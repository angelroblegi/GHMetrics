onfiguración de npm con Azure DevOps
Guía rápida para configurar autenticación npm con Azure Artifacts.

Contexto
La forma estándar de autenticación con Azure DevOps es usando vsts-npm-auth:

Crear .npmrc del proyecto con:

registry=https://pkgs.dev.azure.com/{ORGANIZACION}/_packaging/{FEED}/npm/registry/ 
always-auth=true
Ejecutar: vsts-npm-auth -config .npmrc
Si este método automático no funciona, usa esta guía para configurar la autenticación manualmente con Personal Access Tokens (PAT).
1. Estructura de archivos
Se necesitan DOS archivos .npmrc separados:

.npmrc del PROYECTO (en la carpeta del código, junto a package.json)
Define el registry de Azure DevOps
Se sube a git (compartido con el equipo)
NO contiene credenciales
.npmrc del USUARIO (en C:\Users\TU_USUARIO\.npmrc)
Contiene las credenciales personales
NO se sube a git
Cada desarrollador tiene el suyo
2. Crear .npmrc del proyecto
En la raíz de tu proyecto, crea el archivo .npmrc con:


registry=https://pkgs.dev.azure.com/{ORGANIZACION}/_packaging/{FEED}/npm/registry/
always-auth=true
strict-ssl=false
Reemplaza:

{ORGANIZACION} → Nombre de tu organización en Azure DevOps
{FEED} → Nombre de tu feed/paquete
Ejemplo:


registry=https://pkgs.dev.azure.com/MiEmpresa/_packaging/MiFeed/npm/registry/
always-auth=true
strict-ssl=false
3. Encontrar tu feed en Azure DevOps
Ve a tu organización de Azure DevOps: https://dev.azure.com/{ORGANIZACION}
Selecciona tu proyecto
En el menú lateral izquierdo, click en "Artifacts"
Verás la lista de feeds disponibles
Click en el feed que quieres usar
Click en "Connect to feed" (botón superior derecho)
Selecciona "npm"
Copia la URL del registry que aparece (será algo como: https://pkgs.dev.azure.com/{ORGANIZACION}/_packaging/{FEED}/npm/registry/)
Ruta alternativa si no ves Artifacts:

Puede estar en el nivel de organización: https://dev.azure.com/{ORGANIZACION}/_artifacts
4. Generar Personal Access Token (PAT)
Ve a: https://dev.azure.com/{ORGANIZACION}/_usersSettings/tokens
Click en "New Token"
Configurar:
Name: npm-access (o el nombre que prefieras)
Scopes: Selecciona según tu rol:
"Packaging (Read)" → Para instalar paquetes únicamente
"Packaging (Read & Write)" → Para instalar Y publicar paquetes
Expiration: Elige la duración
Click en "Create"
Copia el token (solo se muestra una vez)
Recomendación: Usa Read para desarrolladores que solo consumen paquetes, y Read & Write solo para quienes publican paquetes o para CI/CD pipelines.

5. Codificar token en Base64
En PowerShell:

$token = "TU_PAT_AQUI"
$base64 = [Convert]::ToBase64String([Text.Encoding]::ASCII.GetBytes($token))
echo $base64
En Linux/Mac:

echo -n "TU_PAT_AQUI" | base64
Copia el resultado (el token codificado en Base64).

6. Crear .npmrc del usuario
Crea el archivo C:\Users\TU_USUARIO\.npmrc con:


//pkgs.dev.azure.com/{ORGANIZACION}/_packaging/{FEED}/npm/registry/:username=tu-email@empresa.com
//pkgs.dev.azure.com/{ORGANIZACION}/_packaging/{FEED}/npm/registry/:_password=TOKEN_BASE64_AQUI
//pkgs.dev.azure.com/{ORGANIZACION}/_packaging/{FEED}/npm/registry/:email=tu-email@empresa.com
//pkgs.dev.azure.com/{ORGANIZACION}/_packaging/{FEED}/npm/:username=tu-email@empresa.com
//pkgs.dev.azure.com/{ORGANIZACION}/_packaging/{FEED}/npm/:_password=TOKEN_BASE64_AQUI
//pkgs.dev.azure.com/{ORGANIZACION}/_packaging/{FEED}/npm/:email=tu-email@empresa.com
Reemplaza:

{ORGANIZACION} → Tu organización de Azure DevOps
{FEED} → Tu feed
tu-email@empresa.com → Tu correo
TOKEN_BASE64_AQUI → El token en Base64 del paso anterior
Nota: Si el archivo ya existe con configuraciones antiguas, elimínalo primero para evitar conflictos.

7. Verificar configuración

npm config list
Deberías ver:

Las credenciales del archivo de usuario (marcadas como protected)
El registry del archivo del proyecto
8. Probar instalación

npm install
Si hay problemas, usa modo verbose:

npm install --verbose
Esto muestra detalles de:

Conexión al registry
Errores de autenticación
Errores de SSL/certificados
Conflictos de dependencias
Solución de problemas comunes
Error: SELF_SIGNED_CERT_IN_CHAIN
Solución: Asegúrate de tener strict-ssl=false en el .npmrc del proyecto.

Error: E401 Incorrect or missing password
Solución:

Verifica que el token esté correctamente codificado en Base64
Verifica que el token no haya expirado
Genera un nuevo token
npm se queda "cargando"
Solución:

Verifica que tengas credenciales en el .npmrc del usuario
Ejecuta con --verbose para ver dónde se detiene
Conflictos de dependencias
Solución: Usa npm install --legacy-peer-deps

Resumen rápido

# 1. Crear .npmrc del proyecto
echo registry=https://pkgs.dev.azure.com/ORG/_packaging/FEED/npm/registry/ > .npmrc
echo always-auth=true >> .npmrc
echo strict-ssl=false >> .npmrc

# 2. Generar PAT en Azure DevOps

# 3. Codificar en Base64 (PowerShell)
$token = "TU_PAT"
[Convert]::ToBase64String([Text.Encoding]::ASCII.GetBytes($token))

# 4. Crear .npmrc del usuario con credenciales

# 5. Instalar
npm install --verbose
Notas importantes
⚠️ NUNCA subas el .npmrc del usuario a git
⚠️ NUNCA compartas tu PAT
✅ SÍ sube el .npmrc del proyecto a git
✅ Cada desarrollador debe crear su propio .npmrc de usuario
🔄 Los tokens expiran, necesitarás regenerarlos periódicamente
