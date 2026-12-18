name: $(date:yyyyMMdd)$(rev:.r)

variables:
  buildConfiguration: 'Release'
  sonarProject: 'AEL.Auditoria.ExportacionEventos.DFuncion:Quality'
  solution: '**/AEL.Auditoria.ExportacionEventos.DurableFunction.slnx'
  testProject: '**/AEL.Auditoria.ExportacionEventos.DurableFunction.UnitTest.csproj'

jobs:
- job: Job_1
  displayName: Agent job 1
  pool:
    name: DEV
  steps:
  - checkout: self
    clean: true
    fetchDepth: 0

  - task: UseDotNet@2
    displayName: 'Usar .NET 10 SDK'
    inputs:
      packageType: 'sdk'
      version: '10.x'

  - task: NuGetAuthenticate@1
    displayName: 'NuGet Authenticate'

  - task: DotNetCoreCLI@2
    displayName: 'Restore NuGet Packages'
    inputs:
      command: 'restore'
      projects: '$(solution)'
      feedsToUse: 'config'
      nugetConfigPath: 'nuget.config'

  - task: SonarQubePrepare@7
    displayName: 'Prepare analysis on SonarQube'
    inputs:
      SonarQube: 'Sonar Qube 8.3 Fanaia Auditoria Nova'
      scannerMode: 'dotnet'
      projectKey: '$(sonarProject)'
      projectName: '$(sonarProject)'
      projectVersion: '$(Build.BuildNumber)_$(Build.SourceBranchName)'
      extraProperties: |
        sonar.cs.opencover.reportsPaths=$(Agent.TempDirectory)/**/coverage.opencover.xml
        sonar.cs.vstest.reportsPaths=$(Agent.TempDirectory)/*.trx
        sonar.coverage.exclusions=**/AEL.Auditoria.ExportacionEventos.DurableFunction/Program.cs
        sonar.inclusions=**/*.cs
        sonar.scm.exclusions.disabled=true
        sonar.scm.provider=git
        sonar.cpd.cross_project=false

  - task: DotNetCoreCLI@2
    displayName: 'Build project'
    inputs:
      command: 'build'
      projects: '**/AEL.Auditoria.ExportacionEventos.DurableFunction.csproj'
      arguments: '--configuration $(buildConfiguration) --no-restore'

  - task: DotNetCoreCLI@2
    displayName: 'Ejecutar pruebas unitarias con cobertura'
    inputs:
      command: 'test'
      projects: '$(testProject)'
      arguments: '--configuration $(buildConfiguration) /p:DebugType=portable /p:DebugSymbols=true /p:ContinuousIntegrationBuild=false /p:DeterministicSourcePaths=false --logger "console;verbosity=detailed" --collect:"XPlat Code Coverage" -- DataCollectionRunSettings.DataCollectors.DataCollector.Configuration.Format=opencover,cobertura DataCollectionRunSettings.DataCollectors.DataCollector.Configuration.Include=[AEL.Auditoria.ExportacionEventos.DurableFunction]*'
      publishTestResults: true
      testRunTitle: 'AEL.Auditoria.ExportacionEventos.DurableFunction.UnitTest'

  - task: SonarQubeAnalyze@7
    displayName: 'Run Code Analysis'
    inputs:
      jdkversion: 'JAVA_HOME_21_X64'

  - task: SonarQubePublish@7
    displayName: 'Publish Quality Gate Result'
    inputs:
      pollingTimeoutSec: '500'

  - task: CopyFiles@2
    displayName: 'Copiar resultados de cobertura'
    condition: succeededOrFailed()
    inputs:
      SourceFolder: '$(Agent.TempDirectory)'
      Contents: |
        **/coverage.cobertura.xml
        **/coverage.opencover.xml
        !**/In/**
      TargetFolder: '$(Build.ArtifactStagingDirectory)/coverage'
      flattenFolders: true

  - task: PublishCodeCoverageResults@2
    displayName: 'Publicar cobertura'
    condition: succeededOrFailed()
    inputs:
      summaryFileLocation: '$(Build.ArtifactStagingDirectory)/coverage/coverage.cobertura.xml'

  - task: sonar-buildbreaker@8
    displayName: 'Break build on quality gate failure'
    inputs:
      SonarQube: 'Sonar Qube 8.3 Fanaia Auditoria Nova'

  - task: PostBuildCleanup@3
    displayName: 'Clean Agent Directories'
    condition: always()
