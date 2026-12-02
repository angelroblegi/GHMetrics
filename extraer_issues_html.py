name: $(date:yyyy).$(date:MMdd)$(rev:.r)
variables:
  sonarProject: 'AEL.Facturador.Portal:Quality'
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
      - task: npmAuthenticate@0
        inputs:
          workingFile: '$(Build.SourcesDirectory)/.npmrc'
      - task: Bash@3
        displayName: Install Dependencies
        inputs:
          targetType: 'inline'
          script: |
            npm ci
          workingDirectory: '$(Build.SourcesDirectory)'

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
              test/AEL.Facturador.Portal.Tests/*.test.ts
          workingDirectory: '$(Build.SourcesDirectory)'

      - task: Bash@3
        displayName: Build Application
        inputs:
          targetType: 'inline'
          script: |
            npm run build
          workingDirectory: '$(Build.SourcesDirectory)'

      - task: SonarQubePrepare@5
        displayName: Prepare analysis on SonarQube
        inputs:
          SonarQube: 'Sonar Qube 8.3 Facturador AEL'
          scannerMode: 'CLI'
          configMode: 'manual'
          cliProjectKey: '$(sonarProject)'
          cliProjectName: '$(sonarProject)'
          cliProjectVersion: '$(Build.BuildNumber)_$(Build.SourceBranchName)'
          cliSources: 'src'
          extraProperties: |
            sonar.sources=src
            sonar.exclusions=**/node_modules/**,**/dist/**,**/coverage/**
            sonar.tests=test
            sonar.test.inclusions=**/*.test.ts
            sonar.javascript.lcov.reportPaths=coverage/lcov.info
            sonar.scm.provider=git
            sonar.inclusions=src/**
            

      - task: SonarQubeAnalyze@5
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
