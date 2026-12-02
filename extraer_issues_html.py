"""Lista, en las 4 organizaciones de Azure DevOps, los pipelines que tienen 'QG' en el nombre y busca dentro de cada
uno el project key de SonarQube.

Uso:
    1. En la lista ORGANIZATIONS (más abajo) pon el PAT de cada organización, o déjalo en "xxxx"
       y defínelo como variable de entorno AZDO_PAT_<ORGANIZACION> (ej. AZDO_PAT_AEL_NOMINA).
    2. python listar_pipelines_qg.py

Opcional, para comprobar que el project key existe en SonarQube:
    set SONAR_URL=https://tu-sonarqube   y   set SONAR_TOKEN=<token>

El PAT de Azure DevOps necesita permisos de solo lectura: Build (Read), Project and Team (Read)
y Code (Read) (para leer el YAML y las políticas de rama).

Si aparece "CERTIFICATE_VERIFY_FAILED ... self-signed certificate in certificate chain":
    pip install truststore        (el script lo usa solo si está instalado)

Genera pipelines_qg.csv con una fila por pipeline. Los lista como están creados en Pipelines,
estén o no como build validation. El project key se busca así:
  - pipeline YAML: en el archivo YAML del repo (projectKey, cliProjectKey o sonar.projectKey)
  - pipeline clásico: en los pasos de la definición
  - si el valor es una variable $(nombre), se reemplaza con las variables del pipeline
Si el YAML usa plantillas (template:) en otro archivo, el key puede no aparecer: queda marcado
para revisarlo a mano.
"""
import base64
import csv
import os
import re

import requests

# En redes corporativas con inspección SSL, Python no confía en el certificado de la empresa.
# truststore hace que use los certificados de Windows (donde ya está el de la empresa).
# Instálalo una vez con:  pip install truststore
try:
    import truststore

    truststore.inject_into_ssl()
except ImportError:
    pass

# Las 4 organizaciones de Azure DevOps. Reemplaza "xxxx" por el PAT de cada una.
# Mejor no guardar los PAT en el archivo: si dejas "xxxx", se toma de la variable de entorno
# AZDO_PAT_<ORGANIZACION> (por ejemplo AZDO_PAT_AEL_NOMINA).
ORGANIZATIONS = [
    {"name": "AEL-Fanaia", "pat": "xxxx"},
    {"name": "AEL-DatosEnLinea", "pat": "xxxx"},
    {"name": "AEL-Nomina", "pat": "xxxx"},
    {"name": "AEL-Transversales", "pat": "xxxx"},
]
VERIFICAR_SSL = False  # False porque la red de la empresa re-firma los certificados; True para verificar
FILTRO = "QG"  # texto que debe contener el nombre del pipeline, en cualquier parte y sin importar mayúsculas
API = "7.1"

if not VERIFICAR_SSL:
    import urllib3

    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Organización que se está procesando (la cambia el bucle del final).
base = ""
headers = {}


def usar_organizacion(org):
    """Selecciona la organización y su PAT (del diccionario o de AZDO_PAT_<ORGANIZACION>)."""
    global base, headers
    pat = org.get("pat")
    if not pat or pat == "xxxx":
        clave = "AZDO_PAT_" + re.sub(r"\W", "_", org["name"]).upper()
        pat = os.environ.get(clave) or os.environ["AZDO_PAT"]
    headers = {"Authorization": "Basic " + base64.b64encode(f":{pat}".encode()).decode()}
    base = f"https://dev.azure.com/{org['name']}"


SONAR_URL = os.environ.get("SONAR_URL", "").rstrip("/")
SONAR_TOKEN = os.environ.get("SONAR_TOKEN", "")

# projectKey / cliProjectKey en la tarea SonarQubePrepare, o -Dsonar.projectKey / /k: en propiedades
PATRONES_KEY = [
    re.compile(r"(?im)^\s*-?\s*(?:projectKey|cliProjectKey)\s*:\s*['\"]?([^'\"\s#]+)"),
    re.compile(r"(?i)sonar\.projectKey\s*[=:]\s*['\"]?([^\s'\"]+)"),
    re.compile(r"(?i)/k:['\"]?([^\s'\"]+)"),
]


def get(url, params=None, extra_headers=None):
    h = {**headers, **(extra_headers or {})}
    r = requests.get(url, headers=h, params=params, timeout=60, verify=VERIFICAR_SSL)
    r.raise_for_status()
    return r


def paginar(url, params, clave="value"):
    """Recorre respuestas paginadas con x-ms-continuationtoken."""
    params = dict(params)
    while True:
        r = get(url, params)
        yield from r.json()[clave]
        token = r.headers.get("x-ms-continuationtoken")
        if not token:
            return
        params["continuationToken"] = token


def proyectos():
    return paginar(f"{base}/_apis/projects", {"api-version": API, "$top": 200})


def definiciones(proyecto):
    return paginar(
        f"{base}/{proyecto}/_apis/build/definitions",
        {"api-version": API, "$top": 1000, "includeLatestBuilds": "true"},
    )


def build_validations(proyecto):
    """{id_pipeline: [politicas]} con las build validations del proyecto."""
    por_pipeline = {}
    for pol in paginar(f"{base}/{proyecto}/_apis/policy/configurations", {"api-version": API}):
        if pol["type"]["displayName"] != "Build":
            continue
        por_pipeline.setdefault(pol["settings"].get("buildDefinitionId"), []).append(pol)
    return por_pipeline


def resolver_variables(valor, variables):
    """Reemplaza $(nombre) con el valor de las variables del pipeline, si existe."""
    def sustituir(m):
        v = (variables.get(m.group(1)) or {}).get("value")
        return v if v else m.group(0)

    return re.sub(r"\$\(([^)]+)\)", sustituir, valor)


def key_en_texto(texto):
    for patron in PATRONES_KEY:
        m = patron.search(texto)
        if m:
            return m.group(1)
    return None


def project_key(proyecto, definicion_id):
    """Devuelve (project_key, origen). Abre la definición completa del pipeline."""
    d = get(
        f"{base}/{proyecto}/_apis/build/definitions/{definicion_id}", {"api-version": API}
    ).json()
    variables = d.get("variables") or {}
    proceso = d.get("process") or {}

    if proceso.get("yamlFilename"):  # pipeline YAML: se lee el archivo del repo
        repo = d.get("repository") or {}
        rama = (repo.get("defaultBranch") or "refs/heads/main").replace("refs/heads/", "")
        try:
            r = get(
                f"{base}/{proyecto}/_apis/git/repositories/{repo['id']}/items",
                {
                    "path": proceso["yamlFilename"],
                    "includeContent": "true",
                    "versionDescriptor.version": rama,
                    "versionDescriptor.versionType": "branch",
                    "api-version": API,
                },
                {"Accept": "application/json"},
            )
        except requests.HTTPError as ex:
            return None, f"no se pudo leer el YAML ({ex.response.status_code})"
        texto = r.json().get("content", "")
        key = key_en_texto(texto)
        if key:
            return resolver_variables(key, variables), "YAML"
        if re.search(r"(?im)^\s*-?\s*template\s*:", texto):
            return None, "usa plantilla: revisar a mano"
        return None, "no se encontró en el YAML"

    # pipeline clásico: se recorren los pasos
    for fase in proceso.get("phases") or []:
        for paso in fase.get("steps") or []:
            entradas = paso.get("inputs") or {}
            key = entradas.get("projectKey") or entradas.get("cliProjectKey")
            if not key:
                key = key_en_texto(" ".join(str(v) for v in entradas.values()))
            if key:
                return resolver_variables(key, variables), "clásico"
    return None, "no se encontró en los pasos"


def existe_en_sonarqube(key):
    if not (SONAR_URL and SONAR_TOKEN and key) or "$(" in key:
        return ""
    r = requests.get(
        f"{SONAR_URL}/api/projects/search",
        params={"projects": key},
        auth=(SONAR_TOKEN, ""),
        timeout=60,
        verify=VERIFICAR_SSL,
    )
    if r.status_code != 200:
        return "error"
    return "Sí" if r.json().get("components") else "No"


def log(*args):
    print(*args, flush=True)


def procesar_organizacion(org):
    usar_organizacion(org)
    log(f"\n=== Organización {org['name']} ===")
    lista = list(proyectos())
    log(f"{len(lista)} proyectos")
    for i, p in enumerate(lista, 1):
        log(f"[{i}/{len(lista)}] Proyecto {p['name']} ...")
        try:
            validaciones = build_validations(p["name"])
            definiciones_proyecto = list(definiciones(p["name"]))
        except requests.HTTPError as ex:
            log(f"    sin acceso o error {ex.response.status_code}, se omite")
            continue
        coinciden = [d for d in definiciones_proyecto if FILTRO.lower() in d["name"].lower()]
        log(f"    {len(definiciones_proyecto)} pipelines, {len(coinciden)} con '{FILTRO}'")
        for d in coinciden:
            try:
                f = fila(org["name"], p, d, validaciones)
            except requests.HTTPError as ex:
                log(f"    {d['name']}: error {ex.response.status_code}, se omite")
                continue
            log(f"    - {d['name']} -> key: {f['sonar_project_key'] or '(no encontrado)'}")
            yield f


def fila(org, p, d, validaciones):
    pols = [x for x in validaciones.get(d["id"], []) if x.get("isEnabled")]
    ultimo = d.get("latestBuild") or {}
    key, origen = project_key(p["name"], d["id"])
    return {
            "organizacion": org,
            "proyecto": p["name"],
            "pipeline": d["name"],
            "qg_como_palabra": "Sí" if re.search(rf"(?<![A-Za-z]){re.escape(FILTRO)}(?![A-Za-z])", d["name"], re.I) else "No",
            "carpeta": d.get("path"),
            "repositorio": (d.get("repository") or {}).get("name"),
            "sonar_project_key": key or "",
            "origen_key": origen,
            "existe_en_sonarqube": existe_en_sonarqube(key),
            "estado_definicion": d.get("queueStatus"),
            "ultimo_resultado": ultimo.get("result") or ultimo.get("status"),
            "ultima_ejecucion": ultimo.get("finishTime") or ultimo.get("queueTime"),
            "es_build_validation": "Sí" if pols else "No",
            "bloqueante": "Sí" if any(x.get("isBlocking") for x in pols) else "No",
            "url": d["_links"]["web"]["href"],
    }


filas = []
log("Iniciando...")
for org in ORGANIZATIONS:
    try:
        filas.extend(procesar_organizacion(org))
    except requests.RequestException as ex:
        log(f"Organización {org['name']}: error de conexión o permisos: {ex}. Revisa el nombre, el PAT y la red.")

with open("pipelines_qg.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=filas[0].keys() if filas else ["organizacion"])
    w.writeheader()
    w.writerows(filas)

sin_key = sum(1 for x in filas if not x["sonar_project_key"])
log(f"\n{len(filas)} pipelines con '{FILTRO}' en el nombre -> pipelines_qg.csv")
log(f"{sin_key} sin project key encontrado (ver columna origen_key)")
