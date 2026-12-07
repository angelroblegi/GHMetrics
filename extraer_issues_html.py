name: $(date:yyyyMMdd)$(rev:.r)
variables:
  solution: 'AEL.Administradora.AportanteIndependiente.Function/AEL.Administradora.AportanteIndependiente.Function.sln'
  projectPath: '$(Build.SourcesDirectory)/AEL.Administradora.AportanteIndependiente.Function'
  sonarProject: 'AEL.Administradora.AportanteIndependiente.Function:Quality'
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
      projects: '$(solution)'
      feedsToUse: 'select'
 
  - task: SonarQubePrepare@5
    displayName: Prepare analysis on SonarQube
    inputs:
      SonarQube: 'c920b15f-1de4-45cf-8de8-00186bd2439a'
      scannerMode: 'MSBuild'
      projectKey: 'AEL.Administradora.AportanteIndependiente.Function:Quality'
      projectName: 'AEL.Administradora.AportanteIndependiente.Function:Quality'
      projectVersion: '$(Build.BuildNumber)_$(Build.SourceBranchName)'
      extraProperties: |
        # Additional properties that will be passed to the scanner, 
        # Put one key=value per line, example:
        sonar.exclusions=**/bin/**,**/obj/**,**/*.dll,**/packages/**,**/.vs/**,**/TestResults/**,**/.gitignore,**/host.json,**/local.settings.json,**/*Tests/**,**/*Test/**
        sonar.coverage.exclusions=**/*Test*.cs,**/*Tests*.cs,**/Program.cs,**/host.json,**/local.settings.json
        sonar.cs.opencover.reportsPaths=$(projectPath)/coverage.opencover.xml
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
      projects: '$(Build.SourcesDirectory)/AEL.Administradora.AportanteIndependiente.Function/AEL.Administradora.AportanteIndependiente.Function/AEL.Administradora.AportanteIndependiente.Function.csproj'
      arguments: '--configuration Release'
      
  - task: DotNetCoreCLI@2
    displayName: 'Ejecutar pruebas unitarias con cobertura'
    continueOnError: True
    enabled: True
    inputs:
      command: 'test'
      projects: '$(Build.SourcesDirectory)/AEL.Administradora.AportanteIndependiente.Function/AEL.Administradora.Independiente.Tests/AEL.Administradora.Independiente.Tests.csproj'
      arguments: '--configuration Release /p:CollectCoverage=true /p:CoverletOutputFormat=opencover /p:CoverletOutput=$(projectPath)/coverage.opencover.xml'
  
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
