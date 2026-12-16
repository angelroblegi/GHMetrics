name: $(date:yyyyMMdd)$(rev:.r)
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

  - task: NuGetAuthenticate@1
  - task: DotNetCoreCLI@2
    displayName: 'Restore NuGet Packages'
    inputs:
      command: 'restore'
      projects: '**/AEL.Auditoria.ExportacionEventos.DurableFunction.slnx'
      feedsToUse: 'config'
      nugetConfigPath: 'nuget.config'
 
  - task: SonarQubePrepare@5
    displayName: Prepare analysis on SonarQube
    inputs:
      SonarQube: 'Sonar Qube 8.3 Fanaia Auditoria Nova'
      scannerMode: 'MSBuild'
      projectKey: 'AEL.Auditoria.ExportacionEventos.DFuncion:Quality'
      projectName: 'AEL.Auditoria.ExportacionEventos.DFuncion:Quality'
      projectVersion: '$(Build.BuildNumber)_$(Build.SourceBranchName)'
      extraProperties: |
        sonar.scm.exclusions.disabled=true
        sonar.verbose=true
        sonar.cs.opencover.reportsPaths=$(System.DefaultWorkingDirectory)/TestResults/**/coverage.opencover.xml
        sonar.coverage.exclusions=**/AEL.Auditoria.ExportacionEventos.DurableFunction/Program.cs
        sonar.scanner.opts=-Xmx2048m
        sonar.scm.provider=git
        sonar.inclusions=**/*.cs
        sonar.cpd.cross_project=false
        
  - task: DotNetCoreCLI@2
    displayName: Build project
    inputs:
      command: 'build'
      projects: '**/AEL.Auditoria.ExportacionEventos.DurableFunction.csproj'
      arguments: '--configuration Release --no-restore'

  - task: PowerShell@2
    inputs:
      targetType: 'inline'
      script: 'Remove-Item "$(System.DefaultWorkingDirectory)/TestResults*" -Recurse -Force'
      
  - task: DotNetCoreCLI@2
    displayName: 'Ejecutar pruebas unitarias con cobertura'
    enabled: True
    inputs:
      command: 'test'
      projects: '**/AEL.Auditoria.ExportacionEventos.DurableFunction.UnitTest.csproj'
      arguments: '--configuration Release --collect:"XPlat Code Coverage;Format=opencover,cobertura" --results-directory $(System.DefaultWorkingDirectory)/TestResults'
      publishTestResults: false

  - task: CopyFiles@2
    displayName: 'Copy Files to TestResults'
    inputs:
      Contents: '**/coverage.opencover.xml'
      TargetFolder: '$(System.DefaultWorkingDirectory)/TestResults/'
      flattenFolders: true

  - task: PublishCodeCoverageResults@2
    displayName: 'Publicar cobertura'
    inputs:
      summaryFileLocation: '$(System.DefaultWorkingDirectory)/TestResults/**/coverage.cobertura.xml'

  - task: reportgenerator@5
    displayName: 'ReportGenerator'
    enabled: true
    inputs:
      reports: '$(System.DefaultWorkingDirectory)/TestResults/**/coverage.opencover.xml'
      targetdir: '$(Build.ArtifactStagingDirectory)/CodeCoverage'

  - task: SonarQubeAnalyze@5
    inputs:
      jdkversion: 'JAVA_HOME_17_X64'
  - task: SonarQubePublish@5
    inputs:
      pollingTimeoutSec: '500'
  - task: sonar-buildbreaker@8
    displayName: Break build on quality gate failure
    inputs:
      SonarQube: 'Sonar Qube 8.3 Fanaia Auditoria Nova'

  - task: PostBuildCleanup@3
    displayName: Clean Agent Directories
