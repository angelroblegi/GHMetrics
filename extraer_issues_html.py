2026-12-29T21:52:01.1055536Z ##[section]Starting: dotnet test
2026-12-29T21:52:01.1072224Z ==============================================================================
2026-12-29T21:52:01.1072377Z Task         : .NET Core
2026-12-29T21:52:01.1072466Z Description  : Build, test, package, or publish a dotnet application, or run a custom dotnet command
2026-12-29T21:52:01.1072591Z Version      : 2.281.1
2026-12-29T21:52:01.1072689Z Author       : Microsoft Corporation
2026-12-29T21:52:01.1072771Z Help         : https://docs.microsoft.com/azure/devops/pipelines/tasks/build/dotnet-core-cli
2026-12-29T21:52:01.1072891Z ==============================================================================
2026-12-29T21:52:02.2702096Z [command]C:\WINDOWS\system32\chcp.com 65001
2026-12-29T21:52:02.3493727Z Active code page: 65001
2026-12-29T21:52:02.3624333Z Info: .NET Core SDK/runtime 2.2 and 3.0 are now End of Life(EOL) and have been removed from all hosted agents. If you're using these SDK/runtimes on hosted agents, kindly upgrade to newer versions which are not EOL, or else use UseDotNet task to install the required version.
2026-12-29T21:52:02.6399234Z [command]"C:\Program Files\dotnet\dotnet.exe" test C:\AG\dev\d_8\_work\85\s\AEL.Anubis.API.slnx --configuration Release --no-build --logger trx --results-directory C:\AG\dev\d_8\_work\85\s/TestResults "--collect:XPlat Code Coverage" -- DataCollectionRunSettings.DataCollectors.DataCollector.Configuration.Format=cobertura,opencover
2026-12-29T21:52:04.9056704Z Test run for C:\AG\dev\d_8\_work\85\s\test\AEL.Anubis.API.UnitTests\bin\Release\net10.0\AEL.Anubis.API.UnitTests.dll (.NETCoreApp,Version=v10.0)
2026-12-29T21:52:05.3778352Z A total of 1 test files matched the specified pattern.
2026-12-29T21:52:09.2893274Z [xUnit.net 00:00:01.01]     AEL.Anubis.API.UnitTests.API.Auditoria.AuditoriaDeliveryTests.FullQueue_DropsAdditionalEventWithoutFailingBusinessOperation [FAIL]
2026-12-29T21:52:09.3574742Z   Failed AEL.Anubis.API.UnitTests.API.Auditoria.AuditoriaDeliveryTests.FullQueue_DropsAdditionalEventWithoutFailingBusinessOperation [299 ms]
2026-12-29T21:52:09.3576402Z   Error Message:
2026-12-29T21:52:09.3577345Z    Assert.Same() Failure: Values are not the same instance
2026-12-29T21:52:09.3578886Z Expected: EventoAuditoriaNegocio { Actividad = "", Actor = Actor { Canal = "", Id = "", Ip = "", Rol = "", Tipo = "", ··· }, Contexto = Contexto { Actividad = "", Mensaje = "", Proceso = "", Resultado = "", Severidad = "" }, Correlacion = Correlacion { Operacion = "", ParentTraceId = "", SpanId = "", TraceId = "d4da3659-ea90-4e9d-bad3-978f448851ba" }, FechaHora = 2026-12-29T21:52:09.1491109Z, ··· }
2026-12-29T21:52:09.3580286Z Actual:   EventoAuditoriaNegocio { Actividad = "", Actor = Actor { Canal = "", Id = "", Ip = "", Rol = "", Tipo = "", ··· }, Contexto = Contexto { Actividad = "", Mensaje = "", Proceso = "", Resultado = "", Severidad = "" }, Correlacion = Correlacion { Operacion = "", ParentTraceId = "", SpanId = "", TraceId = "d4da3659-ea90-4e9d-bad3-978f448851ba" }, FechaHora = 2026-12-29T21:52:09.1491109Z, ··· }
2026-12-29T21:52:09.3580771Z   Stack Trace:
2026-12-29T21:52:09.3581116Z      at AEL.Anubis.API.UnitTests.API.Auditoria.AuditoriaDeliveryTests.FullQueue_DropsAdditionalEventWithoutFailingBusinessOperation() in C:\AG\dev\d_8\_work\85\s\test\AEL.Anubis.API.UnitTests\API\Auditoria\AuditoriaDeliveryTests.cs:line 56
2026-12-29T21:52:09.3582166Z --- End of stack trace from previous location ---
2026-12-29T21:52:12.4814989Z Results File: C:\AG\dev\d_8\_work\85\s\TestResults\adminbuildtfs_HIROSHIMA02S_2026-12-29_16_52_09_net10.0.trx
2026-12-29T21:52:12.4816998Z 
2026-12-29T21:52:12.4891169Z Failed!  - Failed:     1, Passed:   317, Skipped:     0, Total:   318, Duration: 2 s - AEL.Anubis.API.UnitTests.dll (net10.0)
2026-12-29T21:52:13.1018186Z 
2026-12-29T21:52:13.1036209Z Attachments:
2026-12-29T21:52:13.1037162Z   C:\AG\dev\d_8\_work\85\s\TestResults\1e94e0d2-cc3a-4b3a-8e00-e6a50260df64\coverage.cobertura.xml
2026-12-29T21:52:13.1037992Z   C:\AG\dev\d_8\_work\85\s\TestResults\1e94e0d2-cc3a-4b3a-8e00-e6a50260df64\coverage.opencover.xml
2026-12-29T21:52:13.2654856Z 
2026-12-29T21:52:13.2995529Z ##[error]Error: The process 'C:\Program Files\dotnet\dotnet.exe' failed with exit code 1
2026-12-29T21:52:13.3000828Z ##[warning].NET 5 has some compatibility issues with older Nuget versions(<=5.7), so if you are using an older Nuget version(and not dotnet cli) to restore, then the dotnet cli commands (e.g. dotnet build) which rely on such restored packages might fail. To mitigate such error, you can either: (1) - Use dotnet cli to restore, (2) - Use Nuget version 5.8 to restore, (3) - Use global.json using an older sdk version(<=3) to build
2026-12-29T21:52:13.3004659Z Info: Azure Pipelines hosted agents have been updated and now contain .Net 5.x SDK/Runtime along with the older .Net Core version which are currently lts. Unless you have locked down a SDK version for your project(s), 5.x SDK might be picked up which might have breaking behavior as compared to previous versions. You can learn more about the breaking changes here: https://docs.microsoft.com/en-us/dotnet/core/tools/ and https://docs.microsoft.com/en-us/dotnet/core/compatibility/ . To learn about more such changes and troubleshoot, refer here: https://docs.microsoft.com/en-us/azure/devops/pipelines/tasks/build/dotnet-core-cli?view=azure-devops#troubleshooting
2026-12-29T21:52:13.3008810Z ##[error]Dotnet command failed with non-zero exit code on the following projects : [ 'C:\\AG\\dev\\d_8\\_work\\85\\s\\AEL.Anubis.API.slnx' ]
2026-12-29T21:52:13.3314182Z ##[section]Finishing: dotnet test
