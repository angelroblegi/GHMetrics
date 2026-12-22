name: $(date:yyyyMMdd)$(rev:.r)
jobs:
- job: Phase_1
  displayName: Trabajo de agente 1
  pool:
    name: DEV
  steps:
  - checkout: self
    clean: true
  - task: NuGetAuthenticate@2
    inputs:
      nuGetServiceConnections: 'Feed_Transversales_Auditoria'
  - task: NuGetCommand@2
    name: NuGetInstaller_1
    displayName: NuGet restore $(build.sourcesdirectory)/Applications/WCF/MafaWCF01/mafawcf01.sln
    inputs:
      command: 'restore'
      restoreSolution: '$(build.sourcesdirectory)/Applications/WCF/MafaWCF01/mafawcf01.sln'
      feedsToUse: 'config'
      nugetConfigPath: '$(build.sourcesdirectory)/Nuget/nuget.config'
  - task: CmdLine@1
    displayName: Update Nuget release
    inputs:
      filename: C:\Program Files (x86)\NuGet\Nuget.exe
      arguments: update mafawcf01.sln -NonInteractive -ConfigFile $(build.sourcesDirectory)\Nuget\nuget.config
      workingFolder: $(build.sourcesdirectory)/Applications/WCF/MafaWCF01/
  - task: CmdLine@1
    displayName: Update nuget prerelease
    inputs:
      filename: C:\Program Files (x86)\NuGet\Nuget.exe
      arguments: update -DependencyVersion Ignore mafawcf01.sln -NonInteractive -ConfigFile $(build.sourcesDirectory)\Nuget\nuget.config -source $(FeedsNugetUpdate) -prerelease
      workingFolder: $(build.sourcesdirectory)/Applications/WCF/MafaWCF01/
  - task: SonarQubePrepare@7
    displayName: Prepare analysis on SonarQube
    inputs:
      SonarQube: 'Sonar Qube 8.3'
      scannerMode: 'dotnet'
      projectKey: 'MafaWCF01:Quality'
      projectName: 'MafaWCF01:Quality'
      projectVersion: '$(Build.BuildNumber)_$(Build.SourceBranchName)'
  - task: MSBuild@1
    name: MSBuild_4
    displayName: Build solution $(build.sourcesdirectory)/Applications/WCF/MafaWCF01/mafawcf01.sln
    inputs:
      solution: '$(build.sourcesdirectory)/Applications/WCF/MafaWCF01/mafawcf01.sln'
      msbuildArchitecture: 'x64'
      configuration: '$(BuildConfiguration)'
      clean: true
  - task: SonarQubeAnalyze@7
    displayName: Run Code Analysis
    inputs:
      jdkversion: 'JAVA_HOME_17_X64'
  - task: SonarQubePublish@7
    displayName: Publish Quality Gate Result
    inputs:
      pollingTimeoutSec: '500'
  - task: sonar-buildbreaker@8
    displayName: Break build on quality gate failure
    inputs:
      SonarQube: c920b15f-1de4-45cf-8de8-00186bd2439a
  - task: PostBuildCleanup@3
    displayName: Clean Agent Directories
 
