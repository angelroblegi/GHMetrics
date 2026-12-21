from getpass import getpass

import requests

PROYECTO = "Administradora.Monitor.Nube:PruebaQG"
VERIFICAR_SSL = True

if not PROYECTO.endswith(":PruebaQG"):
    raise SystemExit("Bloqueado: solo se eliminan proyectos que terminen en ':PruebaQG'.")

url = input("URL de SonarQube: ").strip().rstrip("/")
token = getpass("Token de usuario: ").strip()

s = requests.Session()
s.auth = (token, "")
s.verify = VERIFICAR_SSL

r = s.get(f"{url}/api/components/show", params={"component": PROYECTO}, timeout=30)
if r.status_code == 404:
    raise SystemExit(f"El proyecto '{PROYECTO}' no existe.")
if r.status_code != 200:
    raise SystemExit(f"No se pudo consultar: HTTP {r.status_code} {r.text[:200]}")

print(f"Se eliminará '{PROYECTO}' de {url}. No se puede deshacer.")
if input("Escribe la key completa para confirmar: ").strip() != PROYECTO:
    raise SystemExit("Cancelado. No se eliminó nada.")

r = s.post(f"{url}/api/projects/delete", data={"project": PROYECTO}, timeout=120, allow_redirects=False)
if r.status_code == 204:
    print("Proyecto eliminado.")
elif r.status_code in (401, 403):
    raise SystemExit("El token no tiene permiso para eliminar el proyecto.")
else:
    raise SystemExit(f"No se pudo eliminar: HTTP {r.status_code} {r.text[:200]}")
