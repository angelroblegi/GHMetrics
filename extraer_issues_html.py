steps:
- task: NuGetAuthenticate@1
  displayName: 'NuGet Authenticate'
  inputs:
    nuGetServiceConnections: 'Feed_Transversales_Auditoria'
steps:
- task: UseDotNet@2
  displayName: 'Use .NET Core sdk 8.x'
  inputs:
    version: 8.x
    installationPath: '$(Agent.ToolsDirectory)/dotnet8'
steps:
- task: DotNetCoreCLI@2
  displayName: 'dotnet restore'
  inputs:
    command: restore
    projects: AEL.Interconexion.sln
    vstsFeed: '122ea80e-b585-4fd5-b166-a70637e9fa11'
    verbosityRestore: Detailed
    verbosityPack: Detailed
steps:
- task: SonarSource.sonarqube.15B84CA1-B62F-4A2A-A403-89B77A063157.SonarQubePrepare@7
  displayName: 'Prepare analysis on SonarQube Server'
  inputs:
    SonarQube: SonarInterconexion
    scannerMode: cli
    configMode: manual
    cliProjectKey: 'AEL.FanaiaRecaudo.CifradoBanRep.Servicio:Quality'
    cliProjectName: 'AEL.FanaiaRecaudo.CifradoBanRep.Servicio:Quality'
    cliProjectVersion: '$(Build.BuildNumber)_$(Build.SourceBranchName)'
    cliSources: '$(build.sourcesDirectory)/succed'
    extraProperties: |
     # Additional properties that will be passed to the scanner, 
     # Put one key=value per line, example:
     # sonar.exclusions=**/*.bin
     sonar.cs.opencover.reportsPaths=$(Build.SourcesDirectory)/AEL.Interconexion.Test/coverage.opencover.xml
     # Configuración de paralelismo
     sonar.parallel=true
     sonar.parallel.maxThreads=4
     # Optimización de memoria para el scanner
     sonar.scanner.opts=-Xmx2048m
     # Configuración para análisis incremental
     sonar.scm.provider=git
steps:
- task: DotNetCoreCLI@2
  displayName: 'dotnet build'
  inputs:
    projects: '$(build.sourcesDirectory)/succed/AEL.CifradoBanRep.Servicio/AEL.CifradoBanRep.Servicio.csproj'
    arguments: '--no-restore --configuration $(buildconfiguration) /p:DebugType=None /p:DebugSymbols=false'
    verbosityRestore: Detailed
    verbosityPack: Detailed
steps:
- task: DotNetCoreCLI@2
  displayName: 'dotnet test'
  inputs:
    command: test
    projects: '**/AEL.FanaiaRecaudo.CifradoBanRep.Servicio.Test.csproj'
    arguments: '--configuration $(buildconfiguration) /p:CollectCoverage=true /p:CoverletOutputFormat=opencover /p:CoverletOutput=$(Build.SourcesDirectory)/AEL.Interconexion.Test/'
    publishTestResults: false
    testRunTitle: UnitTestProcesosSFTP
    verbosityRestore: Detailed
    verbosityPack: Detailed
steps:
- task: SonarSource.sonarqube.6D01813A-9589-4B15-8491-8164AEB38055.SonarQubeAnalyze@7
  displayName: 'Run Code Analysis'
  inputs:
    jdkversion: 'JAVA_HOME_21_X64'
	
steps:
- task: SonarSource.sonarqube.291ed61f-1ee4-45d3-b1b0-bf822d9095ef.SonarQubePublish@7
  displayName: 'Publish Quality Gate Result'
steps:
- task: SimondeLang.sonar-buildbreaker.sonar-buildbreaker.sonar-buildbreaker@8
  displayName: 'Break build on quality gate failure'
  inputs:
    SonarQube: SonarInterconexion
	
#Your build pipeline references an undefined variable named ‘buildconfiguration’. Create or edit the build pipeline for this YAML file, define the variable on the Variables tab. See https://go.microsoft.com/fwlink/?linkid=865972

steps:
- task: DotNetCoreCLI@2
  displayName: 'dotnet publish'
  inputs:
    command: publish
    publishWebProjects: false
    projects: '$(build.sourcesDirectory)/succed/AEL.CifradoBanRep.Servicio/AEL.CifradoBanRep.Servicio.csproj'
    arguments: '--configuration $(buildconfiguration) --output $(build.artifactstagingdirectory) --no-build /p:DebugType=None /p:DebugSymbols=false'
    zipAfterPublish: false
    verbosityRestore: Detailed
    verbosityPack: Detailed
	
steps:
- task: PublishBuildArtifacts@1
  displayName: 'Publish Artifact: AEL.CifradoBanRep.Servicio'
  inputs:
    ArtifactName: AEL.CifradoBanRep.Servicio

steps:
- task: mspremier.PostBuildCleanup.PostBuildCleanup-task.PostBuildCleanup@4
  displayName: 'Clean Agent Directories'
