name: $(date:yyyyMMdd)$(rev:.r)
jobs:
- job: Phase_1
  displayName: Trabajo de agente 1
  pool:
    name: DEV
  steps:
  - checkout: self
    clean: true
    fetchDepth: 0

  - task: NuGetAuthenticate@1
    inputs:
      nuGetServiceConnections: 'Feed_Transversales_Auditoria'

  - task: DotNetCoreCLI@2
    displayName: 'Restore NuGet Packages'
    inputs:
      command: 'restore'
      projects: 'Administradora.Monitor/Administradora.Monitor.sln'
      feedsToUse: 'config'
      nugetConfigPath: '$(build.sourcesDirectory)/Nuget/nuget.config'

  - task: SonarQubePrepare@7
    displayName: Prepare analysis on SonarQube
    inputs:
      SonarQube: 'c920b15f-1de4-45cf-8de8-00186bd2439a'
      scannerMode: 'dotnet'
      projectKey: 'Administradora.Monitor.Nube:Quality'
      projectName: 'Administradora.Monitor.Nube:Quality'
      projectVersion: '1.0'
      extraProperties: |
        sonar.qualitygate.wait=true
        sonar.qualitygate.timeout=500
        sonar.newCode.referenceBranch=main

  - task: DotNetCoreCLI@2
    displayName: 'Build project'
    inputs:
      command: 'build'
      projects: 'Administradora.Monitor/Administradora.Monitor.Funcion/Administradora.Monitor.Funcion.csproj'
      arguments: '--configuration Release --no-restore'

  - task: SonarQubeAnalyze@7
    displayName: Run Code Analysis

  - task: SonarQubePublish@7
    displayName: Publish Quality Gate Result
    condition: succeededOrFailed()
    inputs:
      pollingTimeoutSec: '500'

  - task: PostBuildCleanup@3
    displayName: Clean Agent Directories
    condition: always()
