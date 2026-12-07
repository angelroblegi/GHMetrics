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
      projectKey: '$(sonarProject)'
      projectName: '$(sonarProject)'
      projectVersion: '$(Build.BuildNumber)_$(Build.SourceBranchName)'
      extraProperties: |
        sonar.exclusions=**/bin/**,**/obj/**,**/*.dll,**/packages/**,**/.vs/**,**/TestResults/**,**/.gitignore,**/host.json,**/local.settings.json,**/*Tests/**,**/*Test/**
        sonar.coverage.exclusions=**/*Test*.cs,**/*Tests*.cs,**/Program.cs,**/host.json,**/local.settings.json
        sonar.cs.opencover.reportsPaths=$(System.DefaultWorkingDirectory)/TestResults/coverage.opencover.xml
        sonar.parallel=true
        sonar.parallel.maxThreads=4
        sonar.scanner.opts=-Xmx2048m
        sonar.scm.provider=git

  - task: DotNetCoreCLI@2
    displayName: Build project
    inputs:
      command: 'build'
      projects: '$(projectPath)/AEL.Administradora.AportanteIndependiente.Function/AEL.Administradora.AportanteIndependiente.Function.csproj'
      arguments: '--configuration Release'

  - task: PowerShell@2
    displayName: 'Agregar coverlet.collector'
    inputs:
      targetType: 'inline'
      script: 'dotnet add "$(projectPath)/AEL.Administradora.Independiente.Tests/AEL.Administradora.Independiente.Tests.csproj" package coverlet.collector --version 6.0.4'

  - task: PowerShell@2
    displayName: 'Clean previous TestResults'
    inputs:
      targetType: 'inline'
      script: 'Remove-Item "$(System.DefaultWorkingDirectory)/TestResults*" -Recurse -Force -ErrorAction SilentlyContinue'

  - task: DotNetCoreCLI@2
    displayName: 'Ejecutar pruebas unitarias con cobertura'
    continueOnError: True
    enabled: True
    inputs:
      command: 'test'
      projects: '$(projectPath)/AEL.Administradora.Independiente.Tests/AEL.Administradora.Independiente.Tests.csproj'
      arguments: '--configuration Release --collect:"XPlat Code Coverage;Format=opencover" --results-directory $(System.DefaultWorkingDirectory)/TestResults'
      publishTestResults: false

  - task: CopyFiles@2
    displayName: 'Copy Files to TestResults'
    inputs:
      Contents: '**/coverage.opencover.xml'
      TargetFolder: '$(System.DefaultWorkingDirectory)/TestResults/'
      flattenFolders: true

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
