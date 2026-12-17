name: $(date:yyyy).$(date:MMdd)$(rev:.r)
variables:
  sonarProject: 'AEL.LiquidadorIndependientes.Portal:Quality'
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
    steps:
- powershell: |
   @"
   @pandora:registry=https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/Pandora/npm/registry/
   always-auth=true
   "@ | Out-File -FilePath .npmrc -Encoding utf8
  displayName: 'Preparar .npmrc para Azure Artifacts'
      - task: npmAuthenticate@0
        displayName: 'npm Authenticate'
        inputs:
          workingFile: '$(Build.SourcesDirectory)/AEL.LiquidadorIndependientes.Portal/.npmrc'

      - task: Bash@3
        displayName: Install Dependencies
        inputs:
          targetType: 'inline'
          script: |
            npm install
          workingDirectory: '$(Build.SourcesDirectory)/AEL.LiquidadorIndependientes.Portal'

      - task: Bash@3
        displayName: Run Tests
        inputs:
          targetType: 'inline'
          script: |
            mkdir -p coverage
            node --test \
              --experimental-test-coverage \
              --test-reporter=spec --test-reporter-destination=stdout \
              --test-reporter=lcov --test-reporter-destination=coverage/lcov.info \
              "__test__/**/*.test.js"
          workingDirectory: '$(Build.SourcesDirectory)/AEL.LiquidadorIndependientes.Portal'

      - task: SonarQubePrepare@7
        displayName: Prepare analysis on SonarQube
        inputs:
          SonarQube: 'SonarQube'
          scannerMode: 'cli'
          configMode: 'manual'
          cliProjectKey: '$(sonarProject)'
          cliProjectName: '$(sonarProject)'
          cliProjectVersion: '$(Build.BuildNumber)_$(Build.SourceBranchName)'
          cliSources: 'AEL.LiquidadorIndependientes.Portal'
          extraProperties: |
            sonar.exclusions=**/node_modules/**,**/dist/**,**/coverage/**,**/__test__/**
            sonar.tests=AEL.LiquidadorIndependientes.Portal/__test__
            sonar.test.inclusions=**/*.test.js
            sonar.javascript.lcov.reportPaths=AEL.LiquidadorIndependientes.Portal/coverage/lcov.info
            sonar.scm.provider=git

      - task: SonarQubeAnalyze@7
        displayName: Run Code Analysis
        inputs:
          jdkversion: 'JAVA_HOME_21_X64'

      - task: SonarQubePublish@7
        displayName: Publish Quality Gate Result
        inputs:
          pollingTimeoutSec: 500

      - task: sonar-buildbreaker@8
        displayName: Break build on quality gate failure
        inputs:
          SonarQube: 'SonarQube'

      - task: PostBuildCleanup@3
        displayName: Clean Agent Directories
