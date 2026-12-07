name: "$(date:yyyy).$(date:MMdd)$(rev:.r)"
jobs:
  - job: Job_1
    displayName: Trabajo de agente 1
    pool:
      name: DEV
    steps:
      - checkout: self
        clean: true
        
      - task: NodeTool@0
        displayName: Select Nodejs 18
        inputs:
          versionSpec: "18.x"
          
      - task: Npm@1
        displayName: Clean NPM Cache
        enabled: True
        inputs:
          command: custom
          customCommand: "cache clean --force"
          
      - task: Npm@1
        displayName: Install dependencies
        inputs:
          command: custom
          workingDir: AEL.DebidaDiligencia.FrontEnd
          verbose: True
          customCommand: "install --legacy-peer-deps"
         
      - task: SonarQubePrepare@4
        displayName: Prepare analysis on SonarQube
        inputs:
          SonarQube: 'SonarQube 8.3'
          scannerMode: CLI
          configMode: manual
          cliProjectKey: "AEL.DebidaDiligencia.FrontEnd:Quality"
          cliProjectName: "AEL.DebidaDiligencia.FrontEnd:Quality"
          cliProjectVersion: $(Build.BuildNumber)_$(Build.SourceBranchName)
          cliSources: ael-api-nomina-employee
          extraProperties: |
            #sonar.exclusions=**/coverage/**,**/dist/**,**/node_modules/**,ael-api-nomina-employee/src/databases/**,ael-api-nomina-employee/src/app.*,ael-api-nomina-employee/src/server.*,ael-api-nomina-employee/src/swaggerOptions.*,ael-api-nomina-employee/src/constants/**,ael-api-nomina-employee/src/helpers/test.helper.*,ael-api-nomina-employee/src/helpers/mockAxios.helper.*,ael-api-nomina-employee/src/mocks/**, ael-api-nomina-employee/src/validators/**, ael-api-nomina-employee/src/openTelemetry.*
            sonar.sources=AEL.DebidaDiligencia.FrontEnd/src
            sonar.tests=AEL.DebidaDiligencia.FrontEnd/src
            sonar.test.inclusions=**/*.spec.ts
            sonar.javascript.lcov.reportPaths=AEL.DebidaDiligencia.FrontEnd/coverage/lcov.info
            
      - task: Npm@1
        displayName: Build Project
        inputs:
          command: custom
          workingDir: AEL.DebidaDiligencia.FrontEnd
          verbose: true
          customCommand: "run build"

      - task: Npm@1
        displayName: Run Unit Tests
        enabled: False
        inputs:
          command: custom
          workingDir: AEL.DebidaDiligencia.FrontEnd
          verbose: true
          customCommand: "run test --loglevel verbose"

      - task: SonarQubeAnalyze@5
        displayName: Run Code Analysis
      - task: SonarQubePublish@5
        displayName: Publish Quality Gate Result
        inputs:
          pollingTimeoutSec: 500
      - task: sonar-buildbreaker@8
        displayName: Break build on quality gate failure
        inputs:
          SonarQube: 'SonarQube 8.3'
      - task: PostBuildCleanup@3
        displayName: Clean Agent Directories


2026-12-07T14:40:26.8457360Z npm verbose stack     at async module.exports (C:\AG\dev\d_8\_work\_tool\node\18.20.8\x64\node_modules\npm\lib\cli\entry.js:74:5)
2026-12-07T14:40:26.8457630Z npm verbose pkgid ael-debidadiligencia-front@0.1.0
2026-12-07T14:40:26.8457827Z npm error code EBADENGINE
2026-12-07T14:40:26.8458021Z npm error engine Unsupported engine
2026-12-07T14:40:26.8458468Z npm error engine Not compatible with your version of node/npm: ael-debidadiligencia-front@0.1.0
2026-12-07T14:40:26.8458849Z npm error notsup Not compatible with your version of node/npm: ael-debidadiligencia-front@0.1.0
2026-12-07T14:40:26.8459187Z npm error notsup Required: {"node":">=22.12.0 <23","npm":">=10 <11"}
2026-12-07T14:40:26.8459408Z npm error notsup Actual:   {"npm":"10.8.2","node":"v18.20.8"}
2026-12-07T14:40:26.8459629Z npm verbose cwd C:\AG\dev\d_8\_work\90\s\AEL.DebidaDiligencia.FrontEnd
2026-12-07T14:40:26.8459841Z npm verbose os Windows_NT 10.0.17763
2026-12-07T14:40:26.8460028Z npm verbose node v18.20.8
2026-12-07T14:40:26.8460207Z npm verbose npm  v10.8.2
2026-12-07T14:40:26.8460386Z npm verbose exit 1
2026-12-07T14:40:26.8460555Z npm verbose code 1
2026-12-07T14:40:26.8460800Z npm error A complete log of this run can be found in: C:\Users\adminbuildtfs\AppData\Local\npm-cache\_logs\2026-12-07T14_40_02_285Z-debug-0.log
2026-12-07T14:40:26.8863772Z ##[warning]Couldn't find a debug log in the cache or working directory
2026-12-07T14:40:26.9053853Z ##[error]Error: Npm failed with return code: 1
2026-12-07T14:40:26.9473970Z ##[section]Finishing: Install dependencies
