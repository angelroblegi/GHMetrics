name: $(date:yyyyMMdd)$(rev:.r)
jobs:
- job: Phase_1
  displayName: Trabajo de agente 1
  pool:
    name: DEV
  steps:
  - checkout: self
    clean: true
  - task: NuGetAuthenticate@1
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
  - task: CmdLine@2
    displayName: Update Nuget release
    inputs:
      script: '"C:\Program Files (x86)\NuGet\Nuget.exe" update mafawcf01.sln -NonInteractive -ConfigFile "$(build.sourcesDirectory)\Nuget\nuget.config"'
      workingDirectory: '$(build.sourcesdirectory)/Applications/WCF/MafaWCF01/'
  - task: CmdLine@2
    displayName: Update nuget prerelease
    inputs:
      script: '"C:\Program Files (x86)\NuGet\Nuget.exe" update -DependencyVersion Ignore mafawcf01.sln -NonInteractive -ConfigFile "$(build.sourcesDirectory)\Nuget\nuget.config" -source $(FeedsNugetUpdate) -prerelease'
      workingDirectory: '$(build.sourcesdirectory)/Applications/WCF/MafaWCF01/'
  - task: SonarQubePrepare@9
    displayName: Prepare analysis on SonarQube
    inputs:
      SonarQube: 'Sonar Qube 8.3'
      scannerMode: 'dotnet'
      projectKey: 'MafaWCF01:Quality'
      projectName: 'MafaWCF01:Quality'
      projectVersion: '$(Build.BuildNumber)_$(Build.SourceBranchName)'
      extraProperties: |
        sonar.inclusions=**/MafaWCF01/**
        sonar.exclusions=**/MafaWCF01/.nuget/**,**/MafaWCF01/Manual/**,**/MafaWCF01/packages/**,**/bin/**,**/obj/**
        sonar.coverage.exclusions=**/*
  - task: MSBuild@1
    name: MSBuild_4
    displayName: Build solution $(build.sourcesdirectory)/Applications/WCF/MafaWCF01/mafawcf01.sln
    inputs:
      solution: '$(build.sourcesdirectory)/Applications/WCF/MafaWCF01/mafawcf01.sln'
      msbuildArchitecture: 'x64'
      configuration: '$(BuildConfiguration)'
      clean: true
  - task: SonarQubeAnalyze@9
    displayName: Run Code Analysis
    inputs:
      jdkversion: 'JAVA_HOME_17_X64'
  - task: SonarQubePublish@9
    displayName: Publish Quality Gate Result
    inputs:
      pollingTimeoutSec: '500'
  - task: sonar-buildbreaker@8
    displayName: Break build on quality gate failure
    inputs:
      SonarQube: 'Sonar Qube 8.3'
  - task: PostBuildCleanup@3
    displayName: Clean Agent Directories
