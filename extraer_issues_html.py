"""
merges_main_multiorg.py
Consulta las 4 organizaciones de Azure DevOps de AEL y lista qué componentes
tuvieron Pull Requests completados (merge) hacia main.

Como un repositorio puede tener varios componentes, por cada PR se revisan los
archivos modificados y cada archivo se asigna a su solución así:
  1. Se busca el proyecto (.csproj/.vbproj/.fsproj/.sqlproj) más cercano hacia arriba.
  2. Se busca qué .sln / .slnx incluye ese proyecto (leyendo el contenido del .sln).
  3. Si no hay proyecto o ningún .sln lo referencia: el .sln más cercano hacia arriba.
  4. Si tampoco hay .sln: la carpeta raíz del archivo (primer nivel del repo).

No clona repositorios: usa solo la API REST de Azure DevOps.

Uso:
    1. Pega tus PAT en el diccionario PATS (sección Configuración).
    2. Ajusta DIAS_CONSULTA si quieres otra ventana (default 30).
    3. python merges_main_multiorg.py

Requisitos: pip install requests openpyxl
El PAT necesita alcance "Code (Read)".
OJO: no subas este archivo a un repo con los tokens puestos.
"""

import argparse
import base64
import posixpath
import re
import sys
from urllib.parse import quote
from collections import defaultdict
from datetime import datetime, timedelta, timezone

import requests
import urllib3
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# ---------------------------------------------------------------------------
# Configuración
# ---------------------------------------------------------------------------
# Días hacia atrás a consultar (cámbialo aquí)
DIAS_CONSULTA = 30

# Ramas destino a revisar. Agrega "master" si algún repo aún la usa.
RAMAS = ["main"]

# PAT por organización. Pega aquí tu(s) token(s).
# Si tu PAT es "All accessible organizations", pon el mismo en las 4.
# Deja "" en una organización para saltarla.
PATS = {
    "AEL-Fanaia":        "PEGA_AQUI_TU_PAT",
    "AEL-DatosEnLinea":  "PEGA_AQUI_TU_PAT",
    "AEL-Nomina":        "PEGA_AQUI_TU_PAT",
    "AEL-Transversales": "PEGA_AQUI_TU_PAT",
}

ORGANIZACIONES = list(PATS.keys())
API_VERSION = "7.1"
VERIFY_SSL = False  # proxy corporativo; cambiar a True si no aplica

EXT_PROYECTO = (".csproj", ".vbproj", ".fsproj", ".sqlproj")
EXT_SOLUCION = (".sln", ".slnx")


# ---------------------------------------------------------------------------
# Cliente HTTP
# ---------------------------------------------------------------------------
def crear_sesion(org: str) -> requests.Session:
    pat = PATS.get(org, "").strip()
    if not pat or pat == "PEGA_AQUI_TU_PAT":
        raise RuntimeError(f"No hay PAT configurado para {org} en el diccionario PATS.")
    token = base64.b64encode(f":{pat}".encode()).decode()
    s = requests.Session()
    s.headers.update({"Authorization": f"Basic {token}", "Accept": "application/json"})
    s.verify = VERIFY_SSL
    return s


def get(s: requests.Session, url: str, params: dict | None = None) -> requests.Response:
    params = dict(params or {})
    params.setdefault("api-version", API_VERSION)
    r = s.get(url, params=params, timeout=120)
    if r.status_code in (401, 203):
        raise PermissionError(f"PAT sin acceso ({r.status_code}) a {url}")
    r.raise_for_status()
    return r


def listar_proyectos(s, org) -> list[dict]:
    url = f"https://dev.azure.com/{org}/_apis/projects"
    proyectos, token = [], None
    while True:
        params = {"$top": 200, "stateFilter": "wellFormed"}
        if token:
            params["continuationToken"] = token
        r = get(s, url, params)
        proyectos.extend(r.json().get("value", []))
        token = r.headers.get("x-ms-continuationtoken")
        if not token:
            return proyectos


def listar_prs_completados(s, org, proyecto, rama, desde, hasta) -> list[dict]:
    url = f"https://dev.azure.com/{org}/{proyecto}/_apis/git/pullrequests"
    prs, skip, top = [], 0, 500
    while True:
        params = {
            "searchCriteria.status": "completed",
            "searchCriteria.targetRefName": f"refs/heads/{rama}",
            "searchCriteria.queryTimeRangeType": "closed",
            "searchCriteria.minTime": desde.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "searchCriteria.maxTime": hasta.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "$top": top,
            "$skip": skip,
        }
        lote = get(s, url, params).json().get("value", [])
        prs.extend(lote)
        if len(lote) < top:
            return prs
        skip += top


def archivos_del_pr(s, org, proyecto, repo_id, pr_id) -> list[tuple[str, str]]:
    """Devuelve [(ruta, tipo_cambio)] de la última iteración del PR vs. la base."""
    base = f"https://dev.azure.com/{org}/{proyecto}/_apis/git/repositories/{repo_id}/pullRequests/{pr_id}"
    iteraciones = get(s, f"{base}/iterations").json().get("value", [])
    if not iteraciones:
        return []
    ultima = max(it["id"] for it in iteraciones)
    archivos, skip = [], 0
    while True:
        data = get(s, f"{base}/iterations/{ultima}/changes",
                   {"$top": 2000, "$skip": skip, "$compareTo": 0}).json()
        for c in data.get("changeEntries", []):
            item = c.get("item") or {}
            ruta = item.get("path")
            if ruta and not item.get("isFolder") and item.get("gitObjectType") != "tree":
                archivos.append((ruta, c.get("changeType", "")))
        siguiente = data.get("nextSkip") or 0
        if not siguiente:
            return archivos
        skip = siguiente


# ---------------------------------------------------------------------------
# Mapa de soluciones por repositorio (cacheado)
# ---------------------------------------------------------------------------
def _dir(ruta: str) -> str:
    return ruta.rsplit("/", 1)[0] if "/" in ruta else ""


def _es_ancestro(carpeta: str, ruta: str) -> bool:
    """carpeta '' es la raíz y contiene todo. Comparación sin mayúsculas."""
    c, r = carpeta.lower(), ruta.lower()
    return c == "" or r.startswith(c + "/")


def _proyectos_en_sln(contenido: str, ruta_sln: str) -> set[str]:
    """Rutas absolutas (en minúscula) de los proyectos que incluye un .sln o .slnx."""
    base = _dir(ruta_sln)
    rels = []
    if ruta_sln.lower().endswith(".slnx"):
        rels = re.findall(r'<Project\s+[^>]*Path="([^"]+)"', contenido, re.IGNORECASE)
    else:
        rels = re.findall(r'^Project\("[^"]*"\)\s*=\s*"[^"]*",\s*"([^"]+)"', contenido, re.MULTILINE)
    res = set()
    for rel in rels:
        rel = rel.replace("\\", "/")
        if not rel.lower().endswith(EXT_PROYECTO):
            continue
        abs_ = posixpath.normpath(posixpath.join(base or "/", rel))
        if not abs_.startswith("/"):
            abs_ = "/" + abs_
        res.add(abs_.lower())
    return res


class MapaRepo:
    def __init__(self, proyectos: list[str], soluciones: dict[str, set[str]]):
        self.proyectos = proyectos          # rutas de .csproj
        self.soluciones = soluciones        # ruta .sln -> {rutas csproj en minúscula}

    def proyecto_de(self, archivo: str) -> str | None:
        if archivo.lower().endswith(EXT_PROYECTO):
            return archivo
        candidatos = [p for p in self.proyectos if _es_ancestro(_dir(p), archivo)]
        return max(candidatos, key=lambda p: len(_dir(p))) if candidatos else None

    def solucion_de(self, archivo: str, proyecto: str | None) -> tuple[str | None, str]:
        if archivo.lower().endswith(EXT_SOLUCION):
            return archivo, "Es el .sln"
        if proyecto:
            contienen = [sln for sln, projs in self.soluciones.items() if proyecto.lower() in projs]
            if contienen:
                # si varios .sln incluyen el proyecto, el más cercano en carpetas
                cercanos = [x for x in contienen if _es_ancestro(_dir(x), proyecto)]
                elegido = max(cercanos or contienen, key=lambda x: len(_dir(x)))
                return elegido, "Proyecto referenciado en el .sln"
        ancestros = [sln for sln in self.soluciones if _es_ancestro(_dir(sln), archivo)]
        if ancestros:
            return max(ancestros, key=lambda x: len(_dir(x))), ".sln más cercano en carpetas"
        return None, "Sin .sln"


_cache_mapas: dict[tuple, MapaRepo] = {}


def mapa_repo(s, org, proyecto, repo_id, rama) -> MapaRepo:
    clave = (org, repo_id, rama)
    if clave in _cache_mapas:
        return _cache_mapas[clave]
    url = f"https://dev.azure.com/{org}/{proyecto}/_apis/git/repositories/{repo_id}/items"
    version = {"versionDescriptor.version": rama, "versionDescriptor.versionType": "branch"}
    items = get(s, url, {"scopePath": "/", "recursionLevel": "Full", **version}).json().get("value", [])
    rutas = [i["path"] for i in items if not i.get("isFolder")]
    proyectos = [r for r in rutas if r.lower().endswith(EXT_PROYECTO)]
    soluciones = {}
    for sln in (r for r in rutas if r.lower().endswith(EXT_SOLUCION)):
        try:
            txt = get(s, url, {"path": sln, "includeContent": "true", **version}).json().get("content", "")
            soluciones[sln] = _proyectos_en_sln(txt, sln)
        except Exception:
            soluciones[sln] = set()
    m = MapaRepo(proyectos, soluciones)
    _cache_mapas[clave] = m
    return m


def url_ruta(org, proyecto, repo, ruta, rama) -> str:
    """Link para abrir un archivo o carpeta del repo en Azure DevOps."""
    return (f"https://dev.azure.com/{quote(org)}/{quote(proyecto)}/_git/{quote(repo)}"
            f"?path={quote(ruta)}&version=GB{quote(rama)}")


def carpeta_raiz(archivo: str) -> str:
    partes = archivo.strip("/").split("/")
    return partes[0] if len(partes) > 1 else "(raíz del repo)"


def nombre_componente(sln: str | None, archivo: str) -> str:
    if sln:
        return posixpath.splitext(posixpath.basename(sln))[0]
    return carpeta_raiz(archivo)


# ---------------------------------------------------------------------------
# Proceso principal
# ---------------------------------------------------------------------------
def parse_fecha(txt: str | None) -> datetime | None:
    if not txt:
        return None
    return datetime.fromisoformat(txt.rstrip("Z").split(".")[0])


def recolectar(orgs, ramas, desde, hasta):
    prs_det, archivos_det, errores = [], [], []
    for org in orgs:
        print(f"\n=== {org} ===")
        try:
            s = crear_sesion(org)
            proyectos = listar_proyectos(s, org)
        except Exception as e:
            errores.append(f"{org}: {e}")
            print(f"  ERROR: {e}")
            continue

        for p in proyectos:
            for rama in ramas:
                try:
                    prs = listar_prs_completados(s, org, p["name"], rama, desde, hasta)
                except Exception as e:
                    errores.append(f"{org}/{p['name']} ({rama}): {e}")
                    continue
                if prs:
                    print(f"  {p['name']} [{rama}]: {len(prs)} merges")

                for pr in prs:
                    repo = pr.get("repository", {})
                    repo_id, repo_nom = repo.get("id"), repo.get("name", "")
                    pr_id = pr.get("pullRequestId")
                    cierre = parse_fecha(pr.get("closedDate"))
                    autor = pr.get("createdBy", {}).get("displayName", "")

                    try:
                        mapa = mapa_repo(s, org, p["name"], repo_id, rama)
                        archivos = archivos_del_pr(s, org, p["name"], repo_id, pr_id)
                    except Exception as e:
                        errores.append(f"{org}/{repo_nom} PR {pr_id}: {e}")
                        mapa, archivos = None, []

                    componentes = set()
                    for ruta, tipo in archivos:
                        proj = mapa.proyecto_de(ruta) if mapa else None
                        sln, criterio = mapa.solucion_de(ruta, proj) if mapa else (None, "Sin mapa")
                        comp = nombre_componente(sln, ruta)
                        componentes.add((comp, sln or f"/{carpeta_raiz(ruta)}"))
                        archivos_det.append({
                            "Organización": org, "Proyecto": p["name"], "Repositorio": repo_nom,
                            "PR": pr_id, "Fecha merge": cierre, "Archivo": ruta, "Cambio": tipo,
                            "Proyecto .csproj": proj or "", "Solución (.sln)": sln or "",
                            "Carpeta raíz": carpeta_raiz(ruta), "Componente": comp,
                            "Criterio": criterio,
                            "URL archivo": url_ruta(org, p["name"], repo_nom, ruta, rama),
                        })

                    if not componentes:
                        componentes.add(("(sin archivos detectados)", ""))

                    for comp, ruta_sln in sorted(componentes):
                        prs_det.append({
                            "Organización": org, "Proyecto": p["name"], "Repositorio": repo_nom,
                            "Componente": comp, "Ruta solución / carpeta": ruta_sln,
                            "Rama destino": rama,
                            "Rama origen": pr.get("sourceRefName", "").replace("refs/heads/", ""),
                            "PR": pr_id, "Título": pr.get("title", ""), "Autor": autor,
                            "Completado por": (pr.get("closedBy") or {}).get("displayName", ""),
                            "Fecha merge": cierre,
                            "# Archivos PR": len(archivos),
                            "URL": f"https://dev.azure.com/{quote(org)}/{quote(p['name'])}/_git/{quote(repo_nom)}/pullrequest/{pr_id}",
                            "URL solución": url_ruta(org, p["name"], repo_nom, ruta_sln, rama) if ruta_sln else "",
                        })

    prs_det.sort(key=lambda d: d["Fecha merge"] or datetime.min, reverse=True)
    return prs_det, archivos_det, errores


def resumir(prs_det, archivos_det):
    archivos_por = defaultdict(int)
    for a in archivos_det:
        archivos_por[(a["Organización"], a["Repositorio"], a["Componente"])] += 1

    grupos = defaultdict(list)
    for d in prs_det:
        grupos[(d["Organización"], d["Proyecto"], d["Repositorio"], d["Componente"],
                d["Ruta solución / carpeta"])].append(d)
    resumen = []
    for (org, proy, repo, comp, ruta), items in grupos.items():
        ultimo = max(items, key=lambda x: x["Fecha merge"] or datetime.min)
        resumen.append({
            "Organización": org, "Proyecto": proy, "Repositorio": repo,
            "Componente": comp, "Ruta solución / carpeta": ruta,
            "# PRs": len({i["PR"] for i in items}),
            "# Archivos": archivos_por[(org, repo, comp)],
            "Último merge": ultimo["Fecha merge"], "Último PR": ultimo["PR"],
            "Último autor": ultimo["Autor"],
            "Autores": ", ".join(sorted({i["Autor"] for i in items})),
            "Link solución": ultimo["URL solución"],
            "Link último PR": ultimo["URL"],
        })
    resumen.sort(key=lambda r: (r["Organización"], r["Repositorio"], -r["# PRs"]))
    return resumen


# ---------------------------------------------------------------------------
# Excel
# ---------------------------------------------------------------------------
def escribir_hoja(ws, filas, columnas, cols_url=()):
    ws.append(columnas)
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="1F4E78")
        c.alignment = Alignment(horizontal="center")
    for f in filas:
        ws.append([f.get(col) for col in columnas])
    for i, col in enumerate(columnas, 1):
        ancho = max([len(str(col))] + [len(str(f.get(col) or "")) for f in filas[:500]])
        ws.column_dimensions[get_column_letter(i)].width = 10 if col in cols_url else min(ancho + 2, 70)
        if "merge" in col.lower() and "#" not in col:
            for (celda,) in ws.iter_rows(min_row=2, min_col=i, max_col=i):
                celda.number_format = "yyyy-mm-dd hh:mm"
        if col in cols_url:
            for (celda,) in ws.iter_rows(min_row=2, min_col=i, max_col=i):
                if celda.value:
                    celda.hyperlink = celda.value
                    celda.value = "Abrir"
                    celda.font = Font(color="0563C1", underline="single")
    ws.freeze_panes = "A2"
    if filas:
        ws.auto_filter.ref = ws.dimensions


def exportar_excel(prs_det, archivos_det, resumen, errores, ruta, desde, hasta, ramas):
    wb = Workbook()
    ws = wb.active
    ws.title = "Componentes"
    escribir_hoja(ws, resumen, ["Organización", "Proyecto", "Repositorio", "Componente",
                                "Ruta solución / carpeta", "# PRs", "# Archivos", "Último merge",
                                "Último PR", "Último autor", "Autores", "Link solución", "Link último PR"],
                 cols_url=("Link solución", "Link último PR"))

    ws_org = wb.create_sheet("Por organización")
    conteo = defaultdict(lambda: {"Repositorios": set(), "Componentes": 0, "PRs": set()})
    for r in resumen:
        conteo[r["Organización"]]["Repositorios"].add(r["Repositorio"])
        conteo[r["Organización"]]["Componentes"] += 1
    for d in prs_det:
        conteo[d["Organización"]]["PRs"].add((d["Repositorio"], d["PR"]))
    filas_org = [{"Organización": o, "Repositorios": len(v["Repositorios"]),
                  "Componentes": v["Componentes"], "PRs": len(v["PRs"])} for o, v in conteo.items()]
    escribir_hoja(ws_org, filas_org, ["Organización", "Repositorios", "Componentes", "PRs"])

    ws_pr = wb.create_sheet("Detalle PRs")
    cols_pr = list(prs_det[0].keys()) if prs_det else ["Sin datos"]
    escribir_hoja(ws_pr, prs_det, cols_pr, cols_url=("URL", "URL solución"))

    ws_arch = wb.create_sheet("Archivos")
    cols_arch = list(archivos_det[0].keys()) if archivos_det else ["Sin datos"]
    escribir_hoja(ws_arch, archivos_det, cols_arch, cols_url=("URL archivo",))

    ws_info = wb.create_sheet("Parámetros")
    ws_info.append(["Desde (UTC)", desde.strftime("%Y-%m-%d %H:%M")])
    ws_info.append(["Hasta (UTC)", hasta.strftime("%Y-%m-%d %H:%M")])
    ws_info.append(["Ramas destino", ", ".join(ramas)])
    ws_info.append(["Generado", datetime.now().strftime("%Y-%m-%d %H:%M")])
    ws_info.append([])
    ws_info.append(["Errores"])
    for e in errores or ["(ninguno)"]:
        ws_info.append([e])
    ws_info.column_dimensions["A"].width = 20
    ws_info.column_dimensions["B"].width = 60

    wb.save(ruta)


def main():
    ap = argparse.ArgumentParser(description="Componentes con merge a main en las organizaciones de AEL")
    ap.add_argument("--dias", type=int, default=DIAS_CONSULTA, help=f"Ventana en días (default {DIAS_CONSULTA})")
    ap.add_argument("--desde", help="Fecha inicio YYYY-MM-DD (ignora --dias)")
    ap.add_argument("--hasta", help="Fecha fin YYYY-MM-DD (inclusive, default hoy)")
    ap.add_argument("--ramas", nargs="+", default=RAMAS, help="Ramas destino")
    ap.add_argument("--orgs", nargs="+", default=ORGANIZACIONES, help="Organizaciones a consultar")
    ap.add_argument("--salida", help="Ruta del Excel de salida")
    a = ap.parse_args()

    ahora = datetime.now(timezone.utc)
    hasta = (datetime.strptime(a.hasta, "%Y-%m-%d").replace(tzinfo=timezone.utc) + timedelta(days=1)
             if a.hasta else ahora)
    desde = (datetime.strptime(a.desde, "%Y-%m-%d").replace(tzinfo=timezone.utc)
             if a.desde else ahora - timedelta(days=a.dias))

    print(f"Buscando merges a {a.ramas} entre {desde:%Y-%m-%d %H:%M} y {hasta:%Y-%m-%d %H:%M} UTC")
    prs_det, archivos_det, errores = recolectar(a.orgs, a.ramas, desde, hasta)
    resumen = resumir(prs_det, archivos_det)

    print(f"\nTotal: {len(resumen)} componentes en {len({(d['Organización'], d['Repositorio']) for d in prs_det})} repos")
    for r in resumen:
        fecha = f"{r['Último merge']:%Y-%m-%d}" if r["Último merge"] else ""
        print(f"  {r['Organización']:<18} {r['Repositorio']:<40} -> {r['Componente']:<45} "
              f"PRs: {r['# PRs']:>3}  {fecha}")
    if errores:
        print(f"\n{len(errores)} errores (ver hoja 'Parámetros'):")
        for e in errores[:10]:
            print("  -", e)

    ruta = a.salida or f"merges_main_{desde:%Y%m%d}_{hasta:%Y%m%d}.xlsx"
    exportar_excel(prs_det, archivos_det, resumen, errores, ruta, desde, hasta, a.ramas)
    print(f"\nExcel generado: {ruta}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(1)
