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
      projects: '**/AEL.PasarelaPagos.Funciones.slnx'
      feedsToUse: 'config'
      nugetConfigPath: 'Nuget/nuget.config'

  - task: SonarQubePrepare@5
    displayName: Prepare analysis on SonarQube
    inputs:
      SonarQube: 'sonarpasarela'
      scannerMode: 'MSBuild'
      projectKey: 'AEL.PasarelaFunction.Quality'
      projectName: 'AEL.PasarelaFunction.Quality'
      projectVersion: '$(Build.BuildNumber)_$(Build.SourceBranchName)'
      extraProperties: |
        sonar.scm.exclusions.disabled=true
        sonar.verbose=true
        sonar.cs.opencover.reportsPaths=$(System.DefaultWorkingDirectory)/TestResults/coverage.opencover.xml
        sonar.scm.provider=git
        sonar.inclusions=AEL.PasarelaPagos.Funciones/src/**
        sonar.cpd.cross_project=false

  - task: DotNetCoreCLI@2
    displayName: Build project
    inputs:
      command: 'build'
      projects: '**/AEL.PasarelaPagos.Funciones.slnx'
      arguments: '--configuration Release --no-restore'

  - task: PowerShell@2
    displayName: 'Clean previous TestResults'
    inputs:
      targetType: 'inline'
      script: 'Remove-Item "$(System.DefaultWorkingDirectory)/TestResults*" -Recurse -Force -ErrorAction SilentlyContinue'

  - task: DotNetCoreCLI@2
    displayName: 'Ejecutar pruebas unitarias con cobertura'
    enabled: True
    inputs:
      command: 'test'
      projects: '**/AEL.PasarelaPagos.Tests.csproj'
      arguments: '--configuration Release --collect:"XPlat Code Coverage;Format=opencover" --results-directory $(System.DefaultWorkingDirectory)/TestResults'
      publishTestResults: false

  - task: CopyFiles@2
    displayName: 'Copy Files to TestResults'
    inputs:
      Contents: '**/coverage.opencover.xml'
      TargetFolder: '$(System.DefaultWorkingDirectory)/TestResults/'
      flattenFolders: true

  - task: reportgenerator@5
    displayName: 'ReportGenerator'
    enabled: true
    inputs:
      reports: '$(System.DefaultWorkingDirectory)/TestResults/**/coverage.opencover.xml'
      targetdir: '$(Build.ArtifactStagingDirectory)/CodeCoverage'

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
      SonarQube: 'sonarpasarela'

  - task: PostBuildCleanup@3
    displayName: Clean Agent Directories
