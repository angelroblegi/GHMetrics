5 sonar prepare
sonar.cs.opencover.reportsPaths=$(Build.SourcesDirectory)/TestResults/Coverage/coverage.opencover.xml

7. dotnet test

yaml
- task: DotNetCoreCLI@2
  displayName: 'dotnet test'
  inputs:
    command: test
    projects: '**/AEL.FanaiaRecaudo.CifradoBanRep.Servicio.Test.csproj'
    arguments: '--configuration $(buildconfiguration) --collect:"XPlat Code Coverage;Format=opencover" --logger "trx;LogFileName=results.trx" --results-directory $(Build.SourcesDirectory)/TestResults'
    publishTestResults: false
    testRunTitle: UnitTestProcesosSFTP

8. Copy Files

yaml
- task: CopyFiles@2
  displayName: 'Copiar cobertura'
  inputs:
    SourceFolder: '$(Build.SourcesDirectory)/TestResults'
    Contents: '**/coverage.opencover.xml'
    TargetFolder: '$(Build.SourcesDirectory)/TestResults/Coverage'
    flattenFolders: true

Esta tarea deja el XML en la ruta fija que lee Sonar, porque el collector lo crea dentro de una carpeta con GUID.


9. Publish Test Results

yaml
- task: PublishTestResults@2
  displayName: 'Publicar resultados de pruebas'
  condition: succeededOrFailed()
  inputs:
    testResultsFormat: VSTest
    testResultsFiles: '**/*.trx'
    searchFolder: '$(Build.SourcesDirectory)/TestResults'
    testRunTitle: UnitTestProcesosSFTP
