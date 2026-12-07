name: $(date:yyyyMMdd)$(rev:.r)
variables:
  solution: 'AEL.Administradora.Cifrado.Function/AEL.Administradora.Cifrado.Function.sln'
  projectPath: '$(Build.SourcesDirectory)/AEL.Administradora.Cifrado.Function'
  sonarProject: 'AEL.Administradora.Cifrado.Function:Quality'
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
      scannerMode: 'CLI'
      configMode: 'manual'
      cliProjectKey: '$(sonarProject)'
      cliProjectName: '$(sonarProject)'
      cliProjectVersion: '$(Build.BuildNumber)_$(Build.SourceBranchName)'
      cliSources: '$(projectPath)/'
      extraProperties: |
        sonar.coverage.exclusions=AEL.Administradora.Cifrado.Function/AEL.Administradora.Cifrado.Function/Program.cs,AEL.Administradora.Cifrado.Function/AEL.Administradora.Cifrado.Function/Middlewares/ExceptionHandlingMiddleware.cs,AEL.Administradora.Cifrado.Function/AEL.Administradora.Cifrado.Function/Helpers/Wrappers/*.cs
        sonar.cs.opencover.reportsPaths=$(System.DefaultWorkingDirectory)/TestResults/coverage.opencover.xml
        sonar.parallel=true
        sonar.parallel.maxThreads=4
        sonar.scanner.opts=-Xmx2048m
        sonar.scm.provider=git
        sonar.branch.name=$(Build.SourceBranchName)

  - task: DotNetCoreCLI@2
    displayName: Build project
    inputs:
      command: 'build'
      projects: '$(solution)'
      arguments: '--configuration Release'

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
      projects: '$(projectPath)/AEL.Administradora.Cifrado.Tests/AEL.Administradora.Cifrado.Tests.csproj'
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
