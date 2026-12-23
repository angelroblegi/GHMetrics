name: $(date:yyyyMMdd)
resources:
  repositories:
  - repository: self
    type: git
    ref: refs/heads/develop
jobs:
- job: Phase_1
  displayName: Trabajo de agente 1
  timeoutInMinutes: 0
  pool:
    name: DEV
  steps:
  - checkout: self
    clean: true
  - task: NuGetAuthenticate@1
    inputs:
      nuGetServiceConnections: 'Feed_Transversales_Auditoria, Feed_Transversales_ControlAcceso, Feed_Transversales_Notificaciones, Feed_Transversales_Personas'
  - task: NuGetCommand@2
    inputs:
      command: 'restore'
      restoreSolution: 'Contratos\Mareigua.Fanaia.Contratos.sln'
      feedsToUse: 'config'
      nugetConfigPath: '$(build.sourcesdirectory)/Nuget/nuget.config'
  - task: CmdLine@1
    displayName: 'Run C:\Program Files (x86)\NuGet\Nuget.exe'
    inputs:
      filename: 'C:\Program Files (x86)\NuGet\Nuget.exe'
      arguments: 'update Mareigua.Fanaia.Contratos.sln -NonInteractive -ConfigFile "$(build.sourcesDirectory)\Nuget\nuget.config"'
      workingFolder: Contratos/
  - task: SonarQubePrepare@4
    displayName: Prepare analysis on SonarQube
    inputs:
      SonarQube: c920b15f-1de4-45cf-8de8-00186bd2439a
      projectKey: Mareigua.Fanaia.Contratos.Aplicacion:Quality
      projectName: Mareigua.Fanaia.Contratos.Aplicacion:Quality
      projectVersion: $(Build.BuildNumber)_$(Build.SourceBranchName)
      extraProperties: |
        sonar.cs.opencover.reportsPaths=$(Build.SourcesDirectory)/TestResults/coverage.opencover.xml
        sonar.branch.name=$(Build.SourceBranchName)
        

  - task: MSBuild@1
    name: MSBuild_4
    displayName: Build solution Contratos\Mareigua.Fanaia.Contratos.Aplicacion\Mareigua.Fanaia.Contratos.Aplicacion.csproj
    inputs:
      solution: Contratos\Mareigua.Fanaia.Contratos.Aplicacion\Mareigua.Fanaia.Contratos.Aplicacion.csproj
      msbuildArchitecture: x64
      msbuildArguments: /p:DeployOnBuild=True /p:DeployDefaultTarget=WebPublish /p:WebPublishMethod=FileSystem /p:DeleteExistingFiles=True /p:publishUrl=$(build.artifactstagingdirectory)\Contratos\Mareigua.Fanaia.Contratos.Aplicacion /p:ExcludeFoldersFromDeployment="App_Code" /p:DeleteExistingFiles=True /p:EnableUpdateable=True /p:PrecompileBeforePublish=true /p:DebugSymbols=true /p:WDPMergeOption=DonotMerge
      clean: true

  - task: MSBuild@1
    displayName: Build test project Mareigua.Fanaia.Contratos.Tests
    inputs:
      solution: Contratos\Mareigua.Fanaia.Contratos.Tests\Mareigua.Fanaia.Contratos.Tests.csproj
      msbuildArchitecture: x64

  - task: PowerShell@2
    displayName: 'Ubicar vstest y OpenCover'
    inputs:
      targetType: 'inline'
      script: |
        $vswhere = "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe"
        $vstest = & $vswhere -latest -products * -find "**\vstest.console.exe" | Select-Object -First 1
        if (-not $vstest) { throw "No se encontro vstest.console.exe en el agente" }
        $toolsDir = Join-Path "$(Agent.TempDirectory)" "tools"
        $oc = Get-ChildItem $toolsDir -Recurse -Filter OpenCover.Console.exe -ErrorAction SilentlyContinue | Select-Object -First 1
        if (-not $oc) {
          & "C:\Program Files (x86)\NuGet\Nuget.exe" install OpenCover -Version 4.7.1221 -OutputDirectory $toolsDir -Source https://api.nuget.org/v3/index.json -NonInteractive
          $oc = Get-ChildItem $toolsDir -Recurse -Filter OpenCover.Console.exe | Select-Object -First 1
        }
        $ocPath = $oc.FullName
        Write-Host "##vso[task.setvariable variable=VSTestPath]$vstest"
        Write-Host "##vso[task.setvariable variable=OpenCoverPath]$ocPath"

  - task: CmdLine@2
    displayName: 'Ejecutar pruebas con cobertura (OpenCover)'
    inputs:
      script: |
        if not exist "$(Build.SourcesDirectory)\TestResults" mkdir "$(Build.SourcesDirectory)\TestResults"
        "$(OpenCoverPath)" -register:user -target:"$(VSTestPath)" -targetargs:"\"$(Build.SourcesDirectory)\Contratos\Mareigua.Fanaia.Contratos.Tests\bin\Debug\Mareigua.Fanaia.Contratos.Tests.dll\" /Logger:trx /ResultsDirectory:\"$(Build.SourcesDirectory)\TestResults\"" -filter:"+[Mareigua.Fanaia.Contratos*]* -[Mareigua.Fanaia.Contratos.Tests*]*" -output:"$(Build.SourcesDirectory)\TestResults\coverage.opencover.xml" -returntargetcode

  - task: PublishTestResults@2
    displayName: 'Publicar resultados de pruebas'
    condition: succeededOrFailed()
    inputs:
      testResultsFormat: 'VSTest'
      testResultsFiles: '**/*.trx'
      searchFolder: '$(Build.SourcesDirectory)/TestResults'
      testRunTitle: 'Mareigua.Fanaia.Contratos.Tests'

  - task: SonarQubeAnalyze@5
    displayName: Run Code Analysis
  - task: SonarQubePublish@5
    displayName: Publish Quality Gate Result
    inputs:
      pollingTimeoutSec: 500
  - task: sonar-buildbreaker@8
    displayName: Break build on quality gate failure
    inputs:
      SonarQube: c920b15f-1de4-45cf-8de8-00186bd2439a
  - task: PostBuildCleanup@3
    displayName: Clean Agent Directories
