name: $(date:yyyy).$(date:MMdd)$(rev:.r)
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
          versionSpec: '18.x'
      - task: Npm@1
        displayName: Clean NPM Cache
        enabled: False
        inputs:
          command: custom
          customCommand: 'cache clean --force'
      - task: Npm@1
        displayName: Install pnpm
        inputs:
          command: custom
          workingDir: ael-api-nomina-payroll
          verbose: false
          customCommand: "install -g pnpm@10.14.0"
      - task: Bash@3
        displayName: Install Dependencies
        inputs:
          targetType: 'inline'
          script: |
            cd ael-api-nomina-payroll
            pnpm install
          workingDirectory: '$(System.DefaultWorkingDirectory)'
      - task: Bash@3
        displayName: Run Tests
        inputs:
          targetType: 'inline'
          script: |
            cd ael-api-nomina-payroll
            pnpm run test
          workingDirectory: '$(System.DefaultWorkingDirectory)'
      - task: Bash@3
        displayName: Build Application
        inputs:
          targetType: 'inline'
          script: |
            cd ael-api-nomina-payroll
            pnpm run build
          workingDirectory: '$(System.DefaultWorkingDirectory)'
      - task: SonarQubePrepare@4
        displayName: Prepare analysis on SonarQube
        continueOnError: True
        inputs:
          SonarQube: f888fb0d-cb01-4f98-9d88-9dab141df4d9
          scannerMode: CLI
          configMode: manual
          cliProjectKey: ael-api-nomina-payroll:Quality
          cliProjectName: ael-api-nomina-payroll:Quality
          cliProjectVersion: $(Build.BuildNumber)_$(Build.SourceBranchName)
          cliSources: ael-api-nomina-payroll
          extraProperties: |
            sonar.exclusions=**/coverage/**,**/dist/**,**/node_modules/**,ael-api-nomina-payroll/src/databases/**,ael-api-nomina-payroll/src/app.*,ael-api-nomina-payroll/src/server.*,ael-api-nomina-payroll/src/swaggerOptions.*,ael-api-nomina-payroll/src/constants/**,ael-api-nomina-payroll/src/mocks/**,ael-api-nomina-payroll/src/validators/**
            sonar.sources=ael-api-nomina-payroll/src
            sonar.tests=ael-api-nomina-payroll/src
            sonar.test.inclusions=**/*.spec.ts
            sonar.javascript.lcov.reportPaths=ael-api-nomina-payroll/coverage/lcov.info
            sonar.branch.name=$(Build.SourceBranchName)
      - task: SonarQubeAnalyze@5
        displayName: Run Code Analysis
      - task: SonarQubePublish@5
        displayName: Publish Quality Gate Result
        inputs:
          pollingTimeoutSec: 500
      - task: sonar-buildbreaker@8
        displayName: Break build on quality gate failure
        inputs:
          SonarQube: f888fb0d-cb01-4f98-9d88-9dab141df4d9
      - task: PostBuildCleanup@3
        displayName: Clean Agent Directories
...

Con Node.js 22.18+ o 24
/src carpeta a analizar osea que sonar inclusion solo src
project key AEL.Facturador.Portal:Quality
No se si el workdir es AEL.Facturador.Portal
lo de javascript.lcov no creo que se necesite o no se dime que necesito 
