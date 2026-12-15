- task: DotNetCoreCLI@2
  displayName: 'dotnet test'
  inputs:
    command: test
    projects: 'AEL.Interconexion.Test/AEL.Interconexion.Test.csproj'
    arguments: '--configuration $(buildconfiguration) --collect:"XPlat Code Coverage;Format=opencover" --logger "trx;LogFileName=results.trx" --results-directory $(Build.SourcesDirectory)/TestResults'
    publishTestResults: false
    testRunTitle: UnitTestProcesosSFTP
