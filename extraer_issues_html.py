name: $(date:yyyyMMdd)$(rev:.r)
resources:
  repositories:
  - repository: nova
    type: git
    name: 'Auditoria Nova/AEL.Auditoria.Libreria'
    ref: refs/heads/main
variables:
  MSBUILDDISABLENODEREUSE: '1'
jobs:
- job: Job_1
  displayName: Agent job 1
  pool:
    name: DEV
  steps:
  - checkout: self
    clean: true
    path: s
  - checkout: nova
    clean: true
    path: s/.dependencies/AEL.Auditoria.Libreria

  - task: DotNetCoreCLI@2
    displayName: 'Restore NuGet Packages'
    inputs:
      command: 'restore'
      projects: '**/AEL.Facturador.BFF.sln'
      feedsToUse: 'select'

  - task: SonarQubePrepare@5
    displayName: Prepare analysis on SonarQube
    inputs:
      SonarQube: 'Sonar Qube 8.3 Facturador AEL'
      scannerMode: 'MSBuild'
      projectKey: 'AEL.Facturador.BFF:Quality'
      projectName: 'AEL.Facturador.BFF:Quality'
      projectVersion: '$(Build.BuildNumber)_$(Build.SourceBranchName)'
      extraProperties: |
        sonar.scm.exclusions.disabled=true
        sonar.verbose=true
        sonar.cs.opencover.reportsPaths=$(System.DefaultWorkingDirectory)/TestResults/coverage.opencover.xml
        sonar.scanner.opts=-Xmx2048m
        sonar.scm.provider=git
        sonar.inclusions=**/*.cs
        sonar.cpd.cross_project=false
        sonar.inclusions=src/AEL.Facturador.BFF.API/**

  - task: DotNetCoreCLI@2
    displayName: Build project
    inputs:
      command: 'build'
      projects: '**/AEL.Facturador.BFF.sln'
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
      projects: '**/AEL.Facturador.BFF.Unittest.csproj'
      arguments: '--configuration Release --collect:"XPlat Code Coverage;Format=opencover,cobertura" --results-directory $(System.DefaultWorkingDirectory)/TestResults'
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
      SonarQube: 'Sonar Qube 8.3 Facturador AEL'

  - task: PostBuildCleanup@3
    displayName: Clean Agent Directories
