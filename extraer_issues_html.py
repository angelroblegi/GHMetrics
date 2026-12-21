name: $(date:yyyyMMdd)$(rev:.r)
jobs:
- job: Phase_1
  displayName: Trabajo de agente 1
  pool:
    name: DEV
  steps:
  - checkout: self
    clean: true
  
  - task: DotNetCoreCLI@2
    displayName: 'Restore NuGet Packages'
    inputs:
      command: 'restore'
      projects: 'Administradora.Publicador/Administradora.Publicador/Administradora.Publicador.sln'
  - task: SonarQubePrepare@5
    displayName: Prepare analysis on SonarQube
    inputs:
      SonarQube: c920b15f-1de4-45cf-8de8-00186bd2439a
      scannerMode: 'CLI'
      configMode: 'manual'
      cliProjectKey: 'Administradora.Publicador.Nube:Quality'
      cliProjectName: 'Administradora.Publicador.Nube:Quality'
      cliProjectVersion: '$(Build.BuildNumber)_$(Build.SourceBranchName)'
      cliSources: '$(build.sourcesDirectory)/Administradora.Publicador/Administradora.Publicador/'
    
  - task: DotNetCoreCLI@2
    displayName: 'Build project'
    inputs:
      command: 'build'
      projects: 'Administradora.Publicador/Administradora.Publicador/Administradora.Publicador.csproj'
      arguments: '--configuration Release --no-restore'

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
