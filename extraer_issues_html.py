"""
merges_main_multiorg.py
Consulta las 4 organizaciones de Azure DevOps de AEL y lista los componentes
(repositorios) que tuvieron Pull Requests completados (merge) hacia main.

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
import sys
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


def get_json(s: requests.Session, url: str, params: dict | None = None) -> requests.Response:
    params = dict(params or {})
    params.setdefault("api-version", API_VERSION)
    r = s.get(url, params=params, timeout=60)
    if r.status_code in (401, 203):
        raise PermissionError(f"PAT sin acceso ({r.status_code}) a {url}")
    r.raise_for_status()
    return r


def listar_proyectos(s: requests.Session, org: str) -> list[dict]:
    url = f"https://dev.azure.com/{org}/_apis/projects"
    proyectos, token = [], None
    while True:
        params = {"$top": 200, "stateFilter": "wellFormed"}
        if token:
            params["continuationToken"] = token
        r = get_json(s, url, params)
        proyectos.extend(r.json().get("value", []))
        token = r.headers.get("x-ms-continuationtoken")
        if not token:
            return proyectos


def listar_prs_completados(s, org, proyecto, rama, desde, hasta) -> list[dict]:
    """PRs completados hacia `rama` en todo el proyecto, filtrados por fecha de cierre."""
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
        lote = get_json(s, url, params).json().get("value", [])
        prs.extend(lote)
        if len(lote) < top:
            return prs
        skip += top


def parse_fecha(txt: str | None) -> datetime | None:
    if not txt:
        return None
    txt = txt.rstrip("Z").split(".")[0]
    return datetime.fromisoformat(txt).replace(tzinfo=timezone.utc)


# ---------------------------------------------------------------------------
# Proceso principal
# ---------------------------------------------------------------------------
def recolectar(orgs, ramas, desde, hasta) -> tuple[list[dict], list[str]]:
    detalle, errores = [], []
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
                for pr in prs:
                    repo = pr.get("repository", {})
                    cierre = parse_fecha(pr.get("closedDate"))
                    detalle.append({
                        "Organización": org,
                        "Proyecto": p["name"],
                        "Componente": repo.get("name", ""),
                        "Rama destino": rama,
                        "Rama origen": pr.get("sourceRefName", "").replace("refs/heads/", ""),
                        "PR": pr.get("pullRequestId"),
                        "Título": pr.get("title", ""),
                        "Autor": pr.get("createdBy", {}).get("displayName", ""),
                        "Completado por": (pr.get("closedBy") or {}).get("displayName", ""),
                        "Fecha merge (UTC)": cierre.replace(tzinfo=None) if cierre else None,
                        "Commit merge": (pr.get("lastMergeCommit") or {}).get("commitId", "")[:8],
                        "URL": f"https://dev.azure.com/{org}/{p['name']}/_git/{repo.get('name','')}"
                               f"/pullrequest/{pr.get('pullRequestId')}",
                    })
                if prs:
                    print(f"  {p['name']} [{rama}]: {len(prs)} merges")
    detalle.sort(key=lambda d: d["Fecha merge (UTC)"] or datetime.min, reverse=True)
    return detalle, errores


def resumir(detalle: list[dict]) -> list[dict]:
    grupos = defaultdict(list)
    for d in detalle:
        grupos[(d["Organización"], d["Proyecto"], d["Componente"])].append(d)
    resumen = []
    for (org, proy, comp), items in grupos.items():
        ultimo = max(items, key=lambda x: x["Fecha merge (UTC)"] or datetime.min)
        resumen.append({
            "Organización": org,
            "Proyecto": proy,
            "Componente": comp,
            "# Merges": len(items),
            "Último merge (UTC)": ultimo["Fecha merge (UTC)"],
            "Último PR": ultimo["PR"],
            "Último autor": ultimo["Autor"],
            "Título último PR": ultimo["Título"],
        })
    resumen.sort(key=lambda r: (r["Organización"], -r["# Merges"], r["Componente"]))
    return resumen


def escribir_hoja(ws, filas: list[dict], columnas: list[str]):
    ws.append(columnas)
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="1F4E78")
        c.alignment = Alignment(horizontal="center")
    for f in filas:
        ws.append([f.get(col) for col in columnas])
    for i, col in enumerate(columnas, 1):
        ancho = max([len(str(col))] + [len(str(f.get(col) or "")) for f in filas[:500]])
        ws.column_dimensions[get_column_letter(i)].width = min(ancho + 2, 60)
        if "Fecha" in col or "merge (UTC)" in col:
            for celda in ws.iter_rows(min_row=2, min_col=i, max_col=i):
                celda[0].number_format = "yyyy-mm-dd hh:mm"
    ws.freeze_panes = "A2"
    if filas:
        ws.auto_filter.ref = ws.dimensions


def exportar_excel(detalle, resumen, errores, ruta, desde, hasta, ramas):
    wb = Workbook()
    ws = wb.active
    ws.title = "Resumen componentes"
    escribir_hoja(ws, resumen, ["Organización", "Proyecto", "Componente", "# Merges",
                                "Último merge (UTC)", "Último PR", "Último autor", "Título último PR"])

    ws_org = wb.create_sheet("Por organización")
    conteo = defaultdict(lambda: {"Componentes": 0, "Merges": 0})
    for r in resumen:
        conteo[r["Organización"]]["Componentes"] += 1
        conteo[r["Organización"]]["Merges"] += r["# Merges"]
    escribir_hoja(ws_org, [{"Organización": o, **v} for o, v in conteo.items()],
                  ["Organización", "Componentes", "Merges"])

    ws_det = wb.create_sheet("Detalle PRs")
    escribir_hoja(ws_det, detalle, list(detalle[0].keys()) if detalle else ["Sin datos"])
    for fila in ws_det.iter_rows(min_row=2):
        url = fila[-1]
        if url.value:
            url.hyperlink = url.value
            url.font = Font(color="0563C1", underline="single")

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
    detalle, errores = recolectar(a.orgs, a.ramas, desde, hasta)
    resumen = resumir(detalle)

    print(f"\nTotal: {len(resumen)} componentes, {len(detalle)} merges")
    for r in resumen:
        print(f"  {r['Organización']:<20} {r['Componente']:<55} {r['# Merges']:>3}  "
              f"{r['Último merge (UTC)']:%Y-%m-%d}")
    if errores:
        print(f"\n{len(errores)} errores (ver hoja 'Parámetros'):")
        for e in errores[:10]:
            print("  -", e)

    ruta = a.salida or f"merges_main_{desde:%Y%m%d}_{hasta:%Y%m%d}.xlsx"
    exportar_excel(detalle, resumen, errores, ruta, desde, hasta, a.ramas)
    print(f"\nExcel generado: {ruta}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(1)
