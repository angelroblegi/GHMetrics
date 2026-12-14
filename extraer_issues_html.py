"""
Extracción de datos para el plan de cobertura 2027
==================================================

Solo extrae datos; no filtra ni elige. Junta en un Excel:
  - Todos los proyectos de SonarQube con sus métricas de cobertura, tamaño y complejidad.
  - La célula y la cobertura de cada componente según metricas_2026-11.xlsx,
    incluidos los componentes que están en ese archivo y no en SonarQube.

Uso:
    set SONAR_TOKEN=xxxxx            (Windows)   |  export SONAR_TOKEN=xxxxx  (bash)
    python candidatos_cobertura_2027.py

Requisitos: pip install requests pandas openpyxl
"""

import os
import sys
import unicodedata
from datetime import datetime

import pandas as pd
import requests
import urllib3

# ============================================================================
# CONFIGURACIÓN
# ============================================================================
SONAR_URL = "https://TU-SERVIDOR-SONARQUBE"        # <-- poner la URL del servidor
SONAR_TOKEN = os.getenv("SONAR_TOKEN", "")         # token de usuario (o pegarlo aquí)
VERIFY_SSL = False                                 # False por el proxy corporativo
RAMA = "main"              # rama a medir; si el proyecto no la tiene, usa la rama principal

# Archivo de métricas (se busca junto al script). Hoja y columnas se detectan solas;
# si la detección falla, pon aquí los nombres exactos.
ARCHIVO_METRICAS = "metricas_2026-11.xlsx"
HOJA_METRICAS = None       # None = revisa todas las hojas
COLUMNA_PROYECTO = None    # p. ej. "Proyecto" o "Project Key"
COLUMNA_CELULA = None      # p. ej. "Celula"

ARCHIVO_SALIDA = f"datos_cobertura_2027_{datetime.now():%Y-%m-%d}.xlsx"
# ============================================================================

METRICAS = [
    "coverage", "line_coverage", "branch_coverage",
    "lines_to_cover", "uncovered_lines", "conditions_to_cover", "uncovered_conditions",
    "ncloc", "complexity", "cognitive_complexity",
    "tests", "test_failures", "test_errors",
    "bugs", "code_smells", "sqale_index", "duplicated_lines_density", "alert_status",
]
NOMBRES = {
    "coverage": "Cobertura %", "line_coverage": "Cobertura de líneas %",
    "branch_coverage": "Cobertura de ramas %", "lines_to_cover": "Líneas por cubrir",
    "uncovered_lines": "Líneas sin cubrir", "conditions_to_cover": "Condiciones por cubrir",
    "uncovered_conditions": "Condiciones sin cubrir", "ncloc": "Líneas de código",
    "complexity": "Complejidad ciclomática", "cognitive_complexity": "Complejidad cognitiva",
    "tests": "Pruebas", "test_failures": "Pruebas fallidas", "test_errors": "Pruebas con error",
    "bugs": "Bugs", "code_smells": "Code smells", "sqale_index": "Deuda técnica (min)",
    "duplicated_lines_density": "Duplicación %", "alert_status": "Quality gate",
}

if not VERIFY_SSL:
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
sesion = requests.Session()
sesion.auth = (SONAR_TOKEN, "")
sesion.verify = VERIFY_SSL


# ---------------------------------------------------------------------------
# SonarQube
# ---------------------------------------------------------------------------
def api_get(ruta, params=None, tolerar=(404,)):
    resp = sesion.get(f"{SONAR_URL.rstrip('/')}{ruta}", params=params, timeout=60)
    if resp.status_code in tolerar:
        return None
    resp.raise_for_status()
    return resp.json()


def _paginar(ruta, fecha_key):
    proyectos, pagina = [], 1
    while True:
        datos = api_get(ruta, {"qualifiers": "TRK", "ps": 500, "p": pagina}, tolerar=())
        for c in datos["components"]:
            proyectos.append({"key": c["key"], "nombre": c["name"],
                              "ultimo_analisis": c.get(fecha_key) if fecha_key else None})
        if pagina * 500 >= datos["paging"]["total"]:
            return proyectos
        pagina += 1


def listar_proyectos():
    """/api/projects/search trae la fecha de análisis pero pide permiso de administración."""
    try:
        return _paginar("/api/projects/search", "lastAnalysisDate")
    except requests.HTTPError as e:
        if e.response is None or e.response.status_code != 403:
            raise
        print("  Sin permiso de administración: se listan proyectos sin fecha de análisis.")
        return _paginar("/api/components/search", None)


def medidas_proyecto(key):
    for rama in (RAMA, None):
        params = {"component": key, "metricKeys": ",".join(METRICAS)}
        if rama:
            params["branch"] = rama
        datos = api_get("/api/measures/component", params, tolerar=(400, 404))
        if datos:
            return ({m["metric"]: m.get("value") for m in datos["component"].get("measures", [])},
                    rama or "(principal)")
    return {}, "sin datos"


# ---------------------------------------------------------------------------
# Archivo de métricas
# ---------------------------------------------------------------------------
def _normalizar(texto):
    texto = unicodedata.normalize("NFKD", str(texto)).encode("ascii", "ignore").decode()
    return "".join(ch for ch in texto.lower() if ch.isalnum())


CANDIDATAS_CELULA = ["celula", "celulas", "equipo", "team", "squad"]
CANDIDATAS_PROYECTO = ["projectkey", "key", "clave", "proyectokey", "proyecto", "project",
                       "componente", "nombreproyecto", "projectname", "nombre", "name",
                       "aplicacion", "repositorio"]


def _buscar_columna(columnas, preferida, candidatas):
    normalizadas = {_normalizar(c): c for c in columnas}
    if preferida:
        return normalizadas.get(_normalizar(preferida))
    return next((normalizadas[c] for c in candidatas if c in normalizadas), None)


def cargar_metricas():
    """Devuelve la hoja del archivo que tiene proyecto y célula, con todas sus columnas."""
    ruta = ARCHIVO_METRICAS
    if not os.path.isabs(ruta) and not os.path.exists(ruta):
        ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), ARCHIVO_METRICAS)
    if not os.path.exists(ruta):
        sys.exit(f"No se encontró '{ARCHIVO_METRICAS}'. Ponlo junto al script.")

    hojas = pd.read_excel(ruta, sheet_name=HOJA_METRICAS)
    if isinstance(hojas, pd.DataFrame):
        hojas = {HOJA_METRICAS: hojas}

    for nombre_hoja, df in hojas.items():
        col_proy = _buscar_columna(df.columns, COLUMNA_PROYECTO, CANDIDATAS_PROYECTO)
        col_cel = _buscar_columna(df.columns, COLUMNA_CELULA, CANDIDATAS_CELULA)
        if not (col_proy and col_cel):
            continue
        df = df[df[col_proy].notna()].copy()
        df["_clave"] = df[col_proy].map(_normalizar)
        df = df.drop_duplicates("_clave", keep="last")
        print(f"  Hoja '{nombre_hoja}': proyecto = '{col_proy}', célula = '{col_cel}', "
              f"{len(df)} componentes")
        return df, col_proy, col_cel

    columnas = {h: list(d.columns) for h, d in hojas.items()}
    sys.exit(f"No se identificaron las columnas de proyecto y célula. Columnas: {columnas}. "
             "Pon los nombres exactos en COLUMNA_PROYECTO y COLUMNA_CELULA.")


# ---------------------------------------------------------------------------
# Unión y Excel
# ---------------------------------------------------------------------------
def a_numero(valor):
    try:
        return float(valor)
    except (TypeError, ValueError):
        return valor


def construir_tabla(proyectos, metricas, col_proy, col_cel):
    por_clave = metricas.set_index("_clave")
    extra_cols = [c for c in metricas.columns if c not in (col_proy, col_cel, "_clave")]
    usadas, filas = set(), []

    for i, p in enumerate(proyectos, 1):
        print(f"  [{i}/{len(proyectos)}] {p['key']}".ljust(80), end="\r")
        medidas, rama = medidas_proyecto(p["key"])
        clave = next((c for c in (_normalizar(p["key"]), _normalizar(p["nombre"]))
                      if c in por_clave.index), None)
        fila = {
            "Fuente": "SonarQube y métricas" if clave else "Solo SonarQube",
            "Célula": por_clave.at[clave, col_cel] if clave else None,
            "Componente": p["nombre"],
            "Project key": p["key"],
            "Nombre en métricas": por_clave.at[clave, col_proy] if clave else None,
            "Rama medida": rama,
            "Último análisis": p["ultimo_analisis"][:10] if p["ultimo_analisis"] else None,
        }
        fila.update({NOMBRES[m]: a_numero(medidas.get(m)) for m in METRICAS})
        if clave:
            usadas.add(clave)
            fila.update({f"[métricas] {c}": por_clave.at[clave, c] for c in extra_cols})
        filas.append(fila)
    print()

    for clave, r in por_clave.iterrows():
        if clave in usadas:
            continue
        fila = {"Fuente": "Solo métricas", "Célula": r[col_cel], "Componente": r[col_proy],
                "Nombre en métricas": r[col_proy]}
        fila.update({f"[métricas] {c}": r[c] for c in extra_cols})
        filas.append(fila)

    return pd.DataFrame(filas)


def escribir_excel(df):
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter

    info = pd.DataFrame([
        ("Fecha de extracción", datetime.now().strftime("%Y-%m-%d %H:%M")),
        ("Servidor SonarQube", SONAR_URL),
        ("Rama medida", RAMA),
        ("Archivo de métricas", ARCHIVO_METRICAS),
        ("Componentes en SonarQube y métricas", int((df["Fuente"] == "SonarQube y métricas").sum())),
        ("Componentes solo en SonarQube", int((df["Fuente"] == "Solo SonarQube").sum())),
        ("Componentes solo en métricas", int((df["Fuente"] == "Solo métricas").sum())),
    ], columns=["Dato", "Valor"])

    with pd.ExcelWriter(ARCHIVO_SALIDA, engine="openpyxl") as writer:
        for nombre, datos in {"Componentes": df, "Info": info}.items():
            datos.to_excel(writer, sheet_name=nombre, index=False)
            ws = writer.sheets[nombre]
            ws.freeze_panes = "A2"
            ws.auto_filter.ref = ws.dimensions
            for celda in ws[1]:
                celda.font = Font(bold=True, color="FFFFFF")
                celda.fill = PatternFill("solid", fgColor="1F3864")
                celda.alignment = Alignment(wrap_text=True, vertical="center")
            for idx, col in enumerate(datos.columns, 1):
                largo = max([len(str(col))] + [len(str(v)) for v in datos[col].head(200)])
                ws.column_dimensions[get_column_letter(idx)].width = min(max(10, largo + 2), 50)


def main():
    if "TU-SERVIDOR" in SONAR_URL or not SONAR_TOKEN:
        sys.exit("Configura SONAR_URL y la variable de entorno SONAR_TOKEN antes de ejecutar.")

    print(f"1. Leyendo {ARCHIVO_METRICAS}...")
    metricas, col_proy, col_cel = cargar_metricas()

    print("2. Listando proyectos de SonarQube...")
    proyectos = listar_proyectos()
    print(f"   {len(proyectos)} proyectos.")

    print("3. Consultando métricas por proyecto...")
    df = construir_tabla(proyectos, metricas, col_proy, col_cel)

    print("4. Escribiendo Excel...")
    escribir_excel(df)
    print(f"\nListo: {ARCHIVO_SALIDA}")
    for fuente, n in df["Fuente"].value_counts().items():
        print(f"   {fuente}: {n}")


if __name__ == "__main__":
    main()
