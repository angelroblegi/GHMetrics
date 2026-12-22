2026-12-22T13:34:23.7032017Z ##[section]Starting: Update Nuget release
2026-12-22T13:34:23.7053115Z ==============================================================================
2026-12-22T13:34:23.7053318Z Task         : Command Line
2026-12-22T13:34:23.7053400Z Description  : Run a command line with arguments
2026-12-22T13:34:23.7053518Z Version      : 1.1.3
2026-12-22T13:34:23.7053594Z Author       : Microsoft Corporation
2026-12-22T13:34:23.7053710Z Help         : [More Information](https://go.microsoft.com/fwlink/?LinkID=613735)
2026-12-22T13:34:23.7053823Z ==============================================================================
2026-12-22T13:34:23.7334848Z ##[command]/c ""C:\Program Files (x86)\NuGet\Nuget.exe" update mafawcf01.sln -NonInteractive -ConfigFile C:\AG\dev\d_9\_work\96\s\Nuget\nuget.config"
2026-12-22T13:34:24.7857482Z MSBuild auto-detection: using ms*** version '16.11.6.22506' from 'C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\MSBuild\Current\Bin'.
2026-12-22T13:34:24.8029239Z Scanning for projects...
2026-12-22T13:34:26.5655136Z WARNING: Unable to locate project file for 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\.nuget\packages.config'.
2026-12-22T13:34:26.5655655Z Found 1 project with a packages.config file. (MafaWCF01)
2026-12-22T13:34:26.8098866Z Feeds used:
2026-12-22T13:34:26.8099817Z   https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/RELEASE-MAIN_PROD/nuget/v3/index.json
2026-12-22T13:34:26.8100586Z   https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/NugetExternos/nuget/v3/index.json
2026-12-22T13:34:26.8101576Z   https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/Utilidades/nuget/v3/index.json
2026-12-22T13:34:26.8102500Z   https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/Aportes/nuget/v3/index.json
2026-12-22T13:34:26.8103153Z   https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/Parametros/nuget/v3/index.json
2026-12-22T13:34:26.8103804Z   https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/Personas/nuget/v3/index.json
2026-12-22T13:34:26.8104460Z   https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/BEPS/nuget/v3/index.json
2026-12-22T13:34:26.8105108Z   https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/CENIT/nuget/v3/index.json
2026-12-22T13:34:26.8105746Z   https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/Cesantias/nuget/v3/index.json
2026-12-22T13:34:26.8106411Z   https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/Voluntarias/nuget/v3/index.json
2026-12-22T13:34:26.8107061Z   https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/ChatBot/nuget/v3/index.json
2026-12-22T13:34:26.8107726Z   https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/Notificaciones/nuget/v3/index.json
2026-12-22T13:34:26.8108397Z   https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/Reporteslocales/nuget/v3/index.json
2026-12-22T13:34:26.8109855Z   https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/OtrosOperadores/nuget/v3/index.json
2026-12-22T13:34:26.8110514Z   https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/ADRES/nuget/v3/index.json
2026-12-22T13:34:26.8111164Z   https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/Comercial/nuget/v3/index.json
2026-12-22T13:34:26.8111856Z   https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/Fanaia-ADMINISTRADORA/nuget/v3/index.json
2026-12-22T13:34:26.8112549Z   https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/Pandora/nuget/v3/index.json
2026-12-22T13:34:26.8113215Z   https://pkgs.dev.azure.com/AEL-Transversales/_packaging/Auditoria/nuget/v3/index.json
2026-12-22T13:34:26.8113531Z 
2026-12-22T13:34:26.8572771Z 
2026-12-22T13:34:26.8573466Z 
2026-12-22T13:34:26.8590638Z Attempting to gather dependency information for multiple packages with respect to project 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\MafaWCF01.csproj', targeting '.NETFramework,Version=v4.8'
2026-12-22T13:34:27.7975900Z MSBuild auto-detection: using ms*** version '16.11.6.22506' from 'C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\MSBuild\Current\Bin'.
2026-12-22T13:34:58.2678026Z Gathering dependency information took 31,37 sec
2026-12-22T13:34:58.4040243Z Attempting to resolve dependencies for multiple packages.
2026-12-22T13:34:58.5380627Z WARNING: One or more unresolved package dependency constraints detected in the existing packages.config file. All dependency constraints must be resolved to add or update packages. If these packages are being updated this message may be ignored, if not the following error(s) may be blocking the current package operation: 'mafas25 2022.824.174608 constraint: PDFsharp (= 1.32.3057)', 'MafaS46 2022.913.95609 constraint: AEL.Comercial (>= 2022.309.134502)', 'MafaS46 2022.913.95609 constraint: Microsoft.CSharp (>= 4.7.0)', 'mafaws07 2021.1005.122200 constraint: Microsoft.CSharp (>= 4.7.0)', 'System.Net.Http 4.3.3 constraint: System.Security.Cryptography.X509Certificates (>= 4.3.0)'
2026-12-22T13:34:58.7899548Z Resolving dependency information took 0 ms
2026-12-22T13:34:58.8769413Z Resolving actions install multiple packages
2026-12-22T13:34:59.0743054Z Retrieving package 'AEL.Comercial 2023.1130.143828' from 'Comercial'.
2026-12-22T13:34:59.0744814Z Retrieving package 'AEL.PasarelaPagos45.Entidades 2026.1103.103018' from 'Transversales-Auditoria'.
2026-12-22T13:34:59.0745644Z Retrieving package 'AEL.Utilidades.Comunicaciones 2025.911.145610' from 'Utilidades'.
2026-12-22T13:34:59.0746359Z Retrieving package 'Cesantias.Aplicacion 2025.1212.121306' from 'Cesantias'.
2026-12-22T13:34:59.0746732Z Retrieving package 'Cesantias.Entidades 2024.827.101042' from 'Cesantias'.
2026-12-22T13:34:59.0747097Z Retrieving package 'Cesantias.Validador 2024.1230.160158' from 'Cesantias'.
2026-12-22T13:34:59.0747462Z Retrieving package 'MafaMM25 2026.701.105055' from 'Nuget_Prod'.
2026-12-22T13:34:59.0748139Z Retrieving package 'MafaS12 2026.1214.93607' from 'Nuget_Prod'.
2026-12-22T13:34:59.0748486Z Retrieving package 'MafaS13 2023.831.111821' from 'Nuget_Prod'.
2026-12-22T13:34:59.0748828Z Retrieving package 'MafaS14 2023.831.114024' from 'Nuget_Prod'.
2026-12-22T13:34:59.0749161Z Retrieving package 'MafaS22 2026.611.115946' from 'Nuget_Prod'.
2026-12-22T13:34:59.0749524Z Retrieving package 'MafaS23 2026.819.84811' from 'Nuget_Prod'.
2026-12-22T13:34:59.0749866Z Retrieving package 'mafas24 2026.1214.95040' from 'Nuget_Prod'.
2026-12-22T13:34:59.0750205Z Retrieving package 'mafas25 2026.1216.111335' from 'Nuget_Prod'.
2026-12-22T13:34:59.0750617Z Retrieving package 'mafas26 2023.906.192813' from 'Nuget_Prod'.
2026-12-22T13:34:59.0750949Z Retrieving package 'MafaS29 2024.830.180425' from 'Nuget_Prod'.
2026-12-22T13:34:59.0751287Z Retrieving package 'MafaS37 2023.823.141225' from 'Nuget_Prod'.
2026-12-22T13:34:59.0751640Z Retrieving package 'mafaS43 2025.11.111111' from 'Nuget_Prod'.
2026-12-22T13:34:59.0752360Z Retrieving package 'MafaS44 2025.826.221750' from 'Nuget_Prod'.
2026-12-22T13:34:59.0752697Z Retrieving package 'MafaS46 2025.731.44727' from 'Nuget_Prod'.
2026-12-22T13:34:59.0753042Z Retrieving package 'MafaS48 2026.1218.121228' from 'Nuget_Prod'.
2026-12-22T13:34:59.0753371Z Retrieving package 'MafaS50 2023.906.143453' from 'Nuget_Prod'.
2026-12-22T13:34:59.0753712Z Retrieving package 'MafaS54 2023.906.144046' from 'Nuget_Prod'.
2026-12-22T13:34:59.0754052Z Retrieving package 'mafaS60 2025.1113.101701' from 'Nuget_Prod'.
2026-12-22T13:34:59.0754378Z Retrieving package 'MafaS63 2024.409.93843' from 'Nuget_Prod'.
2026-12-22T13:34:59.0754720Z Retrieving package 'MafaU01 2023.831.121053' from 'Nuget_Prod'.
2026-12-22T13:34:59.0755055Z Retrieving package 'mafaws07 2023.906.150115' from 'Nuget_Prod'.
2026-12-22T13:34:59.0755619Z Retrieving package 'Mareigua.Fanaia.Archivos.Aplicacion 2023.831.122604' from 'Nuget_Prod'.
2026-12-22T13:34:59.0756039Z Retrieving package 'Mareigua.Fanaia.Archivos.Entidades 2023.831.123537' from 'Nuget_Prod'.
2026-12-22T13:34:59.0756444Z Retrieving package 'Mareigua.Fanaia.NotificacionesPILA 2024.716.154154' from 'Notificaciones'.
2026-12-22T13:34:59.0756847Z Retrieving package 'Mareigua.Fanaia.Utilidades.Aplicacion 2024.307.150317' from 'Utilidades'.
2026-12-22T13:34:59.0757258Z Retrieving package 'Mareigua.Fanaia.Utilidades.Comunicaciones 2026.1201.123409' from 'Utilidades'.
2026-12-22T13:34:59.0758864Z Retrieving package 'Mareigua.Fanaia.Utilidades.Entidades 2024.212.121559' from 'Utilidades'.
2026-12-22T13:34:59.0759293Z Retrieving package 'Mareigua.Fanaia.ValidadorPlanillaN 2025.526.191633' from 'Nuget_Prod'.
2026-12-22T13:34:59.0759692Z Retrieving package 'Mareigua.Utilidades.LecturaArchivos 2023.906.183214' from 'Nuget_Prod'.
2026-12-22T13:34:59.0760078Z Retrieving package 'Mareigua.Utilidades.SerializadorXML 2023.906.171851' from 'Nuget_Prod'.
2026-12-22T13:34:59.0760461Z Retrieving package 'Mase05s01 2024.1031.123842' from 'Nuget_Prod'.
2026-12-22T13:34:59.0760818Z Retrieving package 'Mase05s02 2023.1207.94736' from 'Nuget_Prod'.
2026-12-22T13:34:59.0761173Z Retrieving package 'Mase05s03 2023.906.165246' from 'Nuget_Prod'.
2026-12-22T13:34:59.0761648Z Retrieving package 'Microsoft.CSharp 4.7.0' from 'nuget.org'.
2026-12-22T13:34:59.0762008Z Retrieving package 'ProcesadorArchivos.Aplicacion 2023.906.170635' from 'Nuget_Prod'.
2026-12-22T13:34:59.0762404Z Retrieving package 'ProcesadorArchivos.Entidades 2023.906.171841' from 'Nuget_Prod'.
2026-12-22T13:34:59.0762773Z Retrieving package 'ServiciosExternos 2026.1216.105130' from 'Nuget_Prod'.
2026-12-22T13:34:59.0763115Z Retrieving package 'System.IO 4.3.0' from 'nuget.org'.
2026-12-22T13:34:59.0763461Z Retrieving package 'System.Runtime 4.3.0' from 'nuget.org'.
2026-12-22T13:34:59.0763810Z Retrieving package 'System.Security.Cryptography.Algorithms 4.3.1' from 'nuget.org'.
2026-12-22T13:34:59.0764189Z Retrieving package 'System.Security.Cryptography.Encoding 4.3.0' from 'nuget.org'.
2026-12-22T13:34:59.0764561Z Retrieving package 'System.Security.Cryptography.Primitives 4.3.0' from 'nuget.org'.
2026-12-22T13:34:59.0764945Z Retrieving package 'System.Security.Cryptography.X509Certificates 4.3.2' from 'nuget.org'.
2026-12-22T13:34:59.0765339Z Retrieving package 'Voluntarias.Aplicacion 2026.1014.183146' from 'Voluntarias'.
2026-12-22T13:34:59.1278296Z Removed package 'ServiciosExternos 2021.223.222035' from 'packages.config'
2026-12-22T13:34:59.1711709Z Successfully uninstalled 'ServiciosExternos 2021.223.222035' from MafaWCF01
2026-12-22T13:34:59.1860954Z Removed package 'Mase05s01 2022.428.114301' from 'packages.config'
2026-12-22T13:34:59.2509013Z Successfully uninstalled 'Mase05s01 2022.428.114301' from MafaWCF01
2026-12-22T13:34:59.2627814Z Removed package 'Mareigua.Fanaia.ValidadorPlanillaN 2022.307.175405' from 'packages.config'
2026-12-22T13:34:59.2640946Z Successfully uninstalled 'Mareigua.Fanaia.ValidadorPlanillaN 2022.307.175405' from MafaWCF01
2026-12-22T13:34:59.2748038Z Removed package 'mafaws07 2021.1005.122200' from 'packages.config'
2026-12-22T13:34:59.2766155Z Successfully uninstalled 'mafaws07 2021.1005.122200' from MafaWCF01
2026-12-22T13:34:59.2869884Z Removed package 'mafaS60 2022.307.174809' from 'packages.config'
2026-12-22T13:34:59.2882914Z Successfully uninstalled 'mafaS60 2022.307.174809' from MafaWCF01
2026-12-22T13:34:59.2987186Z Removed package 'MafaS50 2020.604.93355' from 'packages.config'
2026-12-22T13:34:59.2997189Z Successfully uninstalled 'MafaS50 2020.604.93355' from MafaWCF01
2026-12-22T13:34:59.3123021Z Removed package 'MafaS46 2022.913.95609' from 'packages.config'
2026-12-22T13:34:59.3133438Z Successfully uninstalled 'MafaS46 2022.913.95609' from MafaWCF01
2026-12-22T13:34:59.3242872Z Removed package 'MafaS44 2021.617.130739' from 'packages.config'
2026-12-22T13:34:59.3254326Z Successfully uninstalled 'MafaS44 2021.617.130739' from MafaWCF01
2026-12-22T13:34:59.3348824Z Removed package 'MafaS29 2020.603.92246' from 'packages.config'
2026-12-22T13:34:59.3357947Z Successfully uninstalled 'MafaS29 2020.603.92246' from MafaWCF01
2026-12-22T13:34:59.3488033Z Removed package 'mafas25 2022.824.174608' from 'packages.config'
2026-12-22T13:34:59.3496359Z Successfully uninstalled 'mafas25 2022.824.174608' from MafaWCF01
2026-12-22T13:34:59.3633589Z Removed package 'MafaS22 2022.826.144241' from 'packages.config'
2026-12-22T13:34:59.3642250Z Successfully uninstalled 'MafaS22 2022.826.144241' from MafaWCF01
2026-12-22T13:34:59.3745834Z Removed package 'MafaS13 2017.915.151451' from 'packages.config'
2026-12-22T13:34:59.3755663Z Successfully uninstalled 'MafaS13 2017.915.151451' from MafaWCF01
2026-12-22T13:34:59.3893956Z Removed package 'MafaMM25 2022.913.112608' from 'packages.config'
2026-12-22T13:34:59.3904283Z Successfully uninstalled 'MafaMM25 2022.913.112608' from MafaWCF01
2026-12-22T13:34:59.4030056Z Removed package 'Cesantias.Validador 2022.304.101651' from 'packages.config'
2026-12-22T13:34:59.4044169Z Successfully uninstalled 'Cesantias.Validador 2022.304.101651' from MafaWCF01
2026-12-22T13:34:59.4169212Z Removed package 'Cesantias.Aplicacion 2021.218.101454' from 'packages.config'
2026-12-22T13:34:59.4177946Z Successfully uninstalled 'Cesantias.Aplicacion 2021.218.101454' from MafaWCF01
2026-12-22T13:34:59.4343972Z Removed package 'Voluntarias.Aplicacion 2021.107.192749' from 'packages.config'
2026-12-22T13:34:59.4369056Z Successfully uninstalled 'Voluntarias.Aplicacion 2021.107.192749' from MafaWCF01
2026-12-22T13:34:59.4530212Z Removed package 'ProcesadorArchivos.Aplicacion 2021.223.223006' from 'packages.config'
2026-12-22T13:34:59.4542368Z Successfully uninstalled 'ProcesadorArchivos.Aplicacion 2021.223.223006' from MafaWCF01
2026-12-22T13:34:59.4686542Z Removed package 'ProcesadorArchivos.Entidades 2021.223.223001' from 'packages.config'
2026-12-22T13:34:59.4700518Z Successfully uninstalled 'ProcesadorArchivos.Entidades 2021.223.223001' from MafaWCF01
2026-12-22T13:34:59.4833478Z Removed package 'Mareigua.Fanaia.Utilidades.Comunicaciones 2022.711.91639' from 'packages.config'
2026-12-22T13:34:59.4838826Z Successfully uninstalled 'Mareigua.Fanaia.Utilidades.Comunicaciones 2022.711.91639' from MafaWCF01
2026-12-22T13:34:59.4955885Z Removed package 'AEL.Utilidades.Comunicaciones 2022.1028.95142' from 'packages.config'
2026-12-22T13:34:59.4969053Z Successfully uninstalled 'AEL.Utilidades.Comunicaciones 2022.1028.95142' from MafaWCF01
2026-12-22T13:34:59.5084660Z Removed package 'Mase05s03 2021.521.103945' from 'packages.config'
2026-12-22T13:34:59.5095308Z Successfully uninstalled 'Mase05s03 2021.521.103945' from MafaWCF01
2026-12-22T13:34:59.5195595Z Removed package 'Mase05s02 2021.521.103941' from 'packages.config'
2026-12-22T13:34:59.5205472Z Successfully uninstalled 'Mase05s02 2021.521.103941' from MafaWCF01
2026-12-22T13:34:59.5313753Z Removed package 'Mareigua.Utilidades.SerializadorXML 2021.223.222958' from 'packages.config'
2026-12-22T13:34:59.5323559Z Successfully uninstalled 'Mareigua.Utilidades.SerializadorXML 2021.223.222958' from MafaWCF01
2026-12-22T13:34:59.5429643Z Removed package 'Mareigua.Utilidades.LecturaArchivos 2021.602.173506' from 'packages.config'
2026-12-22T13:34:59.5442722Z Successfully uninstalled 'Mareigua.Utilidades.LecturaArchivos 2021.602.173506' from MafaWCF01
2026-12-22T13:34:59.5600491Z Removed package 'Mareigua.Fanaia.Utilidades.Aplicacion 2021.929.175437' from 'packages.config'
2026-12-22T13:34:59.5601051Z Successfully uninstalled 'Mareigua.Fanaia.Utilidades.Aplicacion 2021.929.175437' from MafaWCF01
2026-12-22T13:34:59.5722911Z Removed package 'Mareigua.Fanaia.Utilidades.Entidades 2021.929.175452' from 'packages.config'
2026-12-22T13:34:59.5738210Z Successfully uninstalled 'Mareigua.Fanaia.Utilidades.Entidades 2021.929.175452' from MafaWCF01
2026-12-22T13:34:59.5874387Z Removed package 'Mareigua.Fanaia.NotificacionesPILA 2021.301.201956' from 'packages.config'
2026-12-22T13:34:59.5901006Z Successfully uninstalled 'Mareigua.Fanaia.NotificacionesPILA 2021.301.201956' from MafaWCF01
2026-12-22T13:34:59.6000195Z Removed package 'mafaS43 2017.929.124156' from 'packages.config'
2026-12-22T13:34:59.6011718Z Successfully uninstalled 'mafaS43 2017.929.124156' from MafaWCF01
2026-12-22T13:34:59.6119884Z Removed package 'mafas24 2022.824.174140' from 'packages.config'
2026-12-22T13:34:59.6132449Z Successfully uninstalled 'mafas24 2022.824.174140' from MafaWCF01
2026-12-22T13:34:59.6274040Z Removed package 'MafaS14 2020.914.124045' from 'packages.config'
2026-12-22T13:34:59.6285707Z Successfully uninstalled 'MafaS14 2020.914.124045' from MafaWCF01
2026-12-22T13:34:59.6438473Z Removed package 'MafaS12 2022.805.84323' from 'packages.config'
2026-12-22T13:34:59.6449237Z Successfully uninstalled 'MafaS12 2022.805.84323' from MafaWCF01
2026-12-22T13:34:59.6613111Z Removed package 'MafaU01 2020.605.115231' from 'packages.config'
2026-12-22T13:34:59.6632906Z Successfully uninstalled 'MafaU01 2020.605.115231' from MafaWCF01
2026-12-22T13:34:59.6753407Z Removed package 'MafaS63 2020.605.112402' from 'packages.config'
2026-12-22T13:34:59.6761774Z Successfully uninstalled 'MafaS63 2020.605.112402' from MafaWCF01
2026-12-22T13:34:59.6878208Z Removed package 'MafaS54 2020.604.93530' from 'packages.config'
2026-12-22T13:34:59.6886455Z Successfully uninstalled 'MafaS54 2020.604.93530' from MafaWCF01
2026-12-22T13:34:59.6973127Z Removed package 'MafaS48 2022.913.112505' from 'packages.config'
2026-12-22T13:34:59.6983437Z Successfully uninstalled 'MafaS48 2022.913.112505' from MafaWCF01
2026-12-22T13:34:59.7111424Z Removed package 'MafaS37 2020.604.90833' from 'packages.config'
2026-12-22T13:34:59.7135477Z Successfully uninstalled 'MafaS37 2020.604.90833' from MafaWCF01
2026-12-22T13:34:59.7290977Z Removed package 'mafas26 2020.603.91113' from 'packages.config'
2026-12-22T13:34:59.7300480Z Successfully uninstalled 'mafas26 2020.603.91113' from MafaWCF01
2026-12-22T13:34:59.7465274Z Removed package 'MafaS23 2022.916.155138' from 'packages.config'
2026-12-22T13:34:59.7477211Z Successfully uninstalled 'MafaS23 2022.916.155138' from MafaWCF01
2026-12-22T13:34:59.7587069Z Removed package 'Cesantias.Entidades 2021.218.93858' from 'packages.config'
2026-12-22T13:34:59.7596806Z Successfully uninstalled 'Cesantias.Entidades 2021.218.93858' from MafaWCF01
2026-12-22T13:34:59.8379676Z Adding package 'AEL.PasarelaPagos45.Entidades.2026.1103.103018' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:34:59.9385164Z Added package 'AEL.PasarelaPagos45.Entidades.2026.1103.103018' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:00.0409066Z Added package 'AEL.PasarelaPagos45.Entidades.2026.1103.103018' to 'packages.config'
2026-12-22T13:35:00.0430696Z Successfully installed 'AEL.PasarelaPagos45.Entidades 2026.1103.103018' to MafaWCF01
2026-12-22T13:35:00.0491994Z Adding package 'Cesantias.Entidades.2024.827.101042' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:00.0678048Z Added package 'Cesantias.Entidades.2024.827.101042' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:00.0836303Z Added package 'Cesantias.Entidades.2024.827.101042' to 'packages.config'
2026-12-22T13:35:00.0838138Z Successfully installed 'Cesantias.Entidades 2024.827.101042' to MafaWCF01
2026-12-22T13:35:00.0904531Z Adding package 'MafaS23.2026.819.84811' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:00.1137184Z Added package 'MafaS23.2026.819.84811' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:00.1262119Z Added package 'MafaS23.2026.819.84811' to 'packages.config'
2026-12-22T13:35:00.1262998Z Successfully installed 'MafaS23 2026.819.84811' to MafaWCF01
2026-12-22T13:35:00.1324028Z Adding package 'mafas26.2023.906.192813' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:00.1512410Z Added package 'mafas26.2023.906.192813' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:00.1644500Z Added package 'mafas26.2023.906.192813' to 'packages.config'
2026-12-22T13:35:00.1645513Z Successfully installed 'mafas26 2023.906.192813' to MafaWCF01
2026-12-22T13:35:00.1751181Z Adding package 'MafaS37.2023.823.141225' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:01.9603129Z Added package 'MafaS37.2023.823.141225' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.0514572Z Added package 'MafaS37.2023.823.141225' to 'packages.config'
2026-12-22T13:35:02.0515449Z Successfully installed 'MafaS37 2023.823.141225' to MafaWCF01
2026-12-22T13:35:02.0644283Z Adding package 'MafaS48.2026.1218.121228' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.1911591Z Added package 'MafaS48.2026.1218.121228' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.2119454Z Added package 'MafaS48.2026.1218.121228' to 'packages.config'
2026-12-22T13:35:02.2124080Z Successfully installed 'MafaS48 2026.1218.121228' to MafaWCF01
2026-12-22T13:35:02.2244751Z Adding package 'MafaS54.2023.906.144046' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.2509276Z Added package 'MafaS54.2023.906.144046' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.2711278Z Added package 'MafaS54.2023.906.144046' to 'packages.config'
2026-12-22T13:35:02.2712987Z Successfully installed 'MafaS54 2023.906.144046' to MafaWCF01
2026-12-22T13:35:02.2838115Z Adding package 'MafaS63.2024.409.93843' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.3181629Z Added package 'MafaS63.2024.409.93843' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.3388136Z Added package 'MafaS63.2024.409.93843' to 'packages.config'
2026-12-22T13:35:02.3389574Z Successfully installed 'MafaS63 2024.409.93843' to MafaWCF01
2026-12-22T13:35:02.3467834Z Adding package 'MafaU01.2023.831.121053' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.3770664Z Added package 'MafaU01.2023.831.121053' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.3952177Z Added package 'MafaU01.2023.831.121053' to 'packages.config'
2026-12-22T13:35:02.3954413Z Successfully installed 'MafaU01 2023.831.121053' to MafaWCF01
2026-12-22T13:35:02.4060538Z Adding package 'MafaS12.2026.1214.93607' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.4468419Z Added package 'MafaS12.2026.1214.93607' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.4683250Z Added package 'MafaS12.2026.1214.93607' to 'packages.config'
2026-12-22T13:35:02.4685814Z Successfully installed 'MafaS12 2026.1214.93607' to MafaWCF01
2026-12-22T13:35:02.4753293Z Adding package 'MafaS14.2023.831.114024' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.4988251Z Added package 'MafaS14.2023.831.114024' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.5104622Z Added package 'MafaS14.2023.831.114024' to 'packages.config'
2026-12-22T13:35:02.5105873Z Successfully installed 'MafaS14 2023.831.114024' to MafaWCF01
2026-12-22T13:35:02.5163650Z Adding package 'mafaS43.2025.11.111111' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.5375388Z Added package 'mafaS43.2025.11.111111' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.5486644Z Added package 'mafaS43.2025.11.111111' to 'packages.config'
2026-12-22T13:35:02.5491108Z Successfully installed 'mafaS43 2025.11.111111' to MafaWCF01
2026-12-22T13:35:02.5565758Z Adding package 'Mareigua.Fanaia.Archivos.Entidades.2023.831.123537' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.5890022Z Added package 'Mareigua.Fanaia.Archivos.Entidades.2023.831.123537' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.6130211Z Added package 'Mareigua.Fanaia.Archivos.Entidades.2023.831.123537' to 'packages.config'
2026-12-22T13:35:02.6133020Z Successfully installed 'Mareigua.Fanaia.Archivos.Entidades 2023.831.123537' to MafaWCF01
2026-12-22T13:35:02.6341497Z Adding package 'Mareigua.Fanaia.NotificacionesPILA.2024.716.154154' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.7053517Z Added package 'Mareigua.Fanaia.NotificacionesPILA.2024.716.154154' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.7166277Z Added package 'Mareigua.Fanaia.NotificacionesPILA.2024.716.154154' to 'packages.config'
2026-12-22T13:35:02.7166814Z Successfully installed 'Mareigua.Fanaia.NotificacionesPILA 2024.716.154154' to MafaWCF01
2026-12-22T13:35:02.7221503Z Adding package 'Mareigua.Fanaia.Utilidades.Entidades.2024.212.121559' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.7431083Z Added package 'Mareigua.Fanaia.Utilidades.Entidades.2024.212.121559' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.7595044Z Added package 'Mareigua.Fanaia.Utilidades.Entidades.2024.212.121559' to 'packages.config'
2026-12-22T13:35:02.7596858Z Successfully installed 'Mareigua.Fanaia.Utilidades.Entidades 2024.212.121559' to MafaWCF01
2026-12-22T13:35:02.7689610Z Adding package 'Mareigua.Fanaia.Utilidades.Aplicacion.2024.307.150317' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.7985816Z Added package 'Mareigua.Fanaia.Utilidades.Aplicacion.2024.307.150317' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.8207571Z Added package 'Mareigua.Fanaia.Utilidades.Aplicacion.2024.307.150317' to 'packages.config'
2026-12-22T13:35:02.8208155Z Successfully installed 'Mareigua.Fanaia.Utilidades.Aplicacion 2024.307.150317' to MafaWCF01
2026-12-22T13:35:02.8314690Z Adding package 'Mareigua.Fanaia.Archivos.Aplicacion.2023.831.122604' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.8580241Z Added package 'Mareigua.Fanaia.Archivos.Aplicacion.2023.831.122604' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.8728240Z Added package 'Mareigua.Fanaia.Archivos.Aplicacion.2023.831.122604' to 'packages.config'
2026-12-22T13:35:02.8730688Z Successfully installed 'Mareigua.Fanaia.Archivos.Aplicacion 2023.831.122604' to MafaWCF01
2026-12-22T13:35:02.8837455Z Adding package 'mafas24.2026.1214.95040' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.9557487Z Added package 'mafas24.2026.1214.95040' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:02.9770285Z Added package 'mafas24.2026.1214.95040' to 'packages.config'
2026-12-22T13:35:02.9771401Z Successfully installed 'mafas24 2026.1214.95040' to MafaWCF01
2026-12-22T13:35:02.9842267Z Adding package 'Mareigua.Utilidades.LecturaArchivos.2023.906.183214' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:03.0086572Z Added package 'Mareigua.Utilidades.LecturaArchivos.2023.906.183214' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:03.0287202Z Added package 'Mareigua.Utilidades.LecturaArchivos.2023.906.183214' to 'packages.config'
2026-12-22T13:35:03.0289601Z Successfully installed 'Mareigua.Utilidades.LecturaArchivos 2023.906.183214' to MafaWCF01
2026-12-22T13:35:03.0382695Z Adding package 'Mareigua.Utilidades.SerializadorXML.2023.906.171851' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:03.0625930Z Added package 'Mareigua.Utilidades.SerializadorXML.2023.906.171851' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:03.0805900Z Added package 'Mareigua.Utilidades.SerializadorXML.2023.906.171851' to 'packages.config'
2026-12-22T13:35:03.0808189Z Successfully installed 'Mareigua.Utilidades.SerializadorXML 2023.906.171851' to MafaWCF01
2026-12-22T13:35:03.0929830Z Adding package 'Mase05s02.2023.1207.94736' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:03.1220751Z Added package 'Mase05s02.2023.1207.94736' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:03.1431490Z Added package 'Mase05s02.2023.1207.94736' to 'packages.config'
2026-12-22T13:35:03.1433384Z Successfully installed 'Mase05s02 2023.1207.94736' to MafaWCF01
2026-12-22T13:35:03.1545379Z Adding package 'Mase05s03.2023.906.165246' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:03.1784668Z Added package 'Mase05s03.2023.906.165246' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:03.1994169Z Added package 'Mase05s03.2023.906.165246' to 'packages.config'
2026-12-22T13:35:03.2001736Z Successfully installed 'Mase05s03 2023.906.165246' to MafaWCF01
2026-12-22T13:35:03.2347539Z Adding package 'Microsoft.CSharp.4.7.0' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:03.8844281Z Added package 'Microsoft.CSharp.4.7.0' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:03.9082466Z Added package 'Microsoft.CSharp.4.7.0' to 'packages.config'
2026-12-22T13:35:03.9084235Z Successfully installed 'Microsoft.CSharp 4.7.0' to MafaWCF01
2026-12-22T13:35:03.9191065Z Adding package 'AEL.Utilidades.Comunicaciones.2025.911.145610' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:03.9636773Z Added package 'AEL.Utilidades.Comunicaciones.2025.911.145610' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:03.9853237Z Added package 'AEL.Utilidades.Comunicaciones.2025.911.145610' to 'packages.config'
2026-12-22T13:35:03.9854404Z Successfully installed 'AEL.Utilidades.Comunicaciones 2025.911.145610' to MafaWCF01
2026-12-22T13:35:03.9997628Z Adding package 'Mareigua.Fanaia.Utilidades.Comunicaciones.2026.1201.123409' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:04.0286502Z Added package 'Mareigua.Fanaia.Utilidades.Comunicaciones.2026.1201.123409' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:04.0474736Z Added package 'Mareigua.Fanaia.Utilidades.Comunicaciones.2026.1201.123409' to 'packages.config'
2026-12-22T13:35:04.0475579Z Successfully installed 'Mareigua.Fanaia.Utilidades.Comunicaciones 2026.1201.123409' to MafaWCF01
2026-12-22T13:35:04.0541509Z Adding package 'ProcesadorArchivos.Entidades.2023.906.171841' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:04.0766684Z Added package 'ProcesadorArchivos.Entidades.2023.906.171841' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:04.0913272Z Added package 'ProcesadorArchivos.Entidades.2023.906.171841' to 'packages.config'
2026-12-22T13:35:04.0913886Z Successfully installed 'ProcesadorArchivos.Entidades 2023.906.171841' to MafaWCF01
2026-12-22T13:35:04.1008742Z Adding package 'ProcesadorArchivos.Aplicacion.2023.906.170635' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:04.1243060Z Added package 'ProcesadorArchivos.Aplicacion.2023.906.170635' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:04.1436455Z Added package 'ProcesadorArchivos.Aplicacion.2023.906.170635' to 'packages.config'
2026-12-22T13:35:04.1439283Z Successfully installed 'ProcesadorArchivos.Aplicacion 2023.906.170635' to MafaWCF01
2026-12-22T13:35:04.1670356Z Adding package 'System.IO.4.3.0' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:04.7935138Z Added package 'System.IO.4.3.0' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:04.8209734Z Added package 'System.IO.4.3.0' to 'packages.config'
2026-12-22T13:35:04.8210932Z Successfully installed 'System.IO 4.3.0' to MafaWCF01
2026-12-22T13:35:04.8440412Z Adding package 'System.Runtime.4.3.0' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:05.6064029Z Added package 'System.Runtime.4.3.0' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:05.7615618Z Added package 'System.Runtime.4.3.0' to 'packages.config'
2026-12-22T13:35:05.7616599Z Successfully installed 'System.Runtime 4.3.0' to MafaWCF01
2026-12-22T13:35:05.7923223Z Adding package 'System.Security.Cryptography.Encoding.4.3.0' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:06.0110710Z Added package 'System.Security.Cryptography.Encoding.4.3.0' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:06.0269520Z Added package 'System.Security.Cryptography.Encoding.4.3.0' to 'packages.config'
2026-12-22T13:35:06.0270283Z Successfully installed 'System.Security.Cryptography.Encoding 4.3.0' to MafaWCF01
2026-12-22T13:35:06.0394744Z Adding package 'System.Security.Cryptography.Primitives.4.3.0' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:06.1369234Z Added package 'System.Security.Cryptography.Primitives.4.3.0' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:06.1464683Z Added package 'System.Security.Cryptography.Primitives.4.3.0' to 'packages.config'
2026-12-22T13:35:06.1465183Z Successfully installed 'System.Security.Cryptography.Primitives 4.3.0' to MafaWCF01
2026-12-22T13:35:06.1604014Z Adding package 'System.Security.Cryptography.Algorithms.4.3.1' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:06.4048433Z Added package 'System.Security.Cryptography.Algorithms.4.3.1' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:06.4135143Z Added package 'System.Security.Cryptography.Algorithms.4.3.1' to 'packages.config'
2026-12-22T13:35:06.4136147Z Successfully installed 'System.Security.Cryptography.Algorithms 4.3.1' to MafaWCF01
2026-12-22T13:35:06.4287478Z Adding package 'System.Security.Cryptography.X509Certificates.4.3.2' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:06.6488101Z Added package 'System.Security.Cryptography.X509Certificates.4.3.2' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:06.6615409Z Added package 'System.Security.Cryptography.X509Certificates.4.3.2' to 'packages.config'
2026-12-22T13:35:06.6616204Z Successfully installed 'System.Security.Cryptography.X509Certificates 4.3.2' to MafaWCF01
2026-12-22T13:35:06.6684969Z Adding package 'ServiciosExternos.2026.1216.105130' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:06.6910497Z Added package 'ServiciosExternos.2026.1216.105130' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:06.7100698Z Added package 'ServiciosExternos.2026.1216.105130' to 'packages.config'
2026-12-22T13:35:06.7101444Z Successfully installed 'ServiciosExternos 2026.1216.105130' to MafaWCF01
2026-12-22T13:35:06.7178395Z Adding package 'Mase05s01.2024.1031.123842' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:06.7599589Z Added package 'Mase05s01.2024.1031.123842' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:06.7743547Z Added package 'Mase05s01.2024.1031.123842' to 'packages.config'
2026-12-22T13:35:06.7744044Z Successfully installed 'Mase05s01 2024.1031.123842' to MafaWCF01
2026-12-22T13:35:06.7818186Z Adding package 'mafas25.2026.1216.111335' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:06.8185531Z Added package 'mafas25.2026.1216.111335' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:06.8337517Z Added package 'mafas25.2026.1216.111335' to 'packages.config'
2026-12-22T13:35:06.8340630Z Successfully installed 'mafas25 2026.1216.111335' to MafaWCF01
2026-12-22T13:35:06.8432286Z Adding package 'AEL.Comercial.2023.1130.143828' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:06.8709715Z Added package 'AEL.Comercial.2023.1130.143828' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:06.8901106Z Added package 'AEL.Comercial.2023.1130.143828' to 'packages.config'
2026-12-22T13:35:06.8903141Z Successfully installed 'AEL.Comercial 2023.1130.143828' to MafaWCF01
2026-12-22T13:35:06.9010511Z Adding package 'Cesantias.Aplicacion.2025.1212.121306' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:06.9210902Z Added package 'Cesantias.Aplicacion.2025.1212.121306' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:06.9344189Z Added package 'Cesantias.Aplicacion.2025.1212.121306' to 'packages.config'
2026-12-22T13:35:06.9345402Z Successfully installed 'Cesantias.Aplicacion 2025.1212.121306' to MafaWCF01
2026-12-22T13:35:06.9417787Z Adding package 'Cesantias.Validador.2024.1230.160158' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:06.9674112Z Added package 'Cesantias.Validador.2024.1230.160158' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:06.9786074Z Added package 'Cesantias.Validador.2024.1230.160158' to 'packages.config'
2026-12-22T13:35:06.9786777Z Successfully installed 'Cesantias.Validador 2024.1230.160158' to MafaWCF01
2026-12-22T13:35:06.9867937Z Adding package 'MafaMM25.2026.701.105055' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:07.0629181Z Added package 'MafaMM25.2026.701.105055' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:07.0720522Z Added package 'MafaMM25.2026.701.105055' to 'packages.config'
2026-12-22T13:35:07.0721103Z Successfully installed 'MafaMM25 2026.701.105055' to MafaWCF01
2026-12-22T13:35:07.0770998Z Adding package 'MafaS13.2023.831.111821' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:07.0979116Z Added package 'MafaS13.2023.831.111821' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:07.1094304Z Added package 'MafaS13.2023.831.111821' to 'packages.config'
2026-12-22T13:35:07.1095172Z Successfully installed 'MafaS13 2023.831.111821' to MafaWCF01
2026-12-22T13:35:07.1150655Z Adding package 'MafaS22.2026.611.115946' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:07.1669504Z Added package 'MafaS22.2026.611.115946' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:07.1809069Z Added package 'MafaS22.2026.611.115946' to 'packages.config'
2026-12-22T13:35:07.1809754Z Successfully installed 'MafaS22 2026.611.115946' to MafaWCF01
2026-12-22T13:35:07.1882359Z Adding package 'MafaS29.2024.830.180425' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:07.2098160Z Added package 'MafaS29.2024.830.180425' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:07.2238975Z Added package 'MafaS29.2024.830.180425' to 'packages.config'
2026-12-22T13:35:07.2239556Z Successfully installed 'MafaS29 2024.830.180425' to MafaWCF01
2026-12-22T13:35:07.2301008Z Adding package 'MafaS50.2023.906.143453' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:07.2504367Z Added package 'MafaS50.2023.906.143453' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:07.2619427Z Added package 'MafaS50.2023.906.143453' to 'packages.config'
2026-12-22T13:35:07.2621141Z Successfully installed 'MafaS50 2023.906.143453' to MafaWCF01
2026-12-22T13:35:07.2696268Z Adding package 'mafaS60.2025.1113.101701' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:07.2891044Z Added package 'mafaS60.2025.1113.101701' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:07.3047124Z Added package 'mafaS60.2025.1113.101701' to 'packages.config'
2026-12-22T13:35:07.3051382Z Successfully installed 'mafaS60 2025.1113.101701' to MafaWCF01
2026-12-22T13:35:07.3111921Z Adding package 'Mareigua.Fanaia.ValidadorPlanillaN.2025.526.191633' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:07.3279134Z Added package 'Mareigua.Fanaia.ValidadorPlanillaN.2025.526.191633' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:07.3380326Z Added package 'Mareigua.Fanaia.ValidadorPlanillaN.2025.526.191633' to 'packages.config'
2026-12-22T13:35:07.3380910Z Successfully installed 'Mareigua.Fanaia.ValidadorPlanillaN 2025.526.191633' to MafaWCF01
2026-12-22T13:35:07.3451085Z Adding package 'MafaS44.2025.826.221750' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:07.3648404Z Added package 'MafaS44.2025.826.221750' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:07.3750481Z Added package 'MafaS44.2025.826.221750' to 'packages.config'
2026-12-22T13:35:07.3751037Z Successfully installed 'MafaS44 2025.826.221750' to MafaWCF01
2026-12-22T13:35:07.3869882Z Adding package 'Voluntarias.Aplicacion.2026.1014.183146' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:07.4314905Z Added package 'Voluntarias.Aplicacion.2026.1014.183146' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:07.4539942Z Added package 'Voluntarias.Aplicacion.2026.1014.183146' to 'packages.config'
2026-12-22T13:35:07.4540320Z Successfully installed 'Voluntarias.Aplicacion 2026.1014.183146' to MafaWCF01
2026-12-22T13:35:07.4609133Z Adding package 'mafaws07.2023.906.150115' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:07.4848175Z Added package 'mafaws07.2023.906.150115' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:07.5003673Z Added package 'mafaws07.2023.906.150115' to 'packages.config'
2026-12-22T13:35:07.5007241Z Successfully installed 'mafaws07 2023.906.150115' to MafaWCF01
2026-12-22T13:35:07.5083768Z Adding package 'MafaS46.2025.731.44727' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:07.5408129Z Added package 'MafaS46.2025.731.44727' to folder 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\packages'
2026-12-22T13:35:07.5585591Z Added package 'MafaS46.2025.731.44727' to 'packages.config'
2026-12-22T13:35:07.5586218Z Successfully installed 'MafaS46 2025.731.44727' to MafaWCF01
2026-12-22T13:35:07.5694757Z Executing nuget actions took 8,57 sec
2026-12-22T13:35:07.6692129Z ##[section]Finishing: Update Nuget release
