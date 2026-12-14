name: $(date:yyyy).$(date:MMdd)$(rev:.r)
variables:
  sonarProject: 'AEL.ValidadorLiquidacionesEditor.Web:Quality'
jobs:
  - job: Job_1
    displayName: Trabajo de agente 1
    pool:
      name: DEV
    steps:
      - checkout: self
        clean: true

      - task: NodeTool@0
        displayName: Select Nodejs 24
        inputs:
          versionSpec: '24.x'

      - task: Bash@3
        displayName: Install Dependencies
        inputs:
          targetType: 'inline'
          script: |
            npm ci
          workingDirectory: '$(Build.SourcesDirectory)/AEL.ValidadorLiquidaciones.Web.App'

      - task: Bash@3
        displayName: Run Tests
        inputs:
          targetType: 'inline'
          script: |
            mkdir -p coverage
            node --experimental-strip-types --test \
              --experimental-test-coverage \
              --test-coverage-include="src/**" \
              --test-reporter=spec --test-reporter-destination=stdout \
              --test-reporter=lcov --test-reporter-destination=coverage/lcov.info \
              "tests/**/*.test.ts"
          workingDirectory: '$(Build.SourcesDirectory)/AEL.ValidadorLiquidaciones.Web.App'

      - task: SonarQubePrepare@5
        displayName: Prepare analysis on SonarQube
        inputs:
          SonarQube: 'SonarQube'
          scannerMode: 'CLI'
          configMode: 'manual'
          cliProjectKey: '$(sonarProject)'
          cliProjectName: '$(sonarProject)'
          cliProjectVersion: '$(Build.BuildNumber)_$(Build.SourceBranchName)'
          cliSources: 'AEL.ValidadorLiquidaciones.Web.App/src'
          extraProperties: |
            sonar.exclusions=**/node_modules/**,**/dist/**,**/coverage/**
            sonar.tests=AEL.ValidadorLiquidaciones.Web.App/tests
            sonar.test.inclusions=**/*.test.ts
            sonar.javascript.lcov.reportPaths=AEL.ValidadorLiquidaciones.Web.App/coverage/lcov.info
            sonar.scm.provider=git

      - task: SonarQubeAnalyze@5
        displayName: Run Code Analysis
        inputs:
          jdkversion: 'JAVA_HOME_21_X64'

      - task: SonarQubePublish@5
        displayName: Publish Quality Gate Result
        inputs:
          pollingTimeoutSec: 500

      - task: sonar-buildbreaker@8
        displayName: Break build on quality gate failure
        inputs:
          SonarQube: 'SonarQube'

      - task: PostBuildCleanup@3
        displayName: Clean Agent Directories
