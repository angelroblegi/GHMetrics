name: $(date:yyyyMMdd)$(rev:.r)
variables:
  solution: 'AEL.Administradora.Monitor.Funcion/AEL.Administradora.Monitor.Funcion.sln'
  projectPath: '$(Build.SourcesDirectory)/AEL.Administradora.Monitor.Funcion'
  sonarProject: 'AEL.Administradora.Monitor.Function:Quality'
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
      nuGetServiceConnections: 'Feed_Transversales_Auditoria, Feed_Transversales_ControlAcceso, Feed_Transversales_Notificaciones, Feed_Transversales_PasarelaPagos, Feed_Transversales_Personas, Feed_Transversales_TerminosCondiciones'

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
        sonar.cs.opencover.reportsPaths=$(System.DefaultWorkingDirectory)/TestResults/coverage.opencover.xml
        sonar.exclusions=AEL.Administradora.Monitor.Funcion/Program.cs
        sonar.coverage.exclusions=AEL.Administradora.Monitor.Funcion/Monitor/**/*.cs,AEL.Administradora.Monitor.Funcion/Monitor2/**/*.cs
        sonar.cpd.exclusions=**/*Test*.cs,**/*Tests*.cs
        sonar.parallel=true
        sonar.parallel.maxThreads=4
        sonar.scanner.opts=-Xmx2048m
        sonar.scm.provider=git

  - task: DotNetCoreCLI@2
    displayName: Build project
    inputs:
      command: 'build'
      projects: '$(projectPath)/AEL.Administradora.Monitor.Funcion/AEL.Administradora.Monitor.Funcion.csproj'
      arguments: '--configuration Release'

  - task: PowerShell@2
    displayName: 'Agregar coverlet.collector'
    inputs:
      targetType: 'inline'
      script: 'dotnet add "$(projectPath)/AEL.Administradora.Monitor.Pruebas/AEL.Administradora.Monitor.Pruebas.csproj" package coverlet.collector --version 6.0.4'

  - powershell: 'Remove-Item "$(System.DefaultWorkingDirectory)/TestResults*" -Recurse -Force -ErrorAction SilentlyContinue'
    displayName: 'Limpiar carpeta de resultados'

  - task: DotNetCoreCLI@2
    displayName: 'Ejecutar pruebas unitarias con cobertura'
    inputs:
      command: 'test'
      projects: '$(projectPath)/AEL.Administradora.Monitor.Pruebas/AEL.Administradora.Monitor.Pruebas.csproj'
      arguments: '--configuration Release --collect:"XPlat Code Coverage;Format=opencover" --results-directory $(System.DefaultWorkingDirectory)/TestResults --logger trx'
      publishTestResults: false
    continueOnError: true

  - task: CopyFiles@2
    displayName: 'Copy Files to: $(System.DefaultWorkingDirectory)/TestResults/'
    inputs:
      Contents: '**/coverage.opencover.xml'
      TargetFolder: '$(System.DefaultWorkingDirectory)/TestResults/'
      flattenFolders: true

  - task: reportgenerator@5
    displayName: ReportGenerator
    inputs:
      reports: '$(System.DefaultWorkingDirectory)/TestResults/coverage.opencover.xml'
      targetdir: '$(Build.ArtifactStagingDirectory)/CodeCoverage'
      publishCodeCoverageResults: true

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
