2026-12-17T19:12:54.4618974Z ##[section]Starting: Install Dependencies
2026-12-17T19:12:54.4635691Z ==============================================================================
2026-12-17T19:12:54.4635841Z Task         : Bash
2026-12-17T19:12:54.4635927Z Description  : Run a Bash script on macOS, Linux, or Windows
2026-12-17T19:12:54.4636031Z Version      : 3.285.0
2026-12-17T19:12:54.4636107Z Author       : Microsoft Corporation
2026-12-17T19:12:54.4636196Z Help         : https://docs.microsoft.com/azure/devops/pipelines/tasks/utility/bash
2026-12-17T19:12:54.4636300Z ==============================================================================
2026-12-17T19:12:54.9249849Z Generating script.
2026-12-17T19:12:54.9708138Z Script contents:
2026-12-17T19:12:54.9708648Z npm install
2026-12-17T19:12:54.9746368Z [command]"C:\Program Files\Git\bin\bash.exe" -c pwd
2026-12-17T19:12:55.1977396Z /c/AG/dev/d_9/_work/_temp
2026-12-17T19:12:55.2119345Z 
2026-12-17T19:12:55.2164090Z [command]"C:\Program Files\Git\bin\bash.exe" -c pwd
2026-12-17T19:12:55.4797092Z /c/AG/dev/d_9/_work
2026-12-17T19:12:55.5000377Z 
2026-12-17T19:12:55.5025784Z ========================== Starting Command Output ===========================
2026-12-17T19:12:55.5055487Z [command]"C:\Program Files\Git\bin\bash.exe" /c/AG/dev/d_9/_work/_temp/754b342d-7441-4d3b-892d-ae72af0da267.sh
2026-12-17T19:13:09.3672075Z npm error code E403
2026-12-17T19:13:09.3674134Z npm error 403 403 Forbidden - GET https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/Pandora/npm/registry/@pandora%2fpandoraui - User '***' lacks permission to complete this action. You need to have 'ReadPackages'.
2026-12-17T19:13:09.3676442Z npm error 403 In most cases, you or one of your dependencies are requesting a package version that is forbidden by your security policy, or on a server you do not have access to.
2026-12-17T19:13:09.3695940Z npm error A complete log of this run can be found in: C:\Users\adminbuildtfs\AppData\Local\npm-cache\_logs\2026-12-17T19_12_58_103Z-debug-0.log
2026-12-17T19:13:09.5203258Z 
2026-12-17T19:13:09.5278550Z ##[error]Bash exited with code '1'.
2026-12-17T19:13:09.5529041Z ##[section]Finishing: Install Dependencies
