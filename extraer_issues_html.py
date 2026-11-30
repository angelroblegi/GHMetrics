name: $(date:yyyyMMdd)$(rev:.r)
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

  - task: DotNetCoreCLI@2
    displayName: 'Restore NuGet Packages'
    inputs:
      command: 'restore'
      projects: '**/AEL.Facturador.Gestor.API.sln'
      feedsToUse: 'select'
 
  - task: SonarQubePrepare@5
    displayName: Prepare analysis on SonarQube
    inputs:
      SonarQube: 'Sonar Qube 8.3 Facturador AEL'
      scannerMode: 'MSBuild'
      projectKey: 'AEL.Facturador.Gestor.API.Quality'
      projectName: 'AEL.Facturador.Gestor.API.Quality'
      projectVersion: '$(Build.BuildNumber)_$(Build.SourceBranchName)'
      extraProperties: |
        sonar.scm.exclusions.disabled=true
        sonar.verbose=true
        sonar.cs.opencover.reportsPaths=$(System.DefaultWorkingDirectory)/TestResults/coverage.opencover.xml
        sonar.scanner.opts=-Xmx2048m
        sonar.scm.provider=git
        sonar.inclusions=**/*.cs
        sonar.cpd.cross_project=false
        
  - task: DotNetCoreCLI@2
    displayName: Build project
    inputs:
      command: 'build'
      projects: '**/AEL.Facturador.Gestor.API.sln'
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
      projects: '**/AEL.Facturador.Gestor.API.Unittest.csproj'
      arguments: '--configuration Release --collect:"XPlat Code Coverage;Format=opencover,cobertura" --results-directory $(System.DefaultWorkingDirectory)/TestResults'
      publishTestResults: false

  - task: PowerShell@2
    displayName: 'Validar umbral de cobertura por capa'
    inputs:
      targetType: 'filePath'
      filePath: '$(System.DefaultWorkingDirectory)/scripts/Validate-CoverageThresholds.ps1'
      arguments: '-CoverageRoot "$(System.DefaultWorkingDirectory)/TestResults" -ApplicationThreshold 70 -InfrastructureThreshold 70 -ApiThreshold 70'
  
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
    inputs:
      jdkversion: 'JAVA_HOME_21_X64'
    displayName: Run Code Analysis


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


Direccion de la solucion /AEL.Facturador.BFF.sln
Project Key AEL.Facturador.BFF:Quality
Nugetconfig si se necesita /NuGet.Config
Test /test/AEL.Facturador.BFF.Unittest/AEL.Facturador.BFF.Unittest.csproj
