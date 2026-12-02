name: $(date:yyyyMMdd)$(rev:.r)
jobs:
- job: Job_1
  displayName: Agent job 1
  pool:
    name: DEV
  steps:
  - checkout: self
    clean: true

  - task: NuGetAuthenticate@1
    inputs:
      nuGetServiceConnections: 'Feed_Transversales_Auditoria'

  - task: DotNetCoreCLI@2
    displayName: 'Restore NuGet Packages'
    inputs:
      command: 'restore'
      projects: 'AEL.Exportador.API/AEL.Exportador.API.slnx'
      feedsToUse: 'select'

  - task: SonarQubePrepare@5
    displayName: Prepare analysis on SonarQube
    inputs:
      SonarQube: 'c920b15f-1de4-45cf-8de8-00186bd2439a'
      scannerMode: 'MSBuild'
      projectKey: 'AEL.Exportador.Funcion:Quality'
      projectName: 'AEL.Exportador.Funcion:Quality'
      projectVersion: '$(Build.BuildNumber)_$(Build.SourceBranchName)'
      extraProperties: |
        sonar.cs.opencover.reportsPaths=$(Build.SourcesDirectory)/AEL.Exportador.API/coverage.opencover.xml
        sonar.parallel=true
        sonar.parallel.maxThreads=4
        sonar.scanner.opts=-Xmx2048m
        sonar.scm.provider=git

  - task: DotNetCoreCLI@2
    displayName: Build project
    inputs:
      command: 'build'
      projects: '$(Build.SourcesDirectory)/AEL.Exportador.API/AEL.Exportador.API.slnx'
      arguments: '--configuration Release --no-restore'

  - task: DotNetCoreCLI@2
    displayName: 'Ejecutar pruebas unitarias con cobertura'
    enabled: True
    inputs:
      command: 'test'
      projects: '$(Build.SourcesDirectory)/AEL.Exportador.API/AEL.Exportador.API.Tests/AEL.Exportador.API.Tests.csproj'
      arguments: '--configuration Release /p:CollectCoverage=true /p:CoverletOutputFormat=opencover /p:CoverletOutput=$(Build.SourcesDirectory)/AEL.Exportador.API/coverage.opencover.xml'

  - task: SonarQubeAnalyze@5
    displayName: Run Code Analysis
    inputs:
      jdkversion: 'JAVA_HOME_21_X64'

  - task: SonarQubePublish@5
    displayName: Publish Quality Gate Result
    inputs:
      pollingTimeoutSec: 500

  - task: sonar-buildbreaker@8
    displayName: Break build on quality gate failure
    inputs:
      SonarQube: 'c920b15f-1de4-45cf-8de8-00186bd2439a'

  - task: PostBuildCleanup@3
    displayName: Clean Agent Directories
