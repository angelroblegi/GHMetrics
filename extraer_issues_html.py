name: $(date:yyyyMMdd)$(rev:.r)
variables:
  solution: 'AEL.LiquidadorIndependientes.Autorizador/AEL.LiquidadorIndependientes.Autorizador.slnx'
  projectPath: '$(Build.SourcesDirectory)/AEL.LiquidadorIndependientes.Autorizador'
  sonarProject: 'AEL.LiquidadorIndependientes.Autorizador.Api:Quality'
jobs:
- job: Job_1
  displayName: Agent job 1
  pool:
    name: DEV
  steps:
  - checkout: self
    clean: true

  - task: UseDotNet@2
    inputs:
      packageType: 'sdk'
      version: '10.x'

  - task: DotNetCoreCLI@2
    displayName: 'Restore NuGet Packages'
    inputs:
      command: 'restore'
      projects: '$(solution)'
      feedsToUse: 'select'

  - task: DotNetCoreCLI@2
    displayName: 'Agregar coverlet.collector'
    inputs:
      command: 'custom'
      custom: 'add'
      arguments: '$(projectPath)/AEL.LiquidadorIndependientes.Autorizador.Test/AEL.LiquidadorIndependientes.Autorizador.Test.csproj package coverlet.collector --version 6.0.4'

  - task: SonarQubePrepare@7
    displayName: Prepare analysis on SonarQube
    inputs:
      SonarQube: 'SonarQube'
      scannerMode: 'dotnet'
      projectKey: '$(sonarProject)'
      projectName: '$(sonarProject)'
      projectVersion: '$(Build.BuildNumber)_$(Build.SourceBranchName)'
      extraProperties: |
        sonar.exclusions=**/bin/**,**/obj/**
        sonar.coverage.exclusions=**/Program.cs,**/*.Test/**
        sonar.cs.opencover.reportsPaths=$(Agent.TempDirectory)/**/coverage.opencover.xml
        sonar.scm.provider=git

  - task: DotNetCoreCLI@2
    displayName: Build project
    inputs:
      command: 'build'
      projects: '$(solution)'
      arguments: '--configuration Release --no-restore'

  - task: DotNetCoreCLI@2
    displayName: 'Ejecutar pruebas unitarias con cobertura'
    enabled: True
    inputs:
      command: 'test'
      projects: '$(projectPath)/AEL.LiquidadorIndependientes.Autorizador.Test/AEL.LiquidadorIndependientes.Autorizador.Test.csproj'
      arguments: '--configuration Release --no-build --collect:"XPlat Code Coverage" -- DataCollectionRunSettings.DataCollectors.DataCollector.Configuration.Format=opencover'
      publishTestResults: true

  - task: SonarQubeAnalyze@7
    displayName: Run Code Analysis
    inputs:
      jdkversion: 'JAVA_HOME_21_X64'

  - task: SonarQubePublish@7
    displayName: Publish Quality Gate Result
    inputs:
      pollingTimeoutSec: 500

  - task: sonar-buildbreaker@8
    displayName: Break build on quality gate failure
    inputs:
      SonarQube: 'SonarQube'

  - task: PostBuildCleanup@3
    displayName: Clean Agent Directories
