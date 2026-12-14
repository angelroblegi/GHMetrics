stages:
- stage: __default
  variables:
    BuildConfiguration: 'Release'
    BuildPlatform: 'Any CPU'
  jobs:
  - job: Phase_1
    displayName: Agent job 1
    pool:
      name: DEV
    steps:
    - task: 6d15af64-176c-496d-b583-fd2ae21d4df4@1
      inputs:
        repository: self
        clean: true

    - task: NuGetAuthenticate@1
      inputs:
        nuGetServiceConnections: 'Feed_Transversales_Auditoria'
    - task: NuGetCommand@2
      inputs:
        command: 'restore'
        restoreSolution: '$(build.sourcesdirectory)/ReExportadorCesantias/ReExportadorCesantias.sln'
        feedsToUse: 'config'
        nugetConfigPath: '$(build.sourcesdirectory)/Nuget/Nuget.config'
    - task: CmdLine@1
      displayName: Update Nuget release
      inputs:
        filename: C:\Program Files (x86)\NuGet\Nuget.exe
        arguments: update $(build.sourcesdirectory)/ReExportadorCesantias/ReExportadorCesantias.sln -NonInteractive -ConfigFile $(build.sourcesDirectory)\Nuget\Nuget.config
    - task: CmdLine@1
      displayName: Actualizar nugets prerelease
      inputs:
        filename: '"C:\Program Files (x86)\NuGet\Nuget.exe"'
        arguments: update $(build.sourcesdirectory)/ReExportadorCesantias/ReExportadorCesantias.sln -NonInteractive -ConfigFile Nuget/NuGet.Config -source https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/Cesantias/nuget/v3/index.json;https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/MAIN/nuget/v3/index.json -prerelease update ReExportadorCesantias.sln -NonInteractive -ConfigFile Nuget/NuGet.Config

    - task: SonarQubePrepare@5
      displayName: Prepare analysis on SonarQube
      inputs:
        SonarQube: 7e292f19-453d-4c71-9e25-4874b38f6c0f
        projectKey: Cesantias.ReExportador:Qaulity
        projectName: Cesantias.ReExportador:Qaulity
        projectVersion: $(Build.BuildNumber)_$(Build.SourceBranchName)

    - task: VSBuild@1
      name: VSBuild_4
      displayName: Build solution ReExportadorCesantias.sln
      inputs:
        solution: $(build.sourcesdirectory)/ReExportadorCesantias/ReExportadorCesantias.sln
        vsVersion: 15.0
        platform: $(BuildPlatform)
        configuration: $(BuildConfiguration)

    - task: VSTest@2
      displayName: 'Ejecutar pruebas unitarias con cobertura'
      inputs:
        testSelector: 'testAssemblies'
        testAssemblyVer2: |
          **\$(BuildConfiguration)\TestReExportadorCesantias.dll
          !**\obj\**
        searchFolder: '$(System.DefaultWorkingDirectory)'
        platform: '$(BuildPlatform)'
        configuration: '$(BuildConfiguration)'
        codeCoverageEnabled: true

    - task: SonarQubeAnalyze@5
      displayName: Run Code Analysis
    - task: SonarQubePublish@5
      displayName: Publish Quality Gate Result
      inputs:
        pollingTimeoutSec: 500
    - task: sonar-buildbreaker@8
      displayName: Break build on quality gate failure
      inputs:
        SonarQube: 7e292f19-453d-4c71-9e25-4874b38f6c0f
    - task: PostBuildCleanup@3
      displayName: Clean Agent Directories
