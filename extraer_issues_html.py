VERIFICAR_SSL = False  # False porque la red de la empresa re-firma los certificados; True para verificar
FILTRO = "QG"  # texto que debe contener el nombre del pipeline, en cualquier parte y sin importar mayúsculas
API = "7.1"
MAX_LOGS = 60  # cuántos logs de la última ejecución se revisan como último recurso
SALIDA_XLSX = "pipelines_qg.xlsx"
SALIDA_CSV = "pipelines_qg.csv"

if not VERIFICAR_SSL:
    import urllib3

    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Organización que se está procesando (la cambia el bucle del final).
base = ""
headers = {}

# Si dejaste el valor de ejemplo, SonarQube se toma como no configurado (también se pueden usar las
# variables de entorno SONAR_URL y SONAR_TOKEN).
SONAR_URL = (os.environ.get("SONAR_URL") or SONAR_URL).rstrip("/")
SONAR_TOKEN = os.environ.get("SONAR_TOKEN") or SONAR_TOKEN
if "tu-sonarqube" in SONAR_URL:
    SONAR_URL = ""  # sin configurar: no se arma el enlace ni se consulta
if SONAR_TOKEN == "xxxx":
    SONAR_TOKEN = ""

# projectKey / cliProjectKey en la tarea SonarQubePrepare, o -Dsonar.projectKey / /k: en comandos
PATRONES_KEY = [
    re.compile(r"(?im)^\s*-?\s*(?:projectKey|cliProjectKey)\s*:\s*(?:'([^'\n]+)'|\"([^\"\n]+)\"|([^#\n]+?))\s*(?:#.*)?$"),
    re.compile(r"(?i)sonar\.projectKey\s*[=:]\s*['\"]?([^\s'\"]+)"),
    re.compile(r"(?i)/k:\s*['\"]?([^\s'\"]+)"),
]
PATRON_DASHBOARD = re.compile(r"dashboard\?id=([^\s&'\"<>]+)")
PATRON_TEMPLATE = re.compile(r"(?im)^\s*-?\s*template\s*:\s*['\"]?([^\s'\"#]+)")


def log(*args):
    print(*args, flush=True)


def usar_organizacion(org):
    """Selecciona la organización y su PAT (del diccionario o de AZDO_PAT_<ORGANIZACION>)."""
    global base, headers
    pat = org.get("pat")
    if not pat or pat == "xxxx":
        clave = "AZDO_PAT_" + re.sub(r"\W", "_", org["name"]).upper()
        pat = os.environ.get(clave) or os.environ["AZDO_PAT"]
    headers = {"Authorization": "Basic " + base64.b64encode(f":{pat}".encode()).decode()}
    base = f"https://dev.azure.com/{org['name']}"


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


# ---------------------------------------------------------------- búsqueda del project key
# $(Variable)  o  ${{ variables.Variable }}  o  ${{ parameters.Parametro }}
PLACEHOLDER = re.compile(r"\$\(([^)\s]+)\)|\$\{\{\s*(?:variables|parameters)\.([\w.\-]+)\s*\}\}")


def sin_resolver(valor):
    return bool(valor and PLACEHOLDER.search(valor))


def valores_de_grupo(grupo):
    """{nombre_en_minusculas: valor} de un grupo de variables (sin secretos)."""
    salida = {}
    for nombre, v in (grupo.get("variables") or {}).items():
        if isinstance(v, dict) and v.get("value") not in (None, "") and not v.get("isSecret"):
            salida[nombre.lower()] = str(v["value"])
    return salida


def variables_de_definicion(proyecto, completa, d):
    """Variables que el pipeline conoce: predefinidas, propias y de sus grupos de variables."""
    repo = completa.get("repository") or {}
    ctx = {
        "build.repository.name": repo.get("name") or "",
        "build.repository.id": repo.get("id") or "",
        "build.definitionname": d.get("name", ""),
        "system.teamproject": proyecto,
    }
    for nombre, v in (completa.get("variables") or {}).items():
        if isinstance(v, dict) and v.get("value") not in (None, "") and not v.get("isSecret"):
            ctx[nombre.lower()] = str(v["value"])
    grupos = completa.get("variableGroups") or []
    for g in grupos:  # por si ya vienen los valores en la definición
        ctx.update(valores_de_grupo(g))
    ids = [str(g["id"]) for g in grupos if g.get("id")]
    if ids:
        try:
            lista = get(
                f"{base}/{proyecto}/_apis/distributedtask/variablegroups",
                {"groupIds": ",".join(ids), "api-version": API},
            ).json()["value"]
            for g in lista:
                ctx.update(valores_de_grupo(g))
        except (requests.HTTPError, KeyError):
            pass
    return {k: v for k, v in ctx.items() if v}


def grupo_por_nombre(proyecto, nombre):
    try:
        lista = get(
            f"{base}/{proyecto}/_apis/distributedtask/variablegroups",
            {"groupName": nombre, "api-version": API},
        ).json()["value"]
    except (requests.HTTPError, KeyError):
        return {}
    salida = {}
    for g in lista:
        salida.update(valores_de_grupo(g))
    return salida


def grupos_en_textos(textos):
    """Nombres de grupos de variables que usa el YAML:  variables: - group: Nombre"""
    nombres = []
    for t in textos:
        nombres += [n.strip() for n in re.findall(r"(?im)^\s*-\s*group\s*:\s*['\"]?([^'\"\n#]+)", t)]
    return list(dict.fromkeys(nombres))


def buscar_variable_en_textos(nombre, textos):
    """Valor de una variable o parámetro definido en el YAML (o en sus plantillas)."""
    n = re.escape(nombre)
    patrones = [
        # - name: Variable
        #   value: Valor
        rf"(?im)^\s*-?\s*name\s*:\s*['\"]?{n}['\"]?\s*\n\s*value\s*:\s*['\"]?([^'\"\n#]+)",
        # Variable: Valor
        rf"(?im)^\s*{n}\s*:\s*['\"]?([^'\"\n#|>]+)",
        # parameters: - name: Parametro / default: Valor
        rf"(?im)^\s*-?\s*name\s*:\s*['\"]?{n}['\"]?\s*\n(?:\s+\w+\s*:.*\n){{0,3}}?\s+default\s*:\s*['\"]?([^'\"\n#]+)",
    ]
    for t in textos:
        for p in patrones:
            m = re.search(p, t)
            if m and m.group(1).strip():
                return m.group(1).strip()
    return None


def resolver(valor, ctx, textos=()):
    """Reemplaza las variables del valor con las del pipeline, los grupos y el YAML."""
    def sustituir(m):
        nombre = m.group(1) or m.group(2)
        v = ctx.get(nombre.lower())
        if v is None and textos:
            v = buscar_variable_en_textos(nombre, textos)
        return v if v else m.group(0)

    for _ in range(5):  # una variable puede apuntar a otra
        nuevo = PLACEHOLDER.sub(sustituir, valor)
        if nuevo == valor:
            break
        valor = nuevo
    return valor


def key_en_texto(texto):
    for patron in PATRONES_KEY:
        m = patron.search(texto)
        if m:
            valor = next((g for g in m.groups() if g), None)
            if valor:
                return valor.strip()
    return None


def leer_archivo(proyecto, repo_id, ruta, rama):
    """Contenido de un archivo del repo, o None si no se puede leer."""
    try:
        r = get(
            f"{base}/{proyecto}/_apis/git/repositories/{repo_id}/items",
            {
                "path": ruta,
                "includeContent": "true",
                "versionDescriptor.version": rama,
                "versionDescriptor.versionType": "branch",
                "api-version": API,
            },
            {"Accept": "application/json"},
        )
    except requests.HTTPError:
        return None
    return r.json().get("content", "")


def plantillas_del_repo(texto, ruta):
    """Rutas de las plantillas (template:) que están en el mismo repo."""
    rutas = []
    for ref in PATRON_TEMPLATE.findall(texto):
        if "@" in ref and not ref.endswith("@self"):
            continue  # plantilla de otro repo: se resuelve con los logs
        ref = ref.split("@")[0]
        rutas.append(ref if ref.startswith("/") else posixpath.normpath(posixpath.join(posixpath.dirname(ruta), ref)))
    return rutas


def key_en_yaml(proyecto, repo_id, ruta, rama, vistos, nivel=0):
    """Busca el key en el YAML y en las plantillas del mismo repo. Devuelve (key, origen)."""
    ruta = ruta if ruta.startswith("/") else "/" + ruta
    if ruta in vistos or nivel > 3:
        return None, ""
    vistos.add(ruta)
    texto = leer_archivo(proyecto, repo_id, ruta, rama)
    if texto is None:
        return None, ""
    key = key_en_texto(texto)
    if key:
        return key, "YAML" if nivel == 0 else "YAML (plantilla)"
    for destino in plantillas_del_repo(texto, ruta):
        key, origen = key_en_yaml(proyecto, repo_id, destino, rama, vistos, nivel + 1)
        if key:
            return key, origen
    return None, ""


def textos_yaml(proyecto, repo_id, ruta, rama, vistos=None, nivel=0):
    """Texto del YAML y de todas sus plantillas del mismo repo (para buscar variables)."""
    vistos = set() if vistos is None else vistos
    ruta = ruta if ruta.startswith("/") else "/" + ruta
    if ruta in vistos or nivel > 3:
        return []
    vistos.add(ruta)
    texto = leer_archivo(proyecto, repo_id, ruta, rama)
    if texto is None:
        return []
    textos = [texto]
    for destino in plantillas_del_repo(texto, ruta):
        textos += textos_yaml(proyecto, repo_id, destino, rama, vistos, nivel + 1)
    return textos


def pasos_clasicos(proceso):
    for fase in proceso.get("phases") or []:
        yield from fase.get("steps") or []


def key_en_entradas(entradas):
    """Key en las entradas de un paso (tarea SonarQubePrepare, scripts, propiedades extra)."""
    key = entradas.get("projectKey") or entradas.get("cliProjectKey")
    if key:
        return key
    return key_en_texto(" ".join(str(v) for v in entradas.values()))


def key_clasico(proyecto, d_completa, repo_id, rama, ctx):
    """Recorre los pasos del pipeline clásico. Devuelve (key, origen); el key puede traer $(variables)."""
    for paso in pasos_clasicos(d_completa.get("process") or {}):
        entradas = paso.get("inputs") or {}
        tarea = paso.get("task") or {}

        if tarea.get("definitionType") == "metaTask":  # grupo de tareas
            try:
                grupo = get(
                    f"{base}/{proyecto}/_apis/distributedtask/taskgroups/{tarea['id']}",
                    {"api-version": API},
                ).json()["value"][0]
            except (requests.HTTPError, IndexError, KeyError):
                continue
            parametros = {k.lower(): str(v) for k, v in entradas.items()}
            for interno in grupo.get("tasks") or []:
                key = key_en_entradas(interno.get("inputs") or {})
                if key:
                    return resolver(key, {**ctx, **parametros}), "clásico (grupo de tareas)"
            continue

        key = key_en_entradas(entradas)
        if key:
            return key, "clásico"

        # tarea configurada con un archivo (sonar-project.properties) en el repo
        if str(entradas.get("configMode", "")).lower() == "file" or entradas.get("configFile"):
            archivo = entradas.get("configFile") or "sonar-project.properties"
            texto = leer_archivo(proyecto, repo_id, "/" + archivo.lstrip("/"), rama)
            key = key_en_texto(texto or "")
            if key:
                return key, "clásico (archivo de configuración)"
    return None, ""


def key_en_logs(proyecto, build_id):
    """Último recurso: revisa los logs de la última ejecución."""
    try:
        logs = get(
            f"{base}/{proyecto}/_apis/build/builds/{build_id}/logs", {"api-version": API}
        ).json()["value"]
    except requests.HTTPError:
        return None
    candidato = None
    for lg in sorted(logs, key=lambda x: x["id"], reverse=True)[:MAX_LOGS]:
        try:
            texto = get(
                f"{base}/{proyecto}/_apis/build/builds/{build_id}/logs/{lg['id']}",
                {"api-version": API},
                {"Accept": "text/plain"},
            ).text
        except requests.HTTPError:
            continue
        m = PATRON_DASHBOARD.search(texto)
        if m:
            return unquote(m.group(1))
        k = key_en_texto(texto)
        if k and not sin_resolver(k):
            candidato = candidato or k
    return candidato


def project_key(proyecto, d):
    """Devuelve (project_key, tipo_pipeline, origen, key_en_el_pipeline).

    key_en_el_pipeline es el texto tal como está escrito (por ejemplo "$(SonarProject)")."""
    completa = get(
        f"{base}/{proyecto}/_apis/build/definitions/{d['id']}", {"api-version": API}
    ).json()
    ctx = variables_de_definicion(proyecto, completa, d)
    proceso = completa.get("process") or {}
    repo = completa.get("repository") or {}
    rama = (repo.get("defaultBranch") or "refs/heads/main").replace("refs/heads/", "")
    textos = []

    if proceso.get("yamlFilename"):
        tipo = "YAML"
        key, origen = key_en_yaml(proyecto, repo.get("id"), proceso["yamlFilename"], rama, set())
    else:
        tipo = "clásico"
        key, origen = key_clasico(proyecto, completa, repo.get("id"), rama, ctx)

    original = key or ""
    if key and sin_resolver(key):
        # 1) variables del pipeline y de sus grupos
        key = resolver(key, ctx)
        # 2) variables definidas en el YAML, sus plantillas o en grupos que el YAML usa
        if sin_resolver(key) and tipo == "YAML":
            textos = textos_yaml(proyecto, repo.get("id"), proceso["yamlFilename"], rama)
            for nombre_grupo in grupos_en_textos(textos):
                for k, v in grupo_por_nombre(proyecto, nombre_grupo).items():
                    ctx.setdefault(k, v)
            key = resolver(key, ctx, textos)
        if not sin_resolver(key):
            origen = f"{origen} (variable resuelta)"

    ultima = d.get("latestCompletedBuild") or d.get("latestBuild")
    if key and not sin_resolver(key):
        return key, tipo, origen, original

    # el key no está, o sigue con una variable sin valor: se confía en el log de la última ejecución
    if ultima:
        k_log = key_en_logs(proyecto, ultima["id"])
        if k_log:
            motivo = f"la definición dice {original}" if original else "no estaba en la definición"
            return k_log, tipo, f"log de la última ejecución ({motivo})", original
    if key:
        return key, tipo, f"variable sin resolver (el valor se define en tiempo de ejecución o es secreto)", original
    return None, tipo, "no encontrado" + ("" if ultima else " y sin ejecuciones para revisar los logs"), original


def sonar_get(ruta, params):
    return requests.get(
        f"{SONAR_URL}{ruta}", params=params, auth=(SONAR_TOKEN, ""), timeout=60, verify=VERIFICAR_SSL
    )


SONAR_PROYECTOS = None  # {key: nombre} de todos los proyectos de SonarQube, si se pudo consultar


def cargar_proyectos_sonarqube():
    """Consulta la API de SonarQube (api/components/search, proyectos) y guarda todos los keys."""
    global SONAR_PROYECTOS
    if not (SONAR_URL and SONAR_TOKEN):
        log("SonarQube sin configurar (URL y token): no se consulta si existen los proyectos.")
        return
    log(f"\nConsultando proyectos en SonarQube ({SONAR_URL}) ...")
    proyectos_sonar, pagina = {}, 1
    try:
        while True:
            r = sonar_get("/api/components/search", {"qualifiers": "TRK", "ps": 500, "p": pagina})
            if r.status_code != 200:
                log(f"    SonarQube respondió {r.status_code}: {r.text[:200]}. Se consultará proyecto por proyecto.")
                return
            datos = r.json()
            for c in datos.get("components", []):
                proyectos_sonar[c["key"]] = c.get("name", "")
            if pagina * 500 >= datos["paging"]["total"] or pagina >= 20:
                break
            pagina += 1
    except requests.RequestException as ex:
        log(f"    No se pudo conectar con SonarQube: {ex}")
        return
    SONAR_PROYECTOS = proyectos_sonar
    log(f"    {len(proyectos_sonar)} proyectos en SonarQube")


def consulta_sonarqube(key):
    """Consulta a la API de SonarQube si el project key existe. Devuelve (existe, ultimo_analisis, enlace).

    Nunca se da por existente un key sin consultarlo: el resultado es "Sí" solo si la API lo confirma;
    si no se pudo consultar, lo dice."""
    if not key:
        return "", "", ""
    if sin_resolver(key):
        return "key sin resolver (variable)", "", ""
    if not SONAR_URL:
        return "no consultado (falta SONAR_URL)", "", ""
    if not SONAR_TOKEN:
        return "no consultado (falta SONAR_TOKEN)", "", ""
    try:
        r = sonar_get("/api/components/show", {"component": key})
    except requests.RequestException:
        return "no consultado (error de conexión)", "", ""
    if r.status_code == 200:
        comp = r.json().get("component") or {}
        if comp.get("qualifier") not in (None, "TRK"):
            return f"No (ese key es de tipo {comp.get('qualifier')}, no un proyecto)", "", ""
        enlace = f"{SONAR_URL}/dashboard?id={quote(key, safe='')}"
        return "Sí", (comp.get("analysisDate") or "")[:10], enlace
    if r.status_code == 404:
        # puede que el key esté escrito distinto (mayúsculas/minúsculas) en SonarQube
        parecido = next((k for k in (SONAR_PROYECTOS or {}) if k.lower() == key.lower()), None)
        return (f"No (en SonarQube existe como {parecido})" if parecido else "No"), "", ""
    if r.status_code in (401, 403):
        return "no consultado (token sin permiso)", "", ""
    return f"no consultado (error {r.status_code})", "", ""


# ---------------------------------------------------------------- recorrido
def fila(org, p, d, validaciones):
    pols = [x for x in validaciones.get(d["id"], []) if x.get("isEnabled")]
    ultimo = d.get("latestBuild") or {}
    key, tipo, origen, key_original = project_key(p["name"], d)
    existe, analisis, enlace_sonar = consulta_sonarqube(key)
    return {
        "organizacion": org,
        "proyecto": p["name"],
        "pipeline": d["name"],
        "qg_como_palabra": "Sí" if re.search(rf"(?<![A-Za-z]){re.escape(FILTRO)}(?![A-Za-z])", d["name"], re.I) else "No",
        "tipo": tipo,
        "carpeta": d.get("path"),
        "repositorio": (d.get("repository") or {}).get("name"),
        "sonar_project_key": key or "",
        "key_escrito_en_pipeline": key_original if key_original and key_original != key else "",
        "origen_key": origen,
        "existe_en_sonarqube": existe,
        "ultimo_analisis_sonarqube": analisis,
        "link_sonarqube": enlace_sonar,
        "estado_definicion": d.get("queueStatus"),
        "ultimo_resultado": ultimo.get("result") or ultimo.get("status"),
        "ultima_ejecucion": ultimo.get("finishTime") or ultimo.get("queueTime"),
        "es_build_validation": "Sí" if pols else "No",
        "bloqueante": "Sí" if any(x.get("isBlocking") for x in pols) else "No",
        "url": d["_links"]["web"]["href"],
    }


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
            except requests.RequestException as ex:
                log(f"    {d['name']}: error {ex}, se omite")
                continue
            log(f"    - {d['name']} ({f['tipo']}) -> key: {f['sonar_project_key'] or '(no encontrado)'} [{f['origen_key']}] | en SonarQube: {f['existe_en_sonarqube'] or '-'}")
            yield f


# ---------------------------------------------------------------- salida
def guardar_excel(filas):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter

    columnas = list(filas[0].keys())
    wb = Workbook()
    ws = wb.active
    ws.title = "Pipelines QG"
    ws.append(columnas)
    for f in filas:
        ws.append([f[c] if f[c] != "" else None for c in columnas])

    relleno = PatternFill("solid", fgColor="0F2A3D")
    for celda in ws[1]:
        celda.font = Font(bold=True, color="FFFFFF")
        celda.fill = relleno
        celda.alignment = Alignment(vertical="center")
    for nombre in ("url", "link_sonarqube"):  # columnas de enlaces
        col = columnas.index(nombre) + 1
        for fila_xl in range(2, ws.max_row + 1):
            celda = ws.cell(row=fila_xl, column=col)
            if celda.value:
                celda.hyperlink = celda.value
                celda.font = Font(color="0563C1", underline="single")
    for i, c in enumerate(columnas, 1):
        ancho = max(len(str(c)), *(len(str(f[c] or "")) for f in filas))
        ws.column_dimensions[get_column_letter(i)].width = min(ancho + 2, 60)
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions

    # hoja de resumen con fórmulas, para que se actualice si editas la primera hoja
    rs = wb.create_sheet("Resumen")
    rs.append(["organizacion", "pipelines", "con project key", "sin project key", "build validation", "existen en SonarQube", "no existen en SonarQube"])
    letra = {c: get_column_letter(i) for i, c in enumerate(columnas, 1)}
    rango = lambda c: f"'Pipelines QG'!${letra[c]}$2:${letra[c]}${ws.max_row}"
    organizaciones = list(dict.fromkeys(f["organizacion"] for f in filas))
    for n, org in enumerate(organizaciones, 2):
        o = f"$A{n}"
        rs.append([
            org,
            f'=COUNTIF({rango("organizacion")},{o})',
            f'=COUNTIFS({rango("organizacion")},{o},{rango("sonar_project_key")},"<>",{rango("existe_en_sonarqube")},"<>key sin resolver*")',
            f'=B{n}-C{n}',
            f'=COUNTIFS({rango("organizacion")},{o},{rango("es_build_validation")},"Sí")',
            f'=COUNTIFS({rango("organizacion")},{o},{rango("existe_en_sonarqube")},"Sí")',
            f'=COUNTIFS({rango("organizacion")},{o},{rango("existe_en_sonarqube")},"No*")',
        ])
    ultima = len(organizaciones) + 1
    rs.append(["Total"] + [f"=SUM({get_column_letter(c)}2:{get_column_letter(c)}{ultima})" for c in range(2, 8)])
    for fila_xl in (1, ultima + 1):
        for celda in rs[fila_xl]:
            celda.font = Font(bold=True, color="FFFFFF" if fila_xl == 1 else "000000")
            if fila_xl == 1:
                celda.fill = relleno
    for i in range(1, 8):
        rs.column_dimensions[get_column_letter(i)].width = 24

    if SONAR_PROYECTOS is not None:  # proyectos de SonarQube que ningún pipeline con QG usa
        usados = {f["sonar_project_key"] for f in filas if f["sonar_project_key"]}
        sp = wb.create_sheet("SonarQube sin pipeline")
        sp.append(["sonar_project_key", "nombre", "link_sonarqube"])
        for key, nombre in sorted(SONAR_PROYECTOS.items()):
            if key not in usados:
                sp.append([key, nombre, f"{SONAR_URL}/dashboard?id={quote(key, safe='')}"])
        for celda in sp[1]:
            celda.font = Font(bold=True, color="FFFFFF")
            celda.fill = relleno
        for fila_xl in range(2, sp.max_row + 1):
            c = sp.cell(row=fila_xl, column=3)
            c.hyperlink = c.value
            c.font = Font(color="0563C1", underline="single")
        for col, ancho in zip("ABC", (45, 45, 70)):
            sp.column_dimensions[col].width = ancho
        sp.freeze_panes = "A2"
        sp.auto_filter.ref = sp.dimensions
        rs.append([])
        rs.append(["Proyectos de SonarQube sin pipeline con QG", f"=COUNTA('SonarQube sin pipeline'!A2:A{max(sp.max_row, 2)})"])
    wb.save(SALIDA_XLSX)


def guardar(filas):
    if not filas:
        log("No se encontró ningún pipeline; no se genera archivo.")
        return
    try:
        guardar_excel(filas)
        log(f"\nExcel generado: {SALIDA_XLSX}")
    except ImportError:
        with open(SALIDA_CSV, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=filas[0].keys())
            w.writeheader()
            w.writerows(filas)
        log(f"\nNo está instalado openpyxl (pip install openpyxl). Se generó {SALIDA_CSV} en su lugar.")
    sin_key = sum(1 for x in filas if not x["sonar_project_key"])
    log(f"{len(filas)} pipelines con '{FILTRO}' en el nombre, {sin_key} sin project key encontrado")


if __name__ == "__main__":
    filas = []
    log("Iniciando...")
    cargar_proyectos_sonarqube()
    try:
        for org in ORGANIZATIONS:
            try:
                filas.extend(procesar_organizacion(org))
            except requests.RequestException as ex:
                log(f"Organización {org['name']}: error de conexión o permisos: {ex}. Revisa el nombre, el PAT y la red.")
    finally:  # si lo interrumpes con Ctrl+C, igual guarda lo que alcanzó a leer
        guardar(filas)
