name: $(date:yyyyMMdd)$(rev:.r)
jobs:
  - job: Job_1
    displayName: Agent job 1
    pool:
      name: DEV
    steps:
    - checkout: self
      clean: true
    - task: DotNetCoreCLI@2
      displayName: 'Restore NuGet Packages'
      inputs:
        command: 'restore'
        projects: 'AEL.Administradora.CotizantesMP.API/AEL.Administradora.CotizantesMP.API.sln'
        feedsToUse: 'select'
    - task: SonarQubePrepare@5
      displayName: Prepare analysis on SonarQube
      inputs:
        SonarQube: 'c920b15f-1de4-45cf-8de8-00186bd2439a'
        scannerMode: 'MSBuild'
        projectKey: 'AEL.Administradora.CotizantesMultiplesPagos.ValidarEstructura.API:Quality'
        projectName: 'AEL.Administradora.CotizantesMultiplesPagos.ValidarEstructura.API:Quality'
        projectVersion: '$(Build.BuildNumber)_$(Build.SourceBranchName)'
        extraProperties: |
          # Additional properties that will be passed to the scanner, 
          # Put one key=value per line, example:
          sonar.coverage.exclusions=AEL.Administradora.CotizantesMP.API/AEL.Administradora.CotizantesMP.API/Program.cs,
          sonar.cs.opencover.reportsPaths=$(Build.SourcesDirectory)/AEL.Administradora.CotizantesMP.API/coverage.opencover.xml
          # Configuración de paralelismo
          sonar.parallel=true
          sonar.parallel.maxThreads=4
          # Optimización de memoria para el scanner
          sonar.scanner.opts=-Xmx2048m
          # Configuración para análisis incremental
          sonar.scm.provider=git       
    - task: DotNetCoreCLI@2
      displayName: Build project
      inputs:
        command: 'build'
        projects: '$(Build.SourcesDirectory)/AEL.Administradora.CotizantesMP.API/AEL.Administradora.CotizantesMP.API/AEL.Administradora.CotizantesMP.API.csproj'
        arguments: '--configuration Release'
    - task: DotNetCoreCLI@2
      displayName: 'Ejecutar pruebas unitarias con cobertura'
      enabled: True
      inputs:
        command: 'test'
        projects: '$(Build.SourcesDirectory)/AEL.Administradora.CotizantesMP.API/AEL.Administradora.CotizantesMP.Tests/AEL.Administradora.CotizantesMP.Tests.csproj'
        arguments: '--configuration Release /p:CollectCoverage=true /p:CoverletOutputFormat=opencover /p:CoverletOutput=$(Build.SourcesDirectory)/AEL.Administradora.CotizantesMP.API/coverage.opencover.xml'
    - task: SonarQubeAnalyze@5
      displayName: Run Code Analysis
    - task: SonarQubePublish@5
      displayName: Publish Quality Gate Result
      inputs:
        pollingTimeoutSec: 500
    - task: sonar-buildbreaker@8
      displayName: Break build on quality gate failure
      inputs:
        SonarQube: c920b15f-1de4-45cf-8de8-00186bd2439a
    - task: PostBuildCleanup@3
      displayName: Clean Agent Directories


Project key AEL.Exportador.Funcion:Quality
AEL.Exportador.API/AEL.Exportador.API.slnx
test AEL.Exportador.API/AEL.Exportador.API.Tests/AEL.Exportador.API.Tests.csproj

nuget autenticate que va antes del restore
  - task: NuGetAuthenticate@1
    inputs:
      nuGetServiceConnections: 'Feed_Transversales_Auditoria'
