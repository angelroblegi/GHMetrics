name: $(date:yyyyMMdd)$(rev:.r)
jobs:
- job: Job_1
  displayName: Agent job 1
  pool:
    name: DEV
  steps:
  - checkout: self
  - task: NuGetCommand@2
    displayName: 'NuGet restore'
    inputs:
      restoreSolution: AEL.PasarelaPagos.sln
      feedsToUse: config
      nugetConfigPath: Nuget/nuget.config
  - task: SonarQubePrepare@5
    displayName: 'Prepare analysis on SonarQube'
    inputs:
      SonarQube: sonarpasarela
      scannerMode: CLI
      configMode: manual
      cliProjectKey: AEL.PasarelaPagos.Quality
      cliProjectName: AEL.PasarelaPagos:Quality
      cliProjectVersion: '$(Build.BuildNumber)_$(Build.SourceBranchName)'
      cliSources: src/Presentation/AEL.PasarelaPagos.Portal
      extraProperties: "# Additional properties that will be passed to the scanner, \n# Put one key=value per line, example:\n# sonar.exclusions=**/*.bin\nsonar.cs.opencover.reportsPaths=$(Build.SourcesDirectory)/coverage.opencover.xml\n"
  - task: DotNetCoreCLI@2
    displayName: Build
    inputs:
      command: build
      projects: '**/AEL.PasarelaPagos.Portal.csproj'
      arguments: '--configuration Debug'
      workingDirectory: src/Presentation/AEL.PasarelaPagos.Portal/

  - task: SonarQubeAnalyze@5
    inputs:
      jdkversion: 'JAVA_HOME_11_X64'
  - task: SonarQubePublish@5
    displayName: Publish Quality Gate Result
    inputs:
      pollingTimeoutSec: 500
  - task: sonar-buildbreaker@8
    displayName: 'Break build on quality gate failure'
    inputs:
     SonarQube: sonarpasarela  
  - task: PostBuildCleanup@3
    displayName: Clean Agent Directories


Este es el de referencia te paso los datos.

  project key AEL.PasarelaFunction.Quality
solucion path AEL.PasarelaPagos.Funciones/AEL.PasarelaPagos.Funciones.slnx
test AEL.PasarelaPagos.Funciones/tests/AEL.PasarelaPagos.Tests/AEL.PasarelaPagos.Tests.csproj

pongamos MSBUILD en scanner mode por favor mira como va en los anterior y solo vamos a analizar la carpeta AEL.PasarelaPagos.Funciones/src con sonar inclusion

  
