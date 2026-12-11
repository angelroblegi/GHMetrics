# Pipeline NominaElectronica.BackEnd
# Pipeline que permite ejecutar pruebas unitarias, analisis de codigo con sonarqube,
# construir la aplicacion dependiendo el ambiente y generar los artefactos que seran obtenidos en release.

# Trigger per branch
trigger:
  branches:
    include:
    - master
    - test
    - develop
  paths:
    exclude:
    - '**/*yml'

# Set pool
pool:
  name: 'DEV'

# Set variables per env
variables:
  isMaster: $[eq(variables['Build.SourceBranch'], 'refs/heads/master')]
  isTest: $[startsWith(variables['Build.SourceBranch'], 'refs/heads/test')]
  isDev: $[startsWith(variables['Build.SourceBranch'], 'refs/heads/develop')]

# Set tag #branch_date.version
name: $(SourceBranchName)_$(date:yyyyMMdd)$(rev:.r)

# Stages configuration
# there are 3 stages, Dev, Test, Prod, only the branch environments change.
stages:
  ## Build for Dev
- stage: Dev
  condition: eq(variables.isDev, true)
  jobs:
    ### Job analyze sonarqube, build and publish app
  - job: StartBuildDev
    timeoutInMinutes: 180
    steps:
    - task: DotNetCoreCLI@2
      inputs:
        command: 'test'
        projects: '$(build.sourcesdirectory)/AEL.NominaElectronica.Test/*.csproj'
        arguments: '--collect:"XPlat Code Coverage" /p:CollectCoverage=true /p:CoverletOutput=$(Build.SourcesDirectory)/coverage.cobertura.xml /p:CoverletOutputFormat=opencover'
      displayName: Run Unit Test with Coverage
      #### Task Sonarqube prepare
    - task: SonarQubePrepare@4
      inputs:
        SonarQube: 'SonarQube 8.3'
        scannerMode: 'MSBuild'
        projectKey: 'AEL.NominaElectronica.BackEnd:Quality'
        projectName: 'AEL.NominaElectronica.BackEnd:Quality'
        projectVersion: '$(Build.SourceBranch)'
        extraProperties: |
          sonar.cs.opencover.reportsPaths=$(Build.SourcesDirectory)/coverage.cobertura.xml
          sonar.exclusions=**/AEL.NominaElectronica.Infrastructure/Data/Migrations/**,AEL.NominaElectronica.Gateway.Api/DependencyInjection/**,AEL.NominaElectronica.Gateway.Api/Program.cs,AEL.NominaElectronica.Gateway.Api/Startup.cs,AEL.NominaElectronica.Gateway.Api/Dockerfile
          sonar.coverage.exclusions=**/AEL.NominaElectronica.Infrastructure/Data/Migrations/**



      #### Task ps Del sonar.branch.name to avoid error

    - powershell: |
       $params = "$env:SONARQUBE_SCANNER_PARAMS" -replace '"sonar.branch.name":"[\w,/,-]*"\,?'
       Write-Host "##vso[task.setvariable variable=SONARQUBE_SCANNER_PARAMS]$params"
      displayName: Config branch name SonarQube

      #### Task Dotnet core cli build and publish
    - task: DotNetCoreCLI@2
      inputs:
        command: 'publish'
        configuration: 'release'
        publishWebProjects: true
        workingDirectory: '$(build.sourcesdirectory)/AEL.NominaElectronica.Gateway.Api'

      #### Task SonarQube Analyze
    - task: SonarQubeAnalyze@4

      #### Task Publish artifacts
    - task: PublishBuildArtifacts@1
      inputs:
        PathtoPublish: '$(build.sourcesdirectory)/AEL.NominaElectronica.Gateway.Api/bin/Debug/net5.0/publish.zip'
        ArtifactName: 'publish'
        publishLocation: 'Container'

## Build for Test
- stage: Test
  condition: eq(variables.isTest, true)
  jobs:
    ### Job Unit testing dotnet core cli
  - job: StartBuildTest
    timeoutInMinutes: 180
    steps:
    - task: DotNetCoreCLI@2
      inputs:
        command: 'test'
        projects: '$(build.sourcesdirectory)/AEL.NominaElectronica.Test/*.csproj'
        arguments: '--collect:"XPlat Code Coverage" /p:CollectCoverage=true /p:CoverletOutput=$(Build.SourcesDirectory)/coverage.cobertura.xml /p:CoverletOutputFormat=opencover'
      displayName: Run Unit Test with Coverage

      #### Task Sonarqube prepare
    - task: SonarQubePrepare@4
      inputs:
        SonarQube: 'SonarQube 8.3'
        scannerMode: 'MSBuild'
        projectKey: 'AEL.NominaElectronica.BackEnd:Quality' # Set Sonarqube Project key
        projectName: 'AEL.NominaElectronica.BackEnd:Quality'
        projectVersion: '$(Build.SourceBranch)'
        extraProperties: |
          sonar.cs.opencover.reportsPaths=$(Build.SourcesDirectory)/coverage.cobertura.xml
          sonar.exclusions=**/AEL.NominaElectronica.Infrastructure/Data/Migrations/**,AEL.NominaElectronica.Gateway.Api/DependencyInjection/**,AEL.NominaElectronica.Gateway.Api/Program.cs,AEL.NominaElectronica.Gateway.Api/Startup.cs,AEL.NominaElectronica.Gateway.Api/Dockerfile
          sonar.coverage.exclusions=**/AEL.NominaElectronica.Infrastructure/Data/Migrations/**
      #### Task ps Del sonar.branch.name to avoid error

    - powershell: |
       $params = "$env:SONARQUBE_SCANNER_PARAMS" -replace '"sonar.branch.name":"[\w,/,-]*"\,?'
       Write-Host "##vso[task.setvariable variable=SONARQUBE_SCANNER_PARAMS]$params"
      displayName: Config branch name SonarQube

      #### Task Dotnet core cli build and publish
    - task: DotNetCoreCLI@2
      inputs:
        command: 'publish'
        configuration: 'release'
        publishWebProjects: true
        workingDirectory: '$(build.sourcesdirectory)/AEL.NominaElectronica.Gateway.Api'

      #### Task SonarQube Analyze
    - task: SonarQubeAnalyze@4

      #### Task Publish artifacts
    - task: PublishBuildArtifacts@1
      inputs:
        PathtoPublish: '$(build.sourcesdirectory)/AEL.NominaElectronica.Gateway.Api/bin/Debug/net5.0/publish.zip'
        ArtifactName: 'publish'
        publishLocation: 'Container'

## Build for Prod
- stage: Prod
  condition: eq(variables.isMaster, true)
  jobs:
    ### Job Unit testing dotnet core cli
  - job: StartBuildProd
    timeoutInMinutes: 180
    steps:
    - task: DotNetCoreCLI@2
      inputs:
        command: 'test'
        projects: '$(build.sourcesdirectory)/AEL.NominaElectronica.Test/*.csproj'
        arguments: '--collect:"XPlat Code Coverage" /p:CollectCoverage=true /p:CoverletOutput=$(Build.SourcesDirectory)/coverage.cobertura.xml /p:CoverletOutputFormat=opencover'
      displayName: Run Unit Test with Coverage

      #### Task Sonarqube prepare
    - task: SonarQubePrepare@4
      inputs:
        SonarQube: 'SonarQube 8.3'
        scannerMode: 'MSBuild'
        projectKey: 'AEL.NominaElectronica.BackEnd:Quality' # Set Sonarqube Project key
        projectName: 'AEL.NominaElectronica.BackEnd:Quality'
        projectVersion: '$(Build.SourceBranch)'
        extraProperties: |
          sonar.cs.opencover.reportsPaths=$(Build.SourcesDirectory)/coverage.cobertura.xml
          sonar.exclusions=**/AEL.NominaElectronica.Infrastructure/Data/Migrations/**,AEL.NominaElectronica.Gateway.Api/DependencyInjection/**,AEL.NominaElectronica.Gateway.Api/Program.cs,AEL.NominaElectronica.Gateway.Api/Startup.cs,AEL.NominaElectronica.Gateway.Api/Dockerfile
          sonar.coverage.exclusions=**/AEL.NominaElectronica.Infrastructure/Data/Migrations/**
      #### Task ps Del sonar.branch.name to avoid error

    - powershell: |
       $params = "$env:SONARQUBE_SCANNER_PARAMS" -replace '"sonar.branch.name":"[\w,/,-]*"\,?'
       Write-Host "##vso[task.setvariable variable=SONARQUBE_SCANNER_PARAMS]$params"
      displayName: Config branch name SonarQube

      #### Task Dotnet core cli build and publish
    - task: DotNetCoreCLI@2
      inputs:
        command: 'publish'
        configuration: 'release'
        publishWebProjects: true
        workingDirectory: '$(build.sourcesdirectory)/AEL.NominaElectronica.Gateway.Api'

      #### Task SonarQube Analyze
    - task: SonarQubeAnalyze@4

      #### Task Publish artifacts
    - task: PublishBuildArtifacts@1
      inputs:
        PathtoPublish: '$(build.sourcesdirectory)/AEL.NominaElectronica.Gateway.Api/bin/Debug/net5.0/publish.zip'
        ArtifactName: 'publish'
        publishLocation: 'Container'
