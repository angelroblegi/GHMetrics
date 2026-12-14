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
        extraProperties: |
          sonar.cs.opencover.reportsPaths=$(System.DefaultWorkingDirectory)/TestResults/coverage.opencover.xml

    - task: VSBuild@1
      name: VSBuild_4
      displayName: Build solution ReExportadorCesantias.sln
      inputs:
        solution: $(build.sourcesdirectory)/ReExportadorCesantias/ReExportadorCesantias.sln
        vsVersion: 15.0
        platform: $(BuildPlatform)
        configuration: $(BuildConfiguration)

    - task: PowerShell@2
      displayName: 'Ubicar vstest y OpenCover'
      inputs:
        targetType: 'inline'
        script: |
          $ErrorActionPreference = 'Stop'

          # vstest.console.exe
          $vswhere = Join-Path ${env:ProgramFiles(x86)} 'Microsoft Visual Studio\Installer\vswhere.exe'
          $vstest = $null
          if (Test-Path $vswhere) {
            $vstest = & $vswhere -latest -products * -find 'Common7\IDE\CommonExtensions\Microsoft\TestWindow\vstest.console.exe' | Select-Object -First 1
          }
          if (-not $vstest) { throw 'No se encontro vstest.console.exe en el agente' }

          # OpenCover.Console.exe (si no existe, se baja con NuGet)
          $toolsDir = Join-Path $env:AGENT_TEMPDIRECTORY 'tools'
          $opencover = Get-ChildItem -Path $toolsDir, 'C:\Tools' -Recurse -Filter OpenCover.Console.exe -ErrorAction SilentlyContinue | Select-Object -First 1
          if (-not $opencover) {
            & 'C:\Program Files (x86)\NuGet\Nuget.exe' install OpenCover -Version 4.7.1221 -OutputDirectory $toolsDir -NonInteractive -Source https://api.nuget.org/v3/index.json
            $opencover = Get-ChildItem -Path $toolsDir -Recurse -Filter OpenCover.Console.exe -ErrorAction SilentlyContinue | Select-Object -First 1
          }
          if (-not $opencover) { throw 'No se encontro ni se pudo instalar OpenCover' }

          Write-Host ('vstest: ' + $vstest)
          Write-Host ('OpenCover: ' + $opencover.FullName)
          Write-Host ('##vso[task.setvariable variable=VSTestPath]' + $vstest)
          Write-Host ('##vso[task.setvariable variable=OpenCoverPath]' + $opencover.FullName)

    - task: CmdLine@2
      displayName: 'Ejecutar pruebas unitarias con cobertura (OpenCover)'
      continueOnError: true
      inputs:
        script: |
          if not exist "$(System.DefaultWorkingDirectory)\TestResults" mkdir "$(System.DefaultWorkingDirectory)\TestResults"
          "$(OpenCoverPath)" -register:user -target:"$(VSTestPath)" -targetargs:"\"$(Build.SourcesDirectory)\TestReExportadorCesantias\bin\$(BuildConfiguration)\TestReExportadorCesantias.dll\" /Logger:trx /ResultsDirectory:\"$(System.DefaultWorkingDirectory)\TestResults\" /TestAdapterPath:\"$(Build.SourcesDirectory)\TestReExportadorCesantias\bin\$(BuildConfiguration)\"" -output:"$(System.DefaultWorkingDirectory)\TestResults\coverage.opencover.xml" -filter:"+[ReExportadorCesantias*]* -[TestReExportadorCesantias*]*" -mergebyhash -returntargetcode

    - task: PublishTestResults@2
      displayName: 'Publicar resultados de pruebas'
      condition: succeededOrFailed()
      inputs:
        testResultsFormat: 'VSTest'
        testResultsFiles: '**/*.trx'
        searchFolder: '$(System.DefaultWorkingDirectory)/TestResults'

    - task: reportgenerator@5
      displayName: ReportGenerator
      condition: succeededOrFailed()
      inputs:
        reports: '$(System.DefaultWorkingDirectory)/TestResults/coverage.opencover.xml'
        targetdir: '$(Build.ArtifactStagingDirectory)/CodeCoverage'
        publishCodeCoverageResults: true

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
