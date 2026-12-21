import requests
import urllib3

SONAR_URL = "https://tu-sonar"
SONAR_TOKEN = "TU_TOKEN"
PROYECTO = "Administradora.Monitor.Nube:PruebaQG"
VERIFICAR_SSL = False

if not VERIFICAR_SSL:
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

if not PROYECTO.endswith(":PruebaQG"):
    raise SystemExit("Bloqueado: solo se eliminan proyectos que terminen en ':PruebaQG'.")

url = SONAR_URL.strip().rstrip("/")
auth = (SONAR_TOKEN.strip(), "")

r = requests.get(f"{url}/api/components/show", params={"component": PROYECTO},
                 auth=auth, verify=VERIFICAR_SSL, timeout=30)
if r.status_code == 404:
    raise SystemExit(f"El proyecto '{PROYECTO}' no existe.")
if r.status_code != 200:
    raise SystemExit(f"No se pudo consultar: HTTP {r.status_code} {r.text[:200]}")

print(f"Se eliminará '{PROYECTO}' de {url}. No se puede deshacer.")
if input("Escribe la key completa para confirmar: ").strip() != PROYECTO:
    raise SystemExit("Cancelado. No se eliminó nada.")

r = requests.post(f"{url}/api/projects/delete", data={"project": PROYECTO},
                  auth=auth, verify=VERIFICAR_SSL, timeout=120, allow_redirects=False)
if r.status_code == 204:
    print("Proyecto eliminado.")
elif r.status_code in (401, 403):
    raise SystemExit("El token no tiene permiso para eliminar el proyecto.")
else:
    raise SystemExit(f"No se pudo eliminar: HTTP {r.status_code} {r.text[:200]}")
