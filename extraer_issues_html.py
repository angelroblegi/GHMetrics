    - task: CmdLine@2
      displayName: Update Nuget release
      inputs:
        script: '"C:\Program Files (x86)\NuGet\Nuget.exe" update "$(build.sourcesdirectory)\ReExportadorCesantias\ReExportadorCesantias.sln" -NonInteractive -ConfigFile "$(build.sourcesDirectory)\Nuget\Nuget.config"'
        workingDirectory: '$(build.sourcesdirectory)'

    - task: CmdLine@2
      displayName: Actualizar nugets prerelease
      inputs:
        script: '"C:\Program Files (x86)\NuGet\Nuget.exe" update "$(build.sourcesdirectory)\ReExportadorCesantias\ReExportadorCesantias.sln" -NonInteractive -ConfigFile "Nuget\NuGet.Config" -source "https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/Cesantias/nuget/v3/index.json;https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/MAIN/nuget/v3/index.json" -prerelease'
        workingDirectory: '$(build.sourcesdirectory)'
