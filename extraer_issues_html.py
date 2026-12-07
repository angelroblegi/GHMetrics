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
