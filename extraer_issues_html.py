name: $(date:yyyyMMdd)
resources:
  repositories:
  - repository: self
    type: git
    ref: refs/heads/develop
jobs:
- job: Phase_1
  displayName: Trabajo de agente 1
  timeoutInMinutes: 0
  pool:
    name: DEV
  steps:
  - checkout: self
    clean: true
  - task: NuGetAuthenticate@1
    inputs:
      nuGetServiceConnections: 'Feed_Transversales_Auditoria, Feed_Transversales_ControlAcceso, Feed_Transversales_Notificaciones, Feed_Transversales_Personas'
  - task: NuGetCommand@2
    inputs:
      command: 'restore'
      restoreSolution: 'Contratos\Mareigua.Fanaia.Contratos.sln'
      feedsToUse: 'config'
      nugetConfigPath: '$(build.sourcesdirectory)/Nuget/nuget.config'
  - task: CmdLine@1
    displayName: 'Run C:\Program Files (x86)\NuGet\Nuget.exe'
    inputs:
      filename: 'C:\Program Files (x86)\NuGet\Nuget.exe'
      arguments: 'update Mareigua.Fanaia.Contratos.sln -NonInteractive -ConfigFile "$(build.sourcesDirectory)\Nuget\nuget.config"'
      workingFolder: Contratos/
  - task: SonarQubePrepare@4
    displayName: Prepare analysis on SonarQube
    inputs:
      SonarQube: c920b15f-1de4-45cf-8de8-00186bd2439a
      projectKey: Mareigua.Fanaia.Contratos.Aplicacion:Quality
      projectName: Mareigua.Fanaia.Contratos.Aplicacion:Quality
      projectVersion: $(Build.BuildNumber)_$(Build.SourceBranchName)
      extraProperties: |
        sonar.branch.name=$(Build.SourceBranchName)
  - task: MSBuild@1
    name: MSBuild_4
    displayName: Build solution Contratos\Mareigua.Fanaia.Contratos.Aplicacion\Mareigua.Fanaia.Contratos.Aplicacion.csproj
    inputs:
      solution: Contratos\Mareigua.Fanaia.Contratos.Aplicacion\Mareigua.Fanaia.Contratos.Aplicacion.csproj
      msbuildArchitecture: x64
      msbuildArguments: /p:DeployOnBuild=True /p:DeployDefaultTarget=WebPublish /p:WebPublishMethod=FileSystem /p:DeleteExistingFiles=True /p:publishUrl=$(build.artifactstagingdirectory)\Contratos\Mareigua.Fanaia.Contratos.Aplicacion /p:ExcludeFoldersFromDeployment="App_Code" /p:DeleteExistingFiles=True /p:EnableUpdateable=True /p:PrecompileBeforePublish=true /p:DebugSymbols=true /p:WDPMergeOption=DonotMerge
      clean: true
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
