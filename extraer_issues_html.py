Tarea 6: .NET Core, comando test

Command: test
Path to project(s): la ruta del .csproj de pruebas, por ejemplo **/MiProyecto.Tests.csproj.
Arguments: --configuration Release --collect:"XPlat Code Coverage;Format=opencover" --results-directory $(System.DefaultWorkingDirectory)/TestResults
Publish test results and code coverage: desmárcalo. Si lo dejas marcado, la tarea agrega su propio --results-directory y choca con el tuyo.
Restore: no hace falta otra tarea. El restore de la solución ya incluye el proyecto de pruebas.

No pongas --no-build salvo que el proyecto de pruebas esté dentro de la solución que compilas. Si no lo está, el test no encuentra el binario.

Tarea 7: Copy Files

Source Folder: $(System.DefaultWorkingDirectory)
Contents: **/coverage.opencover.xml
Target Folder: $(System.DefaultWorkingDirectory)/TestResults
Flatten Folders: márcalo. Esto deja el XML directamente en TestResults/ y no dentro de una carpeta con GUID.

Cambio en la tarea 3 (Prepare analysis)

En Additional Properties agrega:

sonar.cs.opencover.reportsPaths=$(System.DefaultWorkingDirectory)/TestResults/coverage.opencover.xml

Con eso, Run Code Analysis encuentra el XML en el agente y lo envía a Sonar. No hay un paso de "subir" aparte.

Requisito en el proyecto de pruebas

Su .csproj debe tener coverlet.collector. Si no lo tiene, agrégalo al repo con <PackageReference Include="coverlet.collector" Version="6.0.4" />. Si no quieres tocar el repo, agrega antes de la tarea 6 una tarea .NET Core con comando custom, Custom command add, y en Arguments:

"<ruta al csproj de pruebas>" package coverlet.collector --version 6.0.4

Opcionales

Publish Test Results (**/*.trx, formato VSTest), si quieres ver las pruebas en la pestaña de la ejecución. Para eso, agrega --logger trx a los argumentos de la tarea 6.
Limpieza de TestResults antes de las pruebas, con una tarea de PowerShell: Remove-Item "$(System.DefaultWorkingDirectory)/TestResults*" -Recurse -Force -ErrorAction SilentlyContinue.

Si me pasas los nombres reales de la solución y del proyecto de pruebas, te dejo los valores exactos para pegar en cada campo.
