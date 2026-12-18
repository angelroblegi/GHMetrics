2026-12-18T16:19:08.4866266Z ##[section]Starting: Publicar cobertura
2026-12-18T16:19:08.4875487Z ==============================================================================
2026-12-18T16:19:08.4875616Z Task         : Publish code coverage results v2
2026-12-18T16:19:08.4875680Z Description  : Publish any of the code coverage results from a build
2026-12-18T16:19:08.4875774Z Version      : 2.283.0
2026-12-18T16:19:08.4875827Z Author       : Microsoft Corporation
2026-12-18T16:19:08.4875891Z Help         : https://docs.microsoft.com/azure/devops/pipelines/tasks/test/publish-code-coverage-results
2026-12-18T16:19:08.4875985Z ==============================================================================
2026-12-18T16:19:08.8275785Z Found 1 result(s) matching pattern: C:\AG\dev\d_1\_work\11\a/coverage/coverage.cobertura.xml
2026-12-18T16:19:08.8283203Z C:\AG\dev\d_1\_work\11\a\coverage\coverage.cobertura.xml
2026-12-18T16:19:08.8423637Z [command]C:\AG\dev\d_1\_work\_tasks\PublishCodeCoverageResults_2a7ebc54-c13e-490e-81a5-d7561ab7cd97\2.283.0\node_modules\coveragepublisher\CoveragePublisher\CoveragePublisher.Console.exe C:\AG\dev\d_1\_work\11\a\coverage\coverage.cobertura.xml --reportDirectory C:\AG\dev\d_1\_work\_temp\c950a04f-5c78-4143-ad4f-9dffbf942599 --trustedSourceDirectory C:\AG\dev\d_1\_work\11\s;C:\AG\dev\d_1\_work\11\s --enableTrustedSourcePathFiltering
2026-12-18T16:19:12.0856780Z ##_vso[task.debug]PERF : Parser.Parsing : took 0,3274 ms.
2026-12-18T16:19:12.0874393Z ##_vso[task.debug]Publishing file json coverage supported.
2026-12-18T16:19:12.0879291Z ##_vso[task.debug]Publishing native coverage files is supported.
2026-12-18T16:19:12.0911453Z Publishing file coverage data.
2026-12-18T16:19:12.0911837Z ##_vso[task.debug]PERF : AzurePipelinesPublisher.UploadNativeCoverageFiles : took 0,0552 ms.
2026-12-18T16:19:12.1409794Z ##_vso[task.debug]ReportGeneratorTool.ParseCoverageFiles: Parsing coverage files.
2026-12-18T16:19:12.1881127Z 2026-12-18T11:19:12: Loading report 'C:\AG\dev\d_1\_work\11\a\coverage\coverage.cobertura.xml' 1/1 in memory
2026-12-18T16:19:13.4028448Z 2026-12-18T11:19:13: Preprocessing report
2026-12-18T16:19:19.7956918Z 2026-12-18T11:19:19: Initiating parser for Cobertura
2026-12-18T16:19:19.8264986Z 2026-12-18T11:19:19: Current Assembly: DurableTask.Core
2026-12-18T16:19:19.8828403Z 2026-12-18T11:19:19: Current Assembly: Microsoft.Azure.Functions.Worker.Core
2026-12-18T16:19:19.8946691Z 2026-12-18T11:19:19: Current Assembly: Microsoft.Azure.Functions.Worker
2026-12-18T16:19:19.8956819Z 2026-12-18T11:19:19: Current Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions
2026-12-18T16:19:19.8957146Z 2026-12-18T11:19:19: Current Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask
2026-12-18T16:19:19.8984504Z 2026-12-18T11:19:19: Current Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore
2026-12-18T16:19:19.9006136Z 2026-12-18T11:19:19: Current Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http
2026-12-18T16:19:19.9010215Z 2026-12-18T11:19:19: Current Assembly: Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues
2026-12-18T16:19:19.9016887Z 2026-12-18T11:19:19: Current Assembly: Microsoft.Azure.Functions.Worker.Grpc
2026-12-18T16:19:19.9854817Z 2026-12-18T11:19:19: Current Assembly: Microsoft.Azure.Functions.Worker.OpenTelemetry
2026-12-18T16:19:19.9859084Z 2026-12-18T11:19:19: Current Assembly: Moq
2026-12-18T16:19:19.9939145Z 2026-12-18T11:19:19: Current Assembly: System.Reactive.Core
2026-12-18T16:19:19.9939554Z 2026-12-18T11:19:19: Current Assembly: System.Reactive
2026-12-18T16:19:20.0872158Z 2026-12-18T11:19:20: Current Assembly: System.Reactive.Interfaces
2026-12-18T16:19:20.0872989Z 2026-12-18T11:19:20: Current Assembly: System.Reactive.Linq
2026-12-18T16:19:20.0873287Z 2026-12-18T11:19:20: Current Assembly: System.Reactive.PlatformServices
2026-12-18T16:19:20.0873591Z 2026-12-18T11:19:20: Current Assembly: System.Reactive.Providers
2026-12-18T16:19:20.0873840Z 2026-12-18T11:19:20: Current Assembly: testhost
2026-12-18T16:19:20.0891083Z 2026-12-18T11:19:20: Finished parsing 'C:\AG\dev\d_1\_work\11\a\coverage\coverage.cobertura.xml' 1/1
2026-12-18T16:19:20.0891375Z 2026-12-18T11:19:20: Parsing of 1 files completed
2026-12-18T16:19:20.0891549Z 2026-12-18T11:19:20: Starting merging result 1
2026-12-18T16:19:20.0905735Z 2026-12-18T11:19:20: Finished merging result 1
2026-12-18T16:19:20.0925639Z ##_vso[task.debug]ReportGeneratorTool.CreateHTMLReportFromParserResult: Creating HTML report.
2026-12-18T16:19:20.0939326Z ##_vso[task.debug]ReportGeneratorTool.ParseCoverageFiles: Parsing coverage files.
2026-12-18T16:19:20.0943870Z 2026-12-18T11:19:20: Loading report 'C:\AG\dev\d_1\_work\11\a\coverage\coverage.cobertura.xml' 1/1 in memory
2026-12-18T16:19:20.5036950Z 2026-12-18T11:19:20: Preprocessing report
2026-12-18T16:19:28.1134968Z 2026-12-18T11:19:28: Initiating parser for Cobertura
2026-12-18T16:19:28.1298060Z 2026-12-18T11:19:28: Current Assembly: DurableTask.Core
2026-12-18T16:19:28.1466126Z 2026-12-18T11:19:28: Current Assembly: Microsoft.Azure.Functions.Worker.Core
2026-12-18T16:19:28.1905637Z 2026-12-18T11:19:28: Current Assembly: Microsoft.Azure.Functions.Worker
2026-12-18T16:19:28.1911884Z 2026-12-18T11:19:28: Current Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions
2026-12-18T16:19:28.1912252Z 2026-12-18T11:19:28: Current Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask
2026-12-18T16:19:28.1931669Z 2026-12-18T11:19:28: Current Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore
2026-12-18T16:19:28.1945016Z 2026-12-18T11:19:28: Current Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http
2026-12-18T16:19:28.1947710Z 2026-12-18T11:19:28: Current Assembly: Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues
2026-12-18T16:19:28.1951632Z 2026-12-18T11:19:28: Current Assembly: Microsoft.Azure.Functions.Worker.Grpc
2026-12-18T16:19:28.2618096Z 2026-12-18T11:19:28: Current Assembly: Microsoft.Azure.Functions.Worker.OpenTelemetry
2026-12-18T16:19:28.2622922Z 2026-12-18T11:19:28: Current Assembly: Moq
2026-12-18T16:19:28.2752521Z 2026-12-18T11:19:28: Current Assembly: System.Reactive.Core
2026-12-18T16:19:28.2752865Z 2026-12-18T11:19:28: Current Assembly: System.Reactive
2026-12-18T16:19:28.3757563Z 2026-12-18T11:19:28: Current Assembly: System.Reactive.Interfaces
2026-12-18T16:19:28.3757823Z 2026-12-18T11:19:28: Current Assembly: System.Reactive.Linq
2026-12-18T16:19:28.3758022Z 2026-12-18T11:19:28: Current Assembly: System.Reactive.PlatformServices
2026-12-18T16:19:28.3758231Z 2026-12-18T11:19:28: Current Assembly: System.Reactive.Providers
2026-12-18T16:19:28.3758414Z 2026-12-18T11:19:28: Current Assembly: testhost
2026-12-18T16:19:28.3909411Z 2026-12-18T11:19:28: Finished parsing 'C:\AG\dev\d_1\_work\11\a\coverage\coverage.cobertura.xml' 1/1
2026-12-18T16:19:28.3909894Z 2026-12-18T11:19:28: Parsing of 1 files completed
2026-12-18T16:19:28.3910174Z 2026-12-18T11:19:28: Starting merging result 1
2026-12-18T16:19:28.3910450Z 2026-12-18T11:19:28: Finished merging result 1
2026-12-18T16:19:28.5091928Z 2026-12-18T11:19:28: Initializing report builders for report types: HtmlInline_AzurePipelines
2026-12-18T16:19:28.5209439Z 2026-12-18T11:19:28: Analyzing 984 classes
2026-12-18T16:19:28.5234291Z 2026-12-18T11:19:28: Creating report 1/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.ActivityExecutionResult)
2026-12-18T16:19:28.5247033Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/ActivityExecutionResult.cs' does not exist (any more).
2026-12-18T16:19:28.5409037Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_ActivityExecutionResult.html'
2026-12-18T16:19:28.5638419Z 2026-12-18T11:19:28: Creating report 2/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.AsyncTaskActivity`2)
2026-12-18T16:19:28.5639754Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/TaskActivity.cs' does not exist (any more).
2026-12-18T16:19:28.5646199Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_AsyncTaskActivity_2.html'
2026-12-18T16:19:28.5679854Z 2026-12-18T11:19:28: Creating report 3/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Command.CreateSubOrchestrationAction)
2026-12-18T16:19:28.5680722Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Command/CreateSubOrchestrationAction.cs' does not exist (any more).
2026-12-18T16:19:28.5681259Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_CreateSubOrchestrationAction.html'
2026-12-18T16:19:28.5698339Z 2026-12-18T11:19:28: Creating report 4/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Command.CreateTimerOrchestratorAction)
2026-12-18T16:19:28.5699403Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Command/CreateTimerOrchestratorAction.cs' does not exist (any more).
2026-12-18T16:19:28.5700075Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_CreateTimerOrchestratorAction.html'
2026-12-18T16:19:28.5717678Z 2026-12-18T11:19:28: Creating report 5/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Command.OrchestrationActionConverter)
2026-12-18T16:19:28.5718308Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Command/OrchestratorActionConverter.cs' does not exist (any more).
2026-12-18T16:19:28.5719569Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestrationActionConverter.html'
2026-12-18T16:19:28.5736699Z 2026-12-18T11:19:28: Creating report 6/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Command.OrchestrationCompleteOrchestratorAction)
2026-12-18T16:19:28.5737530Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Command/OrchestrationCompleteOrchestratorAction.cs' does not exist (any more).
2026-12-18T16:19:28.5738078Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestrationCompleteOrchestratorAction.html'
2026-12-18T16:19:28.5751638Z 2026-12-18T11:19:28: Creating report 7/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Command.OrchestratorAction)
2026-12-18T16:19:28.5752535Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Command/OrchestratorAction.cs' does not exist (any more).
2026-12-18T16:19:28.5761517Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestratorAction.html'
2026-12-18T16:19:28.5766589Z 2026-12-18T11:19:28: Creating report 8/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Command.RewindOrchestrationAction)
2026-12-18T16:19:28.5766964Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Command/RewindOrchestrationAction.cs' does not exist (any more).
2026-12-18T16:19:28.5767214Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_RewindOrchestrationAction.html'
2026-12-18T16:19:28.5793412Z 2026-12-18T11:19:28: Creating report 9/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Command.ScheduleTaskOrchestratorAction)
2026-12-18T16:19:28.5794558Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Command/ScheduleTaskOrchestratorAction.cs' does not exist (any more).
2026-12-18T16:19:28.5795130Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_ScheduleTaskOrchestratorAction.html'
2026-12-18T16:19:28.5808139Z 2026-12-18T11:19:28: Creating report 10/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Command.SendEventOrchestratorAction)
2026-12-18T16:19:28.5808735Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Command/SendEventOrchestratorAction.cs' does not exist (any more).
2026-12-18T16:19:28.5809101Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_SendEventOrchestratorAction.html'
2026-12-18T16:19:28.5833714Z 2026-12-18T11:19:28: Creating report 11/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Common.DateTimeUtils)
2026-12-18T16:19:28.5834002Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Common/DateTimeUtils.cs' does not exist (any more).
2026-12-18T16:19:28.5834475Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_DateTimeUtils.html'
2026-12-18T16:19:28.5842568Z 2026-12-18T11:19:28: Creating report 12/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Common.Entities)
2026-12-18T16:19:28.5844013Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Common/Entities.cs' does not exist (any more).
2026-12-18T16:19:28.5844617Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_Entities.html'
2026-12-18T16:19:28.5864226Z 2026-12-18T11:19:28: Creating report 13/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Common.Fnv1aHashHelper)
2026-12-18T16:19:28.5864731Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Common/Fnv1aHashHelper.cs' does not exist (any more).
2026-12-18T16:19:28.5865134Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_Fnv1aHashHelper.html'
2026-12-18T16:19:28.5877667Z 2026-12-18T11:19:28: Creating report 14/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Common.Utils)
2026-12-18T16:19:28.5878434Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Common/Utils.cs' does not exist (any more).
2026-12-18T16:19:28.5879688Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_Utils.html'
2026-12-18T16:19:28.5894909Z 2026-12-18T11:19:28: Creating report 15/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.ContinueAsNewOptions)
2026-12-18T16:19:28.5895290Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/ContinueAsNewOptions.cs' does not exist (any more).
2026-12-18T16:19:28.5895522Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_ContinueAsNewOptions.html'
2026-12-18T16:19:28.5914848Z 2026-12-18T11:19:28: Creating report 16/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.CorrelatedExceptionDetails)
2026-12-18T16:19:28.5915401Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/CorrelatedExceptionDetails.cs' does not exist (any more).
2026-12-18T16:19:28.5915849Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_CorrelatedExceptionDetails.html'
2026-12-18T16:19:28.5929727Z 2026-12-18T11:19:28: Creating report 17/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.CorrelationTraceClient)
2026-12-18T16:19:28.5930082Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/CorrelationTraceClient.cs' does not exist (any more).
2026-12-18T16:19:28.5930396Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_CorrelationTraceClient.html'
2026-12-18T16:19:28.5947037Z 2026-12-18T11:19:28: Creating report 18/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.CorrelationTraceContext)
2026-12-18T16:19:28.5947491Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/CorrelationTraceContext.cs' does not exist (any more).
2026-12-18T16:19:28.5947857Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_CorrelationTraceContext.html'
2026-12-18T16:19:28.5968014Z 2026-12-18T11:19:28: Creating report 19/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.DefaultObjectCreator`1)
2026-12-18T16:19:28.5968453Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/DefaultObjectCreator.cs' does not exist (any more).
2026-12-18T16:19:28.5969015Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_DefaultObjectCreator_1.html'
2026-12-18T16:19:28.5982735Z 2026-12-18T11:19:28: Creating report 20/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.DurableTraceContextWrapperExtensions)
2026-12-18T16:19:28.5983559Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/ISupportsDurableTraceContext.cs' does not exist (any more).
2026-12-18T16:19:28.5984027Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_DurableTraceContextWrapperExtensions.html'
2026-12-18T16:19:28.5998304Z 2026-12-18T11:19:28: Creating report 21/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.ClientEntityHelpers)
2026-12-18T16:19:28.6006161Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Entities/ClientEntityHelpers.cs' does not exist (any more).
2026-12-18T16:19:28.6006525Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_ClientEntityHelpers.html'
2026-12-18T16:19:28.6019519Z 2026-12-18T11:19:28: Creating report 22/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.EntityBackendProperties)
2026-12-18T16:19:28.6019871Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Entities/EntityBackendProperties.cs' does not exist (any more).
2026-12-18T16:19:28.6020128Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_EntityBackendProperties.html'
2026-12-18T16:19:28.6043069Z 2026-12-18T11:19:28: Creating report 23/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.EntityBackendQueries)
2026-12-18T16:19:28.6043683Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Entities/EntityBackendQueries.cs' does not exist (any more).
2026-12-18T16:19:28.6044347Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_EntityBackendQueries.html'
2026-12-18T16:19:28.6054461Z 2026-12-18T11:19:28: Creating report 24/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.EntityId)
2026-12-18T16:19:28.6055322Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Entities/EntityId.cs' does not exist (any more).
2026-12-18T16:19:28.6055645Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_EntityId.html'
2026-12-18T16:19:28.6073049Z 2026-12-18T11:19:28: Creating report 25/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.EntityMessageEvent)
2026-12-18T16:19:28.6073411Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Entities/EntityMessageEvent.cs' does not exist (any more).
2026-12-18T16:19:28.6073735Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_EntityMessageEvent.html'
2026-12-18T16:19:28.6080081Z 2026-12-18T11:19:28: Creating report 26/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.EntityStatus)
2026-12-18T16:19:28.6080468Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Entities/StateFormat/EntityStatus.cs' does not exist (any more).
2026-12-18T16:19:28.6080952Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_EntityStatus.html'
2026-12-18T16:19:28.6094711Z 2026-12-18T11:19:28: Creating report 27/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.EventFormat.EntityMessage)
2026-12-18T16:19:28.6126726Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Entities/EventFormat/EntityMessage.cs' does not exist (any more).
2026-12-18T16:19:28.6127052Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_EntityMessage.html'
2026-12-18T16:19:28.6127368Z 2026-12-18T11:19:28: Creating report 28/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.EventFormat.EntityMessageEventNames)
2026-12-18T16:19:28.6127623Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Entities/EventFormat/EntityMessageEventNames.cs' does not exist (any more).
2026-12-18T16:19:28.6127857Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_EntityMessageEventNames.html'
2026-12-18T16:19:28.6128094Z 2026-12-18T11:19:28: Creating report 29/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.EventFormat.ReleaseMessage)
2026-12-18T16:19:28.6128351Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Entities/EventFormat/ReleaseMessage.cs' does not exist (any more).
2026-12-18T16:19:28.6128570Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_ReleaseMessage.html'
2026-12-18T16:19:28.6129043Z 2026-12-18T11:19:28: Creating report 30/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.EventFormat.RequestMessage)
2026-12-18T16:19:28.6129934Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Entities/EventFormat/RequestMessage.cs' does not exist (any more).
2026-12-18T16:19:28.6130205Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_RequestMessage.html'
2026-12-18T16:19:28.6161059Z 2026-12-18T11:19:28: Creating report 31/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.EventFormat.ResponseMessage)
2026-12-18T16:19:28.6161343Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Entities/EventFormat/ResponseMessage.cs' does not exist (any more).
2026-12-18T16:19:28.6161571Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_ResponseMessage.html'
2026-12-18T16:19:28.6162049Z 2026-12-18T11:19:28: Creating report 32/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.MessageSorter)
2026-12-18T16:19:28.6162460Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Entities/StateFormat/MessageSorter.cs' does not exist (any more).
2026-12-18T16:19:28.6163173Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_MessageSorter.html'
2026-12-18T16:19:28.6187975Z 2026-12-18T11:19:28: Creating report 33/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.OperationFormat.EntityBatchRequest)
2026-12-18T16:19:28.6188308Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Entities/OperationFormat/EntityBatchRequest.cs' does not exist (any more).
2026-12-18T16:19:28.6188616Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_EntityBatchRequest.html'
2026-12-18T16:19:28.6189210Z 2026-12-18T11:19:28: Creating report 34/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.OperationFormat.EntityBatchResult)
2026-12-18T16:19:28.6189742Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Entities/OperationFormat/EntityBatchResult.cs' does not exist (any more).
2026-12-18T16:19:28.6190029Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_EntityBatchResult.html'
2026-12-18T16:19:28.6203073Z 2026-12-18T11:19:28: Creating report 35/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.OperationFormat.OperationActionConverter)
2026-12-18T16:19:28.6203421Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Entities/OperationFormat/OperationActionConverter.cs' does not exist (any more).
2026-12-18T16:19:28.6204188Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OperationActionConverter.html'
2026-12-18T16:19:28.6235780Z 2026-12-18T11:19:28: Creating report 36/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.OperationFormat.OperationRequest)
2026-12-18T16:19:28.6236071Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Entities/OperationFormat/OperationRequest.cs' does not exist (any more).
2026-12-18T16:19:28.6236676Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OperationRequest.html'
2026-12-18T16:19:28.6249190Z 2026-12-18T11:19:28: Creating report 37/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.OperationFormat.OperationResult)
2026-12-18T16:19:28.6249650Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Entities/OperationFormat/OperationResult.cs' does not exist (any more).
2026-12-18T16:19:28.6250064Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OperationResult.html'
2026-12-18T16:19:28.6294110Z 2026-12-18T11:19:28: Creating report 38/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.OperationFormat.SendSignalOperationAction)
2026-12-18T16:19:28.6294520Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Entities/OperationFormat/SendSignalOperationAction.cs' does not exist (any more).
2026-12-18T16:19:28.6294907Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_SendSignalOperationAction.html'
2026-12-18T16:19:28.6311856Z 2026-12-18T11:19:28: Creating report 39/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.OperationFormat.StartNewOrchestrationOperationAction)
2026-12-18T16:19:28.6312790Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Entities/OperationFormat/StartNewOrchestrationOperationAction.cs' does not exist (any more).
2026-12-18T16:19:28.6313236Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_StartNewOrchestrationOperationAction.html'
2026-12-18T16:19:28.6324753Z 2026-12-18T11:19:28: Creating report 40/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.OrchestrationEntityContext)
2026-12-18T16:19:28.6325082Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Entities/OrchestrationEntityContext.cs' does not exist (any more).
2026-12-18T16:19:28.6325351Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestrationEntityContext.html'
2026-12-18T16:19:28.6345723Z 2026-12-18T11:19:28: Creating report 41/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.SchedulerState)
2026-12-18T16:19:28.6346566Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Entities/StateFormat/SchedulerState.cs' does not exist (any more).
2026-12-18T16:19:28.6346811Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_SchedulerState.html'
2026-12-18T16:19:28.6360576Z 2026-12-18T11:19:28: Creating report 42/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.Serializer)
2026-12-18T16:19:28.6360852Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Entities/Serializer.cs' does not exist (any more).
2026-12-18T16:19:28.6361141Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_Serializer.html'
2026-12-18T16:19:28.6372482Z 2026-12-18T11:19:28: Creating report 43/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.TaskOrchestrationEntityParameters)
2026-12-18T16:19:28.6374418Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Entities/TaskOrchestrationEntityParameters.cs' does not exist (any more).
2026-12-18T16:19:28.6374680Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TaskOrchestrationEntityParameters.html'
2026-12-18T16:19:28.6384455Z 2026-12-18T11:19:28: Creating report 44/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.ExceptionPropertiesProviderExtensions)
2026-12-18T16:19:28.6384818Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/ExceptionPropertiesProviderExtensions.cs' does not exist (any more).
2026-12-18T16:19:28.6385074Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_ExceptionPropertiesProviderExtensions.html'
2026-12-18T16:19:28.6419570Z 2026-12-18T11:19:28: Creating report 45/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Exceptions.EntitySchedulerException)
2026-12-18T16:19:28.6419987Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Exceptions/EntitySchedulerException.cs' does not exist (any more).
2026-12-18T16:19:28.6420296Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_EntitySchedulerException.html'
2026-12-18T16:19:28.6420635Z 2026-12-18T11:19:28: Creating report 46/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Exceptions.NonDeterministicOrchestrationException)
2026-12-18T16:19:28.6421002Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Exceptions/NonDeterministicOrchestrationException.cs' does not exist (any more).
2026-12-18T16:19:28.6421333Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_NonDeterministicOrchestrationException.html'
2026-12-18T16:19:28.6421699Z 2026-12-18T11:19:28: Creating report 47/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Exceptions.OrchestrationAlreadyExistsException)
2026-12-18T16:19:28.6422726Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Exceptions/OrchestrationAlreadyExistsException.cs' does not exist (any more).
2026-12-18T16:19:28.6423151Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestrationAlreadyExistsException.html'
2026-12-18T16:19:28.6435513Z 2026-12-18T11:19:28: Creating report 48/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Exceptions.OrchestrationException)
2026-12-18T16:19:28.6435924Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Exceptions/OrchestrationException.cs' does not exist (any more).
2026-12-18T16:19:28.6436238Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestrationException.html'
2026-12-18T16:19:28.6618318Z 2026-12-18T11:19:28: Creating report 49/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Exceptions.OrchestrationFailureException)
2026-12-18T16:19:28.6618756Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Exceptions/OrchestrationFailureException.cs' does not exist (any more).
2026-12-18T16:19:28.6618992Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestrationFailureException.html'
2026-12-18T16:19:28.6627984Z 2026-12-18T11:19:28: Creating report 50/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Exceptions.OrchestrationFrameworkException)
2026-12-18T16:19:28.6630519Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Exceptions/OrchestrationFrameworkException.cs' does not exist (any more).
2026-12-18T16:19:28.6631218Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestrationFrameworkException.html'
2026-12-18T16:19:28.6643036Z 2026-12-18T11:19:28: Creating report 51/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Exceptions.SessionAbortedException)
2026-12-18T16:19:28.6643566Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Exceptions/SessionAbortedException.cs' does not exist (any more).
2026-12-18T16:19:28.6643790Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_SessionAbortedException.html'
2026-12-18T16:19:28.6652973Z 2026-12-18T11:19:28: Creating report 52/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Exceptions.SubOrchestrationFailedException)
2026-12-18T16:19:28.6653371Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Exceptions/SubOrchestrationFailedException.cs' does not exist (any more).
2026-12-18T16:19:28.6653745Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_SubOrchestrationFailedException.html'
2026-12-18T16:19:28.6664548Z 2026-12-18T11:19:28: Creating report 53/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Exceptions.TaskFailedException)
2026-12-18T16:19:28.6665642Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Exceptions/TaskFailedException.cs' does not exist (any more).
2026-12-18T16:19:28.6666237Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TaskFailedException.html'
2026-12-18T16:19:28.6676508Z 2026-12-18T11:19:28: Creating report 54/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Exceptions.TaskFailedExceptionDeserializationException)
2026-12-18T16:19:28.6676938Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Exceptions/TaskFailedExceptionDeserializationException.cs' does not exist (any more).
2026-12-18T16:19:28.6677262Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TaskFailedExceptionDeserializationException.html'
2026-12-18T16:19:28.6696791Z 2026-12-18T11:19:28: Creating report 55/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Exceptions.TaskFailureException)
2026-12-18T16:19:28.6703253Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Exceptions/TaskFailureException.cs' does not exist (any more).
2026-12-18T16:19:28.6703555Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TaskFailureException.html'
2026-12-18T16:19:28.6708519Z 2026-12-18T11:19:28: Creating report 56/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Exceptions.TypeMissingException)
2026-12-18T16:19:28.6708792Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Exceptions/TypeMissingException.cs' does not exist (any more).
2026-12-18T16:19:28.6709239Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TypeMissingException.html'
2026-12-18T16:19:28.6734012Z 2026-12-18T11:19:28: Creating report 57/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.FailureDetails)
2026-12-18T16:19:28.6735317Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/FailureDetails.cs' does not exist (any more).
2026-12-18T16:19:28.6736244Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_FailureDetails.html'
2026-12-18T16:19:28.6748235Z 2026-12-18T11:19:28: Creating report 58/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.FrameworkConstants)
2026-12-18T16:19:28.6748887Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/FrameworkConstants.cs' does not exist (any more).
2026-12-18T16:19:28.6749428Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_FrameworkConstants.html'
2026-12-18T16:19:28.6777365Z 2026-12-18T11:19:28: Creating report 59/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.ContinueAsNewEvent)
2026-12-18T16:19:28.6778648Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/History/ContinueAsNewEvent.cs' does not exist (any more).
2026-12-18T16:19:28.6778957Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_ContinueAsNewEvent.html'
2026-12-18T16:19:28.6792933Z 2026-12-18T11:19:28: Creating report 60/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.EventRaisedEvent)
2026-12-18T16:19:28.6793448Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/History/EventRaisedEvent.cs' does not exist (any more).
2026-12-18T16:19:28.6793750Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_EventRaisedEvent.html'
2026-12-18T16:19:28.6802815Z 2026-12-18T11:19:28: Creating report 61/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.EventSentEvent)
2026-12-18T16:19:28.6803950Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/History/EventSentEvent.cs' does not exist (any more).
2026-12-18T16:19:28.6804414Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_EventSentEvent.html'
2026-12-18T16:19:28.6818480Z 2026-12-18T11:19:28: Creating report 62/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.ExecutionCompletedEvent)
2026-12-18T16:19:28.6819567Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/History/ExecutionCompletedEvent.cs' does not exist (any more).
2026-12-18T16:19:28.6821610Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_ExecutionCompletedEvent.html'
2026-12-18T16:19:28.6833808Z 2026-12-18T11:19:28: Creating report 63/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.ExecutionResumedEvent)
2026-12-18T16:19:28.6834512Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/History/ExecutionResumedEvent.cs' does not exist (any more).
2026-12-18T16:19:28.6834897Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_ExecutionResumedEvent.html'
2026-12-18T16:19:28.6846514Z 2026-12-18T11:19:28: Creating report 64/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.ExecutionRewoundEvent)
2026-12-18T16:19:28.6846957Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/History/ExecutionRewoundEvent.cs' does not exist (any more).
2026-12-18T16:19:28.6857068Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_ExecutionRewoundEvent.html'
2026-12-18T16:19:28.6864378Z 2026-12-18T11:19:28: Creating report 65/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.ExecutionStartedEvent)
2026-12-18T16:19:28.6864866Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/History/ExecutionStartedEvent.cs' does not exist (any more).
2026-12-18T16:19:28.6865143Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_ExecutionStartedEvent.html'
2026-12-18T16:19:28.6884799Z 2026-12-18T11:19:28: Creating report 66/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.ExecutionSuspendedEvent)
2026-12-18T16:19:28.6885344Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/History/ExecutionSuspendedEvent.cs' does not exist (any more).
2026-12-18T16:19:28.6885763Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_ExecutionSuspendedEvent.html'
2026-12-18T16:19:28.6888447Z 2026-12-18T11:19:28: Creating report 67/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.ExecutionTerminatedEvent)
2026-12-18T16:19:28.6888786Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/History/ExecutionTerminatedEvent.cs' does not exist (any more).
2026-12-18T16:19:28.6889027Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_ExecutionTerminatedEvent.html'
2026-12-18T16:19:28.6906971Z 2026-12-18T11:19:28: Creating report 68/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.GenericEvent)
2026-12-18T16:19:28.6907288Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/History/GenericEvent.cs' does not exist (any more).
2026-12-18T16:19:28.6907558Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_GenericEvent.html'
2026-12-18T16:19:28.6910371Z 2026-12-18T11:19:28: Creating report 69/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.HistoryEvent)
2026-12-18T16:19:28.6911098Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/History/HistoryEvent.cs' does not exist (any more).
2026-12-18T16:19:28.6911522Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_HistoryEvent.html'
2026-12-18T16:19:28.6923216Z 2026-12-18T11:19:28: Creating report 70/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.HistoryStateEvent)
2026-12-18T16:19:28.6925042Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/History/HistoryStateEvent.cs' does not exist (any more).
2026-12-18T16:19:28.6926520Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_HistoryStateEvent.html'
2026-12-18T16:19:28.6935962Z 2026-12-18T11:19:28: Creating report 71/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.OrchestratorCompletedEvent)
2026-12-18T16:19:28.6936522Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/History/OrchestratorCompletedEvent.cs' does not exist (any more).
2026-12-18T16:19:28.6936786Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestratorCompletedEvent.html'
2026-12-18T16:19:28.6947785Z 2026-12-18T11:19:28: Creating report 72/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.OrchestratorStartedEvent)
2026-12-18T16:19:28.6948110Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/History/OrchestratorStartedEvent.cs' does not exist (any more).
2026-12-18T16:19:28.6948353Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestratorStartedEvent.html'
2026-12-18T16:19:28.6966204Z 2026-12-18T11:19:28: Creating report 73/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.SubOrchestrationInstanceCompletedEvent)
2026-12-18T16:19:28.6966648Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/History/SubOrchestrationInstanceCompletedEvent.cs' does not exist (any more).
2026-12-18T16:19:28.6966976Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_SubOrchestrationInstanceCompletedEvent.html'
2026-12-18T16:19:28.6981236Z 2026-12-18T11:19:28: Creating report 74/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.SubOrchestrationInstanceCreatedEvent)
2026-12-18T16:19:28.6981558Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/History/SubOrchestrationInstanceCreatedEvent.cs' does not exist (any more).
2026-12-18T16:19:28.6981803Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_SubOrchestrationInstanceCreatedEvent.html'
2026-12-18T16:19:28.6993968Z 2026-12-18T11:19:28: Creating report 75/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.SubOrchestrationInstanceFailedEvent)
2026-12-18T16:19:28.6994585Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/History/SubOrchestrationInstanceFailedEvent.cs' does not exist (any more).
2026-12-18T16:19:28.6994868Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_SubOrchestrationInstanceFailedEvent.html'
2026-12-18T16:19:28.7007062Z 2026-12-18T11:19:28: Creating report 76/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.TaskCompletedEvent)
2026-12-18T16:19:28.7007654Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/History/TaskCompletedEvent.cs' does not exist (any more).
2026-12-18T16:19:28.7007971Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TaskCompletedEvent.html'
2026-12-18T16:19:28.7018204Z 2026-12-18T11:19:28: Creating report 77/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.TaskFailedEvent)
2026-12-18T16:19:28.7018938Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/History/TaskFailedEvent.cs' does not exist (any more).
2026-12-18T16:19:28.7019301Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TaskFailedEvent.html'
2026-12-18T16:19:28.7033110Z 2026-12-18T11:19:28: Creating report 78/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.TaskScheduledEvent)
2026-12-18T16:19:28.7034037Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/History/TaskScheduledEvent.cs' does not exist (any more).
2026-12-18T16:19:28.7034333Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TaskScheduledEvent.html'
2026-12-18T16:19:28.7047408Z 2026-12-18T11:19:28: Creating report 79/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.TimerCreatedEvent)
2026-12-18T16:19:28.7047807Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/History/TimerCreatedEvent.cs' does not exist (any more).
2026-12-18T16:19:28.7048098Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TimerCreatedEvent.html'
2026-12-18T16:19:28.7061836Z 2026-12-18T11:19:28: Creating report 80/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.TimerFiredEvent)
2026-12-18T16:19:28.7062464Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/History/TimerFiredEvent.cs' does not exist (any more).
2026-12-18T16:19:28.7063032Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TimerFiredEvent.html'
2026-12-18T16:19:28.7074331Z 2026-12-18T11:19:28: Creating report 81/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.HttpCorrelationProtocolTraceContext)
2026-12-18T16:19:28.7074991Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/HttpCorrelationProtocolTraceContext.cs' does not exist (any more).
2026-12-18T16:19:28.7075410Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_HttpCorrelationProtocolTraceContext.html'
2026-12-18T16:19:28.7089326Z 2026-12-18T11:19:28: Creating report 82/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Logging.LogEvents)
2026-12-18T16:19:28.7089869Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Logging/LogEvents.cs' does not exist (any more).
2026-12-18T16:19:28.7093186Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_LogEvents.html'
2026-12-18T16:19:28.7119922Z 2026-12-18T11:19:28: Creating report 83/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Logging.LoggingExtensions)
2026-12-18T16:19:28.7120718Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Logging/LoggingExtensions.cs' does not exist (any more).
2026-12-18T16:19:28.7121034Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_LoggingExtensions.html'
2026-12-18T16:19:28.7130798Z 2026-12-18T11:19:28: Creating report 84/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Logging.LogHelper)
2026-12-18T16:19:28.7131209Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Logging/LogHelper.cs' does not exist (any more).
2026-12-18T16:19:28.7136701Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_LogHelper.html'
2026-12-18T16:19:28.7148547Z 2026-12-18T11:19:28: Creating report 85/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Logging.StructuredEventSource)
2026-12-18T16:19:28.7149057Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Logging/StructuredEventSource.cs' does not exist (any more).
2026-12-18T16:19:28.7150114Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_StructuredEventSource.html'
2026-12-18T16:19:28.7166213Z 2026-12-18T11:19:28: Creating report 86/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Logging.StructuredLogEvent)
2026-12-18T16:19:28.7166699Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Logging/StructuredLogEvent.cs' does not exist (any more).
2026-12-18T16:19:28.7166980Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_StructuredLogEvent.html'
2026-12-18T16:19:28.7205345Z 2026-12-18T11:19:28: Creating report 87/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Logging.StructuredLogFieldAttribute)
2026-12-18T16:19:28.7205730Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Logging/StructuredLogFieldAttribute.cs' does not exist (any more).
2026-12-18T16:19:28.7206055Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_StructuredLogFieldAttribute.html'
2026-12-18T16:19:28.7206385Z 2026-12-18T11:19:28: Creating report 88/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Middleware.DispatchMiddlewareContext)
2026-12-18T16:19:28.7206727Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Middleware/DispatchMiddlewareContext.cs' does not exist (any more).
2026-12-18T16:19:28.7207043Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_DispatchMiddlewareContext.html'
2026-12-18T16:19:28.7213286Z 2026-12-18T11:19:28: Creating report 89/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Middleware.DispatchMiddlewarePipeline)
2026-12-18T16:19:28.7213803Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Middleware/DispatchMiddlewarePipeline.cs' does not exist (any more).
2026-12-18T16:19:28.7216749Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_DispatchMiddlewarePipeline.html'
2026-12-18T16:19:28.7225992Z 2026-12-18T11:19:28: Creating report 90/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.NameValueObjectCreator`1)
2026-12-18T16:19:28.7226323Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/NameValueObjectCreator.cs' does not exist (any more).
2026-12-18T16:19:28.7226606Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_NameValueObjectCreator_1.html'
2026-12-18T16:19:28.7256106Z 2026-12-18T11:19:28: Creating report 91/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.NameVersionHelper)
2026-12-18T16:19:28.7256380Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/NameVersionHelper.cs' does not exist (any more).
2026-12-18T16:19:28.7256613Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_NameVersionHelper.html'
2026-12-18T16:19:28.7256940Z 2026-12-18T11:19:28: Creating report 92/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.NameVersionObjectManager`1)
2026-12-18T16:19:28.7259947Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/NameVersionObjectManager.cs' does not exist (any more).
2026-12-18T16:19:28.7260267Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_NameVersionObjectManager_1.html'
2026-12-18T16:19:28.7260614Z 2026-12-18T11:19:28: Creating report 93/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.NullObjectTraceContext)
2026-12-18T16:19:28.7260986Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/NullObjectTraceContext.cs' does not exist (any more).
2026-12-18T16:19:28.7261283Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_NullObjectTraceContext.html'
2026-12-18T16:19:28.7271190Z 2026-12-18T11:19:28: Creating report 94/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.ObjectCreator`1)
2026-12-18T16:19:28.7271520Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/ObjectCreator.cs' does not exist (any more).
2026-12-18T16:19:28.7272009Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_ObjectCreator_1.html'
2026-12-18T16:19:28.7282528Z 2026-12-18T11:19:28: Creating report 95/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationContext)
2026-12-18T16:19:28.7283333Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/OrchestrationContext.cs' does not exist (any more).
2026-12-18T16:19:28.7283759Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestrationContext.html'
2026-12-18T16:19:28.7306639Z 2026-12-18T11:19:28: Creating report 96/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationExecutionContext)
2026-12-18T16:19:28.7307021Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/OrchestrationExecutionContext.cs' does not exist (any more).
2026-12-18T16:19:28.7307303Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestrationExecutionContext.html'
2026-12-18T16:19:28.7309127Z 2026-12-18T11:19:28: Creating report 97/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationExecutionCursor)
2026-12-18T16:19:28.7324357Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/OrchestrationExecutionCursor.cs' does not exist (any more).
2026-12-18T16:19:28.7324669Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestrationExecutionCursor.html'
2026-12-18T16:19:28.7324904Z 2026-12-18T11:19:28: Creating report 98/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationInstance)
2026-12-18T16:19:28.7325146Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/OrchestrationInstance.cs' does not exist (any more).
2026-12-18T16:19:28.7325373Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestrationInstance.html'
2026-12-18T16:19:28.7332797Z 2026-12-18T11:19:28: Creating report 99/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationRuntimeState)
2026-12-18T16:19:28.7333072Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/OrchestrationRuntimeState.cs' does not exist (any more).
2026-12-18T16:19:28.7334676Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestrationRuntimeState.html'
2026-12-18T16:19:28.7346560Z 2026-12-18T11:19:28: Creating report 100/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationRuntimeStateDump)
2026-12-18T16:19:28.7347109Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/OrchestrationRuntimeStateDump.cs' does not exist (any more).
2026-12-18T16:19:28.7347344Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestrationRuntimeStateDump.html'
2026-12-18T16:19:28.7365268Z 2026-12-18T11:19:28: Creating report 101/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationSessionState)
2026-12-18T16:19:28.7365669Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/OrchestrationSessionState.cs' does not exist (any more).
2026-12-18T16:19:28.7365964Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestrationSessionState.html'
2026-12-18T16:19:28.7368940Z 2026-12-18T11:19:28: Creating report 102/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationState)
2026-12-18T16:19:28.7369285Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/OrchestrationState.cs' does not exist (any more).
2026-12-18T16:19:28.7369580Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestrationState.html'
2026-12-18T16:19:28.7380484Z 2026-12-18T11:19:28: Creating report 103/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationStateInstanceFilter)
2026-12-18T16:19:28.7380802Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/OrchestrationStateInstanceFilter.cs' does not exist (any more).
2026-12-18T16:19:28.7385193Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestrationStateInstanceFilter.html'
2026-12-18T16:19:28.7395516Z 2026-12-18T11:19:28: Creating report 104/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationStateNameVersionFilter)
2026-12-18T16:19:28.7395945Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/OrchestrationStateNameVersionFilter.cs' does not exist (any more).
2026-12-18T16:19:28.7396290Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestrationStateNameVersionFilter.html'
2026-12-18T16:19:28.7423564Z 2026-12-18T11:19:28: Creating report 105/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationStateQuery)
2026-12-18T16:19:28.7424259Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/OrchestrationStateQuery.cs' does not exist (any more).
2026-12-18T16:19:28.7424616Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestrationStateQuery.html'
2026-12-18T16:19:28.7443430Z 2026-12-18T11:19:28: Creating report 106/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationStateStatusFilter)
2026-12-18T16:19:28.7444246Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/OrchestrationStateStatusFilter.cs' does not exist (any more).
2026-12-18T16:19:28.7444606Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestrationStateStatusFilter.html'
2026-12-18T16:19:28.7462043Z 2026-12-18T11:19:28: Creating report 107/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationStateTimeRangeFilter)
2026-12-18T16:19:28.7462651Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/OrchestrationStateTimeRangeFilter.cs' does not exist (any more).
2026-12-18T16:19:28.7462985Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestrationStateTimeRangeFilter.html'
2026-12-18T16:19:28.7484326Z 2026-12-18T11:19:28: Creating report 108/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationTags)
2026-12-18T16:19:28.7484693Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/OrchestrationTags.cs' does not exist (any more).
2026-12-18T16:19:28.7484985Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestrationTags.html'
2026-12-18T16:19:28.7493342Z 2026-12-18T11:19:28: Creating report 109/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestratorExecutionResult)
2026-12-18T16:19:28.7493748Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/OrchestratorExecutionResult.cs' does not exist (any more).
2026-12-18T16:19:28.7495941Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestratorExecutionResult.html'
2026-12-18T16:19:28.7513795Z 2026-12-18T11:19:28: Creating report 110/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.ParentInstance)
2026-12-18T16:19:28.7514284Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/ParentInstance.cs' does not exist (any more).
2026-12-18T16:19:28.7514657Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_ParentInstance.html'
2026-12-18T16:19:28.7528783Z 2026-12-18T11:19:28: Creating report 111/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.PurgeInstanceFilter)
2026-12-18T16:19:28.7529162Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/PurgeInstanceFilter.cs' does not exist (any more).
2026-12-18T16:19:28.7529473Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_PurgeInstanceFilter.html'
2026-12-18T16:19:28.7543590Z 2026-12-18T11:19:28: Creating report 112/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.PurgeResult)
2026-12-18T16:19:28.7543945Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/PurgeResult.cs' does not exist (any more).
2026-12-18T16:19:28.7544333Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_PurgeResult.html'
2026-12-18T16:19:28.7558759Z 2026-12-18T11:19:28: Creating report 113/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Query.OrchestrationQuery)
2026-12-18T16:19:28.7559391Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Query/OrchestrationQuery.cs' does not exist (any more).
2026-12-18T16:19:28.7559703Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestrationQuery.html'
2026-12-18T16:19:28.7574578Z 2026-12-18T11:19:28: Creating report 114/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Query.OrchestrationQueryResult)
2026-12-18T16:19:28.7575537Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Query/OrchestrationQueryResult.cs' does not exist (any more).
2026-12-18T16:19:28.7576001Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_OrchestrationQueryResult.html'
2026-12-18T16:19:28.7589595Z 2026-12-18T11:19:28: Creating report 115/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.ReflectionBasedTaskActivity)
2026-12-18T16:19:28.7590449Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/ReflectionBasedTaskActivity.cs' does not exist (any more).
2026-12-18T16:19:28.7590890Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_ReflectionBasedTaskActivity.html'
2026-12-18T16:19:28.7610064Z 2026-12-18T11:19:28: Creating report 116/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.RetryInterceptor`1)
2026-12-18T16:19:28.7610359Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/RetryInterceptor.cs' does not exist (any more).
2026-12-18T16:19:28.7611038Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_RetryInterceptor_1.html'
2026-12-18T16:19:28.7633112Z 2026-12-18T11:19:28: Creating report 117/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.RetryOptions)
2026-12-18T16:19:28.7633575Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/RetryOptions.cs' does not exist (any more).
2026-12-18T16:19:28.7635900Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_RetryOptions.html'
2026-12-18T16:19:28.7649044Z 2026-12-18T11:19:28: Creating report 118/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.RetryProxy)
2026-12-18T16:19:28.7649387Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/RetryProxy.cs' does not exist (any more).
2026-12-18T16:19:28.7649660Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_RetryProxy.html'
2026-12-18T16:19:28.7674834Z 2026-12-18T11:19:28: Creating report 119/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.ScheduleProxy)
2026-12-18T16:19:28.7675642Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/ScheduleProxy.cs' does not exist (any more).
2026-12-18T16:19:28.7675984Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_ScheduleProxy.html'
2026-12-18T16:19:28.7758352Z 2026-12-18T11:19:28: Creating report 120/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.ScheduleProxyV2)
2026-12-18T16:19:28.7758835Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/ScheduleProxyV2.cs' does not exist (any more).
2026-12-18T16:19:28.7760811Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_ScheduleProxyV2.html'
2026-12-18T16:19:28.7826627Z 2026-12-18T11:19:28: Creating report 121/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.ScheduleTaskOptions)
2026-12-18T16:19:28.7827300Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/ScheduleTaskOptions.cs' does not exist (any more).
2026-12-18T16:19:28.7827675Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_ScheduleTaskOptions.html'
2026-12-18T16:19:28.7839680Z 2026-12-18T11:19:28: Creating report 122/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Serializing.DataConverter)
2026-12-18T16:19:28.7844063Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Serializing/DataConverter.cs' does not exist (any more).
2026-12-18T16:19:28.7844362Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_DataConverter.html'
2026-12-18T16:19:28.7854129Z 2026-12-18T11:19:28: Creating report 123/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Serializing.Internal.RawInput)
2026-12-18T16:19:28.7854482Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Serializing/Internal/RawInput.cs' does not exist (any more).
2026-12-18T16:19:28.7854700Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_RawInput.html'
2026-12-18T16:19:28.7864527Z 2026-12-18T11:19:28: Creating report 124/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Serializing.JsonCreationConverter`1)
2026-12-18T16:19:28.7865001Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Serializing/JsonCreationConverter.cs' does not exist (any more).
2026-12-18T16:19:28.7865363Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_JsonCreationConverter_1.html'
2026-12-18T16:19:28.7888877Z 2026-12-18T11:19:28: Creating report 125/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Serializing.JsonDataConverter)
2026-12-18T16:19:28.7889250Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Serializing/JsonDataConverter.cs' does not exist (any more).
2026-12-18T16:19:28.7889613Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_JsonDataConverter.html'
2026-12-18T16:19:28.7889910Z 2026-12-18T11:19:28: Creating report 126/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Serializing.PackageUpgradeSerializationBinder)
2026-12-18T16:19:28.7890236Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Serializing/PackageUpgradeSerializationBinder.cs' does not exist (any more).
2026-12-18T16:19:28.7890526Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_PackageUpgradeSerializationBinder.html'
2026-12-18T16:19:28.7907767Z 2026-12-18T11:19:28: Creating report 127/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Serializing.RuntimeStateStreamConverter)
2026-12-18T16:19:28.7908173Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Serializing/RuntimeStateStreamConverter.cs' does not exist (any more).
2026-12-18T16:19:28.7908557Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_RuntimeStateStreamConverter.html'
2026-12-18T16:19:28.7924578Z 2026-12-18T11:19:28: Creating report 128/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Settings.CompressionSettings)
2026-12-18T16:19:28.7924880Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Settings/CompressionSettings.cs' does not exist (any more).
2026-12-18T16:19:28.7925131Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_CompressionSettings.html'
2026-12-18T16:19:28.7931662Z 2026-12-18T11:19:28: Creating report 129/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Settings.CorrelationSettings)
2026-12-18T16:19:28.7932467Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Settings/CorrelationSettings.cs' does not exist (any more).
2026-12-18T16:19:28.7932900Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_CorrelationSettings.html'
2026-12-18T16:19:28.7948278Z 2026-12-18T11:19:28: Creating report 130/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Settings.TaskActivityDispatcherSettings)
2026-12-18T16:19:28.7949211Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Settings/TaskActivityDispatcherSettings.cs' does not exist (any more).
2026-12-18T16:19:28.7949505Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TaskActivityDispatcherSettings.html'
2026-12-18T16:19:28.7962294Z 2026-12-18T11:19:28: Creating report 131/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Settings.TaskOrchestrationDispatcherSettings)
2026-12-18T16:19:28.7963446Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Settings/TaskOrchestrationDispatcherSettings.cs' does not exist (any more).
2026-12-18T16:19:28.7963767Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TaskOrchestrationDispatcherSettings.html'
2026-12-18T16:19:28.7975851Z 2026-12-18T11:19:28: Creating report 132/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Settings.TrackingDispatcherSettings)
2026-12-18T16:19:28.7976342Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Settings/TrackingDispatcherSettings.cs' does not exist (any more).
2026-12-18T16:19:28.7976747Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TrackingDispatcherSettings.html'
2026-12-18T16:19:28.7992485Z 2026-12-18T11:19:28: Creating report 133/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Settings.VersioningSettings)
2026-12-18T16:19:28.7992931Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Settings/VersioningSettings.cs' does not exist (any more).
2026-12-18T16:19:28.7993275Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_VersioningSettings.html'
2026-12-18T16:19:28.8006730Z 2026-12-18T11:19:28: Creating report 134/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.StackExtensions)
2026-12-18T16:19:28.8007137Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/StackExtensions.cs' does not exist (any more).
2026-12-18T16:19:28.8007463Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_StackExtensions.html'
2026-12-18T16:19:28.8018110Z 2026-12-18T11:19:28: Creating report 135/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Stats.Counter)
2026-12-18T16:19:28.8018555Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Stats/Counter.cs' does not exist (any more).
2026-12-18T16:19:28.8018915Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_Counter.html'
2026-12-18T16:19:28.8030017Z 2026-12-18T11:19:28: Creating report 136/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.SynchronousTaskScheduler)
2026-12-18T16:19:28.8030367Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/SynchronousTaskScheduler.cs' does not exist (any more).
2026-12-18T16:19:28.8038823Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_SynchronousTaskScheduler.html'
2026-12-18T16:19:28.8041644Z 2026-12-18T11:19:28: Creating report 137/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskActivity)
2026-12-18T16:19:28.8042037Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/TaskActivity.cs' does not exist (any more).
2026-12-18T16:19:28.8042735Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TaskActivity.html'
2026-12-18T16:19:28.8053739Z 2026-12-18T11:19:28: Creating report 138/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskActivity`2)
2026-12-18T16:19:28.8054237Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/TaskActivity.cs' does not exist (any more).
2026-12-18T16:19:28.8054509Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TaskActivity_2.html'
2026-12-18T16:19:28.8068543Z 2026-12-18T11:19:28: Creating report 139/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskActivityDispatcher)
2026-12-18T16:19:28.8069224Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/TaskActivityDispatcher.cs' does not exist (any more).
2026-12-18T16:19:28.8069715Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TaskActivityDispatcher.html'
2026-12-18T16:19:28.8141967Z 2026-12-18T11:19:28: Creating report 140/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskContext)
2026-12-18T16:19:28.8142866Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/TaskContext.cs' does not exist (any more).
2026-12-18T16:19:28.8144040Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TaskContext.html'
2026-12-18T16:19:28.8169048Z 2026-12-18T11:19:28: Creating report 141/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskEntityDispatcher)
2026-12-18T16:19:28.8181031Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/TaskEntityDispatcher.cs' does not exist (any more).
2026-12-18T16:19:28.8184558Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TaskEntityDispatcher.html'
2026-12-18T16:19:28.8190362Z 2026-12-18T11:19:28: Creating report 142/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskHubClient)
2026-12-18T16:19:28.8190753Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/TaskHubClient.cs' does not exist (any more).
2026-12-18T16:19:28.8194985Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TaskHubClient.html'
2026-12-18T16:19:28.8236447Z 2026-12-18T11:19:28: Creating report 143/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskHubWorker)
2026-12-18T16:19:28.8236792Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/TaskHubWorker.cs' does not exist (any more).
2026-12-18T16:19:28.8238918Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TaskHubWorker.html'
2026-12-18T16:19:28.8287920Z 2026-12-18T11:19:28: Creating report 144/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskMessage)
2026-12-18T16:19:28.8288687Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/TaskMessage.cs' does not exist (any more).
2026-12-18T16:19:28.8289332Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TaskMessage.html'
2026-12-18T16:19:28.8310162Z 2026-12-18T11:19:28: Creating report 145/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskOrchestration`4)
2026-12-18T16:19:28.8310643Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/TaskOrchestration.cs' does not exist (any more).
2026-12-18T16:19:28.8311041Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TaskOrchestration_4.html'
2026-12-18T16:19:28.8329351Z 2026-12-18T11:19:28: Creating report 146/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskOrchestrationContext)
2026-12-18T16:19:28.8330075Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/TaskOrchestrationContext.cs' does not exist (any more).
2026-12-18T16:19:28.8330643Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TaskOrchestrationContext.html'
2026-12-18T16:19:28.8347332Z 2026-12-18T11:19:28: Creating report 147/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskOrchestrationDispatcher)
2026-12-18T16:19:28.8347790Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/TaskOrchestrationDispatcher.cs' does not exist (any more).
2026-12-18T16:19:28.8348129Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TaskOrchestrationDispatcher.html'
2026-12-18T16:19:28.8359984Z 2026-12-18T11:19:28: Creating report 148/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskOrchestrationExecutor)
2026-12-18T16:19:28.8360682Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/TaskOrchestrationExecutor.cs' does not exist (any more).
2026-12-18T16:19:28.8360996Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TaskOrchestrationExecutor.html'
2026-12-18T16:19:28.8375152Z 2026-12-18T11:19:28: Creating report 149/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskOrchestrationWorkItem)
2026-12-18T16:19:28.8375452Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/TaskOrchestrationWorkItem.cs' does not exist (any more).
2026-12-18T16:19:28.8375712Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TaskOrchestrationWorkItem.html'
2026-12-18T16:19:28.8404197Z 2026-12-18T11:19:28: Creating report 150/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TraceContextBase)
2026-12-18T16:19:28.8404835Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/TraceContextBase.cs' does not exist (any more).
2026-12-18T16:19:28.8405133Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TraceContextBase.html'
2026-12-18T16:19:28.8433686Z 2026-12-18T11:19:28: Creating report 151/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TraceContextFactory)
2026-12-18T16:19:28.8434074Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/TraceContextFactory.cs' does not exist (any more).
2026-12-18T16:19:28.8434940Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TraceContextFactory.html'
2026-12-18T16:19:28.8459435Z 2026-12-18T11:19:28: Creating report 152/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TraceParentObject)
2026-12-18T16:19:28.8463612Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/W3CTraceContext.cs' does not exist (any more).
2026-12-18T16:19:28.8463917Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TraceParentObject.html'
2026-12-18T16:19:28.8471764Z 2026-12-18T11:19:28: Creating report 153/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Tracing.DefaultEventSource)
2026-12-18T16:19:28.8472054Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Tracing/DefaultEventSource.cs' does not exist (any more).
2026-12-18T16:19:28.8472693Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_DefaultEventSource.html'
2026-12-18T16:19:28.8522047Z 2026-12-18T11:19:28: Creating report 154/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Tracing.DiagnosticActivityExtensions)
2026-12-18T16:19:28.8522643Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Tracing/DiagnosticActivityExtensions.cs' does not exist (any more).
2026-12-18T16:19:28.8523048Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_DiagnosticActivityExtensions.html'
2026-12-18T16:19:28.8523396Z 2026-12-18T11:19:28: Creating report 155/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Tracing.DistributedTraceActivity)
2026-12-18T16:19:28.8523797Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Tracing/DistributedTraceActivity.cs' does not exist (any more).
2026-12-18T16:19:28.8524142Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_DistributedTraceActivity.html'
2026-12-18T16:19:28.8524431Z 2026-12-18T11:19:28: Creating report 156/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Tracing.DistributedTraceContext)
2026-12-18T16:19:28.8524674Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Tracing/DistributedTraceContext.cs' does not exist (any more).
2026-12-18T16:19:28.8524897Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_DistributedTraceContext.html'
2026-12-18T16:19:28.8525149Z 2026-12-18T11:19:28: Creating report 157/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Tracing.FieldInfoExtensionMethods)
2026-12-18T16:19:28.8525390Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Tracing/FieldInfoExtensionMethods.cs' does not exist (any more).
2026-12-18T16:19:28.8525616Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_FieldInfoExtensionMethods.html'
2026-12-18T16:19:28.8537374Z 2026-12-18T11:19:28: Creating report 158/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Tracing.TraceHelper)
2026-12-18T16:19:28.8537757Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/Tracing/TraceHelper.cs' does not exist (any more).
2026-12-18T16:19:28.8559414Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_TraceHelper.html'
2026-12-18T16:19:28.8560093Z 2026-12-18T11:19:28: Creating report 159/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.W3CTraceContext)
2026-12-18T16:19:28.8560343Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/W3CTraceContext.cs' does not exist (any more).
2026-12-18T16:19:28.8560569Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_W3CTraceContext.html'
2026-12-18T16:19:28.8565683Z 2026-12-18T11:19:28: Creating report 160/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.WorkItemDispatcher`1)
2026-12-18T16:19:28.8565949Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/WorkItemDispatcher.cs' does not exist (any more).
2026-12-18T16:19:28.8566667Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_WorkItemDispatcher_1.html'
2026-12-18T16:19:28.8581049Z 2026-12-18T11:19:28: Creating report 161/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.WorkItemDispatcherContext)
2026-12-18T16:19:28.8582642Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/WorkItemDispatcherContext.cs' does not exist (any more).
2026-12-18T16:19:28.8583076Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_WorkItemDispatcherContext.html'
2026-12-18T16:19:28.8617585Z 2026-12-18T11:19:28: Creating report 162/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.WorkItemMetadata)
2026-12-18T16:19:28.8618140Z 2026-12-18T11:19:28: File 'src/DurableTask.Core/WorkItemMetadata.cs' does not exist (any more).
2026-12-18T16:19:28.8618436Z 2026-12-18T11:19:28: Writing report file 'DurableTask.Core_WorkItemMetadata.html'
2026-12-18T16:19:28.8626643Z 2026-12-18T11:19:28: Creating report 163/984 (Assembly: Microsoft.Azure.Functions.Worker, Class: Microsoft.Azure.Functions.Worker.Builder.BootstrapHostBuilder)
2026-12-18T16:19:28.8627062Z 2026-12-18T11:19:28: File 'src/DotNetWorker/Builder/BootstrapHostBuilder.cs' does not exist (any more).
2026-12-18T16:19:28.8627373Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker_BootstrapHostBuilder.html'
2026-12-18T16:19:28.8640940Z 2026-12-18T11:19:28: Creating report 164/984 (Assembly: Microsoft.Azure.Functions.Worker, Class: Microsoft.Azure.Functions.Worker.Builder.FunctionsApplication)
2026-12-18T16:19:28.8641405Z 2026-12-18T11:19:28: File 'src/DotNetWorker/Builder/FunctionsApplication.cs' does not exist (any more).
2026-12-18T16:19:28.8642065Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker_FunctionsApplication.html'
2026-12-18T16:19:28.8652582Z 2026-12-18T11:19:28: Creating report 165/984 (Assembly: Microsoft.Azure.Functions.Worker, Class: Microsoft.Azure.Functions.Worker.Builder.FunctionsApplicationBuilder)
2026-12-18T16:19:28.8653076Z 2026-12-18T11:19:28: File 'src/DotNetWorker/Builder/FunctionsApplicationBuilder.cs' does not exist (any more).
2026-12-18T16:19:28.8653420Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker_FunctionsApplicationBuilder.html'
2026-12-18T16:19:28.8663831Z 2026-12-18T11:19:28: Creating report 166/984 (Assembly: Microsoft.Azure.Functions.Worker, Class: Microsoft.Azure.Functions.Worker.FunctionsWorkerHost)
2026-12-18T16:19:28.8664568Z 2026-12-18T11:19:28: File 'src/DotNetWorker/Hosting/FunctionsWorkerHost.cs' does not exist (any more).
2026-12-18T16:19:28.8665275Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker_FunctionsWorkerHost.html'
2026-12-18T16:19:28.8676519Z 2026-12-18T11:19:28: Creating report 167/984 (Assembly: Microsoft.Azure.Functions.Worker, Class: Microsoft.Extensions.DependencyInjection.ServiceCollectionExtensions)
2026-12-18T16:19:28.8676864Z 2026-12-18T11:19:28: File 'src/DotNetWorker/Hosting/ServiceCollectionExtensions.cs' does not exist (any more).
2026-12-18T16:19:28.8677101Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker_ServiceCollectionExtensions.html'
2026-12-18T16:19:28.8689174Z 2026-12-18T11:19:28: Creating report 168/984 (Assembly: Microsoft.Azure.Functions.Worker, Class: Microsoft.Extensions.Hosting.WorkerHostBuilderExtensions)
2026-12-18T16:19:28.8689551Z 2026-12-18T11:19:28: File 'src/DotNetWorker/Hosting/WorkerHostBuilderExtensions.cs' does not exist (any more).
2026-12-18T16:19:28.8689805Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker_WorkerHostBuilderExtensions.html'
2026-12-18T16:19:28.8704155Z 2026-12-18T11:19:28: Creating report 169/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Configuration.FunctionsWorkerApplicationBuilder)
2026-12-18T16:19:28.8704674Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Hosting/FunctionsWorkerApplicationBuilder.cs' does not exist (any more).
2026-12-18T16:19:28.8712726Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionsWorkerApplicationBuilder.html'
2026-12-18T16:19:28.8773307Z 2026-12-18T11:19:28: Creating report 170/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Context.Features.DefaultBindingFeatureProvider)
2026-12-18T16:19:28.8774431Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Context/Features/DefaultBindingFeatureProvider.cs' does not exist (any more).
2026-12-18T16:19:28.8774895Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultBindingFeatureProvider.html'
2026-12-18T16:19:28.8792677Z 2026-12-18T11:19:28: Creating report 171/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Context.Features.DefaultFunctionInputBindingFeature)
2026-12-18T16:19:28.8793094Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Context/Features/DefaultFunctionInputBindingFeature.cs' does not exist (any more).
2026-12-18T16:19:28.8793397Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultFunctionInputBindingFeature.html'
2026-12-18T16:19:28.8809853Z 2026-12-18T11:19:28: Creating report 172/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Context.Features.DefaultInputConversionFeature)
2026-12-18T16:19:28.8810427Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Context/Features/DefaultInputConversionFeature.cs' does not exist (any more).
2026-12-18T16:19:28.8810898Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultInputConversionFeature.html'
2026-12-18T16:19:28.8824224Z 2026-12-18T11:19:28: Creating report 173/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Context.Features.DefaultInputConversionFeatureProvider)
2026-12-18T16:19:28.8824705Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Context/Features/DefaultInputConversionFeatureProvider.cs' does not exist (any more).
2026-12-18T16:19:28.8825057Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultInputConversionFeatureProvider.html'
2026-12-18T16:19:28.8835916Z 2026-12-18T11:19:28: Creating report 174/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Context.Features.FunctionInputBindingResult)
2026-12-18T16:19:28.8843975Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Context/Features/FunctionInputBindingResult.cs' does not exist (any more).
2026-12-18T16:19:28.8844344Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionInputBindingResult.html'
2026-12-18T16:19:28.8847712Z 2026-12-18T11:19:28: Creating report 175/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.ArrayConverter)
2026-12-18T16:19:28.8848108Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Converters/ArrayConverter.cs' does not exist (any more).
2026-12-18T16:19:28.8848470Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_ArrayConverter.html'
2026-12-18T16:19:28.8860314Z 2026-12-18T11:19:28: Creating report 176/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.CancellationTokenConverter)
2026-12-18T16:19:28.8860695Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Converters/CancellationTokenConverter.cs' does not exist (any more).
2026-12-18T16:19:28.8862000Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_CancellationTokenConverter.html'
2026-12-18T16:19:28.8876620Z 2026-12-18T11:19:28: Creating report 177/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.ConversionResult)
2026-12-18T16:19:28.8881877Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Converters/Converter/ConversionResult.cs' does not exist (any more).
2026-12-18T16:19:28.8882401Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_ConversionResult.html'
2026-12-18T16:19:28.8891321Z 2026-12-18T11:19:28: Creating report 178/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.ConverterContextExtensions)
2026-12-18T16:19:28.8892820Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Converters/Converter/ConverterContextExtensions.cs' does not exist (any more).
2026-12-18T16:19:28.8893155Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_ConverterContextExtensions.html'
2026-12-18T16:19:28.8904205Z 2026-12-18T11:19:28: Creating report 179/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.ConverterFallbackBehaviorAttribute)
2026-12-18T16:19:28.8904539Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Converters/Converter/ConverterFallbackBehaviorAttribute.cs' does not exist (any more).
2026-12-18T16:19:28.8904823Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_ConverterFallbackBehaviorAttribute.html'
2026-12-18T16:19:28.8923020Z 2026-12-18T11:19:28: Creating report 180/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.DateTimeConverter)
2026-12-18T16:19:28.8923409Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Converters/DateTimeConverter.cs' does not exist (any more).
2026-12-18T16:19:28.8923828Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DateTimeConverter.html'
2026-12-18T16:19:28.8941805Z 2026-12-18T11:19:28: Creating report 181/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.DefaultConverterContext)
2026-12-18T16:19:28.8942145Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Converters/Converter/DefaultConverterContext.cs' does not exist (any more).
2026-12-18T16:19:28.8943512Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultConverterContext.html'
2026-12-18T16:19:28.8949247Z 2026-12-18T11:19:28: Creating report 182/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.DefaultConverterContextFactory)
2026-12-18T16:19:28.8949641Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Converters/Converter/DefaultConverterContextFactory.cs' does not exist (any more).
2026-12-18T16:19:28.8949999Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultConverterContextFactory.html'
2026-12-18T16:19:28.8971962Z 2026-12-18T11:19:28: Creating report 183/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.DefaultInputConverterProvider)
2026-12-18T16:19:28.8972909Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Converters/Converter/DefaultInputConverterProvider.cs' does not exist (any more).
2026-12-18T16:19:28.8973234Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultInputConverterProvider.html'
2026-12-18T16:19:28.8973553Z 2026-12-18T11:19:28: Creating report 184/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.FunctionContextConverter)
2026-12-18T16:19:28.8973829Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Converters/FunctionContextConverter.cs' does not exist (any more).
2026-12-18T16:19:28.8974066Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionContextConverter.html'
2026-12-18T16:19:28.8991095Z 2026-12-18T11:19:28: Creating report 185/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.GuidConverter)
2026-12-18T16:19:28.8991548Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Converters/GuidConverter.cs' does not exist (any more).
2026-12-18T16:19:28.8991850Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_GuidConverter.html'
2026-12-18T16:19:28.8999315Z 2026-12-18T11:19:28: Creating report 186/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.InputConverterAttribute)
2026-12-18T16:19:28.9000863Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Converters/Converter/InputConverterAttribute.cs' does not exist (any more).
2026-12-18T16:19:28.9001353Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_InputConverterAttribute.html'
2026-12-18T16:19:28.9017698Z 2026-12-18T11:19:28: Creating report 187/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.JsonPocoConverter)
2026-12-18T16:19:28.9018487Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Converters/JsonPocoConverter.cs' does not exist (any more).
2026-12-18T16:19:28.9018886Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_JsonPocoConverter.html'
2026-12-18T16:19:28.9030891Z 2026-12-18T11:19:28: Creating report 188/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.MemoryConverter)
2026-12-18T16:19:28.9031357Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Converters/MemoryConverter.cs' does not exist (any more).
2026-12-18T16:19:28.9031760Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_MemoryConverter.html'
2026-12-18T16:19:28.9090306Z 2026-12-18T11:19:28: Creating report 189/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.StringToByteConverter)
2026-12-18T16:19:28.9128429Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Converters/StringToByteConverter.cs' does not exist (any more).
2026-12-18T16:19:28.9128818Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_StringToByteConverter.html'
2026-12-18T16:19:28.9129159Z 2026-12-18T11:19:28: Creating report 190/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.SupportedTargetTypeAttribute)
2026-12-18T16:19:28.9129502Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Converters/Converter/SupportedTargetTypeAttribute.cs' does not exist (any more).
2026-12-18T16:19:28.9129820Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_SupportedTargetTypeAttribute.html'
2026-12-18T16:19:28.9130138Z 2026-12-18T11:19:28: Creating report 191/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.TypeConverter)
2026-12-18T16:19:28.9130462Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Converters/TypeConverter.cs' does not exist (any more).
2026-12-18T16:19:28.9130734Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_TypeConverter.html'
2026-12-18T16:19:28.9153876Z 2026-12-18T11:19:28: Creating report 192/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Core.DefaultInputConverterInitializer)
2026-12-18T16:19:28.9154527Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Hosting/DefaultInputConverterInitializer.cs' does not exist (any more).
2026-12-18T16:19:28.9155028Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultInputConverterInitializer.html'
2026-12-18T16:19:28.9155652Z 2026-12-18T11:19:28: Creating report 193/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Core.Diagnostics.Telemetry.NullBaggagePropagator)
2026-12-18T16:19:28.9156256Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Diagnostics/Telemetry/NullBaggagePropagator.cs' does not exist (any more).
2026-12-18T16:19:28.9156757Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_NullBaggagePropagator.html'
2026-12-18T16:19:28.9163561Z 2026-12-18T11:19:28: Creating report 194/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Core.ExceptionExtensions)
2026-12-18T16:19:28.9164042Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/ExceptionExtensions.cs' does not exist (any more).
2026-12-18T16:19:28.9164356Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_ExceptionExtensions.html'
2026-12-18T16:19:28.9179460Z 2026-12-18T11:19:28: Creating report 195/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Core.FunctionMetadata.DefaultFunctionMetadata)
2026-12-18T16:19:28.9180045Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/FunctionMetadata/DefaultFunctionMetadata.cs' does not exist (any more).
2026-12-18T16:19:28.9180590Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultFunctionMetadata.html'
2026-12-18T16:19:28.9195956Z 2026-12-18T11:19:28: Creating report 196/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Core.FunctionMetadata.DefaultFunctionMetadataManager)
2026-12-18T16:19:28.9196426Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/FunctionMetadata/DefaultFunctionMetadataManager.cs' does not exist (any more).
2026-12-18T16:19:28.9196764Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultFunctionMetadataManager.html'
2026-12-18T16:19:28.9216340Z 2026-12-18T11:19:28: Creating report 197/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Core.FunctionMetadata.DefaultRetryOptions)
2026-12-18T16:19:28.9216754Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/FunctionMetadata/DefaultRetryOptions.cs' does not exist (any more).
2026-12-18T16:19:28.9217079Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultRetryOptions.html'
2026-12-18T16:19:28.9217612Z 2026-12-18T11:19:28: Creating report 198/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Core.Invocation.FunctionActivatorExtensions)
2026-12-18T16:19:28.9218455Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Invocation/FunctionActivatorExtensions.cs' does not exist (any more).
2026-12-18T16:19:28.9218713Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionActivatorExtensions.html'
2026-12-18T16:19:28.9230147Z 2026-12-18T11:19:28: Creating report 199/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Core.WorkerExtensionStartupAttribute)
2026-12-18T16:19:28.9230599Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/ExtensionStartup/WorkerExtensionStartupAttribute.cs' does not exist (any more).
2026-12-18T16:19:28.9230957Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_WorkerExtensionStartupAttribute.html'
2026-12-18T16:19:28.9245394Z 2026-12-18T11:19:28: Creating report 200/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Core.WorkerExtensionStartupCodeExecutorInfoAttribute)
2026-12-18T16:19:28.9245743Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/ExtensionStartup/WorkerExtensionStartupCodeExecutorInfoAttribute.cs' does not exist (any more).
2026-12-18T16:19:28.9246006Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_WorkerExtensionStartupCodeExecutorInfoAttribute.html'
2026-12-18T16:19:28.9254344Z 2026-12-18T11:19:28: Creating report 201/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.DefaultBindingCache`1)
2026-12-18T16:19:28.9254637Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Context/DefaultBindingCache.cs' does not exist (any more).
2026-12-18T16:19:28.9254884Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultBindingCache_1.html'
2026-12-18T16:19:28.9265116Z 2026-12-18T11:19:28: Creating report 202/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.DefaultBindingContext)
2026-12-18T16:19:28.9265499Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Context/DefaultBindingContext.cs' does not exist (any more).
2026-12-18T16:19:28.9265850Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultBindingContext.html'
2026-12-18T16:19:28.9280605Z 2026-12-18T11:19:28: Creating report 203/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.DefaultFunctionActivator)
2026-12-18T16:19:28.9281716Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Invocation/DefaultFunctionActivator.cs' does not exist (any more).
2026-12-18T16:19:28.9281964Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultFunctionActivator.html'
2026-12-18T16:19:28.9292954Z 2026-12-18T11:19:28: Creating report 204/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.DefaultFunctionContext)
2026-12-18T16:19:28.9295039Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Context/DefaultFunctionContext.cs' does not exist (any more).
2026-12-18T16:19:28.9295378Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultFunctionContext.html'
2026-12-18T16:19:28.9310700Z 2026-12-18T11:19:28: Creating report 205/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.DefaultInputBindingData`1)
2026-12-18T16:19:28.9348635Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/OutputBindings/DefaultInputBindingData.cs' does not exist (any more).
2026-12-18T16:19:28.9348932Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultInputBindingData_1.html'
2026-12-18T16:19:28.9349303Z 2026-12-18T11:19:28: Creating report 206/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.DefaultInvocationFeaturesFactory)
2026-12-18T16:19:28.9349608Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Context/Features/DefaultInvocationFeaturesFactory.cs' does not exist (any more).
2026-12-18T16:19:28.9349922Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultInvocationFeaturesFactory.html'
2026-12-18T16:19:28.9350327Z 2026-12-18T11:19:28: Creating report 207/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.DefaultInvocationResult)
2026-12-18T16:19:28.9350741Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Invocation/DefaultInvocationResult.cs' does not exist (any more).
2026-12-18T16:19:28.9351098Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultInvocationResult.html'
2026-12-18T16:19:28.9360810Z 2026-12-18T11:19:28: Creating report 208/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.DefaultInvocationResult`1)
2026-12-18T16:19:28.9361282Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Invocation/DefaultInvocationResult.cs' does not exist (any more).
2026-12-18T16:19:28.9365130Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultInvocationResult_1.html'
2026-12-18T16:19:28.9381759Z 2026-12-18T11:19:28: Creating report 209/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.DefaultOutputBindingData`1)
2026-12-18T16:19:28.9382091Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/OutputBindings/DefaultOutputBindingData.cs' does not exist (any more).
2026-12-18T16:19:28.9382540Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultOutputBindingData_1.html'
2026-12-18T16:19:28.9388151Z 2026-12-18T11:19:28: Creating report 210/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.DefaultTraceContext)
2026-12-18T16:19:28.9388774Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Context/DefaultTraceContext.cs' does not exist (any more).
2026-12-18T16:19:28.9389145Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultTraceContext.html'
2026-12-18T16:19:28.9400357Z 2026-12-18T11:19:28: Creating report 211/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Diagnostics.TelemetryProvider)
2026-12-18T16:19:28.9401117Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Diagnostics/Telemetry/TelemetryProvider.cs' does not exist (any more).
2026-12-18T16:19:28.9401847Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_TelemetryProvider.html'
2026-12-18T16:19:28.9412914Z 2026-12-18T11:19:28: Creating report 212/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Diagnostics.TelemetryProviderV1_17_0)
2026-12-18T16:19:28.9413514Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Diagnostics/Telemetry/TelemetryProviderV1_17_0.cs' does not exist (any more).
2026-12-18T16:19:28.9413764Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_TelemetryProviderV1_17_0.html'
2026-12-18T16:19:28.9425405Z 2026-12-18T11:19:28: Creating report 213/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Diagnostics.TelemetryProviderV1_37_0)
2026-12-18T16:19:28.9425721Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Diagnostics/Telemetry/TelemetryProviderV1_37_0.cs' does not exist (any more).
2026-12-18T16:19:28.9426010Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_TelemetryProviderV1_37_0.html'
2026-12-18T16:19:28.9440157Z 2026-12-18T11:19:28: Creating report 214/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Diagnostics.TraceConstants)
2026-12-18T16:19:28.9440518Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Diagnostics/TraceConstants.cs' does not exist (any more).
2026-12-18T16:19:28.9440911Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_TraceConstants.html'
2026-12-18T16:19:28.9449889Z 2026-12-18T11:19:28: Creating report 215/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.FunctionContext)
2026-12-18T16:19:28.9450201Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Context/FunctionContext.cs' does not exist (any more).
2026-12-18T16:19:28.9450461Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionContext.html'
2026-12-18T16:19:28.9463256Z 2026-12-18T11:19:28: Creating report 216/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.FunctionContextBindingFeatureExtensions)
2026-12-18T16:19:28.9464179Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Context/FunctionContextBindingFeatureExtensions.cs' does not exist (any more).
2026-12-18T16:19:28.9464797Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionContextBindingFeatureExtensions.html'
2026-12-18T16:19:28.9479273Z 2026-12-18T11:19:28: Creating report 217/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.FunctionContextFunctionBindingExtensions)
2026-12-18T16:19:28.9479795Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Context/FunctionContextFunctionBindingExtensions.cs' does not exist (any more).
2026-12-18T16:19:28.9480212Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionContextFunctionBindingExtensions.html'
2026-12-18T16:19:28.9498293Z 2026-12-18T11:19:28: Creating report 218/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.FunctionContextHttpRequestExtensions)
2026-12-18T16:19:28.9498740Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Context/FunctionContextHttpRequestExtensions.cs' does not exist (any more).
2026-12-18T16:19:28.9499081Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionContextHttpRequestExtensions.html'
2026-12-18T16:19:28.9530313Z 2026-12-18T11:19:28: Creating report 219/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.FunctionContextLoggerExtensions)
2026-12-18T16:19:28.9530792Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Context/FunctionContextLoggerExtensions.cs' does not exist (any more).
2026-12-18T16:19:28.9531144Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionContextLoggerExtensions.html'
2026-12-18T16:19:28.9531847Z 2026-12-18T11:19:28: Creating report 220/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.FunctionInputConverterException)
2026-12-18T16:19:28.9532125Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Diagnostics/Exceptions/FunctionInputConverterException.cs' does not exist (any more).
2026-12-18T16:19:28.9532500Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionInputConverterException.html'
2026-12-18T16:19:28.9543834Z 2026-12-18T11:19:28: Creating report 221/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.FunctionParameter)
2026-12-18T16:19:28.9549210Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Definition/FunctionParameter.cs' does not exist (any more).
2026-12-18T16:19:28.9549584Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionParameter.html'
2026-12-18T16:19:28.9569447Z 2026-12-18T11:19:28: Creating report 222/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.FunctionsApplication)
2026-12-18T16:19:28.9570564Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/FunctionsApplication.cs' does not exist (any more).
2026-12-18T16:19:28.9571426Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/FunctionsApplication.Log.cs' does not exist (any more).
2026-12-18T16:19:28.9571860Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionsApplication.html'
2026-12-18T16:19:28.9580578Z 2026-12-18T11:19:28: Creating report 223/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.FunctionWorkerException)
2026-12-18T16:19:28.9581065Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Diagnostics/Exceptions/FunctionWorkerException.cs' does not exist (any more).
2026-12-18T16:19:28.9581455Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionWorkerException.html'
2026-12-18T16:19:28.9598376Z 2026-12-18T11:19:28: Creating report 224/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Http.DefaultHttpRequestDataFeature)
2026-12-18T16:19:28.9598831Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Http/DefaultHttpRequestDataFeature.cs' does not exist (any more).
2026-12-18T16:19:28.9599193Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultHttpRequestDataFeature.html'
2026-12-18T16:19:28.9616458Z 2026-12-18T11:19:28: Creating report 225/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Http.HttpCookie)
2026-12-18T16:19:28.9616869Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Http/HttpCookie.cs' does not exist (any more).
2026-12-18T16:19:28.9617101Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_HttpCookie.html'
2026-12-18T16:19:28.9630829Z 2026-12-18T11:19:28: Creating report 226/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Http.HttpHeadersCollection)
2026-12-18T16:19:28.9631193Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Http/HttpHeadersCollection.cs' does not exist (any more).
2026-12-18T16:19:28.9631429Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_HttpHeadersCollection.html'
2026-12-18T16:19:28.9660653Z 2026-12-18T11:19:28: Creating report 227/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Http.HttpRequestData)
2026-12-18T16:19:28.9661109Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Http/HttpRequestData.cs' does not exist (any more).
2026-12-18T16:19:28.9661675Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_HttpRequestData.html'
2026-12-18T16:19:28.9689557Z 2026-12-18T11:19:28: Creating report 228/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Http.HttpRequestDataExtensions)
2026-12-18T16:19:28.9717808Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Http/HttpRequestDataExtensions.cs' does not exist (any more).
2026-12-18T16:19:28.9718223Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_HttpRequestDataExtensions.html'
2026-12-18T16:19:28.9718835Z 2026-12-18T11:19:28: Creating report 229/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Http.HttpResponseData)
2026-12-18T16:19:28.9719387Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Http/HttpResponseData.cs' does not exist (any more).
2026-12-18T16:19:28.9719616Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_HttpResponseData.html'
2026-12-18T16:19:28.9719895Z 2026-12-18T11:19:28: Creating report 230/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Http.HttpResponseDataExtensions)
2026-12-18T16:19:28.9720154Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Http/HttpResponseDataExtensions.cs' does not exist (any more).
2026-12-18T16:19:28.9720404Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_HttpResponseDataExtensions.html'
2026-12-18T16:19:28.9724042Z 2026-12-18T11:19:28: Creating report 231/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.InitializationResponse)
2026-12-18T16:19:28.9724414Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/InitializationResponse.cs' does not exist (any more).
2026-12-18T16:19:28.9724649Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_InitializationResponse.html'
2026-12-18T16:19:28.9737379Z 2026-12-18T11:19:28: Creating report 232/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.InputConverterCollection)
2026-12-18T16:19:28.9737869Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Hosting/InputConverterCollection.cs' does not exist (any more).
2026-12-18T16:19:28.9738310Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_InputConverterCollection.html'
2026-12-18T16:19:28.9749509Z 2026-12-18T11:19:28: Creating report 233/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Invocation.DefaultFunctionExecutor)
2026-12-18T16:19:28.9750327Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Invocation/DefaultFunctionExecutor.cs' does not exist (any more).
2026-12-18T16:19:28.9750716Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Invocation/DefaultFunctionExecutor.Log.cs' does not exist (any more).
2026-12-18T16:19:28.9751063Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultFunctionExecutor.html'
2026-12-18T16:19:28.9763336Z 2026-12-18T11:19:28: Creating report 234/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Invocation.DefaultFunctionInvoker`2)
2026-12-18T16:19:28.9763748Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Invocation/DefaultFunctionInvoker.cs' does not exist (any more).
2026-12-18T16:19:28.9764132Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultFunctionInvoker_2.html'
2026-12-18T16:19:28.9775921Z 2026-12-18T11:19:28: Creating report 235/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Invocation.DefaultFunctionInvokerFactory)
2026-12-18T16:19:28.9777377Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Invocation/DefaultFunctionInvokerFactory.cs' does not exist (any more).
2026-12-18T16:19:28.9777689Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultFunctionInvokerFactory.html'
2026-12-18T16:19:28.9799231Z 2026-12-18T11:19:28: Creating report 236/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Invocation.DefaultMethodInfoLocator)
2026-12-18T16:19:28.9799701Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Invocation/DefaultMethodInfoLocator.cs' does not exist (any more).
2026-12-18T16:19:28.9800531Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/obj/Release/net10.0/System.Text.RegularExpressions.Generator/System.Text.RegularExpressions.Generator.RegexGenerator/RegexGenerator.g.cs' does not exist (any more).
2026-12-18T16:19:28.9801057Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultMethodInfoLocator.html'
2026-12-18T16:19:28.9814646Z 2026-12-18T11:19:28: Creating report 237/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Invocation.DefaultMethodInvokerFactory)
2026-12-18T16:19:28.9815063Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Invocation/DefaultMethodInvokerFactory.cs' does not exist (any more).
2026-12-18T16:19:28.9815435Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultMethodInvokerFactory.html'
2026-12-18T16:19:28.9827575Z 2026-12-18T11:19:28: Creating report 238/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Invocation.MethodInvokerWithReturnValue`2)
2026-12-18T16:19:28.9828240Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Invocation/MethodInvokerWithReturnValue.cs' does not exist (any more).
2026-12-18T16:19:28.9828575Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_MethodInvokerWithReturnValue_2.html'
2026-12-18T16:19:28.9846652Z 2026-12-18T11:19:28: Creating report 239/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Invocation.TaskMethodInvoker`2)
2026-12-18T16:19:28.9846936Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Invocation/TaskMethodInvoker.cs' does not exist (any more).
2026-12-18T16:19:28.9847187Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_TaskMethodInvoker_2.html'
2026-12-18T16:19:28.9859686Z 2026-12-18T11:19:28: Creating report 240/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Invocation.VoidMethodInvoker`2)
2026-12-18T16:19:28.9860017Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Invocation/VoidMethodInvoker.cs' does not exist (any more).
2026-12-18T16:19:28.9860284Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_VoidMethodInvoker_2.html'
2026-12-18T16:19:28.9913470Z 2026-12-18T11:19:28: Creating report 241/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Invocation.VoidTaskMethodInvoker`2)
2026-12-18T16:19:28.9913971Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Invocation/VoidTaskMethodInvoker.cs' does not exist (any more).
2026-12-18T16:19:28.9914292Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_VoidTaskMethodInvoker_2.html'
2026-12-18T16:19:28.9953970Z 2026-12-18T11:19:28: Creating report 242/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.InvocationFeatures)
2026-12-18T16:19:28.9954596Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Context/Features/InvocationFeatures.cs' does not exist (any more).
2026-12-18T16:19:28.9954947Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_InvocationFeatures.html'
2026-12-18T16:19:28.9955382Z 2026-12-18T11:19:28: Creating report 243/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.InvocationsFeaturesExtensions)
2026-12-18T16:19:28.9956257Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Context/Features/InvocationFeaturesExtensions.cs' does not exist (any more).
2026-12-18T16:19:28.9957377Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_InvocationsFeaturesExtensions.html'
2026-12-18T16:19:28.9973088Z 2026-12-18T11:19:28: Creating report 244/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Logging.ApplicationInsights.LogConstants)
2026-12-18T16:19:28.9973482Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Logging/LogConstants.cs' does not exist (any more).
2026-12-18T16:19:28.9973962Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_LogConstants.html'
2026-12-18T16:19:28.9986424Z 2026-12-18T11:19:28: Creating report 245/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Logging.NullLogWriter)
2026-12-18T16:19:28.9987327Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Logging/NullLogWriter.cs' does not exist (any more).
2026-12-18T16:19:28.9987705Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_NullLogWriter.html'
2026-12-18T16:19:29.0007985Z 2026-12-18T11:19:28: Creating report 246/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Logging.WorkerLogger)
2026-12-18T16:19:29.0008309Z 2026-12-18T11:19:28: File 'src/DotNetWorker.Core/Logging/WorkerLogger.cs' does not exist (any more).
2026-12-18T16:19:29.0011329Z 2026-12-18T11:19:28: Writing report file 'Microsoft.Azure.Functions.Worker.Core_WorkerLogger.html'
2026-12-18T16:19:29.0027638Z 2026-12-18T11:19:29: Creating report 247/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Logging.WorkerLoggerProvider)
2026-12-18T16:19:29.0028178Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Core/Logging/WorkerLoggerProvider.cs' does not exist (any more).
2026-12-18T16:19:29.0028612Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Core_WorkerLoggerProvider.html'
2026-12-18T16:19:29.0041896Z 2026-12-18T11:19:29: Creating report 248/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.NullFunctionActivator)
2026-12-18T16:19:29.0042734Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Core/NullFunctionActivator.cs' does not exist (any more).
2026-12-18T16:19:29.0043359Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Core_NullFunctionActivator.html'
2026-12-18T16:19:29.0056525Z 2026-12-18T11:19:29: Creating report 249/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.ObjectDisposedThrowHelper)
2026-12-18T16:19:29.0058778Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Core/Helpers/ThrowHelpers/ObjectDisposedThrowHelper.cs' does not exist (any more).
2026-12-18T16:19:29.0064330Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Core_ObjectDisposedThrowHelper.html'
2026-12-18T16:19:29.0074506Z 2026-12-18T11:19:29: Creating report 250/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.OutputBindings.DefaultOutputBindingsInfoProvider)
2026-12-18T16:19:29.0078304Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Core/OutputBindings/DefaultOutputBindingsInfoProvider.cs' does not exist (any more).
2026-12-18T16:19:29.0078592Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultOutputBindingsInfoProvider.html'
2026-12-18T16:19:29.0086036Z 2026-12-18T11:19:29: Creating report 251/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.OutputBindings.EmptyOutputBindingsInfo)
2026-12-18T16:19:29.0086478Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Core/OutputBindings/EmptyOutputBindingsInfo.cs' does not exist (any more).
2026-12-18T16:19:29.0087285Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Core_EmptyOutputBindingsInfo.html'
2026-12-18T16:19:29.0098707Z 2026-12-18T11:19:29: Creating report 252/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.OutputBindings.MethodReturnOutputBindingsInfo)
2026-12-18T16:19:29.0099054Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Core/OutputBindings/MethodReturnOutputBindingsInfo.cs' does not exist (any more).
2026-12-18T16:19:29.0099312Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Core_MethodReturnOutputBindingsInfo.html'
2026-12-18T16:19:29.0113342Z 2026-12-18T11:19:29: Creating report 253/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.OutputBindings.OutputBindingsMiddleware)
2026-12-18T16:19:29.0118717Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Core/OutputBindings/OutputBindingsMiddleware.cs' does not exist (any more).
2026-12-18T16:19:29.0119100Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Core_OutputBindingsMiddleware.html'
2026-12-18T16:19:29.0158199Z 2026-12-18T11:19:29: Creating report 254/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.OutputBindings.PropertyOutputBindingsInfo)
2026-12-18T16:19:29.0158652Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Core/OutputBindings/PropertyOutputBindingsInfo.cs' does not exist (any more).
2026-12-18T16:19:29.0158983Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Core_PropertyOutputBindingsInfo.html'
2026-12-18T16:19:29.0159345Z 2026-12-18T11:19:29: Creating report 255/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Pipeline.DefaultFunctionContextFactory)
2026-12-18T16:19:29.0159719Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Core/Context/DefaultFunctionContextFactory.cs' does not exist (any more).
2026-12-18T16:19:29.0160051Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultFunctionContextFactory.html'
2026-12-18T16:19:29.0172752Z 2026-12-18T11:19:29: Creating report 256/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Pipeline.DefaultInvocationPipelineBuilder`1)
2026-12-18T16:19:29.0173254Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Core/Pipeline/DefaultInvocationPipelineBuilder.cs' does not exist (any more).
2026-12-18T16:19:29.0173551Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultInvocationPipelineBuilder_1.html'
2026-12-18T16:19:29.0185936Z 2026-12-18T11:19:29: Creating report 257/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Pipeline.FunctionExecutionMiddleware)
2026-12-18T16:19:29.0186408Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Core/Pipeline/FunctionExecutionMiddleware.cs' does not exist (any more).
2026-12-18T16:19:29.0186831Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionExecutionMiddleware.html'
2026-12-18T16:19:29.0198449Z 2026-12-18T11:19:29: Creating report 258/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.TraceContext)
2026-12-18T16:19:29.0199053Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Core/Context/TraceContext.cs' does not exist (any more).
2026-12-18T16:19:29.0199405Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Core_TraceContext.html'
2026-12-18T16:19:29.0212387Z 2026-12-18T11:19:29: Creating report 259/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.WorkerHostedService)
2026-12-18T16:19:29.0212705Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Core/WorkerHostedService.cs' does not exist (any more).
2026-12-18T16:19:29.0212934Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Core_WorkerHostedService.html'
2026-12-18T16:19:29.0223230Z 2026-12-18T11:19:29: Creating report 260/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.WorkerInformation)
2026-12-18T16:19:29.0223672Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Core/WorkerInformation.cs' does not exist (any more).
2026-12-18T16:19:29.0224004Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Core_WorkerInformation.html'
2026-12-18T16:19:29.0235926Z 2026-12-18T11:19:29: Creating report 261/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.WorkerMessage)
2026-12-18T16:19:29.0236402Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Core/Diagnostics/WorkerMessage.cs' does not exist (any more).
2026-12-18T16:19:29.0237038Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Core_WorkerMessage.html'
2026-12-18T16:19:29.0254140Z 2026-12-18T11:19:29: Creating report 262/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.WorkerOptions)
2026-12-18T16:19:29.0255169Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Core/Hosting/WorkerOptions.cs' does not exist (any more).
2026-12-18T16:19:29.0255398Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Core_WorkerOptions.html'
2026-12-18T16:19:29.0267538Z 2026-12-18T11:19:29: Creating report 263/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Extensions.DependencyInjection.ServiceCollectionExtensions)
2026-12-18T16:19:29.0268006Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Core/Hosting/ServiceCollectionExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.0268324Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Core_ServiceCollectionExtensions.html'
2026-12-18T16:19:29.0283355Z 2026-12-18T11:19:29: Creating report 264/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Extensions.Hosting.CoreWorkerHostBuilderExtensions)
2026-12-18T16:19:29.0283857Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Core/Hosting/CoreWorkerHostBuilderExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.0284114Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Core_CoreWorkerHostBuilderExtensions.html'
2026-12-18T16:19:29.0294364Z 2026-12-18T11:19:29: Creating report 265/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Extensions.Hosting.MiddlewareWorkerApplicationBuilderExtensions)
2026-12-18T16:19:29.0294712Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Core/Hosting/WorkerMiddlewareWorkerApplicationBuilderExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.0294984Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Core_MiddlewareWorkerApplicationBuilderExtensions.html'
2026-12-18T16:19:29.0309213Z 2026-12-18T11:19:29: Creating report 266/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Extensions.Logging.FunctionsLoggerExtensions)
2026-12-18T16:19:29.0309549Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Core/Logging/FunctionsLoggerExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.0309796Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionsLoggerExtensions.html'
2026-12-18T16:19:29.0320709Z 2026-12-18T11:19:29: Creating report 267/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: StartupHook)
2026-12-18T16:19:29.0321023Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Core/StartupHook.cs' does not exist (any more).
2026-12-18T16:19:29.0321329Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Core_StartupHook.html'
2026-12-18T16:19:29.0332941Z 2026-12-18T11:19:29: Creating report 268/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: System.Text.RegularExpressions.Generated)
2026-12-18T16:19:29.0333749Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Core/obj/Release/net10.0/System.Text.RegularExpressions.Generator/System.Text.RegularExpressions.Generator.RegexGenerator/RegexGenerator.g.cs' does not exist (any more).
2026-12-18T16:19:29.0334467Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Core_Generated.html'
2026-12-18T16:19:29.0359003Z 2026-12-18T11:19:29: Creating report 269/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: System.Text.RegularExpressions.Generated.<RegexGenerator_g>F3C7A7B2F9DB258BF0A7063BB5503AA92C8B65F02726391D66D53F7A6E09382AA__EntryPointRegex_0)
2026-12-18T16:19:29.0359608Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Core/obj/Release/net10.0/System.Text.RegularExpressions.Generator/System.Text.RegularExpressions.Generator.RegexGenerator/RegexGenerator.g.cs' does not exist (any more).
2026-12-18T16:19:29.0360136Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Core__RegexGenera391D66D53F7A6E09382AA__EntryPointRegex_0.html'
2026-12-18T16:19:29.0361246Z 2026-12-18T11:19:29: Creating report 270/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions, Class: Microsoft.Azure.Functions.Worker.ExponentialBackoffRetryAttribute)
2026-12-18T16:19:29.0361910Z 2026-12-18T11:19:29: File 'Worker.Extensions.Abstractions/src/ExponentialBackoffRetryAttribute.cs' does not exist (any more).
2026-12-18T16:19:29.0362925Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Abstractions_ExponentialBackoffRetryAttribute.html'
2026-12-18T16:19:29.0380990Z 2026-12-18T11:19:29: Creating report 271/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions, Class: Microsoft.Azure.Functions.Worker.Extensions.Abstractions.BindingAttribute)
2026-12-18T16:19:29.0381712Z 2026-12-18T11:19:29: File 'Worker.Extensions.Abstractions/src/BindingAttribute.cs' does not exist (any more).
2026-12-18T16:19:29.0382178Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Abstractions_BindingAttribute.html'
2026-12-18T16:19:29.0397482Z 2026-12-18T11:19:29: Creating report 272/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions, Class: Microsoft.Azure.Functions.Worker.Extensions.Abstractions.BindingCapabilitiesAttribute)
2026-12-18T16:19:29.0397939Z 2026-12-18T11:19:29: File 'Worker.Extensions.Abstractions/src/BindingCapabilitiesAttribute.cs' does not exist (any more).
2026-12-18T16:19:29.0398378Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Abstractions_BindingCapabilitiesAttribute.html'
2026-12-18T16:19:29.0398772Z 2026-12-18T11:19:29: Creating report 273/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions, Class: Microsoft.Azure.Functions.Worker.Extensions.Abstractions.BindingPropertyNameAttribute)
2026-12-18T16:19:29.0399151Z 2026-12-18T11:19:29: File 'Worker.Extensions.Abstractions/src/BindingPropertyNameAttribute.cs' does not exist (any more).
2026-12-18T16:19:29.0399482Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Abstractions_BindingPropertyNameAttribute.html'
2026-12-18T16:19:29.0467092Z 2026-12-18T11:19:29: Creating report 274/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions, Class: Microsoft.Azure.Functions.Worker.Extensions.Abstractions.DefaultValueAttribute)
2026-12-18T16:19:29.0472642Z 2026-12-18T11:19:29: File 'Worker.Extensions.Abstractions/src/DefaultValueAttribute.cs' does not exist (any more).
2026-12-18T16:19:29.0473569Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Abstractions_DefaultValueAttribute.html'
2026-12-18T16:19:29.0474166Z 2026-12-18T11:19:29: Creating report 275/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions, Class: Microsoft.Azure.Functions.Worker.Extensions.Abstractions.ExtensionInformationAttribute)
2026-12-18T16:19:29.0474674Z 2026-12-18T11:19:29: File 'Worker.Extensions.Abstractions/src/ExtensionInformationAttribute.cs' does not exist (any more).
2026-12-18T16:19:29.0475102Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Abstractions_ExtensionInformationAttribute.html'
2026-12-18T16:19:29.0508561Z 2026-12-18T11:19:29: Creating report 276/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions, Class: Microsoft.Azure.Functions.Worker.Extensions.Abstractions.InputBindingAttribute)
2026-12-18T16:19:29.0508967Z 2026-12-18T11:19:29: File 'Worker.Extensions.Abstractions/src/InputBindingAttribute.cs' does not exist (any more).
2026-12-18T16:19:29.0509400Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Abstractions_InputBindingAttribute.html'
2026-12-18T16:19:29.0511703Z 2026-12-18T11:19:29: Creating report 277/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions, Class: Microsoft.Azure.Functions.Worker.Extensions.Abstractions.OutputBindingAttribute)
2026-12-18T16:19:29.0512719Z 2026-12-18T11:19:29: File 'Worker.Extensions.Abstractions/src/OutputBindingAttribute.cs' does not exist (any more).
2026-12-18T16:19:29.0513120Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Abstractions_OutputBindingAttribute.html'
2026-12-18T16:19:29.0535840Z 2026-12-18T11:19:29: Creating report 278/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions, Class: Microsoft.Azure.Functions.Worker.Extensions.Abstractions.TriggerBindingAttribute)
2026-12-18T16:19:29.0536387Z 2026-12-18T11:19:29: File 'Worker.Extensions.Abstractions/src/TriggerBindingAttribute.cs' does not exist (any more).
2026-12-18T16:19:29.0536791Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Abstractions_TriggerBindingAttribute.html'
2026-12-18T16:19:29.0570103Z 2026-12-18T11:19:29: Creating report 279/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions, Class: Microsoft.Azure.Functions.Worker.FixedDelayRetryAttribute)
2026-12-18T16:19:29.0570568Z 2026-12-18T11:19:29: File 'Worker.Extensions.Abstractions/src/FixedDelayRetryAttribute.cs' does not exist (any more).
2026-12-18T16:19:29.0572788Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Abstractions_FixedDelayRetryAttribute.html'
2026-12-18T16:19:29.0576546Z 2026-12-18T11:19:29: Creating report 280/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions, Class: Microsoft.Azure.Functions.Worker.FunctionAttribute)
2026-12-18T16:19:29.0576849Z 2026-12-18T11:19:29: File 'Worker.Extensions.Abstractions/src/FunctionAttribute.cs' does not exist (any more).
2026-12-18T16:19:29.0577090Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Abstractions_FunctionAttribute.html'
2026-12-18T16:19:29.0589683Z 2026-12-18T11:19:29: Creating report 281/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions, Class: Microsoft.Azure.Functions.Worker.RetryAttribute)
2026-12-18T16:19:29.0590133Z 2026-12-18T11:19:29: File 'Worker.Extensions.Abstractions/src/RetryAttribute.cs' does not exist (any more).
2026-12-18T16:19:29.0590458Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Abstractions_RetryAttribute.html'
2026-12-18T16:19:29.0604390Z 2026-12-18T11:19:29: Creating report 282/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.ActivityTriggerAttribute)
2026-12-18T16:19:29.0604752Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/ActivityTriggerAttribute.cs' does not exist (any more).
2026-12-18T16:19:29.0605000Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_ActivityTriggerAttribute.html'
2026-12-18T16:19:29.0613700Z 2026-12-18T11:19:29: Creating report 283/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.DurableClientAttribute)
2026-12-18T16:19:29.0614292Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/DurableClientAttribute.cs' does not exist (any more).
2026-12-18T16:19:29.0614907Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableClientAttribute.html'
2026-12-18T16:19:29.0625336Z 2026-12-18T11:19:29: Creating report 284/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.DurableTaskClientExtensions)
2026-12-18T16:19:29.0633383Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/DurableTaskClientExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.0633859Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableTaskClientExtensions.html'
2026-12-18T16:19:29.0638960Z 2026-12-18T11:19:29: Creating report 285/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.EntityTriggerAttribute)
2026-12-18T16:19:29.0639558Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/EntityTriggerAttribute.cs' does not exist (any more).
2026-12-18T16:19:29.0639876Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_EntityTriggerAttribute.html'
2026-12-18T16:19:29.0678105Z 2026-12-18T11:19:29: Creating report 286/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.ActivityInputConverter)
2026-12-18T16:19:29.0678578Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/ActivityInputConverter.cs' does not exist (any more).
2026-12-18T16:19:29.0678910Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_ActivityInputConverter.html'
2026-12-18T16:19:29.0698830Z 2026-12-18T11:19:29: Creating report 287/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.DurableTaskClientConverter)
2026-12-18T16:19:29.0699380Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/DurableTaskClientConverter.cs' does not exist (any more).
2026-12-18T16:19:29.0699757Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableTaskClientConverter.html'
2026-12-18T16:19:29.0714013Z 2026-12-18T11:19:29: Creating report 288/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.DurableTaskExtensionStartup)
2026-12-18T16:19:29.0714339Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/DurableTaskExtensionStartup.cs' does not exist (any more).
2026-12-18T16:19:29.0714592Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableTaskExtensionStartup.html'
2026-12-18T16:19:29.0727978Z 2026-12-18T11:19:29: Creating report 289/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.DurableTaskFunctionsMiddleware)
2026-12-18T16:19:29.0728593Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/DurableTaskFunctionsMiddleware.cs' does not exist (any more).
2026-12-18T16:19:29.0729026Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableTaskFunctionsMiddleware.html'
2026-12-18T16:19:29.0740072Z 2026-12-18T11:19:29: Creating report 290/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.Exceptions.DurableSerializationException)
2026-12-18T16:19:29.0740639Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/Exceptions/DurableSerializationException.cs' does not exist (any more).
2026-12-18T16:19:29.0741077Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableSerializationException.html'
2026-12-18T16:19:29.0754588Z 2026-12-18T11:19:29: Creating report 291/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.Execution.DurableFunctionExecutor)
2026-12-18T16:19:29.0755246Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/Execution/DurableFunctionExecutor.Activity.cs' does not exist (any more).
2026-12-18T16:19:29.0756935Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/Execution/DurableFunctionExecutor.cs' does not exist (any more).
2026-12-18T16:19:29.0757224Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/Execution/DurableFunctionExecutor.Entity.cs' does not exist (any more).
2026-12-18T16:19:29.0757519Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/Execution/DurableFunctionExecutor.Orchestration.cs' does not exist (any more).
2026-12-18T16:19:29.0757787Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableFunctionExecutor.html'
2026-12-18T16:19:29.0770165Z 2026-12-18T11:19:29: Creating report 292/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.Execution.DurableFunctionMetadata)
2026-12-18T16:19:29.0770619Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/Execution/DurableFunctionMetadata.cs' does not exist (any more).
2026-12-18T16:19:29.0771162Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableFunctionMetadata.html'
2026-12-18T16:19:29.0809138Z 2026-12-18T11:19:29: Creating report 293/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.Execution.DurableMetadataTransformer)
2026-12-18T16:19:29.0809861Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/Execution/DurableMetadataTransformer.cs' does not exist (any more).
2026-12-18T16:19:29.0810169Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableMetadataTransformer.html'
2026-12-18T16:19:29.0822950Z 2026-12-18T11:19:29: Creating report 294/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.Execution.DurableTaskRegistryExtensions)
2026-12-18T16:19:29.0823583Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/Execution/DurableTaskRegistryExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.0823973Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableTaskRegistryExtensions.html'
2026-12-18T16:19:29.0837848Z 2026-12-18T11:19:29: Creating report 295/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.Execution.DurableWorkerBuilderExtensions)
2026-12-18T16:19:29.0838242Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/Execution/DurableWorkerBuilderExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.0838548Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableWorkerBuilderExtensions.html'
2026-12-18T16:19:29.0864776Z 2026-12-18T11:19:29: Creating report 296/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.Execution.WrapperOrchestrator)
2026-12-18T16:19:29.0865253Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/Execution/WrapperOrchestrator.cs' does not exist (any more).
2026-12-18T16:19:29.0865949Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_WrapperOrchestrator.html'
2026-12-18T16:19:29.0879919Z 2026-12-18T11:19:29: Creating report 297/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.FunctionContextExtensions)
2026-12-18T16:19:29.0880324Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/FunctionContextExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.0880617Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_FunctionContextExtensions.html'
2026-12-18T16:19:29.0894319Z 2026-12-18T11:19:29: Creating report 298/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.FunctionsDurableClientProvider)
2026-12-18T16:19:29.0894764Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/FunctionsDurableClientProvider.cs' does not exist (any more).
2026-12-18T16:19:29.0895458Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/FunctionsDurableClientProvider.net6.cs' does not exist (any more).
2026-12-18T16:19:29.0895862Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_FunctionsDurableClientProvider.html'
2026-12-18T16:19:29.0908749Z 2026-12-18T11:19:29: Creating report 299/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.FunctionsOrchestrationContext)
2026-12-18T16:19:29.0909195Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/FunctionsOrchestrationContext.cs' does not exist (any more).
2026-12-18T16:19:29.0909656Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/FunctionsOrchestrationContext.EntityFeature.cs' does not exist (any more).
2026-12-18T16:19:29.0909947Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/FunctionsOrchestrationContext.InputConverter.cs' does not exist (any more).
2026-12-18T16:19:29.0934128Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_FunctionsOrchestrationContext.html'
2026-12-18T16:19:29.0934600Z 2026-12-18T11:19:29: Creating report 300/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.FunctionsOrchestrator)
2026-12-18T16:19:29.0934994Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/Execution/FunctionsOrchestrator.cs' does not exist (any more).
2026-12-18T16:19:29.0941676Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_FunctionsOrchestrator.html'
2026-12-18T16:19:29.0942801Z 2026-12-18T11:19:29: Creating report 301/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.Http.DurableHttpRequest)
2026-12-18T16:19:29.0943272Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/HTTP/DurableHttpRequest.cs' does not exist (any more).
2026-12-18T16:19:29.0943540Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableHttpRequest.html'
2026-12-18T16:19:29.0949487Z 2026-12-18T11:19:29: Creating report 302/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.Http.DurableHttpResponse)
2026-12-18T16:19:29.0949863Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/HTTP/DurableHttpResponse.cs' does not exist (any more).
2026-12-18T16:19:29.0950124Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableHttpResponse.html'
2026-12-18T16:19:29.0970779Z 2026-12-18T11:19:29: Creating report 303/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.Http.HttpHeadersConverter)
2026-12-18T16:19:29.0975307Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/HTTP/HttpHeadersConverter.cs' does not exist (any more).
2026-12-18T16:19:29.0975741Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_HttpHeadersConverter.html'
2026-12-18T16:19:29.0996789Z 2026-12-18T11:19:29: Creating report 304/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.Http.HttpMethodConverter)
2026-12-18T16:19:29.0997111Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/HTTP/HttpMethodConverter.cs' does not exist (any more).
2026-12-18T16:19:29.0997406Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_HttpMethodConverter.html'
2026-12-18T16:19:29.1015536Z 2026-12-18T11:19:29: Creating report 305/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.Http.HttpRetryOptions)
2026-12-18T16:19:29.1015846Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/HTTP/HttpRetryOptions.cs' does not exist (any more).
2026-12-18T16:19:29.1016113Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_HttpRetryOptions.html'
2026-12-18T16:19:29.1050634Z 2026-12-18T11:19:29: Creating report 306/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.InvocationIdCallInvoker)
2026-12-18T16:19:29.1051001Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/InvocationIdCallInvoker.cs' does not exist (any more).
2026-12-18T16:19:29.1051580Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_InvocationIdCallInvoker.html'
2026-12-18T16:19:29.1068747Z 2026-12-18T11:19:29: Creating report 307/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.ManagedIdentityOptions)
2026-12-18T16:19:29.1069187Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/ManagedIdentityOptions.cs' does not exist (any more).
2026-12-18T16:19:29.1069442Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_ManagedIdentityOptions.html'
2026-12-18T16:19:29.1087805Z 2026-12-18T11:19:29: Creating report 308/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.ManagedIdentityTokenSource)
2026-12-18T16:19:29.1088156Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/ManagedIdentityTokenSource.cs' does not exist (any more).
2026-12-18T16:19:29.1088421Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_ManagedIdentityTokenSource.html'
2026-12-18T16:19:29.1102363Z 2026-12-18T11:19:29: Creating report 309/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.ObjectConverterShim)
2026-12-18T16:19:29.1102780Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/ObjectConverterShim.cs' does not exist (any more).
2026-12-18T16:19:29.1103030Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_ObjectConverterShim.html'
2026-12-18T16:19:29.1121713Z 2026-12-18T11:19:29: Creating report 310/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.OrchestrationInputConverter)
2026-12-18T16:19:29.1122102Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/OrchestrationInputConverter.cs' does not exist (any more).
2026-12-18T16:19:29.1122545Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_OrchestrationInputConverter.html'
2026-12-18T16:19:29.1133727Z 2026-12-18T11:19:29: Creating report 311/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.TaskFailureDetailsConverter)
2026-12-18T16:19:29.1134194Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/TaskFailureDetailsConverter.cs' does not exist (any more).
2026-12-18T16:19:29.1134522Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_TaskFailureDetailsConverter.html'
2026-12-18T16:19:29.1164616Z 2026-12-18T11:19:29: Creating report 312/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.TokenSource)
2026-12-18T16:19:29.1165229Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/TokenSource.cs' does not exist (any more).
2026-12-18T16:19:29.1165683Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_TokenSource.html'
2026-12-18T16:19:29.1171920Z 2026-12-18T11:19:29: Creating report 313/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.TokenSourceConverter)
2026-12-18T16:19:29.1183042Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/TokenSourceConverter.cs' does not exist (any more).
2026-12-18T16:19:29.1188752Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_TokenSourceConverter.html'
2026-12-18T16:19:29.1189274Z 2026-12-18T11:19:29: Creating report 314/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.FunctionsDurableTaskClient)
2026-12-18T16:19:29.1189847Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/FunctionsDurableTaskClient.cs' does not exist (any more).
2026-12-18T16:19:29.1190183Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_FunctionsDurableTaskClient.html'
2026-12-18T16:19:29.1221930Z 2026-12-18T11:19:29: Creating report 315/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.FunctionsWorkerApplicationBuilderExtensions)
2026-12-18T16:19:29.1222398Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/FunctionsWorkerApplicationBuilderExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.1222682Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurablctionsWorkerApplicationBuilderExtensions.html'
2026-12-18T16:19:29.1244319Z 2026-12-18T11:19:29: Creating report 316/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.HttpManagementPayload)
2026-12-18T16:19:29.1244677Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/HttpManagementPayload.cs' does not exist (any more).
2026-12-18T16:19:29.1244930Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_HttpManagementPayload.html'
2026-12-18T16:19:29.1272188Z 2026-12-18T11:19:29: Creating report 317/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.OrchestrationTriggerAttribute)
2026-12-18T16:19:29.1273037Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/OrchestrationTriggerAttribute.cs' does not exist (any more).
2026-12-18T16:19:29.1273391Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_OrchestrationTriggerAttribute.html'
2026-12-18T16:19:29.1276192Z 2026-12-18T11:19:29: Creating report 318/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.TaskEntityDispatcher)
2026-12-18T16:19:29.1276598Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/TaskEntityDispatcher.cs' does not exist (any more).
2026-12-18T16:19:29.1276958Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_TaskEntityDispatcher.html'
2026-12-18T16:19:29.1308138Z 2026-12-18T11:19:29: Creating report 319/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.DurableTask.TaskOrchestrationContextExtensionMethods)
2026-12-18T16:19:29.1308458Z 2026-12-18T11:19:29: File 'src/Worker.Extensions.DurableTask/TaskOrchestrationContextExtensionMethods.cs' does not exist (any more).
2026-12-18T16:19:29.1308738Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurablTaskOrchestrationContextExtensionMethods.html'
2026-12-18T16:19:29.1314886Z 2026-12-18T11:19:29: Creating report 320/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.Converters.FromBodyConverter)
2026-12-18T16:19:29.1316607Z 2026-12-18T11:19:29: File 'Worker.Extensions.Http/src/FromBodyConverter.cs' does not exist (any more).
2026-12-18T16:19:29.1318035Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http_FromBodyConverter.html'
2026-12-18T16:19:29.1330540Z 2026-12-18T11:19:29: Creating report 321/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.DefaultFromBodyConversionFeature)
2026-12-18T16:19:29.1331173Z 2026-12-18T11:19:29: File 'Worker.Extensions.Http/src/DefaultFromBodyConversionFeature.cs' does not exist (any more).
2026-12-18T16:19:29.1331428Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http_DefaultFromBodyConversionFeature.html'
2026-12-18T16:19:29.1353169Z 2026-12-18T11:19:29: Creating report 322/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.KeyValuePairExtensions)
2026-12-18T16:19:29.1354088Z 2026-12-18T11:19:29: File 'Worker.Extensions.Http/src/KeyValuePairExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.1354551Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http_KeyValuePairExtensions.html'
2026-12-18T16:19:29.1365266Z 2026-12-18T11:19:29: Creating report 323/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http, Class: Microsoft.Azure.Functions.Worker.Http.FromBodyAttribute)
2026-12-18T16:19:29.1365690Z 2026-12-18T11:19:29: File 'Worker.Extensions.Http/src/FromBodyAttribute.cs' does not exist (any more).
2026-12-18T16:19:29.1365928Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http_FromBodyAttribute.html'
2026-12-18T16:19:29.1380995Z 2026-12-18T11:19:29: Creating report 324/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http, Class: Microsoft.Azure.Functions.Worker.HttpTriggerAttribute)
2026-12-18T16:19:29.1381298Z 2026-12-18T11:19:29: File 'Worker.Extensions.Http/src/HttpTriggerAttribute.cs' does not exist (any more).
2026-12-18T16:19:29.1381545Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http_HttpTriggerAttribute.html'
2026-12-18T16:19:29.1402730Z 2026-12-18T11:19:29: Creating report 325/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.AspNetCore.Http.FunctionsHttpContextExtensions)
2026-12-18T16:19:29.1403185Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/AspNetMiddleware/FunctionsHttpContextExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.1403563Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_FunctionsHttpContextExtensions.html'
2026-12-18T16:19:29.1426901Z 2026-12-18T11:19:29: Creating report 326/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Builder.FunctionsApplicationBuilderAspNetCoreExtensions)
2026-12-18T16:19:29.1435906Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/FunctionsApplicationBuilderAspNetCoreExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.1436306Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AnsApplicationBuilderAspNetCoreExtensions.html'
2026-12-18T16:19:29.1441111Z 2026-12-18T11:19:29: Creating report 327/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.AspNetCoreHttpHeadersCollection)
2026-12-18T16:19:29.1441468Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/HttpDataModel/AspNetCoreHttpHeadersCollection.cs' does not exist (any more).
2026-12-18T16:19:29.1441771Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_AspNetCoreHttpHeadersCollection.html'
2026-12-18T16:19:29.1460231Z 2026-12-18T11:19:29: Creating report 328/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.AspNetCoreHttpRequestData)
2026-12-18T16:19:29.1461348Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/HttpDataModel/AspNetCoreHttpRequestData.cs' does not exist (any more).
2026-12-18T16:19:29.1461938Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_AspNetCoreHttpRequestData.html'
2026-12-18T16:19:29.1496720Z 2026-12-18T11:19:29: Creating report 329/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.AspNetCoreHttpRequestDataFeature)
2026-12-18T16:19:29.1497068Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/HttpDataModel/AspNetCoreHttpRequestDataFeature.cs' does not exist (any more).
2026-12-18T16:19:29.1497557Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_AspNetCoreHttpRequestDataFeature.html'
2026-12-18T16:19:29.1510793Z 2026-12-18T11:19:29: Creating report 330/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.AspNetCoreHttpRequestHeadersCollection)
2026-12-18T16:19:29.1517654Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/HttpDataModel/AspNetCoreHttpHeadersCollection.cs' does not exist (any more).
2026-12-18T16:19:29.1517953Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.Ae_AspNetCoreHttpRequestHeadersCollection.html'
2026-12-18T16:19:29.1529082Z 2026-12-18T11:19:29: Creating report 331/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.AspNetCoreHttpResponseData)
2026-12-18T16:19:29.1529498Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/HttpDataModel/AspNetCoreHttpResponseData.cs' does not exist (any more).
2026-12-18T16:19:29.1529765Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_AspNetCoreHttpResponseData.html'
2026-12-18T16:19:29.1546658Z 2026-12-18T11:19:29: Creating report 332/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.AspNetCoreHttpResponseHeadersCollection)
2026-12-18T16:19:29.1549511Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/HttpDataModel/AspNetCoreHttpHeadersCollection.cs' does not exist (any more).
2026-12-18T16:19:29.1549963Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.A_AspNetCoreHttpResponseHeadersCollection.html'
2026-12-18T16:19:29.1575972Z 2026-12-18T11:19:29: Creating report 333/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.AspNetCoreResponseCookies)
2026-12-18T16:19:29.1581075Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/HttpDataModel/AspNetCoreResponseCookies.cs' does not exist (any more).
2026-12-18T16:19:29.1581356Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_AspNetCoreResponseCookies.html'
2026-12-18T16:19:29.1581660Z 2026-12-18T11:19:29: Creating report 334/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.AspNetMiddleware.FunctionsEndpointDataSource)
2026-12-18T16:19:29.1586096Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/AspNetMiddleware/FunctionsEndpointDataSource.cs' does not exist (any more).
2026-12-18T16:19:29.1586541Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_FunctionsEndpointDataSource.html'
2026-12-18T16:19:29.1596452Z 2026-12-18T11:19:29: Creating report 335/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.ContextReference)
2026-12-18T16:19:29.1596971Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/Coordinator/ContextReference.cs' does not exist (any more).
2026-12-18T16:19:29.1599109Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_ContextReference.html'
2026-12-18T16:19:29.1628552Z 2026-12-18T11:19:29: Creating report 336/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.DefaultHttpCoordinator)
2026-12-18T16:19:29.1643054Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/Coordinator/DefaultHttpCoordinator.cs' does not exist (any more).
2026-12-18T16:19:29.1643782Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_DefaultHttpCoordinator.html'
2026-12-18T16:19:29.1652147Z 2026-12-18T11:19:29: Creating report 337/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.FromBodyConversionFeature)
2026-12-18T16:19:29.1652781Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/FromBodyConversionFeature.cs' does not exist (any more).
2026-12-18T16:19:29.1728181Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_FromBodyConversionFeature.html'
2026-12-18T16:19:29.1773461Z 2026-12-18T11:19:29: Creating report 338/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.FunctionHttpBinding)
2026-12-18T16:19:29.1788914Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/AspNetMiddleware/FunctionHttpBinding.cs' does not exist (any more).
2026-12-18T16:19:29.1789243Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_FunctionHttpBinding.html'
2026-12-18T16:19:29.1848340Z 2026-12-18T11:19:29: Creating report 339/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.FunctionsHttpProxyingMiddleware)
2026-12-18T16:19:29.1849126Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/FunctionsMiddleware/FunctionsHttpProxyingMiddleware.cs' does not exist (any more).
2026-12-18T16:19:29.1849730Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_FunctionsHttpProxyingMiddleware.html'
2026-12-18T16:19:29.2037593Z 2026-12-18T11:19:29: Creating report 340/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.HostJsonExtensionHttpModel)
2026-12-18T16:19:29.2038059Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/AspNetMiddleware/HostJsonModel.cs' does not exist (any more).
2026-12-18T16:19:29.2038334Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_HostJsonExtensionHttpModel.html'
2026-12-18T16:19:29.2038700Z 2026-12-18T11:19:29: Creating report 341/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.HostJsonExtensionModel)
2026-12-18T16:19:29.2039001Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/AspNetMiddleware/HostJsonModel.cs' does not exist (any more).
2026-12-18T16:19:29.2039259Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_HostJsonExtensionModel.html'
2026-12-18T16:19:29.2043485Z 2026-12-18T11:19:29: Creating report 342/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.HostJsonModel)
2026-12-18T16:19:29.2044049Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/AspNetMiddleware/HostJsonModel.cs' does not exist (any more).
2026-12-18T16:19:29.2044436Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_HostJsonModel.html'
2026-12-18T16:19:29.2059589Z 2026-12-18T11:19:29: Creating report 343/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.HttpContextConverter)
2026-12-18T16:19:29.2060385Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/HttpContextConverter.cs' does not exist (any more).
2026-12-18T16:19:29.2060943Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_HttpContextConverter.html'
2026-12-18T16:19:29.2089208Z 2026-12-18T11:19:29: Creating report 344/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.HttpUriProvider)
2026-12-18T16:19:29.2099823Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/HttpUriProvider.cs' does not exist (any more).
2026-12-18T16:19:29.2100198Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_HttpUriProvider.html'
2026-12-18T16:19:29.2107260Z 2026-12-18T11:19:29: Creating report 345/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.Infrastructure.ExtensionTrace)
2026-12-18T16:19:29.2107703Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/Infrastructure/ExtensionTrace.cs' does not exist (any more).
2026-12-18T16:19:29.2107999Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/Infrastructure/ExtensionTrace.General.cs' does not exist (any more).
2026-12-18T16:19:29.2108379Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/obj/release/net8.0/Microsoft.Extensions.Logging.Generators/Microsoft.Extensions.Logging.Generators.LoggerMessageGenerator/LoggerMessage.g.cs' does not exist (any more).
2026-12-18T16:19:29.2108697Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_ExtensionTrace.html'
2026-12-18T16:19:29.2144078Z 2026-12-18T11:19:29: Creating report 346/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.Utilities)
2026-12-18T16:19:29.2144406Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/Utilities.cs' does not exist (any more).
2026-12-18T16:19:29.2144714Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_Utilities.html'
2026-12-18T16:19:29.2179448Z 2026-12-18T11:19:29: Creating report 347/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.WorkerRequestServicesMiddleware)
2026-12-18T16:19:29.2179936Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/AspNetMiddleware/WorkerRequestServicesMiddleware.cs' does not exist (any more).
2026-12-18T16:19:29.2180282Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_WorkerRequestServicesMiddleware.html'
2026-12-18T16:19:29.2202290Z 2026-12-18T11:19:29: Creating report 348/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.FunctionContextExtensions)
2026-12-18T16:19:29.2204238Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/FunctionContext/FunctionContextExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.2204602Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_FunctionContextExtensions.html'
2026-12-18T16:19:29.2227153Z 2026-12-18T11:19:29: Creating report 349/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.WorkerBuilderExtensions)
2026-12-18T16:19:29.2227663Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/WorkerBuilderExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.2228328Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_WorkerBuilderExtensions.html'
2026-12-18T16:19:29.2246929Z 2026-12-18T11:19:29: Creating report 350/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Extensions.Hosting.FunctionsHostBuilderExtensions)
2026-12-18T16:19:29.2247555Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Http.AspNetCore/src/FunctionsHostBuilderExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.2247823Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_FunctionsHostBuilderExtensions.html'
2026-12-18T16:19:29.2253445Z 2026-12-18T11:19:29: Creating report 351/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues, Class: Microsoft.Azure.Functions.Worker.Extensions.ConfigurationExtensions)
2026-12-18T16:19:29.2254029Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Shared/Configuration/ConfigurationExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.2254308Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues_ConfigurationExtensions.html'
2026-12-18T16:19:29.2289503Z 2026-12-18T11:19:29: Creating report 352/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues, Class: Microsoft.Azure.Functions.Worker.Extensions.InvalidBindingSourceException)
2026-12-18T16:19:29.2291988Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Shared/Exceptions/InvalidBindingSourceException.cs' does not exist (any more).
2026-12-18T16:19:29.2296530Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues_InvalidBindingSourceException.html'
2026-12-18T16:19:29.2336745Z 2026-12-18T11:19:29: Creating report 353/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues, Class: Microsoft.Azure.Functions.Worker.Extensions.InvalidContentTypeException)
2026-12-18T16:19:29.2343921Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Shared/Exceptions/InvalidContentTypeException.cs' does not exist (any more).
2026-12-18T16:19:29.2379617Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues_InvalidContentTypeException.html'
2026-12-18T16:19:29.2385833Z 2026-12-18T11:19:29: Creating report 354/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues, Class: Microsoft.Azure.Functions.Worker.Extensions.ParameterBinder)
2026-12-18T16:19:29.2433536Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Shared/Reflection/ParameterBinder.cs' does not exist (any more).
2026-12-18T16:19:29.2434370Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues_ParameterBinder.html'
2026-12-18T16:19:29.2434722Z 2026-12-18T11:19:29: Creating report 355/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues, Class: Microsoft.Azure.Functions.Worker.Extensions.TypeExtensions)
2026-12-18T16:19:29.2435628Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Shared/Reflection/TypeExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.2435966Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues_TypeExtensions.html'
2026-12-18T16:19:29.2448587Z 2026-12-18T11:19:29: Creating report 356/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues, Class: Microsoft.Azure.Functions.Worker.QueueConverterBase`1)
2026-12-18T16:19:29.2448944Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Storage.Queues/src/TypeConverters/QueueConverterBase.cs' does not exist (any more).
2026-12-18T16:19:29.2449699Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues_QueueConverterBase_1.html'
2026-12-18T16:19:29.2493826Z 2026-12-18T11:19:29: Creating report 357/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues, Class: Microsoft.Azure.Functions.Worker.QueueMessageBinaryDataConverter)
2026-12-18T16:19:29.2494429Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Storage.Queues/src/TypeConverters/QueueMessageBinaryDataConverter.cs' does not exist (any more).
2026-12-18T16:19:29.2494704Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues_QueueMessageBinaryDataConverter.html'
2026-12-18T16:19:29.2495160Z 2026-12-18T11:19:29: Creating report 358/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues, Class: Microsoft.Azure.Functions.Worker.QueueMessageConverter)
2026-12-18T16:19:29.2495439Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Storage.Queues/src/TypeConverters/QueueMessageConverter.cs' does not exist (any more).
2026-12-18T16:19:29.2495693Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues_QueueMessageConverter.html'
2026-12-18T16:19:29.2504718Z 2026-12-18T11:19:29: Creating report 359/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues, Class: Microsoft.Azure.Functions.Worker.QueueOutputAttribute)
2026-12-18T16:19:29.2505116Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Storage.Queues/src/QueueOutputAttribute.cs' does not exist (any more).
2026-12-18T16:19:29.2505426Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues_QueueOutputAttribute.html'
2026-12-18T16:19:29.2515679Z 2026-12-18T11:19:29: Creating report 360/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues, Class: Microsoft.Azure.Functions.Worker.QueueTriggerAttribute)
2026-12-18T16:19:29.2516483Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Storage.Queues/src/QueueTriggerAttribute.cs' does not exist (any more).
2026-12-18T16:19:29.2517054Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues_QueueTriggerAttribute.html'
2026-12-18T16:19:29.2529062Z 2026-12-18T11:19:29: Creating report 361/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues, Class: Microsoft.Azure.Functions.Worker.Storage.Queues.QueueMessageJsonConverter)
2026-12-18T16:19:29.2529717Z 2026-12-18T11:19:29: File 'extensions/Worker.Extensions.Storage.Queues/src/JsonConverters/QueueMessageJsonConverter.cs' does not exist (any more).
2026-12-18T16:19:29.2530226Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues_QueueMessageJsonConverter.html'
2026-12-18T16:19:29.2542608Z 2026-12-18T11:19:29: Creating report 362/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: ClaimsIdentityRpcReflection)
2026-12-18T16:19:29.2542974Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/identity/ClaimsIdentityRpc.cs' does not exist (any more).
2026-12-18T16:19:29.2543546Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_ClaimsIdentityRpcReflection.html'
2026-12-18T16:19:29.2560871Z 2026-12-18T11:19:29: Creating report 363/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.DefaultFunctionMetadataProvider)
2026-12-18T16:19:29.2561283Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/FunctionMetadata/DefaultFunctionMetadataProvider.cs' does not exist (any more).
2026-12-18T16:19:29.2561611Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_DefaultFunctionMetadataProvider.html'
2026-12-18T16:19:29.2574881Z 2026-12-18T11:19:29: Creating report 364/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Definition.GrpcFunctionDefinition)
2026-12-18T16:19:29.2575271Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/Definition/GrpcFunctionDefinition.cs' does not exist (any more).
2026-12-18T16:19:29.2575507Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcFunctionDefinition.html'
2026-12-18T16:19:29.2597293Z 2026-12-18T11:19:29: Creating report 365/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Features.GrpcFunctionBindingsFeature)
2026-12-18T16:19:29.2598170Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/Features/GrpcFunctionBindingsFeature.cs' does not exist (any more).
2026-12-18T16:19:29.2598434Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcFunctionBindingsFeature.html'
2026-12-18T16:19:29.2667850Z 2026-12-18T11:19:29: Creating report 366/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.FunctionMetadata.FunctionMetadataRpcExtensions)
2026-12-18T16:19:29.2668225Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/FunctionMetadata/FunctionMetadataRpcExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.2668512Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_FunctionMetadataRpcExtensions.html'
2026-12-18T16:19:29.2699096Z 2026-12-18T11:19:29: Creating report 367/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.GrpcFunctionInvocation)
2026-12-18T16:19:29.2704511Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/GrpcFunctionInvocation.cs' does not exist (any more).
2026-12-18T16:19:29.2705957Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcFunctionInvocation.html'
2026-12-18T16:19:29.2748251Z 2026-12-18T11:19:29: Creating report 368/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.GrpcRetryContext)
2026-12-18T16:19:29.2748557Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/GrpcRetryContext.cs' does not exist (any more).
2026-12-18T16:19:29.2748814Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcRetryContext.html'
2026-12-18T16:19:29.2793362Z 2026-12-18T11:19:29: Creating report 369/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.GrpcWorkerClientFactory)
2026-12-18T16:19:29.2793986Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/GrpcWorkerClientFactory.cs' does not exist (any more).
2026-12-18T16:19:29.2797685Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcWorkerClientFactory.html'
2026-12-18T16:19:29.2822467Z 2026-12-18T11:19:29: Creating report 370/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.GrpcWorkerDiagnostics)
2026-12-18T16:19:29.2828770Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/Http/GrpcWorkerDiagnostics.cs' does not exist (any more).
2026-12-18T16:19:29.2829097Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcWorkerDiagnostics.html'
2026-12-18T16:19:29.2840872Z 2026-12-18T11:19:29: Creating report 371/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.BindingInfo)
2026-12-18T16:19:29.2841338Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.2913165Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_BindingInfo.html'
2026-12-18T16:19:29.2938474Z 2026-12-18T11:19:29: Creating report 372/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.CloseSharedMemoryResourcesRequest)
2026-12-18T16:19:29.2939139Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.2941424Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_CloseSharedMemoryResourcesRequest.html'
2026-12-18T16:19:29.2964952Z 2026-12-18T11:19:29: Creating report 373/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.CloseSharedMemoryResourcesResponse)
2026-12-18T16:19:29.2965487Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.2975339Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_CloseSharedMemoryResourcesResponse.html'
2026-12-18T16:19:29.2988087Z 2026-12-18T11:19:29: Creating report 374/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.CollectionBytes)
2026-12-18T16:19:29.2988888Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.3011899Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_CollectionBytes.html'
2026-12-18T16:19:29.3028302Z 2026-12-18T11:19:29: Creating report 375/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.CollectionDouble)
2026-12-18T16:19:29.3037271Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.3078568Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_CollectionDouble.html'
2026-12-18T16:19:29.3254030Z 2026-12-18T11:19:29: Creating report 376/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.CollectionModelBindingData)
2026-12-18T16:19:29.3254533Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.3281148Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_CollectionModelBindingData.html'
2026-12-18T16:19:29.3354447Z 2026-12-18T11:19:29: Creating report 377/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.CollectionSInt64)
2026-12-18T16:19:29.3355321Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.3364010Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_CollectionSInt64.html'
2026-12-18T16:19:29.3397947Z 2026-12-18T11:19:29: Creating report 378/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.CollectionString)
2026-12-18T16:19:29.3398279Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.3398640Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_CollectionString.html'
2026-12-18T16:19:29.3416508Z 2026-12-18T11:19:29: Creating report 379/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.FileChangeEventRequest)
2026-12-18T16:19:29.3417080Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.3420501Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_FileChangeEventRequest.html'
2026-12-18T16:19:29.3454747Z 2026-12-18T11:19:29: Creating report 380/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.FunctionEnvironmentReloadRequest)
2026-12-18T16:19:29.3455139Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.3485269Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_FunctionEnvironmentReloadRequest.html'
2026-12-18T16:19:29.3485599Z 2026-12-18T11:19:29: Creating report 381/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.FunctionEnvironmentReloadResponse)
2026-12-18T16:19:29.3485877Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.3501171Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_FunctionEnvironmentReloadResponse.html'
2026-12-18T16:19:29.3517291Z 2026-12-18T11:19:29: Creating report 382/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.FunctionLoadRequest)
2026-12-18T16:19:29.3517619Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.3541828Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_FunctionLoadRequest.html'
2026-12-18T16:19:29.3564395Z 2026-12-18T11:19:29: Creating report 383/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.FunctionLoadRequestCollection)
2026-12-18T16:19:29.3564864Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.3581355Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_FunctionLoadRequestCollection.html'
2026-12-18T16:19:29.3633225Z 2026-12-18T11:19:29: Creating report 384/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.FunctionLoadResponse)
2026-12-18T16:19:29.3633608Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.3633857Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_FunctionLoadResponse.html'
2026-12-18T16:19:29.3640069Z 2026-12-18T11:19:29: Creating report 385/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.FunctionLoadResponseCollection)
2026-12-18T16:19:29.3640903Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.3842943Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_FunctionLoadResponseCollection.html'
2026-12-18T16:19:29.3859282Z 2026-12-18T11:19:29: Creating report 386/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.FunctionMetadataResponse)
2026-12-18T16:19:29.3859795Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.3885935Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_FunctionMetadataResponse.html'
2026-12-18T16:19:29.3931148Z 2026-12-18T11:19:29: Creating report 387/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.FunctionRpc)
2026-12-18T16:19:29.3931611Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpcGrpc.cs' does not exist (any more).
2026-12-18T16:19:29.3931963Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_FunctionRpc.html'
2026-12-18T16:19:29.3969604Z 2026-12-18T11:19:29: Creating report 388/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.FunctionRpcReflection)
2026-12-18T16:19:29.3973021Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.3973353Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_FunctionRpcReflection.html'
2026-12-18T16:19:29.3977804Z 2026-12-18T11:19:29: Creating report 389/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.FunctionsMetadataRequest)
2026-12-18T16:19:29.3978124Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.3991052Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_FunctionsMetadataRequest.html'
2026-12-18T16:19:29.4005379Z 2026-12-18T11:19:29: Creating report 390/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.GrpcCollectionModelBindingData)
2026-12-18T16:19:29.4007051Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/GrpcCollectionModelBindingData.cs' does not exist (any more).
2026-12-18T16:19:29.4009270Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcCollectionModelBindingData.html'
2026-12-18T16:19:29.4017110Z 2026-12-18T11:19:29: Creating report 391/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.GrpcModelBindingData)
2026-12-18T16:19:29.4017593Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/GrpcModelBindingData.cs' does not exist (any more).
2026-12-18T16:19:29.4017823Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcModelBindingData.html'
2026-12-18T16:19:29.4028264Z 2026-12-18T11:19:29: Creating report 392/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.InvocationCancel)
2026-12-18T16:19:29.4028705Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.4046928Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_InvocationCancel.html'
2026-12-18T16:19:29.4061850Z 2026-12-18T11:19:29: Creating report 393/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.InvocationRequest)
2026-12-18T16:19:29.4062160Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.4094607Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_InvocationRequest.html'
2026-12-18T16:19:29.4120089Z 2026-12-18T11:19:29: Creating report 394/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.InvocationResponse)
2026-12-18T16:19:29.4120685Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.4151886Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_InvocationResponse.html'
2026-12-18T16:19:29.4154705Z 2026-12-18T11:19:29: Creating report 395/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.ModelBindingData)
2026-12-18T16:19:29.4155226Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.4180923Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_ModelBindingData.html'
2026-12-18T16:19:29.4195125Z 2026-12-18T11:19:29: Creating report 396/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.ParameterBinding)
2026-12-18T16:19:29.4195459Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.4217488Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_ParameterBinding.html'
2026-12-18T16:19:29.4232616Z 2026-12-18T11:19:29: Creating report 397/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.RetryContext)
2026-12-18T16:19:29.4233388Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.4403066Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_RetryContext.html'
2026-12-18T16:19:29.4423979Z 2026-12-18T11:19:29: Creating report 398/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.RpcException)
2026-12-18T16:19:29.4424497Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.4451062Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_RpcException.html'
2026-12-18T16:19:29.4465543Z 2026-12-18T11:19:29: Creating report 399/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.RpcFunctionMetadata)
2026-12-18T16:19:29.4466436Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/FunctionMetadata/RpcFunctionMetadata.cs' does not exist (any more).
2026-12-18T16:19:29.4466694Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.4483653Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_RpcFunctionMetadata.html'
2026-12-18T16:19:29.4501063Z 2026-12-18T11:19:29: Creating report 400/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.RpcHttp)
2026-12-18T16:19:29.4501624Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.4528294Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_RpcHttp.html'
2026-12-18T16:19:29.4546020Z 2026-12-18T11:19:29: Creating report 401/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.RpcHttpCookie)
2026-12-18T16:19:29.4546500Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/Http/RpcHttpCookie.cs' does not exist (any more).
2026-12-18T16:19:29.4547040Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.4570302Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_RpcHttpCookie.html'
2026-12-18T16:19:29.4587733Z 2026-12-18T11:19:29: Creating report 402/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.RpcLog)
2026-12-18T16:19:29.4588245Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.4615731Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_RpcLog.html'
2026-12-18T16:19:29.4641710Z 2026-12-18T11:19:29: Creating report 403/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.RpcRetryOptions)
2026-12-18T16:19:29.4642058Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/FunctionMetadata/RpcRetryOptions.cs' does not exist (any more).
2026-12-18T16:19:29.4642529Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.4977967Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_RpcRetryOptions.html'
2026-12-18T16:19:29.4997925Z 2026-12-18T11:19:29: Creating report 404/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.RpcSharedMemory)
2026-12-18T16:19:29.4998251Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.5196318Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_RpcSharedMemory.html'
2026-12-18T16:19:29.5215386Z 2026-12-18T11:19:29: Creating report 405/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.RpcTraceContext)
2026-12-18T16:19:29.5215744Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.5498162Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_RpcTraceContext.html'
2026-12-18T16:19:29.5516795Z 2026-12-18T11:19:29: Creating report 406/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.StartStream)
2026-12-18T16:19:29.5520613Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.5579932Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_StartStream.html'
2026-12-18T16:19:29.5580492Z 2026-12-18T11:19:29: Creating report 407/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.StatusResult)
2026-12-18T16:19:29.5580843Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.5581069Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/StatusResult.cs' does not exist (any more).
2026-12-18T16:19:29.5608672Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_StatusResult.html'
2026-12-18T16:19:29.5609368Z 2026-12-18T11:19:29: Creating report 408/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.StreamingMessage)
2026-12-18T16:19:29.5609735Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.5610043Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_StreamingMessage.html'
2026-12-18T16:19:29.5648044Z 2026-12-18T11:19:29: Creating report 409/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.TypedData)
2026-12-18T16:19:29.5648487Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.5648813Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_TypedData.html'
2026-12-18T16:19:29.5649100Z 2026-12-18T11:19:29: Creating report 410/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.WorkerActionResponse)
2026-12-18T16:19:29.5649378Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.5649607Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_WorkerActionResponse.html'
2026-12-18T16:19:29.5661965Z 2026-12-18T11:19:29: Creating report 411/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.WorkerHeartbeat)
2026-12-18T16:19:29.5662328Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.5669006Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_WorkerHeartbeat.html'
2026-12-18T16:19:29.5681591Z 2026-12-18T11:19:29: Creating report 412/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.WorkerInitRequest)
2026-12-18T16:19:29.5682047Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.5698959Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_WorkerInitRequest.html'
2026-12-18T16:19:29.5702926Z 2026-12-18T11:19:29: Creating report 413/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.WorkerInitResponse)
2026-12-18T16:19:29.5706531Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.5708484Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_WorkerInitResponse.html'
2026-12-18T16:19:29.5720826Z 2026-12-18T11:19:29: Creating report 414/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.WorkerMetadata)
2026-12-18T16:19:29.5721275Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.5727025Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_WorkerMetadata.html'
2026-12-18T16:19:29.5742716Z 2026-12-18T11:19:29: Creating report 415/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.WorkerStatusRequest)
2026-12-18T16:19:29.5752785Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.5753532Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_WorkerStatusRequest.html'
2026-12-18T16:19:29.5768742Z 2026-12-18T11:19:29: Creating report 416/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.WorkerStatusResponse)
2026-12-18T16:19:29.5769405Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.5777248Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_WorkerStatusResponse.html'
2026-12-18T16:19:29.5801580Z 2026-12-18T11:19:29: Creating report 417/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.WorkerTerminate)
2026-12-18T16:19:29.5901874Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.5902284Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_WorkerTerminate.html'
2026-12-18T16:19:29.5913346Z 2026-12-18T11:19:29: Creating report 418/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.WorkerWarmupRequest)
2026-12-18T16:19:29.5913695Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.5930426Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_WorkerWarmupRequest.html'
2026-12-18T16:19:29.5943869Z 2026-12-18T11:19:29: Creating report 419/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.WorkerWarmupResponse)
2026-12-18T16:19:29.5944331Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:29.5976753Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_WorkerWarmupResponse.html'
2026-12-18T16:19:29.5996554Z 2026-12-18T11:19:29: Creating report 420/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.NativeHostIntegration.NativeLibraryLinux)
2026-12-18T16:19:29.5997065Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/NativeHostIntegration/Shim/NativeLibrary.Linux.cs' does not exist (any more).
2026-12-18T16:19:29.5997423Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_NativeLibraryLinux.html'
2026-12-18T16:19:29.6011164Z 2026-12-18T11:19:29: Creating report 421/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.NativeHostIntegration.NativeMethods)
2026-12-18T16:19:29.6011507Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/NativeHostIntegration/NativeMethods.cs' does not exist (any more).
2026-12-18T16:19:29.6011746Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_NativeMethods.html'
2026-12-18T16:19:29.6037010Z 2026-12-18T11:19:29: Creating report 422/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.NativeHostIntegration.NativeSafeHandle)
2026-12-18T16:19:29.6038473Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/NativeHostIntegration/NativeSafeHandle.cs' does not exist (any more).
2026-12-18T16:19:29.6039004Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_NativeSafeHandle.html'
2026-12-18T16:19:29.6054857Z 2026-12-18T11:19:29: Creating report 423/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.NativeHostIntegration.NativeWorkerClient)
2026-12-18T16:19:29.6055193Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/NativeHostIntegration/NativeWorkerClient.cs' does not exist (any more).
2026-12-18T16:19:29.6055697Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_NativeWorkerClient.html'
2026-12-18T16:19:29.6056293Z 2026-12-18T11:19:29: Creating report 424/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.NativeHostIntegration.NativeWorkerClientFactory)
2026-12-18T16:19:29.6056695Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/NativeHostIntegration/NativeWorkerClientFactory.cs' does not exist (any more).
2026-12-18T16:19:29.6057162Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_NativeWorkerClientFactory.html'
2026-12-18T16:19:29.6079604Z 2026-12-18T11:19:29: Creating report 425/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.GrpcBindingMetadata)
2026-12-18T16:19:29.6079941Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/Definition/GrpcBindingMetadata.cs' does not exist (any more).
2026-12-18T16:19:29.6080174Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcBindingMetadata.html'
2026-12-18T16:19:29.6099114Z 2026-12-18T11:19:29: Creating report 426/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.GrpcHostChannel)
2026-12-18T16:19:29.6099464Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/GrpcHostChannel.cs' does not exist (any more).
2026-12-18T16:19:29.6099676Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcHostChannel.html'
2026-12-18T16:19:29.6113055Z 2026-12-18T11:19:29: Creating report 427/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.GrpcHttpCookies)
2026-12-18T16:19:29.6113389Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/Http/GrpcHttpCookies.cs' does not exist (any more).
2026-12-18T16:19:29.6119661Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcHttpCookies.html'
2026-12-18T16:19:29.6133622Z 2026-12-18T11:19:29: Creating report 428/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.GrpcHttpRequestData)
2026-12-18T16:19:29.6133972Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/Http/GrpcHttpRequestData.cs' does not exist (any more).
2026-12-18T16:19:29.6134206Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcHttpRequestData.html'
2026-12-18T16:19:29.6156725Z 2026-12-18T11:19:29: Creating report 429/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.GrpcHttpResponseData)
2026-12-18T16:19:29.6157028Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/Http/GrpcHttpResponseData.cs' does not exist (any more).
2026-12-18T16:19:29.6157313Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcHttpResponseData.html'
2026-12-18T16:19:29.6178131Z 2026-12-18T11:19:29: Creating report 430/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.GrpcWorker)
2026-12-18T16:19:29.6178480Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/GrpcWorker.cs' does not exist (any more).
2026-12-18T16:19:29.6178842Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/System.Text.RegularExpressions.Generator/System.Text.RegularExpressions.Generator.RegexGenerator/RegexGenerator.g.cs' does not exist (any more).
2026-12-18T16:19:29.6179199Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcWorker.html'
2026-12-18T16:19:29.6179466Z 2026-12-18T11:19:29: Creating report 431/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.GrpcWorkerStartupOptions)
2026-12-18T16:19:29.6179717Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/GrpcStartupOptions.cs' does not exist (any more).
2026-12-18T16:19:29.6179991Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcWorkerStartupOptions.html'
2026-12-18T16:19:29.6190992Z 2026-12-18T11:19:29: Creating report 432/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Handlers.InvocationHandler)
2026-12-18T16:19:29.6191793Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/Handlers/InvocationHandler.cs' does not exist (any more).
2026-12-18T16:19:29.6192139Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_InvocationHandler.html'
2026-12-18T16:19:29.6203816Z 2026-12-18T11:19:29: Creating report 433/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Logging.GrpcFunctionsHostLogWriter)
2026-12-18T16:19:29.6204586Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/GrpcFunctionsHostLogWriter.cs' does not exist (any more).
2026-12-18T16:19:29.6204905Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcFunctionsHostLogWriter.html'
2026-12-18T16:19:29.6215038Z 2026-12-18T11:19:29: Creating report 434/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Rpc.RpcExtensions)
2026-12-18T16:19:29.6215561Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/RpcExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.6215797Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_RpcExtensions.html'
2026-12-18T16:19:29.6243702Z 2026-12-18T11:19:29: Creating report 435/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Extensions.DependencyInjection.GrpcServiceCollectionExtensions)
2026-12-18T16:19:29.6244214Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/GrpcServiceCollectionExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.6244495Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcServiceCollectionExtensions.html'
2026-12-18T16:19:29.6257038Z 2026-12-18T11:19:29: Creating report 436/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Extensions.DependencyInjection.GrpcWorkerApplicationBuilderExtensions)
2026-12-18T16:19:29.6257409Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/Hosting/GrpcWorkerApplicationBuilderExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.6257674Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcWorkerApplicationBuilderExtensions.html'
2026-12-18T16:19:29.6271524Z 2026-12-18T11:19:29: Creating report 437/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: NullableBool)
2026-12-18T16:19:29.6271918Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/shared/NullableTypes.cs' does not exist (any more).
2026-12-18T16:19:29.6279215Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_NullableBool.html'
2026-12-18T16:19:29.6290577Z 2026-12-18T11:19:29: Creating report 438/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: NullableDouble)
2026-12-18T16:19:29.6290905Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/shared/NullableTypes.cs' does not exist (any more).
2026-12-18T16:19:29.6291187Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_NullableDouble.html'
2026-12-18T16:19:29.6309855Z 2026-12-18T11:19:29: Creating report 439/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: NullableString)
2026-12-18T16:19:29.6310266Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/shared/NullableTypes.cs' does not exist (any more).
2026-12-18T16:19:29.6310631Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_NullableString.html'
2026-12-18T16:19:29.6321865Z 2026-12-18T11:19:29: Creating report 440/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: NullableTimestamp)
2026-12-18T16:19:29.6332225Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/shared/NullableTypes.cs' does not exist (any more).
2026-12-18T16:19:29.6335458Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_NullableTimestamp.html'
2026-12-18T16:19:29.6347744Z 2026-12-18T11:19:29: Creating report 441/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: NullableTypesReflection)
2026-12-18T16:19:29.6348405Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/shared/NullableTypes.cs' does not exist (any more).
2026-12-18T16:19:29.6348734Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_NullableTypesReflection.html'
2026-12-18T16:19:29.6362057Z 2026-12-18T11:19:29: Creating report 442/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: RpcClaim)
2026-12-18T16:19:29.6363394Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/identity/ClaimsIdentityRpc.cs' does not exist (any more).
2026-12-18T16:19:29.6364512Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_RpcClaim.html'
2026-12-18T16:19:29.6387915Z 2026-12-18T11:19:29: Creating report 443/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: RpcClaimsIdentity)
2026-12-18T16:19:29.6388219Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/identity/ClaimsIdentityRpc.cs' does not exist (any more).
2026-12-18T16:19:29.6388475Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_RpcClaimsIdentity.html'
2026-12-18T16:19:29.6398470Z 2026-12-18T11:19:29: Creating report 444/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: System.Text.RegularExpressions.Generated)
2026-12-18T16:19:29.6399164Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/System.Text.RegularExpressions.Generator/System.Text.RegularExpressions.Generator.RegexGenerator/RegexGenerator.g.cs' does not exist (any more).
2026-12-18T16:19:29.6399657Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_Generated.html'
2026-12-18T16:19:29.6442922Z 2026-12-18T11:19:29: Creating report 445/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: System.Text.RegularExpressions.Generated.<RegexGenerator_g>FC6CDC32D279694B59128A376167277B4F04431C7F132ADA7D700E1D1C0DE3D0F__FrameworkDescriptionRegex_0)
2026-12-18T16:19:29.6443634Z 2026-12-18T11:19:29: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/System.Text.RegularExpressions.Generator/System.Text.RegularExpressions.Generator.RegexGenerator/RegexGenerator.g.cs' does not exist (any more).
2026-12-18T16:19:29.6444098Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc__RegexGenera1D1C0DE3D0F__FrameworkDescriptionRegex_0.html'
2026-12-18T16:19:29.6444538Z 2026-12-18T11:19:29: Creating report 446/984 (Assembly: Microsoft.Azure.Functions.Worker.OpenTelemetry, Class: Microsoft.Azure.Functions.Worker.OpenTelemetry.ConfigureFunctionsOpenTelemetry)
2026-12-18T16:19:29.6444966Z 2026-12-18T11:19:29: File 'src/DotNetWorker.OpenTelemetry/ConfigureFunctionsOpenTelemetry.cs' does not exist (any more).
2026-12-18T16:19:29.6445354Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.OpenTelemetry_ConfigureFunctionsOpenTelemetry.html'
2026-12-18T16:19:29.6451766Z 2026-12-18T11:19:29: Creating report 447/984 (Assembly: Microsoft.Azure.Functions.Worker.OpenTelemetry, Class: Microsoft.Azure.Functions.Worker.OpenTelemetry.DefaultBaggagePropagator)
2026-12-18T16:19:29.6452653Z 2026-12-18T11:19:29: File 'src/DotNetWorker.OpenTelemetry/DefaultBaggagePropagator.cs' does not exist (any more).
2026-12-18T16:19:29.6452991Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.OpenTelemetry_DefaultBaggagePropagator.html'
2026-12-18T16:19:29.6469776Z 2026-12-18T11:19:29: Creating report 448/984 (Assembly: Microsoft.Azure.Functions.Worker.OpenTelemetry, Class: Microsoft.Azure.Functions.Worker.OpenTelemetry.FunctionsResourceDetector)
2026-12-18T16:19:29.6470090Z 2026-12-18T11:19:29: File 'src/DotNetWorker.OpenTelemetry/FunctionsResourceDetector.cs' does not exist (any more).
2026-12-18T16:19:29.6470335Z 2026-12-18T11:19:29: Writing report file 'Microsoft.Azure.Functions.Worker.OpenTelemetry_FunctionsResourceDetector.html'
2026-12-18T16:19:29.6480232Z 2026-12-18T11:19:29: Creating report 449/984 (Assembly: Moq, Class: Moq.ActionObserver)
2026-12-18T16:19:29.6480842Z 2026-12-18T11:19:29: File 'src/Moq/ActionObserver.cs' does not exist (any more).
2026-12-18T16:19:29.6481077Z 2026-12-18T11:19:29: Writing report file 'Moq_ActionObserver.html'
2026-12-18T16:19:29.6493467Z 2026-12-18T11:19:29: Creating report 450/984 (Assembly: Moq, Class: Moq.AsInterface`1)
2026-12-18T16:19:29.6493946Z 2026-12-18T11:19:29: File 'src/Moq/AsInterface.cs' does not exist (any more).
2026-12-18T16:19:29.6494155Z 2026-12-18T11:19:29: Writing report file 'Moq_AsInterface_1.html'
2026-12-18T16:19:29.6528927Z 2026-12-18T11:19:29: Creating report 451/984 (Assembly: Moq, Class: Moq.Async.Awaitable)
2026-12-18T16:19:29.6529315Z 2026-12-18T11:19:29: File 'src/Moq/Async/Awaitable.cs' does not exist (any more).
2026-12-18T16:19:29.6529608Z 2026-12-18T11:19:29: Writing report file 'Moq_Awaitable.html'
2026-12-18T16:19:29.6529890Z 2026-12-18T11:19:29: Creating report 452/984 (Assembly: Moq, Class: Moq.Async.AwaitableFactory)
2026-12-18T16:19:29.6530210Z 2026-12-18T11:19:29: File 'src/Moq/Async/AwaitableFactory.cs' does not exist (any more).
2026-12-18T16:19:29.6530496Z 2026-12-18T11:19:29: Writing report file 'Moq_AwaitableFactory.html'
2026-12-18T16:19:29.6530778Z 2026-12-18T11:19:29: Creating report 453/984 (Assembly: Moq, Class: Moq.Async.AwaitableFactory`1)
2026-12-18T16:19:29.6531085Z 2026-12-18T11:19:29: File 'src/Moq/Async/AwaitableFactory`1.cs' does not exist (any more).
2026-12-18T16:19:29.6531372Z 2026-12-18T11:19:29: Writing report file 'Moq_AwaitableFactory_1.html'
2026-12-18T16:19:29.6541058Z 2026-12-18T11:19:29: Creating report 454/984 (Assembly: Moq, Class: Moq.Async.AwaitableFactory`2)
2026-12-18T16:19:29.6541312Z 2026-12-18T11:19:29: File 'src/Moq/Async/AwaitableFactory`2.cs' does not exist (any more).
2026-12-18T16:19:29.6541512Z 2026-12-18T11:19:29: Writing report file 'Moq_AwaitableFactory_2.html'
2026-12-18T16:19:29.6551555Z 2026-12-18T11:19:29: Creating report 455/984 (Assembly: Moq, Class: Moq.Async.AwaitExpression)
2026-12-18T16:19:29.6551798Z 2026-12-18T11:19:29: File 'src/Moq/Async/AwaitExpression.cs' does not exist (any more).
2026-12-18T16:19:29.6552628Z 2026-12-18T11:19:29: Writing report file 'Moq_AwaitExpression.html'
2026-12-18T16:19:29.6563104Z 2026-12-18T11:19:29: Creating report 456/984 (Assembly: Moq, Class: Moq.Async.TaskFactory)
2026-12-18T16:19:29.6563584Z 2026-12-18T11:19:29: File 'src/Moq/Async/TaskFactory.cs' does not exist (any more).
2026-12-18T16:19:29.6563933Z 2026-12-18T11:19:29: Writing report file 'Moq_TaskFactory.html'
2026-12-18T16:19:29.6575745Z 2026-12-18T11:19:29: Creating report 457/984 (Assembly: Moq, Class: Moq.Async.TaskFactory`1)
2026-12-18T16:19:29.6575994Z 2026-12-18T11:19:29: File 'src/Moq/Async/TaskFactory`1.cs' does not exist (any more).
2026-12-18T16:19:29.6576381Z 2026-12-18T11:19:29: Writing report file 'Moq_TaskFactory_1.html'
2026-12-18T16:19:29.6587000Z 2026-12-18T11:19:29: Creating report 458/984 (Assembly: Moq, Class: Moq.Async.ValueTaskFactory)
2026-12-18T16:19:29.6587404Z 2026-12-18T11:19:29: File 'src/Moq/Async/ValueTaskFactory.cs' does not exist (any more).
2026-12-18T16:19:29.6587606Z 2026-12-18T11:19:29: Writing report file 'Moq_ValueTaskFactory.html'
2026-12-18T16:19:29.6599696Z 2026-12-18T11:19:29: Creating report 459/984 (Assembly: Moq, Class: Moq.Async.ValueTaskFactory`1)
2026-12-18T16:19:29.6600026Z 2026-12-18T11:19:29: File 'src/Moq/Async/ValueTaskFactory`1.cs' does not exist (any more).
2026-12-18T16:19:29.6600353Z 2026-12-18T11:19:29: Writing report file 'Moq_ValueTaskFactory_1.html'
2026-12-18T16:19:29.6610211Z 2026-12-18T11:19:29: Creating report 460/984 (Assembly: Moq, Class: Moq.Behavior)
2026-12-18T16:19:29.6610453Z 2026-12-18T11:19:29: File 'src/Moq/Behavior.cs' does not exist (any more).
2026-12-18T16:19:29.6610687Z 2026-12-18T11:19:29: Writing report file 'Moq_Behavior.html'
2026-12-18T16:19:29.6624313Z 2026-12-18T11:19:29: Creating report 461/984 (Assembly: Moq, Class: Moq.Behaviors.Callback)
2026-12-18T16:19:29.6624714Z 2026-12-18T11:19:29: File 'src/Moq/Behaviors/Callback.cs' does not exist (any more).
2026-12-18T16:19:29.6625149Z 2026-12-18T11:19:29: Writing report file 'Moq_Callback.html'
2026-12-18T16:19:29.6634572Z 2026-12-18T11:19:29: Creating report 462/984 (Assembly: Moq, Class: Moq.Behaviors.NoOp)
2026-12-18T16:19:29.6634857Z 2026-12-18T11:19:29: File 'src/Moq/Behaviors/NoOp.cs' does not exist (any more).
2026-12-18T16:19:29.6635305Z 2026-12-18T11:19:29: Writing report file 'Moq_NoOp.html'
2026-12-18T16:19:29.6648999Z 2026-12-18T11:19:29: Creating report 463/984 (Assembly: Moq, Class: Moq.Behaviors.RaiseEvent)
2026-12-18T16:19:29.6650683Z 2026-12-18T11:19:29: File 'src/Moq/Behaviors/RaiseEvent.cs' does not exist (any more).
2026-12-18T16:19:29.6650901Z 2026-12-18T11:19:29: Writing report file 'Moq_RaiseEvent.html'
2026-12-18T16:19:29.6657748Z 2026-12-18T11:19:29: Creating report 464/984 (Assembly: Moq, Class: Moq.Behaviors.ReturnBase)
2026-12-18T16:19:29.6657994Z 2026-12-18T11:19:29: File 'src/Moq/Behaviors/ReturnBase.cs' does not exist (any more).
2026-12-18T16:19:29.6658210Z 2026-12-18T11:19:29: Writing report file 'Moq_ReturnBase.html'
2026-12-18T16:19:29.6669273Z 2026-12-18T11:19:29: Creating report 465/984 (Assembly: Moq, Class: Moq.Behaviors.ReturnBaseOrDefaultValue)
2026-12-18T16:19:29.6669587Z 2026-12-18T11:19:29: File 'src/Moq/Behaviors/ReturnBaseOrDefaultValue.cs' does not exist (any more).
2026-12-18T16:19:29.6669846Z 2026-12-18T11:19:29: Writing report file 'Moq_ReturnBaseOrDefaultValue.html'
2026-12-18T16:19:29.6683304Z 2026-12-18T11:19:29: Creating report 466/984 (Assembly: Moq, Class: Moq.Behaviors.ReturnComputedValue)
2026-12-18T16:19:29.6683629Z 2026-12-18T11:19:29: File 'src/Moq/Behaviors/ReturnComputedValue.cs' does not exist (any more).
2026-12-18T16:19:29.6683890Z 2026-12-18T11:19:29: Writing report file 'Moq_ReturnComputedValue.html'
2026-12-18T16:19:29.6727359Z 2026-12-18T11:19:29: Creating report 467/984 (Assembly: Moq, Class: Moq.Behaviors.ReturnValue)
2026-12-18T16:19:29.6727615Z 2026-12-18T11:19:29: File 'src/Moq/Behaviors/ReturnValue.cs' does not exist (any more).
2026-12-18T16:19:29.6727834Z 2026-12-18T11:19:29: Writing report file 'Moq_ReturnValue.html'
2026-12-18T16:19:29.6728051Z 2026-12-18T11:19:29: Creating report 468/984 (Assembly: Moq, Class: Moq.Behaviors.ThrowComputedException)
2026-12-18T16:19:29.6728284Z 2026-12-18T11:19:29: File 'src/Moq/Behaviors/ThrowComputedException.cs' does not exist (any more).
2026-12-18T16:19:29.6728510Z 2026-12-18T11:19:29: Writing report file 'Moq_ThrowComputedException.html'
2026-12-18T16:19:29.6728728Z 2026-12-18T11:19:29: Creating report 469/984 (Assembly: Moq, Class: Moq.Behaviors.ThrowException)
2026-12-18T16:19:29.6728942Z 2026-12-18T11:19:29: File 'src/Moq/Behaviors/ThrowException.cs' does not exist (any more).
2026-12-18T16:19:29.6729152Z 2026-12-18T11:19:29: Writing report file 'Moq_ThrowException.html'
2026-12-18T16:19:29.6729399Z 2026-12-18T11:19:29: Creating report 470/984 (Assembly: Moq, Class: Moq.Behaviors.VerifyInvocationCount)
2026-12-18T16:19:29.6729623Z 2026-12-18T11:19:29: File 'src/Moq/Behaviors/VerifyInvocationCount.cs' does not exist (any more).
2026-12-18T16:19:29.6729840Z 2026-12-18T11:19:29: Writing report file 'Moq_VerifyInvocationCount.html'
2026-12-18T16:19:29.6741040Z 2026-12-18T11:19:29: Creating report 471/984 (Assembly: Moq, Class: Moq.Capture)
2026-12-18T16:19:29.6741337Z 2026-12-18T11:19:29: File 'src/Moq/Capture.cs' does not exist (any more).
2026-12-18T16:19:29.6741660Z 2026-12-18T11:19:29: Writing report file 'Moq_Capture.html'
2026-12-18T16:19:29.6752601Z 2026-12-18T11:19:29: Creating report 472/984 (Assembly: Moq, Class: Moq.CaptureMatch`1)
2026-12-18T16:19:29.6752960Z 2026-12-18T11:19:29: File 'src/Moq/CaptureMatch.cs' does not exist (any more).
2026-12-18T16:19:29.6753208Z 2026-12-18T11:19:29: Writing report file 'Moq_CaptureMatch_1.html'
2026-12-18T16:19:29.6765164Z 2026-12-18T11:19:29: Creating report 473/984 (Assembly: Moq, Class: Moq.CastleProxyFactory)
2026-12-18T16:19:29.6765422Z 2026-12-18T11:19:29: File 'src/Moq/Interception/CastleProxyFactory.cs' does not exist (any more).
2026-12-18T16:19:29.6765923Z 2026-12-18T11:19:29: Writing report file 'Moq_CastleProxyFactory.html'
2026-12-18T16:19:29.6789230Z 2026-12-18T11:19:29: Creating report 474/984 (Assembly: Moq, Class: Moq.Condition)
2026-12-18T16:19:29.6789506Z 2026-12-18T11:19:29: File 'src/Moq/Condition.cs' does not exist (any more).
2026-12-18T16:19:29.6789980Z 2026-12-18T11:19:29: Writing report file 'Moq_Condition.html'
2026-12-18T16:19:29.6790205Z 2026-12-18T11:19:29: Creating report 475/984 (Assembly: Moq, Class: Moq.DefaultExpressionCompiler)
2026-12-18T16:19:29.6790420Z 2026-12-18T11:19:29: File 'src/Moq/DefaultExpressionCompiler.cs' does not exist (any more).
2026-12-18T16:19:29.6790626Z 2026-12-18T11:19:29: Writing report file 'Moq_DefaultExpressionCompiler.html'
2026-12-18T16:19:29.6800319Z 2026-12-18T11:19:29: Creating report 476/984 (Assembly: Moq, Class: Moq.DefaultValueProvider)
2026-12-18T16:19:29.6800649Z 2026-12-18T11:19:29: File 'src/Moq/DefaultValueProvider.cs' does not exist (any more).
2026-12-18T16:19:29.6800952Z 2026-12-18T11:19:29: Writing report file 'Moq_DefaultValueProvider.html'
2026-12-18T16:19:29.6811943Z 2026-12-18T11:19:29: Creating report 477/984 (Assembly: Moq, Class: Moq.EmptyDefaultValueProvider)
2026-12-18T16:19:29.6812739Z 2026-12-18T11:19:29: File 'src/Moq/EmptyDefaultValueProvider.cs' does not exist (any more).
2026-12-18T16:19:29.6813049Z 2026-12-18T11:19:29: Writing report file 'Moq_EmptyDefaultValueProvider.html'
2026-12-18T16:19:29.6833964Z 2026-12-18T11:19:29: Creating report 478/984 (Assembly: Moq, Class: Moq.Evaluator)
2026-12-18T16:19:29.6838073Z 2026-12-18T11:19:29: File 'src/Moq/Evaluator.cs' does not exist (any more).
2026-12-18T16:19:29.6838341Z 2026-12-18T11:19:29: Writing report file 'Moq_Evaluator.html'
2026-12-18T16:19:29.6845665Z 2026-12-18T11:19:29: Creating report 479/984 (Assembly: Moq, Class: Moq.EventHandlerCollection)
2026-12-18T16:19:29.6846306Z 2026-12-18T11:19:29: File 'src/Moq/EventHandlerCollection.cs' does not exist (any more).
2026-12-18T16:19:29.6846667Z 2026-12-18T11:19:29: Writing report file 'Moq_EventHandlerCollection.html'
2026-12-18T16:19:29.6873833Z 2026-12-18T11:19:29: Creating report 480/984 (Assembly: Moq, Class: Moq.Expectation)
2026-12-18T16:19:29.6874155Z 2026-12-18T11:19:29: File 'src/Moq/Expectation.cs' does not exist (any more).
2026-12-18T16:19:29.6874457Z 2026-12-18T11:19:29: Writing report file 'Moq_Expectation.html'
2026-12-18T16:19:29.6887910Z 2026-12-18T11:19:29: Creating report 481/984 (Assembly: Moq, Class: Moq.ExpressionComparer)
2026-12-18T16:19:29.6888484Z 2026-12-18T11:19:29: File 'src/Moq/ExpressionComparer.cs' does not exist (any more).
2026-12-18T16:19:29.6889320Z 2026-12-18T11:19:29: Writing report file 'Moq_ExpressionComparer.html'
2026-12-18T16:19:29.6917954Z 2026-12-18T11:19:29: Creating report 482/984 (Assembly: Moq, Class: Moq.ExpressionCompiler)
2026-12-18T16:19:29.6918319Z 2026-12-18T11:19:29: File 'src/Moq/ExpressionCompiler.cs' does not exist (any more).
2026-12-18T16:19:29.6920632Z 2026-12-18T11:19:29: Writing report file 'Moq_ExpressionCompiler.html'
2026-12-18T16:19:29.6959553Z 2026-12-18T11:19:29: Creating report 483/984 (Assembly: Moq, Class: Moq.ExpressionExtensions)
2026-12-18T16:19:29.6959919Z 2026-12-18T11:19:29: File 'src/Moq/ExpressionExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.6960254Z 2026-12-18T11:19:29: File 'src/Moq/Expressions/Visitors/Apply.cs' does not exist (any more).
2026-12-18T16:19:29.6960569Z 2026-12-18T11:19:29: Writing report file 'Moq_ExpressionExtensions.html'
2026-12-18T16:19:29.6960936Z 2026-12-18T11:19:29: Creating report 484/984 (Assembly: Moq, Class: Moq.ExpressionReconstructor)
2026-12-18T16:19:29.6961271Z 2026-12-18T11:19:29: File 'src/Moq/ExpressionReconstructor.cs' does not exist (any more).
2026-12-18T16:19:29.6961592Z 2026-12-18T11:19:29: Writing report file 'Moq_ExpressionReconstructor.html'
2026-12-18T16:19:29.6979655Z 2026-12-18T11:19:29: Creating report 485/984 (Assembly: Moq, Class: Moq.Expressions.Visitors.ConstructorCallVisitor)
2026-12-18T16:19:29.6980577Z 2026-12-18T11:19:29: File 'src/Moq/Expressions/Visitors/ConstructorCallVisitor.cs' does not exist (any more).
2026-12-18T16:19:29.6981042Z 2026-12-18T11:19:29: Writing report file 'Moq_ConstructorCallVisitor.html'
2026-12-18T16:19:29.6998108Z 2026-12-18T11:19:29: Creating report 486/984 (Assembly: Moq, Class: Moq.Expressions.Visitors.EvaluateCaptures)
2026-12-18T16:19:29.6998704Z 2026-12-18T11:19:29: File 'src/Moq/Expressions/Visitors/EvaluateCaptures.cs' does not exist (any more).
2026-12-18T16:19:29.6998953Z 2026-12-18T11:19:29: Writing report file 'Moq_EvaluateCaptures.html'
2026-12-18T16:19:29.7027619Z 2026-12-18T11:19:29: Creating report 487/984 (Assembly: Moq, Class: Moq.Expressions.Visitors.UpgradePropertyAccessorMethods)
2026-12-18T16:19:29.7028064Z 2026-12-18T11:19:29: File 'src/Moq/Expressions/Visitors/UpgradePropertyAccessorMethods.cs' does not exist (any more).
2026-12-18T16:19:29.7028754Z 2026-12-18T11:19:29: Writing report file 'Moq_UpgradePropertyAccessorMethods.html'
2026-12-18T16:19:29.7103157Z 2026-12-18T11:19:29: Creating report 488/984 (Assembly: Moq, Class: Moq.Extensions)
2026-12-18T16:19:29.7103562Z 2026-12-18T11:19:29: File 'src/Moq/Extensions.cs' does not exist (any more).
2026-12-18T16:19:29.7131968Z 2026-12-18T11:19:29: Writing report file 'Moq_Extensions.html'
2026-12-18T16:19:29.7132975Z 2026-12-18T11:19:29: Creating report 489/984 (Assembly: Moq, Class: Moq.FailForStrictMock)
2026-12-18T16:19:29.7133721Z 2026-12-18T11:19:29: File 'src/Moq/Interception/InterceptionAspects.cs' does not exist (any more).
2026-12-18T16:19:29.7134252Z 2026-12-18T11:19:29: Writing report file 'Moq_FailForStrictMock.html'
2026-12-18T16:19:29.7150003Z 2026-12-18T11:19:29: Creating report 490/984 (Assembly: Moq, Class: Moq.FindAndExecuteMatchingSetup)
2026-12-18T16:19:29.7150394Z 2026-12-18T11:19:29: File 'src/Moq/Interception/InterceptionAspects.cs' does not exist (any more).
2026-12-18T16:19:29.7151384Z 2026-12-18T11:19:29: Writing report file 'Moq_FindAndExecuteMatchingSetup.html'
2026-12-18T16:19:29.7169073Z 2026-12-18T11:19:29: Creating report 491/984 (Assembly: Moq, Class: Moq.GeneratedReturnsExtensions)
2026-12-18T16:19:29.7218271Z 2026-12-18T11:19:29: File 'src/Moq/ReturnsExtensions.Generated.cs' does not exist (any more).
2026-12-18T16:19:29.7218965Z 2026-12-18T11:19:29: Writing report file 'Moq_GeneratedReturnsExtensions.html'
2026-12-18T16:19:29.7219317Z 2026-12-18T11:19:29: Creating report 492/984 (Assembly: Moq, Class: Moq.Guard)
2026-12-18T16:19:29.7219631Z 2026-12-18T11:19:29: File 'src/Moq/Guard.cs' does not exist (any more).
2026-12-18T16:19:29.7219885Z 2026-12-18T11:19:29: Writing report file 'Moq_Guard.html'
2026-12-18T16:19:29.7240405Z 2026-12-18T11:19:29: Creating report 493/984 (Assembly: Moq, Class: Moq.HandleEventSubscription)
2026-12-18T16:19:29.7240772Z 2026-12-18T11:19:29: File 'src/Moq/Interception/InterceptionAspects.cs' does not exist (any more).
2026-12-18T16:19:29.7241001Z 2026-12-18T11:19:29: Writing report file 'Moq_HandleEventSubscription.html'
2026-12-18T16:19:29.7267179Z 2026-12-18T11:19:29: Creating report 494/984 (Assembly: Moq, Class: Moq.HandleWellKnownMethods)
2026-12-18T16:19:29.7267613Z 2026-12-18T11:19:29: File 'src/Moq/Interception/InterceptionAspects.cs' does not exist (any more).
2026-12-18T16:19:29.7267915Z 2026-12-18T11:19:29: Writing report file 'Moq_HandleWellKnownMethods.html'
2026-12-18T16:19:29.7268582Z 2026-12-18T11:19:29: Creating report 495/984 (Assembly: Moq, Class: Moq.ImmutablePopOnlyStack`1)
2026-12-18T16:19:29.7269182Z 2026-12-18T11:19:29: File 'src/Moq/ImmutablePopOnlyStack.cs' does not exist (any more).
2026-12-18T16:19:29.7269485Z 2026-12-18T11:19:29: Writing report file 'Moq_ImmutablePopOnlyStack_1.html'
2026-12-18T16:19:29.7281021Z 2026-12-18T11:19:29: Creating report 496/984 (Assembly: Moq, Class: Moq.InnerMockSetup)
2026-12-18T16:19:29.7281511Z 2026-12-18T11:19:29: File 'src/Moq/InnerMockSetup.cs' does not exist (any more).
2026-12-18T16:19:29.7282194Z 2026-12-18T11:19:29: Writing report file 'Moq_InnerMockSetup.html'
2026-12-18T16:19:29.7292910Z 2026-12-18T11:19:29: Creating report 497/984 (Assembly: Moq, Class: Moq.Internals.InterfaceProxy)
2026-12-18T16:19:29.7293214Z 2026-12-18T11:19:29: File 'src/Moq/Interception/InterfaceProxy.cs' does not exist (any more).
2026-12-18T16:19:29.7293728Z 2026-12-18T11:19:29: Writing report file 'Moq_InterfaceProxy.html'
2026-12-18T16:19:29.7334201Z 2026-12-18T11:19:29: Creating report 498/984 (Assembly: Moq, Class: Moq.Invocation)
2026-12-18T16:19:29.7334697Z 2026-12-18T11:19:29: File 'src/Moq/Invocation.cs' does not exist (any more).
2026-12-18T16:19:29.7335051Z 2026-12-18T11:19:29: Writing report file 'Moq_Invocation.html'
2026-12-18T16:19:29.7335420Z 2026-12-18T11:19:29: Creating report 499/984 (Assembly: Moq, Class: Moq.InvocationAction)
2026-12-18T16:19:29.7335802Z 2026-12-18T11:19:29: File 'src/Moq/InvocationAction.cs' does not exist (any more).
2026-12-18T16:19:29.7336188Z 2026-12-18T11:19:29: Writing report file 'Moq_InvocationAction.html'
2026-12-18T16:19:29.7341703Z 2026-12-18T11:19:29: Creating report 500/984 (Assembly: Moq, Class: Moq.InvocationCollection)
2026-12-18T16:19:29.7342002Z 2026-12-18T11:19:29: File 'src/Moq/InvocationCollection.cs' does not exist (any more).
2026-12-18T16:19:29.7342217Z 2026-12-18T11:19:29: Writing report file 'Moq_InvocationCollection.html'
2026-12-18T16:19:29.7356757Z 2026-12-18T11:19:29: Creating report 501/984 (Assembly: Moq, Class: Moq.InvocationFunc)
2026-12-18T16:19:29.7357235Z 2026-12-18T11:19:29: File 'src/Moq/InvocationFunc.cs' does not exist (any more).
2026-12-18T16:19:29.7357610Z 2026-12-18T11:19:29: Writing report file 'Moq_InvocationFunc.html'
2026-12-18T16:19:29.7369913Z 2026-12-18T11:19:29: Creating report 502/984 (Assembly: Moq, Class: Moq.It)
2026-12-18T16:19:29.7370246Z 2026-12-18T11:19:29: File 'src/Moq/It.cs' does not exist (any more).
2026-12-18T16:19:29.7370566Z 2026-12-18T11:19:29: Writing report file 'Moq_It.html'
2026-12-18T16:19:29.7385347Z 2026-12-18T11:19:29: Creating report 503/984 (Assembly: Moq, Class: Moq.Language.Flow.NonVoidSetupPhrase`2)
2026-12-18T16:19:29.7385766Z 2026-12-18T11:19:29: File 'src/Moq/Language/Flow/NonVoidSetupPhrase.cs' does not exist (any more).
2026-12-18T16:19:29.7386078Z 2026-12-18T11:19:29: Writing report file 'Moq_NonVoidSetupPhrase_2.html'
2026-12-18T16:19:29.7420096Z 2026-12-18T11:19:29: Creating report 504/984 (Assembly: Moq, Class: Moq.Language.Flow.SetterSetupPhrase`2)
2026-12-18T16:19:29.7420526Z 2026-12-18T11:19:29: File 'src/Moq/Language/Flow/SetterSetupPhrase.cs' does not exist (any more).
2026-12-18T16:19:29.7420836Z 2026-12-18T11:19:29: Writing report file 'Moq_SetterSetupPhrase_2.html'
2026-12-18T16:19:29.7446844Z 2026-12-18T11:19:29: Creating report 505/984 (Assembly: Moq, Class: Moq.Language.Flow.SetupPhrase)
2026-12-18T16:19:29.7447105Z 2026-12-18T11:19:29: File 'src/Moq/Language/Flow/SetupPhrase.cs' does not exist (any more).
2026-12-18T16:19:29.7447332Z 2026-12-18T11:19:29: Writing report file 'Moq_SetupPhrase.html'
2026-12-18T16:19:29.7454655Z 2026-12-18T11:19:29: Creating report 506/984 (Assembly: Moq, Class: Moq.Language.Flow.SetupSequencePhrase)
2026-12-18T16:19:29.7454909Z 2026-12-18T11:19:29: File 'src/Moq/Language/Flow/SetupSequencePhrase.cs' does not exist (any more).
2026-12-18T16:19:29.7455137Z 2026-12-18T11:19:29: Writing report file 'Moq_SetupSequencePhrase.html'
2026-12-18T16:19:29.7458453Z 2026-12-18T11:19:29: Creating report 507/984 (Assembly: Moq, Class: Moq.Language.Flow.SetupSequencePhrase`1)
2026-12-18T16:19:29.7458718Z 2026-12-18T11:19:29: File 'src/Moq/Language/Flow/SetupSequencePhrase.cs' does not exist (any more).
2026-12-18T16:19:29.7459000Z 2026-12-18T11:19:29: Writing report file 'Moq_SetupSequencePhrase_1.html'
2026-12-18T16:19:29.7469740Z 2026-12-18T11:19:29: Creating report 508/984 (Assembly: Moq, Class: Moq.Language.Flow.VoidSetupPhrase`1)
2026-12-18T16:19:29.7470073Z 2026-12-18T11:19:29: File 'src/Moq/Language/Flow/VoidSetupPhrase.cs' does not exist (any more).
2026-12-18T16:19:29.7470546Z 2026-12-18T11:19:29: Writing report file 'Moq_VoidSetupPhrase_1.html'
2026-12-18T16:19:29.7484046Z 2026-12-18T11:19:29: Creating report 509/984 (Assembly: Moq, Class: Moq.Language.Flow.WhenPhrase`1)
2026-12-18T16:19:29.7484429Z 2026-12-18T11:19:29: File 'src/Moq/Language/Flow/WhenPhrase.cs' does not exist (any more).
2026-12-18T16:19:29.7485003Z 2026-12-18T11:19:29: Writing report file 'Moq_WhenPhrase_1.html'
2026-12-18T16:19:29.7498187Z 2026-12-18T11:19:29: Creating report 510/984 (Assembly: Moq, Class: Moq.Linq.MockQueryable`1)
2026-12-18T16:19:29.7498643Z 2026-12-18T11:19:29: File 'src/Moq/Linq/MockQuery.cs' does not exist (any more).
2026-12-18T16:19:29.7498981Z 2026-12-18T11:19:29: Writing report file 'Moq_MockQueryable_1.html'
2026-12-18T16:19:29.7511006Z 2026-12-18T11:19:29: Creating report 511/984 (Assembly: Moq, Class: Moq.Linq.MockSetupsBuilder)
2026-12-18T16:19:29.7512411Z 2026-12-18T11:19:29: File 'src/Moq/Linq/MockSetupsBuilder.cs' does not exist (any more).
2026-12-18T16:19:29.7513708Z 2026-12-18T11:19:29: Writing report file 'Moq_MockSetupsBuilder.html'
2026-12-18T16:19:29.7524775Z 2026-12-18T11:19:29: Creating report 512/984 (Assembly: Moq, Class: Moq.LookupOrFallbackDefaultValueProvider)
2026-12-18T16:19:29.7525158Z 2026-12-18T11:19:29: File 'src/Moq/LookupOrFallbackDefaultValueProvider.cs' does not exist (any more).
2026-12-18T16:19:29.7525544Z 2026-12-18T11:19:29: Writing report file 'Moq_LookupOrFallbackDefaultValueProvider.html'
2026-12-18T16:19:29.7536406Z 2026-12-18T11:19:29: Creating report 513/984 (Assembly: Moq, Class: Moq.Match)
2026-12-18T16:19:29.7537083Z 2026-12-18T11:19:29: File 'src/Moq/Match.cs' does not exist (any more).
2026-12-18T16:19:29.7537409Z 2026-12-18T11:19:29: Writing report file 'Moq_Match.html'
2026-12-18T16:19:29.7550994Z 2026-12-18T11:19:29: Creating report 514/984 (Assembly: Moq, Class: Moq.Match`1)
2026-12-18T16:19:29.7551240Z 2026-12-18T11:19:29: File 'src/Moq/Match.cs' does not exist (any more).
2026-12-18T16:19:29.7551486Z 2026-12-18T11:19:29: Writing report file 'Moq_Match_1.html'
2026-12-18T16:19:29.7565425Z 2026-12-18T11:19:29: Creating report 515/984 (Assembly: Moq, Class: Moq.MatcherFactory)
2026-12-18T16:19:29.7565795Z 2026-12-18T11:19:29: File 'src/Moq/MatcherFactory.cs' does not exist (any more).
2026-12-18T16:19:29.7566158Z 2026-12-18T11:19:29: Writing report file 'Moq_MatcherFactory.html'
2026-12-18T16:19:29.7578828Z 2026-12-18T11:19:29: Creating report 516/984 (Assembly: Moq, Class: Moq.MatcherObserver)
2026-12-18T16:19:29.7579700Z 2026-12-18T11:19:29: File 'src/Moq/MatcherObserver.cs' does not exist (any more).
2026-12-18T16:19:29.7580022Z 2026-12-18T11:19:29: Writing report file 'Moq_MatcherObserver.html'
2026-12-18T16:19:29.7592431Z 2026-12-18T11:19:29: Creating report 517/984 (Assembly: Moq, Class: Moq.Matchers.AnyMatcher)
2026-12-18T16:19:29.7593450Z 2026-12-18T11:19:29: File 'src/Moq/Matchers/AnyMatcher.cs' does not exist (any more).
2026-12-18T16:19:29.7593801Z 2026-12-18T11:19:29: Writing report file 'Moq_AnyMatcher.html'
2026-12-18T16:19:29.7606294Z 2026-12-18T11:19:29: Creating report 518/984 (Assembly: Moq, Class: Moq.Matchers.ConstantMatcher)
2026-12-18T16:19:29.7606649Z 2026-12-18T11:19:29: File 'src/Moq/Matchers/ConstantMatcher.cs' does not exist (any more).
2026-12-18T16:19:29.7606984Z 2026-12-18T11:19:29: Writing report file 'Moq_ConstantMatcher.html'
2026-12-18T16:19:29.7617549Z 2026-12-18T11:19:29: Creating report 519/984 (Assembly: Moq, Class: Moq.Matchers.ExpressionMatcher)
2026-12-18T16:19:29.7617946Z 2026-12-18T11:19:29: File 'src/Moq/Matchers/ExpressionMatcher.cs' does not exist (any more).
2026-12-18T16:19:29.7618261Z 2026-12-18T11:19:29: Writing report file 'Moq_ExpressionMatcher.html'
2026-12-18T16:19:29.7644125Z 2026-12-18T11:19:29: Creating report 520/984 (Assembly: Moq, Class: Moq.Matchers.LazyEvalMatcher)
2026-12-18T16:19:29.7644433Z 2026-12-18T11:19:29: File 'src/Moq/Matchers/LazyEvalMatcher.cs' does not exist (any more).
2026-12-18T16:19:29.7644865Z 2026-12-18T11:19:29: Writing report file 'Moq_LazyEvalMatcher.html'
2026-12-18T16:19:29.7645087Z 2026-12-18T11:19:29: Creating report 521/984 (Assembly: Moq, Class: Moq.Matchers.MatcherAttributeMatcher)
2026-12-18T16:19:29.7645315Z 2026-12-18T11:19:29: File 'src/Moq/Matchers/MatcherAttributeMatcher.cs' does not exist (any more).
2026-12-18T16:19:29.7645637Z 2026-12-18T11:19:29: Writing report file 'Moq_MatcherAttributeMatcher.html'
2026-12-18T16:19:29.7655324Z 2026-12-18T11:19:29: Creating report 522/984 (Assembly: Moq, Class: Moq.Matchers.ParamArrayMatcher)
2026-12-18T16:19:29.7655911Z 2026-12-18T11:19:29: File 'src/Moq/Matchers/ParamArrayMatcher.cs' does not exist (any more).
2026-12-18T16:19:29.7656337Z 2026-12-18T11:19:29: Writing report file 'Moq_ParamArrayMatcher.html'
2026-12-18T16:19:29.7667812Z 2026-12-18T11:19:29: Creating report 523/984 (Assembly: Moq, Class: Moq.Matchers.RefMatcher)
2026-12-18T16:19:29.7668943Z 2026-12-18T11:19:29: File 'src/Moq/Matchers/RefMatcher.cs' does not exist (any more).
2026-12-18T16:19:29.7669424Z 2026-12-18T11:19:29: Writing report file 'Moq_RefMatcher.html'
2026-12-18T16:19:29.7683958Z 2026-12-18T11:19:29: Creating report 524/984 (Assembly: Moq, Class: Moq.MatchExpression)
2026-12-18T16:19:29.7684285Z 2026-12-18T11:19:29: File 'src/Moq/MatchExpression.cs' does not exist (any more).
2026-12-18T16:19:29.7684548Z 2026-12-18T11:19:29: Writing report file 'Moq_MatchExpression.html'
2026-12-18T16:19:29.7696995Z 2026-12-18T11:19:29: Creating report 525/984 (Assembly: Moq, Class: Moq.MatchFactory)
2026-12-18T16:19:29.7697396Z 2026-12-18T11:19:29: File 'src/Moq/Match.cs' does not exist (any more).
2026-12-18T16:19:29.7697698Z 2026-12-18T11:19:29: Writing report file 'Moq_MatchFactory.html'
2026-12-18T16:19:29.7709861Z 2026-12-18T11:19:29: Creating report 526/984 (Assembly: Moq, Class: Moq.MethodCall)
2026-12-18T16:19:29.7712346Z 2026-12-18T11:19:29: File 'src/Moq/MethodCall.cs' does not exist (any more).
2026-12-18T16:19:29.7715650Z 2026-12-18T11:19:29: Writing report file 'Moq_MethodCall.html'
2026-12-18T16:19:29.7722976Z 2026-12-18T11:19:29: Creating report 527/984 (Assembly: Moq, Class: Moq.MethodExpectation)
2026-12-18T16:19:29.7723350Z 2026-12-18T11:19:29: File 'src/Moq/MethodExpectation.cs' does not exist (any more).
2026-12-18T16:19:29.7724015Z 2026-12-18T11:19:29: Writing report file 'Moq_MethodExpectation.html'
2026-12-18T16:19:29.7736209Z 2026-12-18T11:19:29: Creating report 528/984 (Assembly: Moq, Class: Moq.MethodSetup)
2026-12-18T16:19:29.7736680Z 2026-12-18T11:19:29: File 'src/Moq/MethodSetup.cs' does not exist (any more).
2026-12-18T16:19:29.7737013Z 2026-12-18T11:19:29: Writing report file 'Moq_MethodSetup.html'
2026-12-18T16:19:29.7747495Z 2026-12-18T11:19:29: Creating report 529/984 (Assembly: Moq, Class: Moq.Mock)
2026-12-18T16:19:29.7748201Z 2026-12-18T11:19:29: File 'src/Moq/Interception/Mock.cs' does not exist (any more).
2026-12-18T16:19:29.7749117Z 2026-12-18T11:19:29: File 'src/Moq/Linq/Mock.cs' does not exist (any more).
2026-12-18T16:19:29.7749527Z 2026-12-18T11:19:29: File 'src/Moq/Mock.cs' does not exist (any more).
2026-12-18T16:19:29.7750873Z 2026-12-18T11:19:29: Writing report file 'Moq_Mock.html'
2026-12-18T16:19:29.7766999Z 2026-12-18T11:19:29: Creating report 530/984 (Assembly: Moq, Class: Moq.Mock`1)
2026-12-18T16:19:29.7767314Z 2026-12-18T11:19:29: File 'src/Moq/Mock`1.cs' does not exist (any more).
2026-12-18T16:19:29.7769548Z 2026-12-18T11:19:29: File 'src/Moq/Obsolete/Mock.Generic.Legacy.cs' does not exist (any more).
2026-12-18T16:19:29.7769912Z 2026-12-18T11:19:29: Writing report file 'Moq_Mock_1.html'
2026-12-18T16:19:29.7787853Z 2026-12-18T11:19:29: Creating report 531/984 (Assembly: Moq, Class: Moq.MockDefaultValueProvider)
2026-12-18T16:19:29.7788183Z 2026-12-18T11:19:29: File 'src/Moq/MockDefaultValueProvider.cs' does not exist (any more).
2026-12-18T16:19:29.7788402Z 2026-12-18T11:19:29: Writing report file 'Moq_MockDefaultValueProvider.html'
2026-12-18T16:19:29.7799770Z 2026-12-18T11:19:29: Creating report 532/984 (Assembly: Moq, Class: Moq.MockException)
2026-12-18T16:19:29.7800633Z 2026-12-18T11:19:29: File 'src/Moq/MockException.cs' does not exist (any more).
2026-12-18T16:19:29.7800914Z 2026-12-18T11:19:29: Writing report file 'Moq_MockException.html'
2026-12-18T16:19:29.7818187Z 2026-12-18T11:19:29: Creating report 533/984 (Assembly: Moq, Class: Moq.MockExtensions)
2026-12-18T16:19:29.7818817Z 2026-12-18T11:19:29: File 'src/Moq/MockExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.7819585Z 2026-12-18T11:19:29: File 'src/Moq/Obsolete/MockExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.7820269Z 2026-12-18T11:19:29: Writing report file 'Moq_MockExtensions.html'
2026-12-18T16:19:29.7843365Z 2026-12-18T11:19:29: Creating report 534/984 (Assembly: Moq, Class: Moq.MockFactory)
2026-12-18T16:19:29.7843799Z 2026-12-18T11:19:29: File 'src/Moq/Obsolete/MockFactory.cs' does not exist (any more).
2026-12-18T16:19:29.7849718Z 2026-12-18T11:19:29: Writing report file 'Moq_MockFactory.html'
2026-12-18T16:19:29.7869741Z 2026-12-18T11:19:29: Creating report 535/984 (Assembly: Moq, Class: Moq.MockLegacyExtensions)
2026-12-18T16:19:29.7870932Z 2026-12-18T11:19:29: File 'src/Moq/Obsolete/Mock.Generic.Legacy.cs' does not exist (any more).
2026-12-18T16:19:29.7871158Z 2026-12-18T11:19:29: Writing report file 'Moq_MockLegacyExtensions.html'
2026-12-18T16:19:29.7891190Z 2026-12-18T11:19:29: Creating report 536/984 (Assembly: Moq, Class: Moq.MockRepository)
2026-12-18T16:19:29.7891438Z 2026-12-18T11:19:29: File 'src/Moq/Linq/MockRepository.cs' does not exist (any more).
2026-12-18T16:19:29.7891652Z 2026-12-18T11:19:29: File 'src/Moq/MockRepository.cs' does not exist (any more).
2026-12-18T16:19:29.7893032Z 2026-12-18T11:19:29: Writing report file 'Moq_MockRepository.html'
2026-12-18T16:19:29.7913304Z 2026-12-18T11:19:29: Creating report 537/984 (Assembly: Moq, Class: Moq.Mocks)
2026-12-18T16:19:29.7913573Z 2026-12-18T11:19:29: File 'src/Moq/Linq/Mocks.cs' does not exist (any more).
2026-12-18T16:19:29.7913984Z 2026-12-18T11:19:29: Writing report file 'Moq_Mocks.html'
2026-12-18T16:19:29.7927942Z 2026-12-18T11:19:29: Creating report 538/984 (Assembly: Moq, Class: Moq.MockSequence)
2026-12-18T16:19:29.7928363Z 2026-12-18T11:19:29: File 'src/Moq/MockSequence.cs' does not exist (any more).
2026-12-18T16:19:29.7929031Z 2026-12-18T11:19:29: Writing report file 'Moq_MockSequence.html'
2026-12-18T16:19:29.7948758Z 2026-12-18T11:19:29: Creating report 539/984 (Assembly: Moq, Class: Moq.MockSequenceHelper)
2026-12-18T16:19:29.7949186Z 2026-12-18T11:19:29: File 'src/Moq/MockSequence.cs' does not exist (any more).
2026-12-18T16:19:29.7949518Z 2026-12-18T11:19:29: Writing report file 'Moq_MockSequenceHelper.html'
2026-12-18T16:19:29.7969425Z 2026-12-18T11:19:29: Creating report 540/984 (Assembly: Moq, Class: Moq.ObsoleteMockExtensions)
2026-12-18T16:19:29.7970141Z 2026-12-18T11:19:29: File 'src/Moq/Obsolete/ObsoleteMockExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.7970632Z 2026-12-18T11:19:29: Writing report file 'Moq_ObsoleteMockExtensions.html'
2026-12-18T16:19:29.7991664Z 2026-12-18T11:19:29: Creating report 541/984 (Assembly: Moq, Class: Moq.Pair`2)
2026-12-18T16:19:29.7991945Z 2026-12-18T11:19:29: File 'src/Moq/Pair.cs' does not exist (any more).
2026-12-18T16:19:29.7992147Z 2026-12-18T11:19:29: Writing report file 'Moq_Pair_2.html'
2026-12-18T16:19:29.8016835Z 2026-12-18T11:19:29: Creating report 542/984 (Assembly: Moq, Class: Moq.ParameterTypes)
2026-12-18T16:19:29.8017168Z 2026-12-18T11:19:29: File 'src/Moq/ParameterTypes.cs' does not exist (any more).
2026-12-18T16:19:29.8017586Z 2026-12-18T11:19:29: Writing report file 'Moq_ParameterTypes.html'
2026-12-18T16:19:29.8035930Z 2026-12-18T11:19:29: Creating report 543/984 (Assembly: Moq, Class: Moq.Properties.Resources)
2026-12-18T16:19:29.8036338Z 2026-12-18T11:19:29: File 'src/Moq/Properties/Resources.Designer.cs' does not exist (any more).
2026-12-18T16:19:29.8037982Z 2026-12-18T11:19:29: Writing report file 'Moq_Resources.html'
2026-12-18T16:19:29.8057270Z 2026-12-18T11:19:29: Creating report 544/984 (Assembly: Moq, Class: Moq.Protected.ItExpr)
2026-12-18T16:19:29.8057981Z 2026-12-18T11:19:29: File 'src/Moq/Protected/ItExpr.cs' does not exist (any more).
2026-12-18T16:19:29.8058357Z 2026-12-18T11:19:29: Writing report file 'Moq_ItExpr.html'
2026-12-18T16:19:29.8073140Z 2026-12-18T11:19:29: Creating report 545/984 (Assembly: Moq, Class: Moq.Protected.ProtectedAsMock`2)
2026-12-18T16:19:29.8073444Z 2026-12-18T11:19:29: File 'src/Moq/Protected/ProtectedAsMock.cs' does not exist (any more).
2026-12-18T16:19:29.8075741Z 2026-12-18T11:19:29: Writing report file 'Moq_ProtectedAsMock_2.html'
2026-12-18T16:19:29.8089100Z 2026-12-18T11:19:29: Creating report 546/984 (Assembly: Moq, Class: Moq.Protected.ProtectedExtension)
2026-12-18T16:19:29.8089443Z 2026-12-18T11:19:29: File 'src/Moq/Protected/ProtectedExtension.cs' does not exist (any more).
2026-12-18T16:19:29.8089722Z 2026-12-18T11:19:29: Writing report file 'Moq_ProtectedExtension.html'
2026-12-18T16:19:29.8105408Z 2026-12-18T11:19:29: Creating report 547/984 (Assembly: Moq, Class: Moq.Protected.ProtectedMock`1)
2026-12-18T16:19:29.8105762Z 2026-12-18T11:19:29: File 'src/Moq/Protected/ProtectedMock.cs' does not exist (any more).
2026-12-18T16:19:29.8107332Z 2026-12-18T11:19:29: Writing report file 'Moq_ProtectedMock_1.html'
2026-12-18T16:19:29.8128024Z 2026-12-18T11:19:29: Creating report 548/984 (Assembly: Moq, Class: Moq.ProxyFactory)
2026-12-18T16:19:29.8128601Z 2026-12-18T11:19:29: File 'src/Moq/Interception/ProxyFactory.cs' does not exist (any more).
2026-12-18T16:19:29.8129086Z 2026-12-18T11:19:29: Writing report file 'Moq_ProxyFactory.html'
2026-12-18T16:19:29.8138948Z 2026-12-18T11:19:29: Creating report 549/984 (Assembly: Moq, Class: Moq.RecordInvocation)
2026-12-18T16:19:29.8139383Z 2026-12-18T11:19:29: File 'src/Moq/Interception/InterceptionAspects.cs' does not exist (any more).
2026-12-18T16:19:29.8139705Z 2026-12-18T11:19:29: Writing report file 'Moq_RecordInvocation.html'
2026-12-18T16:19:29.8152272Z 2026-12-18T11:19:29: Creating report 550/984 (Assembly: Moq, Class: Moq.Return)
2026-12-18T16:19:29.8152935Z 2026-12-18T11:19:29: File 'src/Moq/Interception/InterceptionAspects.cs' does not exist (any more).
2026-12-18T16:19:29.8153242Z 2026-12-18T11:19:29: Writing report file 'Moq_Return.html'
2026-12-18T16:19:29.8166117Z 2026-12-18T11:19:29: Creating report 551/984 (Assembly: Moq, Class: Moq.ReturnsExtensions)
2026-12-18T16:19:29.8166689Z 2026-12-18T11:19:29: File 'src/Moq/ReturnsExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.8167086Z 2026-12-18T11:19:29: Writing report file 'Moq_ReturnsExtensions.html'
2026-12-18T16:19:29.8181870Z 2026-12-18T11:19:29: Creating report 552/984 (Assembly: Moq, Class: Moq.SequenceExtensions)
2026-12-18T16:19:29.8182704Z 2026-12-18T11:19:29: File 'src/Moq/Obsolete/SequenceExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.8183240Z 2026-12-18T11:19:29: File 'src/Moq/SequenceExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.8183705Z 2026-12-18T11:19:29: Writing report file 'Moq_SequenceExtensions.html'
2026-12-18T16:19:29.8197180Z 2026-12-18T11:19:29: Creating report 553/984 (Assembly: Moq, Class: Moq.SequenceSetup)
2026-12-18T16:19:29.8197691Z 2026-12-18T11:19:29: File 'src/Moq/SequenceSetup.cs' does not exist (any more).
2026-12-18T16:19:29.8198126Z 2026-12-18T11:19:29: Writing report file 'Moq_SequenceSetup.html'
2026-12-18T16:19:29.8212129Z 2026-12-18T11:19:29: Creating report 554/984 (Assembly: Moq, Class: Moq.Setup)
2026-12-18T16:19:29.8212887Z 2026-12-18T11:19:29: File 'src/Moq/Setup.cs' does not exist (any more).
2026-12-18T16:19:29.8213257Z 2026-12-18T11:19:29: Writing report file 'Moq_Setup.html'
2026-12-18T16:19:29.8226476Z 2026-12-18T11:19:29: Creating report 555/984 (Assembly: Moq, Class: Moq.SetupCollection)
2026-12-18T16:19:29.8226869Z 2026-12-18T11:19:29: File 'src/Moq/SetupCollection.cs' does not exist (any more).
2026-12-18T16:19:29.8242916Z 2026-12-18T11:19:29: Writing report file 'Moq_SetupCollection.html'
2026-12-18T16:19:29.8258735Z 2026-12-18T11:19:29: Creating report 556/984 (Assembly: Moq, Class: Moq.SetupWithOutParameterSupport)
2026-12-18T16:19:29.8259077Z 2026-12-18T11:19:29: File 'src/Moq/SetupWithOutParameterSupport.cs' does not exist (any more).
2026-12-18T16:19:29.8259901Z 2026-12-18T11:19:29: Writing report file 'Moq_SetupWithOutParameterSupport.html'
2026-12-18T16:19:29.8272027Z 2026-12-18T11:19:29: Creating report 557/984 (Assembly: Moq, Class: Moq.StringBuilderExtensions)
2026-12-18T16:19:29.8273307Z 2026-12-18T11:19:29: File 'src/Moq/StringBuilderExtensions.AppendExpression.cs' does not exist (any more).
2026-12-18T16:19:29.8273851Z 2026-12-18T11:19:29: File 'src/Moq/StringBuilderExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.8274335Z 2026-12-18T11:19:29: Writing report file 'Moq_StringBuilderExtensions.html'
2026-12-18T16:19:29.8290419Z 2026-12-18T11:19:29: Creating report 558/984 (Assembly: Moq, Class: Moq.StubbedPropertiesSetup)
2026-12-18T16:19:29.8290855Z 2026-12-18T11:19:29: File 'src/Moq/StubbedPropertiesSetup.cs' does not exist (any more).
2026-12-18T16:19:29.8291191Z 2026-12-18T11:19:29: Writing report file 'Moq_StubbedPropertiesSetup.html'
2026-12-18T16:19:29.8304492Z 2026-12-18T11:19:29: Creating report 559/984 (Assembly: Moq, Class: Moq.StubbedPropertySetup)
2026-12-18T16:19:29.8305118Z 2026-12-18T11:19:29: File 'src/Moq/StubbedPropertySetup.cs' does not exist (any more).
2026-12-18T16:19:29.8305983Z 2026-12-18T11:19:29: Writing report file 'Moq_StubbedPropertySetup.html'
2026-12-18T16:19:29.8321948Z 2026-12-18T11:19:29: Creating report 560/984 (Assembly: Moq, Class: Moq.Times)
2026-12-18T16:19:29.8322284Z 2026-12-18T11:19:29: File 'src/Moq/Times.cs' does not exist (any more).
2026-12-18T16:19:29.8322824Z 2026-12-18T11:19:29: Writing report file 'Moq_Times.html'
2026-12-18T16:19:29.8339179Z 2026-12-18T11:19:29: Creating report 561/984 (Assembly: Moq, Class: Moq.TypeMatcherAttribute)
2026-12-18T16:19:29.8340063Z 2026-12-18T11:19:29: File 'src/Moq/TypeMatcherAttribute.cs' does not exist (any more).
2026-12-18T16:19:29.8340292Z 2026-12-18T11:19:29: Writing report file 'Moq_TypeMatcherAttribute.html'
2026-12-18T16:19:29.8384757Z 2026-12-18T11:19:29: Creating report 562/984 (Assembly: Moq, Class: TypeNameFormatter.TypeName)
2026-12-18T16:19:29.8385114Z 2026-12-18T11:19:29: File 'src/Moq/obj/TypeNameFormatter.cs' does not exist (any more).
2026-12-18T16:19:29.8385375Z 2026-12-18T11:19:29: Writing report file 'Moq_TypeName.html'
2026-12-18T16:19:29.8425487Z 2026-12-18T11:19:29: Creating report 563/984 (Assembly: System.Reactive, Class: System.ObservableExtensions)
2026-12-18T16:19:29.8425931Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Observable.Extensions.cs' does not exist (any more).
2026-12-18T16:19:29.8426309Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_ObservableExtensions.html'
2026-12-18T16:19:29.8444120Z 2026-12-18T11:19:29: Creating report 564/984 (Assembly: System.Reactive, Class: System.Reactive.AnonymousEnumerable`1)
2026-12-18T16:19:29.8444487Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Internal/AnonymousEnumerable.cs' does not exist (any more).
2026-12-18T16:19:29.8444715Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_AnonymousEnumerable_1.html'
2026-12-18T16:19:29.8458817Z 2026-12-18T11:19:29: Creating report 565/984 (Assembly: System.Reactive, Class: System.Reactive.AnonymousObservable`1)
2026-12-18T16:19:29.8459338Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/AnonymousObservable.cs' does not exist (any more).
2026-12-18T16:19:29.8460043Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_AnonymousObservable_1.html'
2026-12-18T16:19:29.8471894Z 2026-12-18T11:19:29: Creating report 566/984 (Assembly: System.Reactive, Class: System.Reactive.AnonymousObserver`1)
2026-12-18T16:19:29.8472320Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/AnonymousObserver.cs' does not exist (any more).
2026-12-18T16:19:29.8473254Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_AnonymousObserver_1.html'
2026-12-18T16:19:29.8487857Z 2026-12-18T11:19:29: Creating report 567/984 (Assembly: System.Reactive, Class: System.Reactive.AnonymousSafeObserver`1)
2026-12-18T16:19:29.8488724Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/AnonymousSafeObserver.cs' does not exist (any more).
2026-12-18T16:19:29.8489362Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_AnonymousSafeObserver_1.html'
2026-12-18T16:19:29.8521703Z 2026-12-18T11:19:29: Creating report 568/984 (Assembly: System.Reactive, Class: System.Reactive.AsyncLockObserver`1)
2026-12-18T16:19:29.8522168Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Internal/AsyncLockObserver.cs' does not exist (any more).
2026-12-18T16:19:29.8522574Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_AsyncLockObserver_1.html'
2026-12-18T16:19:29.8522835Z 2026-12-18T11:19:29: Creating report 569/984 (Assembly: System.Reactive, Class: System.Reactive.AutoDetachObserver`1)
2026-12-18T16:19:29.8523092Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Internal/AutoDetachObserver.cs' does not exist (any more).
2026-12-18T16:19:29.8523316Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_AutoDetachObserver_1.html'
2026-12-18T16:19:29.9131777Z 2026-12-18T11:19:29: Creating report 570/984 (Assembly: System.Reactive, Class: System.Reactive.BasicProducer`1)
2026-12-18T16:19:29.9132160Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Internal/Producer.cs' does not exist (any more).
2026-12-18T16:19:29.9132569Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_BasicProducer_1.html'
2026-12-18T16:19:29.9147819Z 2026-12-18T11:19:29: Creating report 571/984 (Assembly: System.Reactive, Class: System.Reactive.BinaryObserver`2)
2026-12-18T16:19:29.9148222Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Internal/BinaryObserver.cs' does not exist (any more).
2026-12-18T16:19:29.9148474Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_BinaryObserver_2.html'
2026-12-18T16:19:29.9159608Z 2026-12-18T11:19:29: Creating report 572/984 (Assembly: System.Reactive, Class: System.Reactive.CheckedObserver`1)
2026-12-18T16:19:29.9160084Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Internal/CheckedObserver.cs' does not exist (any more).
2026-12-18T16:19:29.9160428Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_CheckedObserver_1.html'
2026-12-18T16:19:29.9175458Z 2026-12-18T11:19:29: Creating report 573/984 (Assembly: System.Reactive, Class: System.Reactive.ConcatSink`1)
2026-12-18T16:19:29.9175956Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Internal/ConcatSink.cs' does not exist (any more).
2026-12-18T16:19:29.9176347Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_ConcatSink_1.html'
2026-12-18T16:19:29.9201592Z 2026-12-18T11:19:29: Creating report 574/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.AsyncLock)
2026-12-18T16:19:29.9202005Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/AsyncLock.cs' does not exist (any more).
2026-12-18T16:19:29.9202226Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_AsyncLock.html'
2026-12-18T16:19:29.9206850Z 2026-12-18T11:19:29: Creating report 575/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.CatchScheduler`1)
2026-12-18T16:19:29.9207244Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/CatchScheduler.cs' does not exist (any more).
2026-12-18T16:19:29.9207597Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_CatchScheduler_1.html'
2026-12-18T16:19:29.9232109Z 2026-12-18T11:19:29: Creating report 576/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.ConcurrencyAbstractionLayer)
2026-12-18T16:19:29.9232867Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/ConcurrencyAbstractionLayer.cs' does not exist (any more).
2026-12-18T16:19:29.9233598Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_ConcurrencyAbstractionLayer.html'
2026-12-18T16:19:29.9234028Z 2026-12-18T11:19:29: Creating report 577/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.ConcurrencyAbstractionLayerImpl)
2026-12-18T16:19:29.9234548Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/ConcurrencyAbstractionLayerImpl.cs' does not exist (any more).
2026-12-18T16:19:29.9235444Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_ConcurrencyAbstractionLayerImpl.html'
2026-12-18T16:19:29.9249826Z 2026-12-18T11:19:29: Creating report 578/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.CurrentThreadScheduler)
2026-12-18T16:19:29.9250284Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/CurrentThreadScheduler.cs' does not exist (any more).
2026-12-18T16:19:29.9250700Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_CurrentThreadScheduler.html'
2026-12-18T16:19:29.9264079Z 2026-12-18T11:19:29: Creating report 579/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.DefaultScheduler)
2026-12-18T16:19:29.9264516Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/DefaultScheduler.cs' does not exist (any more).
2026-12-18T16:19:29.9264918Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_DefaultScheduler.html'
2026-12-18T16:19:29.9275231Z 2026-12-18T11:19:29: Creating report 580/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.DisableOptimizationsScheduler)
2026-12-18T16:19:29.9275743Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/DisableOptimizationsScheduler.cs' does not exist (any more).
2026-12-18T16:19:29.9276108Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_DisableOptimizationsScheduler.html'
2026-12-18T16:19:29.9336592Z 2026-12-18T11:19:29: Creating report 581/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.EventLoopScheduler)
2026-12-18T16:19:29.9336981Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/EventLoopScheduler.cs' does not exist (any more).
2026-12-18T16:19:29.9337317Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_EventLoopScheduler.html'
2026-12-18T16:19:29.9337644Z 2026-12-18T11:19:29: Creating report 582/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.HistoricalScheduler)
2026-12-18T16:19:29.9337996Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/HistoricalScheduler.cs' does not exist (any more).
2026-12-18T16:19:29.9338319Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_HistoricalScheduler.html'
2026-12-18T16:19:29.9346468Z 2026-12-18T11:19:29: Creating report 583/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.HistoricalSchedulerBase)
2026-12-18T16:19:29.9346777Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/HistoricalScheduler.cs' does not exist (any more).
2026-12-18T16:19:29.9347004Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_HistoricalSchedulerBase.html'
2026-12-18T16:19:29.9358579Z 2026-12-18T11:19:29: Creating report 584/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.ImmediateScheduler)
2026-12-18T16:19:29.9358973Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/ImmediateScheduler.cs' does not exist (any more).
2026-12-18T16:19:29.9359336Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_ImmediateScheduler.html'
2026-12-18T16:19:29.9369519Z 2026-12-18T11:19:29: Creating report 585/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.LocalScheduler)
2026-12-18T16:19:29.9369863Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/LocalScheduler.cs' does not exist (any more).
2026-12-18T16:19:29.9370168Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/LocalScheduler.TimerQueue.cs' does not exist (any more).
2026-12-18T16:19:29.9370693Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_LocalScheduler.html'
2026-12-18T16:19:29.9383630Z 2026-12-18T11:19:29: Creating report 586/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.NewThreadScheduler)
2026-12-18T16:19:29.9384021Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/NewThreadScheduler.cs' does not exist (any more).
2026-12-18T16:19:29.9385462Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_NewThreadScheduler.html'
2026-12-18T16:19:29.9399958Z 2026-12-18T11:19:29: Creating report 587/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.ObserveOn`1)
2026-12-18T16:19:29.9400253Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/Synchronization.ObserveOn.cs' does not exist (any more).
2026-12-18T16:19:29.9401295Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_ObserveOn_1.html'
2026-12-18T16:19:29.9414630Z 2026-12-18T11:19:29: Creating report 588/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.ScheduledItem`1)
2026-12-18T16:19:29.9415118Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/ScheduledItem.cs' does not exist (any more).
2026-12-18T16:19:29.9415438Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_ScheduledItem_1.html'
2026-12-18T16:19:29.9431702Z 2026-12-18T11:19:29: Creating report 589/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.ScheduledItem`2)
2026-12-18T16:19:29.9432330Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/ScheduledItem.cs' does not exist (any more).
2026-12-18T16:19:29.9433012Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_ScheduledItem_2.html'
2026-12-18T16:19:29.9444442Z 2026-12-18T11:19:29: Creating report 590/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.Scheduler)
2026-12-18T16:19:29.9444975Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/Scheduler.Async.cs' does not exist (any more).
2026-12-18T16:19:29.9445435Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/Scheduler.cs' does not exist (any more).
2026-12-18T16:19:29.9445794Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/Scheduler.Recursive.cs' does not exist (any more).
2026-12-18T16:19:29.9448843Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/Scheduler.Services.cs' does not exist (any more).
2026-12-18T16:19:29.9449176Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/Scheduler.Services.Emulation.cs' does not exist (any more).
2026-12-18T16:19:29.9449427Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/Scheduler.Simple.cs' does not exist (any more).
2026-12-18T16:19:29.9449823Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/Scheduler.Wrappers.cs' does not exist (any more).
2026-12-18T16:19:29.9450074Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_Scheduler.html'
2026-12-18T16:19:29.9470102Z 2026-12-18T11:19:29: Creating report 591/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.SchedulerDefaults)
2026-12-18T16:19:29.9470559Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/SchedulerDefaults.cs' does not exist (any more).
2026-12-18T16:19:29.9470889Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_SchedulerDefaults.html'
2026-12-18T16:19:29.9491313Z 2026-12-18T11:19:29: Creating report 592/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.SchedulerOperation)
2026-12-18T16:19:29.9491660Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/SchedulerOperation.cs' does not exist (any more).
2026-12-18T16:19:29.9491900Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_SchedulerOperation.html'
2026-12-18T16:19:29.9497846Z 2026-12-18T11:19:29: Creating report 593/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.SchedulerOperationAwaiter)
2026-12-18T16:19:29.9498546Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/SchedulerOperation.cs' does not exist (any more).
2026-12-18T16:19:29.9498858Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_SchedulerOperationAwaiter.html'
2026-12-18T16:19:29.9510679Z 2026-12-18T11:19:29: Creating report 594/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.SchedulerQueue`1)
2026-12-18T16:19:29.9511360Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/SchedulerQueue.cs' does not exist (any more).
2026-12-18T16:19:29.9511596Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_SchedulerQueue_1.html'
2026-12-18T16:19:29.9523026Z 2026-12-18T11:19:29: Creating report 595/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.SchedulerWrapper)
2026-12-18T16:19:29.9523786Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/SchedulerWrapper.cs' does not exist (any more).
2026-12-18T16:19:29.9524164Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_SchedulerWrapper.html'
2026-12-18T16:19:29.9536454Z 2026-12-18T11:19:29: Creating report 596/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.StopwatchImpl)
2026-12-18T16:19:29.9536916Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Internal/StopwatchImpl.cs' does not exist (any more).
2026-12-18T16:19:29.9537256Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_StopwatchImpl.html'
2026-12-18T16:19:29.9548690Z 2026-12-18T11:19:29: Creating report 597/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.Synchronization)
2026-12-18T16:19:29.9549123Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/Synchronization.cs' does not exist (any more).
2026-12-18T16:19:29.9549431Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_Synchronization.html'
2026-12-18T16:19:29.9564685Z 2026-12-18T11:19:29: Creating report 598/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.SynchronizationContextExtensions)
2026-12-18T16:19:29.9565095Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Internal/SynchronizationContextExtensions.cs' does not exist (any more).
2026-12-18T16:19:29.9565413Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_SynchronizationContextExtensions.html'
2026-12-18T16:19:29.9574117Z 2026-12-18T11:19:29: Creating report 599/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.SynchronizationContextScheduler)
2026-12-18T16:19:29.9574572Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/SynchronizationContextScheduler.cs' does not exist (any more).
2026-12-18T16:19:29.9574929Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_SynchronizationContextScheduler.html'
2026-12-18T16:19:29.9585821Z 2026-12-18T11:19:29: Creating report 600/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.Synchronize`1)
2026-12-18T16:19:29.9586248Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/Synchronization.Synchronize.cs' does not exist (any more).
2026-12-18T16:19:29.9586642Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_Synchronize_1.html'
2026-12-18T16:19:29.9599312Z 2026-12-18T11:19:29: Creating report 601/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.TaskHelpers)
2026-12-18T16:19:29.9599705Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/TaskHelpers.cs' does not exist (any more).
2026-12-18T16:19:29.9599970Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_TaskHelpers.html'
2026-12-18T16:19:29.9613209Z 2026-12-18T11:19:29: Creating report 602/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.TaskPoolScheduler)
2026-12-18T16:19:29.9623713Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/TaskPoolScheduler.cs' does not exist (any more).
2026-12-18T16:19:29.9625283Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_TaskPoolScheduler.html'
2026-12-18T16:19:29.9626001Z 2026-12-18T11:19:29: Creating report 603/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.ThreadPoolScheduler)
2026-12-18T16:19:29.9626382Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/ThreadPoolScheduler.cs' does not exist (any more).
2026-12-18T16:19:29.9626740Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_ThreadPoolScheduler.html'
2026-12-18T16:19:29.9669069Z 2026-12-18T11:19:29: Creating report 604/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.UserWorkItem`1)
2026-12-18T16:19:29.9669664Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/UserWorkItem.cs' does not exist (any more).
2026-12-18T16:19:29.9669991Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_UserWorkItem_1.html'
2026-12-18T16:19:29.9670303Z 2026-12-18T11:19:29: Creating report 605/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.VirtualTimeScheduler`2)
2026-12-18T16:19:29.9670646Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/VirtualTimeScheduler.cs' does not exist (any more).
2026-12-18T16:19:29.9670946Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_VirtualTimeScheduler_2.html'
2026-12-18T16:19:29.9671259Z 2026-12-18T11:19:29: Creating report 606/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.VirtualTimeSchedulerBase`2)
2026-12-18T16:19:29.9671586Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/VirtualTimeScheduler.cs' does not exist (any more).
2026-12-18T16:19:29.9671893Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_VirtualTimeSchedulerBase_2.html'
2026-12-18T16:19:29.9680851Z 2026-12-18T11:19:29: Creating report 607/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.VirtualTimeSchedulerExtensions)
2026-12-18T16:19:29.9681287Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Concurrency/VirtualTimeScheduler.Extensions.cs' does not exist (any more).
2026-12-18T16:19:29.9681611Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_VirtualTimeSchedulerExtensions.html'
2026-12-18T16:19:29.9692897Z 2026-12-18T11:19:29: Creating report 608/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.AnonymousDisposable)
2026-12-18T16:19:29.9693221Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Disposables/AnonymousDisposable.cs' does not exist (any more).
2026-12-18T16:19:29.9693463Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_AnonymousDisposable.html'
2026-12-18T16:19:29.9705758Z 2026-12-18T11:19:29: Creating report 609/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.AnonymousDisposable`1)
2026-12-18T16:19:29.9706130Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Disposables/AnonymousDisposable.cs' does not exist (any more).
2026-12-18T16:19:29.9706451Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_AnonymousDisposable_1.html'
2026-12-18T16:19:29.9717951Z 2026-12-18T11:19:29: Creating report 610/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.BooleanDisposable)
2026-12-18T16:19:29.9718446Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Disposables/BooleanDisposable.cs' does not exist (any more).
2026-12-18T16:19:29.9718824Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_BooleanDisposable.html'
2026-12-18T16:19:29.9765831Z 2026-12-18T11:19:29: Creating report 611/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.CancellationDisposable)
2026-12-18T16:19:29.9766476Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Disposables/CancellationDisposable.cs' does not exist (any more).
2026-12-18T16:19:29.9766771Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_CancellationDisposable.html'
2026-12-18T16:19:29.9779256Z 2026-12-18T11:19:29: Creating report 612/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.CompositeDisposable)
2026-12-18T16:19:29.9779742Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Disposables/CompositeDisposable.cs' does not exist (any more).
2026-12-18T16:19:29.9780814Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_CompositeDisposable.html'
2026-12-18T16:19:29.9794169Z 2026-12-18T11:19:29: Creating report 613/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.ContextDisposable)
2026-12-18T16:19:29.9794846Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Disposables/ContextDisposable.cs' does not exist (any more).
2026-12-18T16:19:29.9795208Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_ContextDisposable.html'
2026-12-18T16:19:29.9814258Z 2026-12-18T11:19:29: Creating report 614/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.Disposable)
2026-12-18T16:19:29.9816426Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Disposables/Disposable.cs' does not exist (any more).
2026-12-18T16:19:29.9816685Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_Disposable.html'
2026-12-18T16:19:29.9840145Z 2026-12-18T11:19:29: Creating report 615/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.MultipleAssignmentDisposable)
2026-12-18T16:19:29.9841537Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Disposables/MultipleAssignmentDisposable.cs' does not exist (any more).
2026-12-18T16:19:29.9841926Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_MultipleAssignmentDisposable.html'
2026-12-18T16:19:29.9864371Z 2026-12-18T11:19:29: Creating report 616/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.RefCountDisposable)
2026-12-18T16:19:29.9864684Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Disposables/RefCountDisposable.cs' does not exist (any more).
2026-12-18T16:19:29.9864924Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_RefCountDisposable.html'
2026-12-18T16:19:29.9876931Z 2026-12-18T11:19:29: Creating report 617/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.ScheduledDisposable)
2026-12-18T16:19:29.9877362Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Disposables/ScheduledDisposable.cs' does not exist (any more).
2026-12-18T16:19:29.9877674Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_ScheduledDisposable.html'
2026-12-18T16:19:29.9892951Z 2026-12-18T11:19:29: Creating report 618/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.SerialDisposable)
2026-12-18T16:19:29.9893390Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Disposables/SerialDisposable.cs' does not exist (any more).
2026-12-18T16:19:29.9894816Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_SerialDisposable.html'
2026-12-18T16:19:29.9923020Z 2026-12-18T11:19:29: Creating report 619/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.SingleAssignmentDisposable)
2026-12-18T16:19:29.9923497Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Disposables/SingleAssignmentDisposable.cs' does not exist (any more).
2026-12-18T16:19:29.9924341Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_SingleAssignmentDisposable.html'
2026-12-18T16:19:29.9947853Z 2026-12-18T11:19:29: Creating report 620/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.StableCompositeDisposable)
2026-12-18T16:19:29.9948191Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Disposables/StableCompositeDisposable.cs' does not exist (any more).
2026-12-18T16:19:29.9948440Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_StableCompositeDisposable.html'
2026-12-18T16:19:29.9956434Z 2026-12-18T11:19:29: Creating report 621/984 (Assembly: System.Reactive, Class: System.Reactive.Either`2)
2026-12-18T16:19:29.9956740Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/Internal/Either.Generic.cs' does not exist (any more).
2026-12-18T16:19:29.9957199Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_Either_2.html'
2026-12-18T16:19:29.9976851Z 2026-12-18T11:19:29: Creating report 622/984 (Assembly: System.Reactive, Class: System.Reactive.EventPattern`1)
2026-12-18T16:19:29.9977865Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/EventPattern.cs' does not exist (any more).
2026-12-18T16:19:29.9978090Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_EventPattern_1.html'
2026-12-18T16:19:29.9992828Z 2026-12-18T11:19:29: Creating report 623/984 (Assembly: System.Reactive, Class: System.Reactive.EventPattern`2)
2026-12-18T16:19:29.9993204Z 2026-12-18T11:19:29: File 'Rx.NET/Source/src/System.Reactive/EventPattern.cs' does not exist (any more).
2026-12-18T16:19:29.9993423Z 2026-12-18T11:19:29: Writing report file 'System.Reactive_EventPattern_2.html'
2026-12-18T16:19:30.0013114Z 2026-12-18T11:19:30: Creating report 624/984 (Assembly: System.Reactive, Class: System.Reactive.EventPatternSource`1)
2026-12-18T16:19:30.0013361Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/EventPatternSource.cs' does not exist (any more).
2026-12-18T16:19:30.0013583Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_EventPatternSource_1.html'
2026-12-18T16:19:30.0051969Z 2026-12-18T11:19:30: Creating report 625/984 (Assembly: System.Reactive, Class: System.Reactive.EventPatternSourceBase`2)
2026-12-18T16:19:30.0052310Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/EventPatternSourceBase.cs' does not exist (any more).
2026-12-18T16:19:30.0059195Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_EventPatternSourceBase_2.html'
2026-12-18T16:19:30.0070443Z 2026-12-18T11:19:30: Creating report 626/984 (Assembly: System.Reactive, Class: System.Reactive.EventSource`1)
2026-12-18T16:19:30.0070768Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/EventSource.cs' does not exist (any more).
2026-12-18T16:19:30.0071080Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_EventSource_1.html'
2026-12-18T16:19:30.0087051Z 2026-12-18T11:19:30: Creating report 627/984 (Assembly: System.Reactive, Class: System.Reactive.ExceptionHelper)
2026-12-18T16:19:30.0087388Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/ExceptionHelper.cs' does not exist (any more).
2026-12-18T16:19:30.0087616Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ExceptionHelper.html'
2026-12-18T16:19:30.0104770Z 2026-12-18T11:19:30: Creating report 628/984 (Assembly: System.Reactive, Class: System.Reactive.ExceptionHelpers)
2026-12-18T16:19:30.0105238Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/ExceptionServices.cs' does not exist (any more).
2026-12-18T16:19:30.0105675Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ExceptionHelpers.html'
2026-12-18T16:19:30.0120525Z 2026-12-18T11:19:30: Creating report 629/984 (Assembly: System.Reactive, Class: System.Reactive.HalfSerializer)
2026-12-18T16:19:30.0120849Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/HalfSerializer.cs' does not exist (any more).
2026-12-18T16:19:30.0121074Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_HalfSerializer.html'
2026-12-18T16:19:30.0139667Z 2026-12-18T11:19:30: Creating report 630/984 (Assembly: System.Reactive, Class: System.Reactive.Helpers)
2026-12-18T16:19:30.0140032Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/Helpers.cs' does not exist (any more).
2026-12-18T16:19:30.0140298Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Helpers.html'
2026-12-18T16:19:30.0161763Z 2026-12-18T11:19:30: Creating report 631/984 (Assembly: System.Reactive, Class: System.Reactive.IdentitySink`1)
2026-12-18T16:19:30.0162065Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/IdentitySink.cs' does not exist (any more).
2026-12-18T16:19:30.0162274Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_IdentitySink_1.html'
2026-12-18T16:19:30.0174051Z 2026-12-18T11:19:30: Creating report 632/984 (Assembly: System.Reactive, Class: System.Reactive.ImmutableList`1)
2026-12-18T16:19:30.0174369Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/ImmutableList.cs' does not exist (any more).
2026-12-18T16:19:30.0183038Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ImmutableList_1.html'
2026-12-18T16:19:30.0190780Z 2026-12-18T11:19:30: Creating report 633/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan)
2026-12-18T16:19:30.0191327Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:30.0191589Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ActivePlan.html'
2026-12-18T16:19:30.0231745Z 2026-12-18T11:19:30: Creating report 634/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`1)
2026-12-18T16:19:30.0232157Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:30.0232653Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ActivePlan_1.html'
2026-12-18T16:19:30.0233000Z 2026-12-18T11:19:30: Creating report 635/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`10)
2026-12-18T16:19:30.0233344Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:30.0233662Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ActivePlan_10.html'
2026-12-18T16:19:30.0243178Z 2026-12-18T11:19:30: Creating report 636/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`11)
2026-12-18T16:19:30.0246288Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:30.0246729Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ActivePlan_11.html'
2026-12-18T16:19:30.0256720Z 2026-12-18T11:19:30: Creating report 637/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`12)
2026-12-18T16:19:30.0257093Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:30.0259144Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ActivePlan_12.html'
2026-12-18T16:19:30.0269686Z 2026-12-18T11:19:30: Creating report 638/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`13)
2026-12-18T16:19:30.0269974Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:30.0271515Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ActivePlan_13.html'
2026-12-18T16:19:30.0283071Z 2026-12-18T11:19:30: Creating report 639/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`14)
2026-12-18T16:19:30.0283374Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:30.0283602Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ActivePlan_14.html'
2026-12-18T16:19:30.0308121Z 2026-12-18T11:19:30: Creating report 640/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`15)
2026-12-18T16:19:30.0308532Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:30.0308917Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ActivePlan_15.html'
2026-12-18T16:19:30.0319577Z 2026-12-18T11:19:30: Creating report 641/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`16)
2026-12-18T16:19:30.0319885Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:30.0321804Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ActivePlan_16.html'
2026-12-18T16:19:30.0337091Z 2026-12-18T11:19:30: Creating report 642/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`2)
2026-12-18T16:19:30.0337355Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:30.0337607Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ActivePlan_2.html'
2026-12-18T16:19:30.0345413Z 2026-12-18T11:19:30: Creating report 643/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`3)
2026-12-18T16:19:30.0345907Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:30.0346253Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ActivePlan_3.html'
2026-12-18T16:19:30.0358166Z 2026-12-18T11:19:30: Creating report 644/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`4)
2026-12-18T16:19:30.0358558Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:30.0358829Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ActivePlan_4.html'
2026-12-18T16:19:30.0372090Z 2026-12-18T11:19:30: Creating report 645/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`5)
2026-12-18T16:19:30.0373452Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:30.0374338Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ActivePlan_5.html'
2026-12-18T16:19:30.0384280Z 2026-12-18T11:19:30: Creating report 646/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`6)
2026-12-18T16:19:30.0384599Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:30.0384828Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ActivePlan_6.html'
2026-12-18T16:19:30.0395584Z 2026-12-18T11:19:30: Creating report 647/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`7)
2026-12-18T16:19:30.0395895Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:30.0396123Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ActivePlan_7.html'
2026-12-18T16:19:30.0407120Z 2026-12-18T11:19:30: Creating report 648/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`8)
2026-12-18T16:19:30.0407429Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:30.0407911Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ActivePlan_8.html'
2026-12-18T16:19:30.0418005Z 2026-12-18T11:19:30: Creating report 649/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`9)
2026-12-18T16:19:30.0418306Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:30.0468484Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ActivePlan_9.html'
2026-12-18T16:19:30.0479908Z 2026-12-18T11:19:30: Creating report 650/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.JoinObserver`1)
2026-12-18T16:19:30.0480344Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/JoinObserver.cs' does not exist (any more).
2026-12-18T16:19:30.0480692Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_JoinObserver_1.html'
2026-12-18T16:19:30.0503753Z 2026-12-18T11:19:30: Creating report 651/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern)
2026-12-18T16:19:30.0504232Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:30.0504608Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Pattern.html'
2026-12-18T16:19:30.0514163Z 2026-12-18T11:19:30: Creating report 652/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`1)
2026-12-18T16:19:30.0514582Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:30.0514908Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Pattern_1.html'
2026-12-18T16:19:30.0527345Z 2026-12-18T11:19:30: Creating report 653/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`10)
2026-12-18T16:19:30.0528107Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:30.0542832Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Pattern_10.html'
2026-12-18T16:19:30.0543320Z 2026-12-18T11:19:30: Creating report 654/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`11)
2026-12-18T16:19:30.0544054Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:30.0544369Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Pattern_11.html'
2026-12-18T16:19:30.0573884Z 2026-12-18T11:19:30: Creating report 655/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`12)
2026-12-18T16:19:30.0574353Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:30.0574672Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Pattern_12.html'
2026-12-18T16:19:30.0587404Z 2026-12-18T11:19:30: Creating report 656/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`13)
2026-12-18T16:19:30.0587825Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:30.0589631Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Pattern_13.html'
2026-12-18T16:19:30.0608210Z 2026-12-18T11:19:30: Creating report 657/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`14)
2026-12-18T16:19:30.0608530Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:30.0608827Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Pattern_14.html'
2026-12-18T16:19:30.0623661Z 2026-12-18T11:19:30: Creating report 658/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`15)
2026-12-18T16:19:30.0623987Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:30.0627771Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Pattern_15.html'
2026-12-18T16:19:30.0653837Z 2026-12-18T11:19:30: Creating report 659/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`16)
2026-12-18T16:19:30.0654324Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:30.0681758Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Pattern_16.html'
2026-12-18T16:19:30.0693578Z 2026-12-18T11:19:30: Creating report 660/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`2)
2026-12-18T16:19:30.0693976Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:30.0694616Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Pattern_2.html'
2026-12-18T16:19:30.0705568Z 2026-12-18T11:19:30: Creating report 661/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`3)
2026-12-18T16:19:30.0705940Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:30.0706205Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Pattern_3.html'
2026-12-18T16:19:30.0716569Z 2026-12-18T11:19:30: Creating report 662/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`4)
2026-12-18T16:19:30.0717023Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:30.0717315Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Pattern_4.html'
2026-12-18T16:19:30.0728292Z 2026-12-18T11:19:30: Creating report 663/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`5)
2026-12-18T16:19:30.0728739Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:30.0729162Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Pattern_5.html'
2026-12-18T16:19:30.0739491Z 2026-12-18T11:19:30: Creating report 664/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`6)
2026-12-18T16:19:30.0740223Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:30.0740600Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Pattern_6.html'
2026-12-18T16:19:30.0753260Z 2026-12-18T11:19:30: Creating report 665/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`7)
2026-12-18T16:19:30.0753791Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:30.0754203Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Pattern_7.html'
2026-12-18T16:19:30.0782951Z 2026-12-18T11:19:30: Creating report 666/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`8)
2026-12-18T16:19:30.0783523Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:30.0783762Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Pattern_8.html'
2026-12-18T16:19:30.0783983Z 2026-12-18T11:19:30: Creating report 667/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`9)
2026-12-18T16:19:30.0784213Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:30.0784438Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Pattern_9.html'
2026-12-18T16:19:30.0794549Z 2026-12-18T11:19:30: Creating report 668/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`1)
2026-12-18T16:19:30.0794869Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:30.0795335Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Plan_1.html'
2026-12-18T16:19:30.0807917Z 2026-12-18T11:19:30: Creating report 669/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`10)
2026-12-18T16:19:30.0808284Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:30.0808546Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Plan_10.html'
2026-12-18T16:19:30.0817151Z 2026-12-18T11:19:30: Creating report 670/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`11)
2026-12-18T16:19:30.0818448Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:30.0818679Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Plan_11.html'
2026-12-18T16:19:30.0828843Z 2026-12-18T11:19:30: Creating report 671/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`12)
2026-12-18T16:19:30.0829630Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:30.0829925Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Plan_12.html'
2026-12-18T16:19:30.0840975Z 2026-12-18T11:19:30: Creating report 672/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`13)
2026-12-18T16:19:30.0841250Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:30.0856383Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Plan_13.html'
2026-12-18T16:19:30.0856894Z 2026-12-18T11:19:30: Creating report 673/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`14)
2026-12-18T16:19:30.0857365Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:30.0857688Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Plan_14.html'
2026-12-18T16:19:30.0896077Z 2026-12-18T11:19:30: Creating report 674/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`15)
2026-12-18T16:19:30.0896787Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:30.0897104Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Plan_15.html'
2026-12-18T16:19:30.0897695Z 2026-12-18T11:19:30: Creating report 675/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`16)
2026-12-18T16:19:30.0897991Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:30.0898270Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Plan_16.html'
2026-12-18T16:19:30.0898692Z 2026-12-18T11:19:30: Creating report 676/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`17)
2026-12-18T16:19:30.0898985Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:30.0899257Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Plan_17.html'
2026-12-18T16:19:30.0904756Z 2026-12-18T11:19:30: Creating report 677/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`2)
2026-12-18T16:19:30.0905464Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:30.0905832Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Plan_2.html'
2026-12-18T16:19:30.0921195Z 2026-12-18T11:19:30: Creating report 678/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`3)
2026-12-18T16:19:30.0921686Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:30.0922013Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Plan_3.html'
2026-12-18T16:19:30.0936911Z 2026-12-18T11:19:30: Creating report 679/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`4)
2026-12-18T16:19:30.0937271Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:30.0937538Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Plan_4.html'
2026-12-18T16:19:30.0955643Z 2026-12-18T11:19:30: Creating report 680/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`5)
2026-12-18T16:19:30.0956270Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:30.0956709Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Plan_5.html'
2026-12-18T16:19:30.0999162Z 2026-12-18T11:19:30: Creating report 681/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`6)
2026-12-18T16:19:30.0999612Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:30.0999942Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Plan_6.html'
2026-12-18T16:19:30.1019159Z 2026-12-18T11:19:30: Creating report 682/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`7)
2026-12-18T16:19:30.1019485Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:30.1019786Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Plan_7.html'
2026-12-18T16:19:30.1031239Z 2026-12-18T11:19:30: Creating report 683/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`8)
2026-12-18T16:19:30.1031568Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:30.1031871Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Plan_8.html'
2026-12-18T16:19:30.1045244Z 2026-12-18T11:19:30: Creating report 684/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`9)
2026-12-18T16:19:30.1045622Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:30.1045949Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Plan_9.html'
2026-12-18T16:19:30.1066034Z 2026-12-18T11:19:30: Creating report 685/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern)
2026-12-18T16:19:30.1066342Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:30.1066811Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_QueryablePattern.html'
2026-12-18T16:19:30.1067039Z 2026-12-18T11:19:30: Creating report 686/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`10)
2026-12-18T16:19:30.1067316Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:30.1068623Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_QueryablePattern_10.html'
2026-12-18T16:19:30.1091242Z 2026-12-18T11:19:30: Creating report 687/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`11)
2026-12-18T16:19:30.1091668Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:30.1092031Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_QueryablePattern_11.html'
2026-12-18T16:19:30.1096743Z 2026-12-18T11:19:30: Creating report 688/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`12)
2026-12-18T16:19:30.1097097Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:30.1097369Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_QueryablePattern_12.html'
2026-12-18T16:19:30.1119572Z 2026-12-18T11:19:30: Creating report 689/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`13)
2026-12-18T16:19:30.1119960Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:30.1120239Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_QueryablePattern_13.html'
2026-12-18T16:19:30.1122223Z 2026-12-18T11:19:30: Creating report 690/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`14)
2026-12-18T16:19:30.1122647Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:30.1124113Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_QueryablePattern_14.html'
2026-12-18T16:19:30.1134965Z 2026-12-18T11:19:30: Creating report 691/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`15)
2026-12-18T16:19:30.1152786Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:30.1153265Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_QueryablePattern_15.html'
2026-12-18T16:19:30.1153685Z 2026-12-18T11:19:30: Creating report 692/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`16)
2026-12-18T16:19:30.1154014Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:30.1154586Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_QueryablePattern_16.html'
2026-12-18T16:19:30.1160772Z 2026-12-18T11:19:30: Creating report 693/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`2)
2026-12-18T16:19:30.1161435Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:30.1161815Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_QueryablePattern_2.html'
2026-12-18T16:19:30.1174054Z 2026-12-18T11:19:30: Creating report 694/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`3)
2026-12-18T16:19:30.1174440Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:30.1174736Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_QueryablePattern_3.html'
2026-12-18T16:19:30.1183501Z 2026-12-18T11:19:30: Creating report 695/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`4)
2026-12-18T16:19:30.1183885Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:30.1184781Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_QueryablePattern_4.html'
2026-12-18T16:19:30.1195340Z 2026-12-18T11:19:30: Creating report 696/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`5)
2026-12-18T16:19:30.1195631Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:30.1196100Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_QueryablePattern_5.html'
2026-12-18T16:19:30.1206637Z 2026-12-18T11:19:30: Creating report 697/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`6)
2026-12-18T16:19:30.1206982Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:30.1207218Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_QueryablePattern_6.html'
2026-12-18T16:19:30.1219086Z 2026-12-18T11:19:30: Creating report 698/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`7)
2026-12-18T16:19:30.1219561Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:30.1220161Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_QueryablePattern_7.html'
2026-12-18T16:19:30.1233838Z 2026-12-18T11:19:30: Creating report 699/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`8)
2026-12-18T16:19:30.1234243Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:30.1235547Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_QueryablePattern_8.html'
2026-12-18T16:19:30.1247554Z 2026-12-18T11:19:30: Creating report 700/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`9)
2026-12-18T16:19:30.1247938Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:30.1248226Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_QueryablePattern_9.html'
2026-12-18T16:19:30.1263073Z 2026-12-18T11:19:30: Creating report 701/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePlan`1)
2026-12-18T16:19:30.1263484Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePlan.cs' does not exist (any more).
2026-12-18T16:19:30.1263982Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_QueryablePlan_1.html'
2026-12-18T16:19:30.1274613Z 2026-12-18T11:19:30: Creating report 702/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.DefaultQueryServices)
2026-12-18T16:19:30.1275061Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/QueryServices.cs' does not exist (any more).
2026-12-18T16:19:30.1275359Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_DefaultQueryServices.html'
2026-12-18T16:19:30.1287111Z 2026-12-18T11:19:30: Creating report 703/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.GroupedObservable`2)
2026-12-18T16:19:30.1287562Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/GroupedObservable.cs' does not exist (any more).
2026-12-18T16:19:30.1287903Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_GroupedObservable_2.html'
2026-12-18T16:19:30.1300547Z 2026-12-18T11:19:30: Creating report 704/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.LocalQueryMethodImplementationTypeAttribute)
2026-12-18T16:19:30.1301060Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/LocalQueryMethodImplementationTypeAttribute.cs' does not exist (any more).
2026-12-18T16:19:30.1301441Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_LocalQueryMethodImplementationTypeAttribute.html'
2026-12-18T16:19:30.1313548Z 2026-12-18T11:19:30: Creating report 705/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.Observable)
2026-12-18T16:19:30.1314282Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable_.cs' does not exist (any more).
2026-12-18T16:19:30.1314966Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Aggregates.cs' does not exist (any more).
2026-12-18T16:19:30.1321727Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Async.cs' does not exist (any more).
2026-12-18T16:19:30.1329092Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Awaiter.cs' does not exist (any more).
2026-12-18T16:19:30.1329501Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Binding.cs' does not exist (any more).
2026-12-18T16:19:30.1349635Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Blocking.cs' does not exist (any more).
2026-12-18T16:19:30.1350235Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Concurrency.cs' does not exist (any more).
2026-12-18T16:19:30.1350604Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Conversions.cs' does not exist (any more).
2026-12-18T16:19:30.1350944Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Creation.cs' does not exist (any more).
2026-12-18T16:19:30.1351263Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Events.cs' does not exist (any more).
2026-12-18T16:19:30.1351580Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Imperative.cs' does not exist (any more).
2026-12-18T16:19:30.1351895Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Joins.cs' does not exist (any more).
2026-12-18T16:19:30.1352210Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Multiple.cs' does not exist (any more).
2026-12-18T16:19:30.1383588Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Single.cs' does not exist (any more).
2026-12-18T16:19:30.1384386Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.StandardSequenceOperators.cs' does not exist (any more).
2026-12-18T16:19:30.1388493Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Time.cs' does not exist (any more).
2026-12-18T16:19:30.1393048Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Observable.html'
2026-12-18T16:19:30.1467388Z 2026-12-18T11:19:30: Creating report 706/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableEx)
2026-12-18T16:19:30.1467870Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/ObservableEx.cs' does not exist (any more).
2026-12-18T16:19:30.1468151Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ObservableEx.html'
2026-12-18T16:19:30.1480809Z 2026-12-18T11:19:30: Creating report 707/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AddRef`1)
2026-12-18T16:19:30.1481374Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/AddRef.cs' does not exist (any more).
2026-12-18T16:19:30.1481617Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_AddRef_1.html'
2026-12-18T16:19:30.1488308Z 2026-12-18T11:19:30: Creating report 708/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Aggregate`1)
2026-12-18T16:19:30.1488856Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Aggregate.cs' does not exist (any more).
2026-12-18T16:19:30.1489280Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Aggregate_1.html'
2026-12-18T16:19:30.1500548Z 2026-12-18T11:19:30: Creating report 709/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Aggregate`2)
2026-12-18T16:19:30.1501464Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Aggregate.cs' does not exist (any more).
2026-12-18T16:19:30.1501933Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Aggregate_2.html'
2026-12-18T16:19:30.1518018Z 2026-12-18T11:19:30: Creating report 710/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Aggregate`3)
2026-12-18T16:19:30.1518751Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Aggregate.cs' does not exist (any more).
2026-12-18T16:19:30.1519058Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Aggregate_3.html'
2026-12-18T16:19:30.1523513Z 2026-12-18T11:19:30: Creating report 711/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.All`1)
2026-12-18T16:19:30.1524141Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/All.cs' does not exist (any more).
2026-12-18T16:19:30.1524436Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_All_1.html'
2026-12-18T16:19:30.1537992Z 2026-12-18T11:19:30: Creating report 712/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Amb`1)
2026-12-18T16:19:30.1538267Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Amb.cs' does not exist (any more).
2026-12-18T16:19:30.1538731Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Amb_1.html'
2026-12-18T16:19:30.1548182Z 2026-12-18T11:19:30: Creating report 713/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AmbCoordinator`1)
2026-12-18T16:19:30.1548641Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/AmbMany.cs' does not exist (any more).
2026-12-18T16:19:30.1549070Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_AmbCoordinator_1.html'
2026-12-18T16:19:30.1560049Z 2026-12-18T11:19:30: Creating report 714/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AmbManyArray`1)
2026-12-18T16:19:30.1560503Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/AmbMany.cs' does not exist (any more).
2026-12-18T16:19:30.1560876Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_AmbManyArray_1.html'
2026-12-18T16:19:30.1570825Z 2026-12-18T11:19:30: Creating report 715/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AmbManyEnumerable`1)
2026-12-18T16:19:30.1572295Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/AmbMany.cs' does not exist (any more).
2026-12-18T16:19:30.1572856Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_AmbManyEnumerable_1.html'
2026-12-18T16:19:30.1586128Z 2026-12-18T11:19:30: Creating report 716/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Any`1)
2026-12-18T16:19:30.1587394Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Any.cs' does not exist (any more).
2026-12-18T16:19:30.1587858Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Any_1.html'
2026-12-18T16:19:30.1596128Z 2026-12-18T11:19:30: Creating report 717/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AppendPrepend`1)
2026-12-18T16:19:30.1596501Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/AppendPrepend.cs' does not exist (any more).
2026-12-18T16:19:30.1597204Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_AppendPrepend_1.html'
2026-12-18T16:19:30.1611653Z 2026-12-18T11:19:30: Creating report 718/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AsObservable`1)
2026-12-18T16:19:30.1612054Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/AsObservable.cs' does not exist (any more).
2026-12-18T16:19:30.1613761Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_AsObservable_1.html'
2026-12-18T16:19:30.1630154Z 2026-12-18T11:19:30: Creating report 719/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AutoConnect`1)
2026-12-18T16:19:30.1630606Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/AutoConnect.cs' does not exist (any more).
2026-12-18T16:19:30.1630948Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_AutoConnect_1.html'
2026-12-18T16:19:30.1642562Z 2026-12-18T11:19:30: Creating report 720/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AverageDecimal)
2026-12-18T16:19:30.1643335Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Average.cs' does not exist (any more).
2026-12-18T16:19:30.1643916Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_AverageDecimal.html'
2026-12-18T16:19:30.1654328Z 2026-12-18T11:19:30: Creating report 721/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AverageDecimalNullable)
2026-12-18T16:19:30.1654754Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Average.cs' does not exist (any more).
2026-12-18T16:19:30.1709801Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_AverageDecimalNullable.html'
2026-12-18T16:19:30.1710076Z 2026-12-18T11:19:30: Creating report 722/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AverageDouble)
2026-12-18T16:19:30.1710326Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Average.cs' does not exist (any more).
2026-12-18T16:19:30.1710571Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_AverageDouble.html'
2026-12-18T16:19:30.1710806Z 2026-12-18T11:19:30: Creating report 723/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AverageDoubleNullable)
2026-12-18T16:19:30.1711060Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Average.cs' does not exist (any more).
2026-12-18T16:19:30.1711281Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_AverageDoubleNullable.html'
2026-12-18T16:19:30.1711518Z 2026-12-18T11:19:30: Creating report 724/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AverageInt32)
2026-12-18T16:19:30.1711762Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Average.cs' does not exist (any more).
2026-12-18T16:19:30.1712040Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_AverageInt32.html'
2026-12-18T16:19:30.1712340Z 2026-12-18T11:19:30: Creating report 725/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AverageInt32Nullable)
2026-12-18T16:19:30.1712674Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Average.cs' does not exist (any more).
2026-12-18T16:19:30.1713036Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_AverageInt32Nullable.html'
2026-12-18T16:19:30.1718262Z 2026-12-18T11:19:30: Creating report 726/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AverageInt64)
2026-12-18T16:19:30.1718653Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Average.cs' does not exist (any more).
2026-12-18T16:19:30.1719014Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_AverageInt64.html'
2026-12-18T16:19:30.1732269Z 2026-12-18T11:19:30: Creating report 727/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AverageInt64Nullable)
2026-12-18T16:19:30.1732808Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Average.cs' does not exist (any more).
2026-12-18T16:19:30.1733060Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_AverageInt64Nullable.html'
2026-12-18T16:19:30.1754791Z 2026-12-18T11:19:30: Creating report 728/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AverageSingle)
2026-12-18T16:19:30.1755143Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Average.cs' does not exist (any more).
2026-12-18T16:19:30.1755368Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_AverageSingle.html'
2026-12-18T16:19:30.1786458Z 2026-12-18T11:19:30: Creating report 729/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AverageSingleNullable)
2026-12-18T16:19:30.1788769Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Average.cs' does not exist (any more).
2026-12-18T16:19:30.1789091Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_AverageSingleNullable.html'
2026-12-18T16:19:30.1808719Z 2026-12-18T11:19:30: Creating report 730/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.BaseBlocking`1)
2026-12-18T16:19:30.1809093Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/FirstLastBlocking.cs' does not exist (any more).
2026-12-18T16:19:30.1809705Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_BaseBlocking_1.html'
2026-12-18T16:19:30.1825167Z 2026-12-18T11:19:30: Creating report 731/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Buffer`1)
2026-12-18T16:19:30.1825656Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Buffer.cs' does not exist (any more).
2026-12-18T16:19:30.1829218Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Buffer_1.html'
2026-12-18T16:19:30.1844090Z 2026-12-18T11:19:30: Creating report 732/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Buffer`2)
2026-12-18T16:19:30.1844446Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Buffer.cs' does not exist (any more).
2026-12-18T16:19:30.1845270Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Buffer_2.html'
2026-12-18T16:19:30.1859480Z 2026-12-18T11:19:30: Creating report 733/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Case`2)
2026-12-18T16:19:30.1859945Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Case.cs' does not exist (any more).
2026-12-18T16:19:30.1860266Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Case_2.html'
2026-12-18T16:19:30.1874967Z 2026-12-18T11:19:30: Creating report 734/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Cast`2)
2026-12-18T16:19:30.1877063Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Cast.cs' does not exist (any more).
2026-12-18T16:19:30.1877493Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Cast_2.html'
2026-12-18T16:19:30.1941733Z 2026-12-18T11:19:30: Creating report 735/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Catch`1)
2026-12-18T16:19:30.1942022Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Catch.cs' does not exist (any more).
2026-12-18T16:19:30.1942313Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Catch_1.html'
2026-12-18T16:19:30.1954779Z 2026-12-18T11:19:30: Creating report 736/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Catch`2)
2026-12-18T16:19:30.1955102Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Catch.cs' does not exist (any more).
2026-12-18T16:19:30.1955671Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Catch_2.html'
2026-12-18T16:19:30.1968119Z 2026-12-18T11:19:30: Creating report 737/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ClassicEventProducer`2)
2026-12-18T16:19:30.1968670Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/FromEvent.cs' does not exist (any more).
2026-12-18T16:19:30.1970125Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ClassicEventProducer_2.html'
2026-12-18T16:19:30.1989023Z 2026-12-18T11:19:30: Creating report 738/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Collect`2)
2026-12-18T16:19:30.1989466Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Collect.cs' does not exist (any more).
2026-12-18T16:19:30.1989770Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Collect_2.html'
2026-12-18T16:19:30.1991724Z 2026-12-18T11:19:30: Creating report 739/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`10)
2026-12-18T16:19:30.1992188Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.1992560Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_CombineLatest_10.html'
2026-12-18T16:19:30.2004061Z 2026-12-18T11:19:30: Creating report 740/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`11)
2026-12-18T16:19:30.2004359Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.2004852Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_CombineLatest_11.html'
2026-12-18T16:19:30.2017465Z 2026-12-18T11:19:30: Creating report 741/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`12)
2026-12-18T16:19:30.2017774Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.2017995Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_CombineLatest_12.html'
2026-12-18T16:19:30.2035580Z 2026-12-18T11:19:30: Creating report 742/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`13)
2026-12-18T16:19:30.2035910Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.2059383Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_CombineLatest_13.html'
2026-12-18T16:19:30.2069889Z 2026-12-18T11:19:30: Creating report 743/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`14)
2026-12-18T16:19:30.2070183Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.2070484Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_CombineLatest_14.html'
2026-12-18T16:19:30.2091422Z 2026-12-18T11:19:30: Creating report 744/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`15)
2026-12-18T16:19:30.2091719Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.2092000Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_CombineLatest_15.html'
2026-12-18T16:19:30.2101062Z 2026-12-18T11:19:30: Creating report 745/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`16)
2026-12-18T16:19:30.2101408Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.2103814Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_CombineLatest_16.html'
2026-12-18T16:19:30.2136981Z 2026-12-18T11:19:30: Creating report 746/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`17)
2026-12-18T16:19:30.2137344Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.2140635Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_CombineLatest_17.html'
2026-12-18T16:19:30.2154583Z 2026-12-18T11:19:30: Creating report 747/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`2)
2026-12-18T16:19:30.2155059Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.cs' does not exist (any more).
2026-12-18T16:19:30.2155438Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_CombineLatest_2.html'
2026-12-18T16:19:30.2167058Z 2026-12-18T11:19:30: Creating report 748/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`3)
2026-12-18T16:19:30.2167346Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.cs' does not exist (any more).
2026-12-18T16:19:30.2167612Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_CombineLatest_3.html'
2026-12-18T16:19:30.2188796Z 2026-12-18T11:19:30: Creating report 749/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`4)
2026-12-18T16:19:30.2189424Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.2189658Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_CombineLatest_4.html'
2026-12-18T16:19:30.2201275Z 2026-12-18T11:19:30: Creating report 750/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`5)
2026-12-18T16:19:30.2202026Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.2202337Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_CombineLatest_5.html'
2026-12-18T16:19:30.2247108Z 2026-12-18T11:19:30: Creating report 751/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`6)
2026-12-18T16:19:30.2247413Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.2247669Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_CombineLatest_6.html'
2026-12-18T16:19:30.2256099Z 2026-12-18T11:19:30: Creating report 752/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`7)
2026-12-18T16:19:30.2256407Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.2256621Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_CombineLatest_7.html'
2026-12-18T16:19:30.2256853Z 2026-12-18T11:19:30: Creating report 753/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`8)
2026-12-18T16:19:30.2257095Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.2257505Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_CombineLatest_8.html'
2026-12-18T16:19:30.2268235Z 2026-12-18T11:19:30: Creating report 754/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`9)
2026-12-18T16:19:30.2268595Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.2268839Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_CombineLatest_9.html'
2026-12-18T16:19:30.2288373Z 2026-12-18T11:19:30: Creating report 755/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatestObserver`1)
2026-12-18T16:19:30.2288668Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.cs' does not exist (any more).
2026-12-18T16:19:30.2288902Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_CombineLatestObserver_1.html'
2026-12-18T16:19:30.2297862Z 2026-12-18T11:19:30: Creating report 756/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatestSink`1)
2026-12-18T16:19:30.2298214Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.cs' does not exist (any more).
2026-12-18T16:19:30.2298753Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_CombineLatestSink_1.html'
2026-12-18T16:19:30.2311350Z 2026-12-18T11:19:30: Creating report 757/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Concat`1)
2026-12-18T16:19:30.2311644Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Concat.cs' does not exist (any more).
2026-12-18T16:19:30.2311904Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Concat_1.html'
2026-12-18T16:19:30.2341840Z 2026-12-18T11:19:30: Creating report 758/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ConcatMany`1)
2026-12-18T16:19:30.2342284Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/ConcatMany.cs' does not exist (any more).
2026-12-18T16:19:30.2351589Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ConcatMany_1.html'
2026-12-18T16:19:30.2361591Z 2026-12-18T11:19:30: Creating report 759/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Contains`1)
2026-12-18T16:19:30.2361917Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Contains.cs' does not exist (any more).
2026-12-18T16:19:30.2362389Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Contains_1.html'
2026-12-18T16:19:30.2390612Z 2026-12-18T11:19:30: Creating report 760/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Count`1)
2026-12-18T16:19:30.2391157Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Count.cs' does not exist (any more).
2026-12-18T16:19:30.2391520Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Count_1.html'
2026-12-18T16:19:30.2391905Z 2026-12-18T11:19:30: Creating report 761/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.DefaultIfEmpty`1)
2026-12-18T16:19:30.2392335Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/DefaultIfEmpty.cs' does not exist (any more).
2026-12-18T16:19:30.2392713Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_DefaultIfEmpty_1.html'
2026-12-18T16:19:30.2404254Z 2026-12-18T11:19:30: Creating report 762/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Defer`1)
2026-12-18T16:19:30.2404672Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Defer.cs' does not exist (any more).
2026-12-18T16:19:30.2405052Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Defer_1.html'
2026-12-18T16:19:30.2426872Z 2026-12-18T11:19:30: Creating report 763/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Delay`1)
2026-12-18T16:19:30.2427284Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Delay.cs' does not exist (any more).
2026-12-18T16:19:30.2427595Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Delay_1.html'
2026-12-18T16:19:30.2432088Z 2026-12-18T11:19:30: Creating report 764/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Delay`2)
2026-12-18T16:19:30.2433488Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Delay.cs' does not exist (any more).
2026-12-18T16:19:30.2498085Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Delay_2.html'
2026-12-18T16:19:30.2528762Z 2026-12-18T11:19:30: Creating report 765/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.DelaySubscription`1)
2026-12-18T16:19:30.2529326Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/DelaySubscription.cs' does not exist (any more).
2026-12-18T16:19:30.2530070Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_DelaySubscription_1.html'
2026-12-18T16:19:30.2530698Z 2026-12-18T11:19:30: Creating report 766/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Dematerialize`1)
2026-12-18T16:19:30.2531197Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Dematerialize.cs' does not exist (any more).
2026-12-18T16:19:30.2531839Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Dematerialize_1.html'
2026-12-18T16:19:30.2558593Z 2026-12-18T11:19:30: Creating report 767/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Distinct`2)
2026-12-18T16:19:30.2559030Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Distinct.cs' does not exist (any more).
2026-12-18T16:19:30.2559376Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Distinct_2.html'
2026-12-18T16:19:30.2570479Z 2026-12-18T11:19:30: Creating report 768/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.DistinctUntilChanged`2)
2026-12-18T16:19:30.2570896Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/DistinctUntilChanged.cs' does not exist (any more).
2026-12-18T16:19:30.2571566Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_DistinctUntilChanged_2.html'
2026-12-18T16:19:30.2583824Z 2026-12-18T11:19:30: Creating report 769/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Do`1)
2026-12-18T16:19:30.2584222Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Do.cs' does not exist (any more).
2026-12-18T16:19:30.2585054Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Do_1.html'
2026-12-18T16:19:30.2632678Z 2026-12-18T11:19:30: Creating report 770/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.DoWhile`1)
2026-12-18T16:19:30.2633276Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/DoWhile.cs' does not exist (any more).
2026-12-18T16:19:30.2633679Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_DoWhile_1.html'
2026-12-18T16:19:30.2634093Z 2026-12-18T11:19:30: Creating report 771/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ElementAt`1)
2026-12-18T16:19:30.2634550Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/ElementAt.cs' does not exist (any more).
2026-12-18T16:19:30.2634959Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ElementAt_1.html'
2026-12-18T16:19:30.2635379Z 2026-12-18T11:19:30: Creating report 772/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ElementAtOrDefault`1)
2026-12-18T16:19:30.2635839Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/ElementAtOrDefault.cs' does not exist (any more).
2026-12-18T16:19:30.2636256Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ElementAtOrDefault_1.html'
2026-12-18T16:19:30.2636675Z 2026-12-18T11:19:30: Creating report 773/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Empty`1)
2026-12-18T16:19:30.2637119Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Empty.cs' does not exist (any more).
2026-12-18T16:19:30.2637507Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Empty_1.html'
2026-12-18T16:19:30.2639776Z 2026-12-18T11:19:30: Creating report 774/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.EmptyDirect`1)
2026-12-18T16:19:30.2640115Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Empty.cs' does not exist (any more).
2026-12-18T16:19:30.2640362Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_EmptyDirect_1.html'
2026-12-18T16:19:30.2654149Z 2026-12-18T11:19:30: Creating report 775/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.EventProducer`2)
2026-12-18T16:19:30.2657367Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/FromEvent.cs' does not exist (any more).
2026-12-18T16:19:30.2674303Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_EventProducer_2.html'
2026-12-18T16:19:30.2692886Z 2026-12-18T11:19:30: Creating report 776/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Finally`1)
2026-12-18T16:19:30.2693225Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Finally.cs' does not exist (any more).
2026-12-18T16:19:30.2693563Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Finally_1.html'
2026-12-18T16:19:30.2699764Z 2026-12-18T11:19:30: Creating report 777/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.FirstAsync`1)
2026-12-18T16:19:30.2700171Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/FirstAsync.cs' does not exist (any more).
2026-12-18T16:19:30.2700386Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_FirstAsync_1.html'
2026-12-18T16:19:30.2721589Z 2026-12-18T11:19:30: Creating report 778/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.FirstBlocking`1)
2026-12-18T16:19:30.2723994Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/FirstLastBlocking.cs' does not exist (any more).
2026-12-18T16:19:30.2724642Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_FirstBlocking_1.html'
2026-12-18T16:19:30.2738319Z 2026-12-18T11:19:30: Creating report 779/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.FirstOrDefaultAsync`1)
2026-12-18T16:19:30.2738947Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/FirstOrDefaultAsync.cs' does not exist (any more).
2026-12-18T16:19:30.2739273Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_FirstOrDefaultAsync_1.html'
2026-12-18T16:19:30.2756285Z 2026-12-18T11:19:30: Creating report 780/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.For`2)
2026-12-18T16:19:30.2756666Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/For.cs' does not exist (any more).
2026-12-18T16:19:30.2756938Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_For_2.html'
2026-12-18T16:19:30.2776479Z 2026-12-18T11:19:30: Creating report 781/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ForEach`1)
2026-12-18T16:19:30.2785996Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/ForEach.cs' does not exist (any more).
2026-12-18T16:19:30.2786422Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ForEach_1.html'
2026-12-18T16:19:30.2818263Z 2026-12-18T11:19:30: Creating report 782/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.FromEvent`2)
2026-12-18T16:19:30.2818726Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/FromEvent.cs' does not exist (any more).
2026-12-18T16:19:30.2819003Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_FromEvent_2.html'
2026-12-18T16:19:30.2830102Z 2026-12-18T11:19:30: Creating report 783/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.FromEventPattern)
2026-12-18T16:19:30.2830573Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/FromEventPattern.cs' does not exist (any more).
2026-12-18T16:19:30.2845487Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_FromEventPattern.html'
2026-12-18T16:19:30.2873895Z 2026-12-18T11:19:30: Creating report 784/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Generate`2)
2026-12-18T16:19:30.2874493Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Generate.cs' does not exist (any more).
2026-12-18T16:19:30.2874909Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Generate_2.html'
2026-12-18T16:19:30.2903857Z 2026-12-18T11:19:30: Creating report 785/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.GetEnumerator`1)
2026-12-18T16:19:30.2904252Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/GetEnumerator.cs' does not exist (any more).
2026-12-18T16:19:30.2904547Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_GetEnumerator_1.html'
2026-12-18T16:19:30.2905999Z 2026-12-18T11:19:30: Creating report 786/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.GroupBy`3)
2026-12-18T16:19:30.2906943Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/GroupBy.cs' does not exist (any more).
2026-12-18T16:19:30.2907346Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_GroupBy_3.html'
2026-12-18T16:19:30.2919238Z 2026-12-18T11:19:30: Creating report 787/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.GroupByUntil`4)
2026-12-18T16:19:30.2919711Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/GroupByUntil.cs' does not exist (any more).
2026-12-18T16:19:30.2942420Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_GroupByUntil_4.html'
2026-12-18T16:19:30.2942885Z 2026-12-18T11:19:30: Creating report 788/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.GroupJoin`5)
2026-12-18T16:19:30.2943433Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/GroupJoin.cs' does not exist (any more).
2026-12-18T16:19:30.2943666Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_GroupJoin_5.html'
2026-12-18T16:19:30.2947568Z 2026-12-18T11:19:30: Creating report 789/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.If`1)
2026-12-18T16:19:30.2948205Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/If.cs' does not exist (any more).
2026-12-18T16:19:30.2948426Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_If_1.html'
2026-12-18T16:19:30.3003262Z 2026-12-18T11:19:30: Creating report 790/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.IgnoreElements`1)
2026-12-18T16:19:30.3004272Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/IgnoreElements.cs' does not exist (any more).
2026-12-18T16:19:30.3004672Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_IgnoreElements_1.html'
2026-12-18T16:19:30.3015150Z 2026-12-18T11:19:30: Creating report 791/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.IsEmpty`1)
2026-12-18T16:19:30.3015444Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/IsEmpty.cs' does not exist (any more).
2026-12-18T16:19:30.3015728Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_IsEmpty_1.html'
2026-12-18T16:19:30.3027085Z 2026-12-18T11:19:30: Creating report 792/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Join`5)
2026-12-18T16:19:30.3027538Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Join.cs' does not exist (any more).
2026-12-18T16:19:30.3027830Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Join_5.html'
2026-12-18T16:19:30.3040525Z 2026-12-18T11:19:30: Creating report 793/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.LastAsync`1)
2026-12-18T16:19:30.3040825Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/LastAsync.cs' does not exist (any more).
2026-12-18T16:19:30.3041088Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_LastAsync_1.html'
2026-12-18T16:19:30.3052833Z 2026-12-18T11:19:30: Creating report 794/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.LastBlocking`1)
2026-12-18T16:19:30.3053181Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/FirstLastBlocking.cs' does not exist (any more).
2026-12-18T16:19:30.3053452Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_LastBlocking_1.html'
2026-12-18T16:19:30.3066175Z 2026-12-18T11:19:30: Creating report 795/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.LastOrDefaultAsync`1)
2026-12-18T16:19:30.3066675Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/LastOrDefaultAsync.cs' does not exist (any more).
2026-12-18T16:19:30.3121656Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_LastOrDefaultAsync_1.html'
2026-12-18T16:19:30.3123218Z 2026-12-18T11:19:30: Creating report 796/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Latest`1)
2026-12-18T16:19:30.3123759Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Latest.cs' does not exist (any more).
2026-12-18T16:19:30.3124065Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Latest_1.html'
2026-12-18T16:19:30.3124371Z 2026-12-18T11:19:30: Creating report 797/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.LongCount`1)
2026-12-18T16:19:30.3124704Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/LongCount.cs' does not exist (any more).
2026-12-18T16:19:30.3124993Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_LongCount_1.html'
2026-12-18T16:19:30.3125285Z 2026-12-18T11:19:30: Creating report 798/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Map`2)
2026-12-18T16:19:30.3126017Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/GroupByUntil.cs' does not exist (any more).
2026-12-18T16:19:30.3126316Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Map_2.html'
2026-12-18T16:19:30.3126609Z 2026-12-18T11:19:30: Creating report 799/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Materialize`1)
2026-12-18T16:19:30.3127076Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Materialize.cs' does not exist (any more).
2026-12-18T16:19:30.3161417Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Materialize_1.html'
2026-12-18T16:19:30.3171306Z 2026-12-18T11:19:30: Creating report 800/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Max`1)
2026-12-18T16:19:30.3171805Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Max.cs' does not exist (any more).
2026-12-18T16:19:30.3172106Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Max_1.html'
2026-12-18T16:19:30.3195152Z 2026-12-18T11:19:30: Creating report 801/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MaxBy`2)
2026-12-18T16:19:30.3195710Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/MaxBy.cs' does not exist (any more).
2026-12-18T16:19:30.3196069Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_MaxBy_2.html'
2026-12-18T16:19:30.3203310Z 2026-12-18T11:19:30: Creating report 802/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MaxDecimal)
2026-12-18T16:19:30.3203961Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Max.cs' does not exist (any more).
2026-12-18T16:19:30.3204324Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_MaxDecimal.html'
2026-12-18T16:19:30.3209921Z 2026-12-18T11:19:30: Creating report 803/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MaxDecimalNullable)
2026-12-18T16:19:30.3210232Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Max.cs' does not exist (any more).
2026-12-18T16:19:30.3217563Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_MaxDecimalNullable.html'
2026-12-18T16:19:30.3223592Z 2026-12-18T11:19:30: Creating report 804/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MaxDouble)
2026-12-18T16:19:30.3223916Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Max.cs' does not exist (any more).
2026-12-18T16:19:30.3224142Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_MaxDouble.html'
2026-12-18T16:19:30.3236257Z 2026-12-18T11:19:30: Creating report 805/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MaxDoubleNullable)
2026-12-18T16:19:30.3236625Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Max.cs' does not exist (any more).
2026-12-18T16:19:30.3236915Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_MaxDoubleNullable.html'
2026-12-18T16:19:30.3254075Z 2026-12-18T11:19:30: Creating report 806/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MaxInt32)
2026-12-18T16:19:30.3254417Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Max.cs' does not exist (any more).
2026-12-18T16:19:30.3254681Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_MaxInt32.html'
2026-12-18T16:19:30.3274361Z 2026-12-18T11:19:30: Creating report 807/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MaxInt32Nullable)
2026-12-18T16:19:30.3274889Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Max.cs' does not exist (any more).
2026-12-18T16:19:30.3275212Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_MaxInt32Nullable.html'
2026-12-18T16:19:30.3296830Z 2026-12-18T11:19:30: Creating report 808/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MaxInt64)
2026-12-18T16:19:30.3297520Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Max.cs' does not exist (any more).
2026-12-18T16:19:30.3297808Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_MaxInt64.html'
2026-12-18T16:19:30.3309913Z 2026-12-18T11:19:30: Creating report 809/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MaxInt64Nullable)
2026-12-18T16:19:30.3310725Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Max.cs' does not exist (any more).
2026-12-18T16:19:30.3313165Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_MaxInt64Nullable.html'
2026-12-18T16:19:30.3324085Z 2026-12-18T11:19:30: Creating report 810/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MaxSingle)
2026-12-18T16:19:30.3324579Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Max.cs' does not exist (any more).
2026-12-18T16:19:30.3324816Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_MaxSingle.html'
2026-12-18T16:19:30.3342719Z 2026-12-18T11:19:30: Creating report 811/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MaxSingleNullable)
2026-12-18T16:19:30.3343040Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Max.cs' does not exist (any more).
2026-12-18T16:19:30.3343699Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_MaxSingleNullable.html'
2026-12-18T16:19:30.3354635Z 2026-12-18T11:19:30: Creating report 812/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Merge`1)
2026-12-18T16:19:30.3355229Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Merge.cs' does not exist (any more).
2026-12-18T16:19:30.3356211Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Merge_1.html'
2026-12-18T16:19:30.3369006Z 2026-12-18T11:19:30: Creating report 813/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Min`1)
2026-12-18T16:19:30.3369331Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Min.cs' does not exist (any more).
2026-12-18T16:19:30.3369548Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Min_1.html'
2026-12-18T16:19:30.3393739Z 2026-12-18T11:19:30: Creating report 814/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MinBy`2)
2026-12-18T16:19:30.3394216Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/MinBy.cs' does not exist (any more).
2026-12-18T16:19:30.3394528Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_MinBy_2.html'
2026-12-18T16:19:30.3418651Z 2026-12-18T11:19:30: Creating report 815/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MinDecimal)
2026-12-18T16:19:30.3419375Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Min.cs' does not exist (any more).
2026-12-18T16:19:30.3419792Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_MinDecimal.html'
2026-12-18T16:19:30.3420250Z 2026-12-18T11:19:30: Creating report 816/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MinDecimalNullable)
2026-12-18T16:19:30.3420667Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Min.cs' does not exist (any more).
2026-12-18T16:19:30.3421465Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_MinDecimalNullable.html'
2026-12-18T16:19:30.3432855Z 2026-12-18T11:19:30: Creating report 817/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MinDouble)
2026-12-18T16:19:30.3433238Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Min.cs' does not exist (any more).
2026-12-18T16:19:30.3433546Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_MinDouble.html'
2026-12-18T16:19:30.3456469Z 2026-12-18T11:19:30: Creating report 818/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MinDoubleNullable)
2026-12-18T16:19:30.3457448Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Min.cs' does not exist (any more).
2026-12-18T16:19:30.3457918Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_MinDoubleNullable.html'
2026-12-18T16:19:30.3473016Z 2026-12-18T11:19:30: Creating report 819/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MinInt32)
2026-12-18T16:19:30.3473548Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Min.cs' does not exist (any more).
2026-12-18T16:19:30.3474000Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_MinInt32.html'
2026-12-18T16:19:30.3499709Z 2026-12-18T11:19:30: Creating report 820/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MinInt32Nullable)
2026-12-18T16:19:30.3500048Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Min.cs' does not exist (any more).
2026-12-18T16:19:30.3500536Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_MinInt32Nullable.html'
2026-12-18T16:19:30.3519495Z 2026-12-18T11:19:30: Creating report 821/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MinInt64)
2026-12-18T16:19:30.3519979Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Min.cs' does not exist (any more).
2026-12-18T16:19:30.3520313Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_MinInt64.html'
2026-12-18T16:19:30.3535181Z 2026-12-18T11:19:30: Creating report 822/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MinInt64Nullable)
2026-12-18T16:19:30.3535538Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Min.cs' does not exist (any more).
2026-12-18T16:19:30.3537075Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_MinInt64Nullable.html'
2026-12-18T16:19:30.3559485Z 2026-12-18T11:19:30: Creating report 823/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MinSingle)
2026-12-18T16:19:30.3559817Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Min.cs' does not exist (any more).
2026-12-18T16:19:30.3561484Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_MinSingle.html'
2026-12-18T16:19:30.3580843Z 2026-12-18T11:19:30: Creating report 824/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MinSingleNullable)
2026-12-18T16:19:30.3581144Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Min.cs' does not exist (any more).
2026-12-18T16:19:30.3581412Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_MinSingleNullable.html'
2026-12-18T16:19:30.3593230Z 2026-12-18T11:19:30: Creating report 825/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MostRecent`1)
2026-12-18T16:19:30.3593555Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/MostRecent.cs' does not exist (any more).
2026-12-18T16:19:30.3593788Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_MostRecent_1.html'
2026-12-18T16:19:30.3620285Z 2026-12-18T11:19:30: Creating report 826/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Multicast`3)
2026-12-18T16:19:30.3620905Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Multicast.cs' does not exist (any more).
2026-12-18T16:19:30.3621256Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Multicast_3.html'
2026-12-18T16:19:30.3621579Z 2026-12-18T11:19:30: Creating report 827/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Never`1)
2026-12-18T16:19:30.3621913Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Never.cs' does not exist (any more).
2026-12-18T16:19:30.3632861Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Never_1.html'
2026-12-18T16:19:30.3633277Z 2026-12-18T11:19:30: Creating report 828/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Next`1)
2026-12-18T16:19:30.3651128Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Next.cs' does not exist (any more).
2026-12-18T16:19:30.3651420Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Next_1.html'
2026-12-18T16:19:30.3659818Z 2026-12-18T11:19:30: Creating report 829/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.OfType`2)
2026-12-18T16:19:30.3661844Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/OfType.cs' does not exist (any more).
2026-12-18T16:19:30.3662086Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_OfType_2.html'
2026-12-18T16:19:30.3670081Z 2026-12-18T11:19:30: Creating report 830/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.OnErrorResumeNext`1)
2026-12-18T16:19:30.3670427Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/OnErrorResumeNext.cs' does not exist (any more).
2026-12-18T16:19:30.3670846Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_OnErrorResumeNext_1.html'
2026-12-18T16:19:30.3695537Z 2026-12-18T11:19:30: Creating report 831/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.PushToPullAdapter`2)
2026-12-18T16:19:30.3695817Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/PushToPullAdapter.cs' does not exist (any more).
2026-12-18T16:19:30.3696103Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_PushToPullAdapter_2.html'
2026-12-18T16:19:30.3696339Z 2026-12-18T11:19:30: Creating report 832/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.PushToPullSink`2)
2026-12-18T16:19:30.3696595Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/PushToPullAdapter.cs' does not exist (any more).
2026-12-18T16:19:30.3696819Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_PushToPullSink_2.html'
2026-12-18T16:19:30.3705680Z 2026-12-18T11:19:30: Creating report 833/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.RangeLongRunning)
2026-12-18T16:19:30.3706065Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Range.cs' does not exist (any more).
2026-12-18T16:19:30.3706487Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_RangeLongRunning.html'
2026-12-18T16:19:30.3716220Z 2026-12-18T11:19:30: Creating report 834/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.RangeRecursive)
2026-12-18T16:19:30.3716784Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Range.cs' does not exist (any more).
2026-12-18T16:19:30.3717304Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_RangeRecursive.html'
2026-12-18T16:19:30.3727954Z 2026-12-18T11:19:30: Creating report 835/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.RedoSerializedObserver`1)
2026-12-18T16:19:30.3728238Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/RetryWhen.cs' does not exist (any more).
2026-12-18T16:19:30.3728514Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_RedoSerializedObserver_1.html'
2026-12-18T16:19:30.3738935Z 2026-12-18T11:19:30: Creating report 836/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.RefCount`1)
2026-12-18T16:19:30.3739337Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/RefCount.cs' does not exist (any more).
2026-12-18T16:19:30.3739609Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_RefCount_1.html'
2026-12-18T16:19:30.3750198Z 2026-12-18T11:19:30: Creating report 837/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Repeat`1)
2026-12-18T16:19:30.3750903Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Repeat.cs' does not exist (any more).
2026-12-18T16:19:30.3751270Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Repeat_1.html'
2026-12-18T16:19:30.3763759Z 2026-12-18T11:19:30: Creating report 838/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.RepeatWhen`2)
2026-12-18T16:19:30.3764376Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/RepeatWhen.cs' does not exist (any more).
2026-12-18T16:19:30.3764630Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_RepeatWhen_2.html'
2026-12-18T16:19:30.3782485Z 2026-12-18T11:19:30: Creating report 839/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.RetryWhen`2)
2026-12-18T16:19:30.3782818Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/RetryWhen.cs' does not exist (any more).
2026-12-18T16:19:30.3783211Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_RetryWhen_2.html'
2026-12-18T16:19:30.3808196Z 2026-12-18T11:19:30: Creating report 840/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Return`1)
2026-12-18T16:19:30.3808792Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Return.cs' does not exist (any more).
2026-12-18T16:19:30.3809248Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Return_1.html'
2026-12-18T16:19:30.3819742Z 2026-12-18T11:19:30: Creating report 841/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ReturnImmediate`1)
2026-12-18T16:19:30.3820151Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Return.cs' does not exist (any more).
2026-12-18T16:19:30.3820380Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ReturnImmediate_1.html'
2026-12-18T16:19:30.3844331Z 2026-12-18T11:19:30: Creating report 842/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Sample`1)
2026-12-18T16:19:30.3844817Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Sample.cs' does not exist (any more).
2026-12-18T16:19:30.3845152Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Sample_1.html'
2026-12-18T16:19:30.3849181Z 2026-12-18T11:19:30: Creating report 843/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Sample`2)
2026-12-18T16:19:30.3849609Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Sample.cs' does not exist (any more).
2026-12-18T16:19:30.3849912Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Sample_2.html'
2026-12-18T16:19:30.3863355Z 2026-12-18T11:19:30: Creating report 844/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Scan`1)
2026-12-18T16:19:30.3881814Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Scan.cs' does not exist (any more).
2026-12-18T16:19:30.3882554Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Scan_1.html'
2026-12-18T16:19:30.3883033Z 2026-12-18T11:19:30: Creating report 845/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Scan`2)
2026-12-18T16:19:30.3883355Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Scan.cs' does not exist (any more).
2026-12-18T16:19:30.3883661Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Scan_2.html'
2026-12-18T16:19:30.3900576Z 2026-12-18T11:19:30: Creating report 846/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Select`2)
2026-12-18T16:19:30.3901405Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Select.cs' does not exist (any more).
2026-12-18T16:19:30.3901743Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Select_2.html'
2026-12-18T16:19:30.3902048Z 2026-12-18T11:19:30: Creating report 847/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SelectMany`2)
2026-12-18T16:19:30.3902376Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/SelectMany.cs' does not exist (any more).
2026-12-18T16:19:30.3929016Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_SelectMany_2.html'
2026-12-18T16:19:30.3949320Z 2026-12-18T11:19:30: Creating report 848/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SelectMany`3)
2026-12-18T16:19:30.3949889Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/SelectMany.cs' does not exist (any more).
2026-12-18T16:19:30.3951783Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_SelectMany_3.html'
2026-12-18T16:19:30.3971115Z 2026-12-18T11:19:30: Creating report 849/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SequenceEqual`1)
2026-12-18T16:19:30.3971504Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/SequenceEqual.cs' does not exist (any more).
2026-12-18T16:19:30.3971827Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_SequenceEqual_1.html'
2026-12-18T16:19:30.3987116Z 2026-12-18T11:19:30: Creating report 850/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SingleAsync`1)
2026-12-18T16:19:30.3987617Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/SingleAsync.cs' does not exist (any more).
2026-12-18T16:19:30.3988044Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_SingleAsync_1.html'
2026-12-18T16:19:30.4015296Z 2026-12-18T11:19:30: Creating report 851/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SingleOrDefaultAsync`1)
2026-12-18T16:19:30.4015820Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/SingleOrDefaultAsync.cs' does not exist (any more).
2026-12-18T16:19:30.4035406Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_SingleOrDefaultAsync_1.html'
2026-12-18T16:19:30.4035740Z 2026-12-18T11:19:30: Creating report 852/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Skip`1)
2026-12-18T16:19:30.4036183Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Skip.cs' does not exist (any more).
2026-12-18T16:19:30.4036805Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Skip_1.html'
2026-12-18T16:19:30.4069995Z 2026-12-18T11:19:30: Creating report 853/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SkipLast`1)
2026-12-18T16:19:30.4070321Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/SkipLast.cs' does not exist (any more).
2026-12-18T16:19:30.4070543Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_SkipLast_1.html'
2026-12-18T16:19:30.4070792Z 2026-12-18T11:19:30: Creating report 854/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SkipUntil`1)
2026-12-18T16:19:30.4071037Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/SkipUntil.cs' does not exist (any more).
2026-12-18T16:19:30.4071258Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_SkipUntil_1.html'
2026-12-18T16:19:30.4098569Z 2026-12-18T11:19:30: Creating report 855/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SkipUntil`2)
2026-12-18T16:19:30.4098992Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/SkipUntil.cs' does not exist (any more).
2026-12-18T16:19:30.4099236Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_SkipUntil_2.html'
2026-12-18T16:19:30.4129414Z 2026-12-18T11:19:30: Creating report 856/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SkipWhile`1)
2026-12-18T16:19:30.4129973Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/SkipWhile.cs' does not exist (any more).
2026-12-18T16:19:30.4130396Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_SkipWhile_1.html'
2026-12-18T16:19:30.4158339Z 2026-12-18T11:19:30: Creating report 857/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SumDecimal)
2026-12-18T16:19:30.4158804Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Sum.cs' does not exist (any more).
2026-12-18T16:19:30.4159121Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_SumDecimal.html'
2026-12-18T16:19:30.4163697Z 2026-12-18T11:19:30: Creating report 858/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SumDecimalNullable)
2026-12-18T16:19:30.4164285Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Sum.cs' does not exist (any more).
2026-12-18T16:19:30.4164636Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_SumDecimalNullable.html'
2026-12-18T16:19:30.4197169Z 2026-12-18T11:19:30: Creating report 859/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SumDouble)
2026-12-18T16:19:30.4197694Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Sum.cs' does not exist (any more).
2026-12-18T16:19:30.4198048Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_SumDouble.html'
2026-12-18T16:19:30.4198477Z 2026-12-18T11:19:30: Creating report 860/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SumDoubleNullable)
2026-12-18T16:19:30.4198838Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Sum.cs' does not exist (any more).
2026-12-18T16:19:30.4199141Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_SumDoubleNullable.html'
2026-12-18T16:19:30.4208608Z 2026-12-18T11:19:30: Creating report 861/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SumInt32)
2026-12-18T16:19:30.4208954Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Sum.cs' does not exist (any more).
2026-12-18T16:19:30.4209219Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_SumInt32.html'
2026-12-18T16:19:30.4224846Z 2026-12-18T11:19:30: Creating report 862/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SumInt32Nullable)
2026-12-18T16:19:30.4225180Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Sum.cs' does not exist (any more).
2026-12-18T16:19:30.4225465Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_SumInt32Nullable.html'
2026-12-18T16:19:30.4233166Z 2026-12-18T11:19:30: Creating report 863/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SumInt64)
2026-12-18T16:19:30.4236891Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Sum.cs' does not exist (any more).
2026-12-18T16:19:30.4237486Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_SumInt64.html'
2026-12-18T16:19:30.4244590Z 2026-12-18T11:19:30: Creating report 864/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SumInt64Nullable)
2026-12-18T16:19:30.4245170Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Sum.cs' does not exist (any more).
2026-12-18T16:19:30.4245979Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_SumInt64Nullable.html'
2026-12-18T16:19:30.4255943Z 2026-12-18T11:19:30: Creating report 865/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SumSingle)
2026-12-18T16:19:30.4256254Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Sum.cs' does not exist (any more).
2026-12-18T16:19:30.4256508Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_SumSingle.html'
2026-12-18T16:19:30.4268404Z 2026-12-18T11:19:30: Creating report 866/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SumSingleNullable)
2026-12-18T16:19:30.4268984Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Sum.cs' does not exist (any more).
2026-12-18T16:19:30.4269515Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_SumSingleNullable.html'
2026-12-18T16:19:30.4279504Z 2026-12-18T11:19:30: Creating report 867/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Switch`1)
2026-12-18T16:19:30.4280055Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Switch.cs' does not exist (any more).
2026-12-18T16:19:30.4280540Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Switch_1.html'
2026-12-18T16:19:30.4291420Z 2026-12-18T11:19:30: Creating report 868/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Synchronize`1)
2026-12-18T16:19:30.4291745Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Synchronize.cs' does not exist (any more).
2026-12-18T16:19:30.4293390Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Synchronize_1.2.html'
2026-12-18T16:19:30.4306409Z 2026-12-18T11:19:30: Creating report 869/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Take`1)
2026-12-18T16:19:30.4307042Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Take.cs' does not exist (any more).
2026-12-18T16:19:30.4307488Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Take_1.html'
2026-12-18T16:19:30.4318649Z 2026-12-18T11:19:30: Creating report 870/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.TakeLast`1)
2026-12-18T16:19:30.4318948Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/TakeLast.cs' does not exist (any more).
2026-12-18T16:19:30.4319211Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_TakeLast_1.html'
2026-12-18T16:19:30.4341470Z 2026-12-18T11:19:30: Creating report 871/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.TakeLastBuffer`1)
2026-12-18T16:19:30.4342153Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/TakeLastBuffer.cs' does not exist (any more).
2026-12-18T16:19:30.4343112Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_TakeLastBuffer_1.html'
2026-12-18T16:19:30.4343631Z 2026-12-18T11:19:30: Creating report 872/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.TakeUntil`1)
2026-12-18T16:19:30.4344137Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/TakeUntil.cs' does not exist (any more).
2026-12-18T16:19:30.4344590Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_TakeUntil_1.html'
2026-12-18T16:19:30.4353425Z 2026-12-18T11:19:30: Creating report 873/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.TakeUntil`2)
2026-12-18T16:19:30.4353733Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/TakeUntil.cs' does not exist (any more).
2026-12-18T16:19:30.4354006Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_TakeUntil_2.html'
2026-12-18T16:19:30.4362856Z 2026-12-18T11:19:30: Creating report 874/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.TakeUntilPredicate`1)
2026-12-18T16:19:30.4363138Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/TakeUntilPredicate.cs' does not exist (any more).
2026-12-18T16:19:30.4364505Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_TakeUntilPredicate_1.html'
2026-12-18T16:19:30.4373007Z 2026-12-18T11:19:30: Creating report 875/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.TakeWhile`1)
2026-12-18T16:19:30.4373332Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/TakeWhile.cs' does not exist (any more).
2026-12-18T16:19:30.4373603Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_TakeWhile_1.html'
2026-12-18T16:19:30.4383216Z 2026-12-18T11:19:30: Creating report 876/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Throttle`1)
2026-12-18T16:19:30.4383494Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Throttle.cs' does not exist (any more).
2026-12-18T16:19:30.4383720Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Throttle_1.html'
2026-12-18T16:19:30.4431825Z 2026-12-18T11:19:30: Creating report 877/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Throttle`2)
2026-12-18T16:19:30.4447654Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Throttle.cs' does not exist (any more).
2026-12-18T16:19:30.4448165Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Throttle_2.html'
2026-12-18T16:19:30.4448401Z 2026-12-18T11:19:30: Creating report 878/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Throw`1)
2026-12-18T16:19:30.4448641Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Throw.cs' does not exist (any more).
2026-12-18T16:19:30.4449028Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Throw_1.html'
2026-12-18T16:19:30.4449739Z 2026-12-18T11:19:30: Creating report 879/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ThrowImmediate`1)
2026-12-18T16:19:30.4449997Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Throw.cs' does not exist (any more).
2026-12-18T16:19:30.4459889Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ThrowImmediate_1.html'
2026-12-18T16:19:30.4460150Z 2026-12-18T11:19:30: Creating report 880/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.TimeInterval`1)
2026-12-18T16:19:30.4460441Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/TimeInterval.cs' does not exist (any more).
2026-12-18T16:19:30.4460650Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_TimeInterval_1.html'
2026-12-18T16:19:30.4469976Z 2026-12-18T11:19:30: Creating report 881/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Timeout`1)
2026-12-18T16:19:30.4470635Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Timeout.cs' does not exist (any more).
2026-12-18T16:19:30.4470866Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Timeout_1.html'
2026-12-18T16:19:30.4480568Z 2026-12-18T11:19:30: Creating report 882/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Timeout`2)
2026-12-18T16:19:30.4480829Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Timeout.cs' does not exist (any more).
2026-12-18T16:19:30.4481083Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Timeout_2.html'
2026-12-18T16:19:30.4492074Z 2026-12-18T11:19:30: Creating report 883/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Timer)
2026-12-18T16:19:30.4492445Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Timer.cs' does not exist (any more).
2026-12-18T16:19:30.4493224Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Timer.html'
2026-12-18T16:19:30.4503170Z 2026-12-18T11:19:30: Creating report 884/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Timestamp`1)
2026-12-18T16:19:30.4503572Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Timestamp.cs' does not exist (any more).
2026-12-18T16:19:30.4503883Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Timestamp_1.html'
2026-12-18T16:19:30.4513234Z 2026-12-18T11:19:30: Creating report 885/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ToArray`1)
2026-12-18T16:19:30.4513563Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/ToArray.cs' does not exist (any more).
2026-12-18T16:19:30.4513781Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ToArray_1.html'
2026-12-18T16:19:30.4523678Z 2026-12-18T11:19:30: Creating report 886/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ToDictionary`3)
2026-12-18T16:19:30.4524047Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/ToDictionary.cs' does not exist (any more).
2026-12-18T16:19:30.4524336Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ToDictionary_3.html'
2026-12-18T16:19:30.4533394Z 2026-12-18T11:19:30: Creating report 887/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ToList`1)
2026-12-18T16:19:30.4533654Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/ToList.cs' does not exist (any more).
2026-12-18T16:19:30.4534219Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ToList_1.html'
2026-12-18T16:19:30.4543712Z 2026-12-18T11:19:30: Creating report 888/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ToLookup`3)
2026-12-18T16:19:30.4543994Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/ToLookup.cs' does not exist (any more).
2026-12-18T16:19:30.4545128Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ToLookup_3.html'
2026-12-18T16:19:30.4553375Z 2026-12-18T11:19:30: Creating report 889/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ToObservableLongRunning`1)
2026-12-18T16:19:30.4559221Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/ToObservable.cs' does not exist (any more).
2026-12-18T16:19:30.4560008Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ToObservableLongRunning_1.html'
2026-12-18T16:19:30.4562851Z 2026-12-18T11:19:30: Creating report 890/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ToObservableRecursive`1)
2026-12-18T16:19:30.4569344Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/ToObservable.cs' does not exist (any more).
2026-12-18T16:19:30.4569633Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ToObservableRecursive_1.html'
2026-12-18T16:19:30.4572409Z 2026-12-18T11:19:30: Creating report 891/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Using`2)
2026-12-18T16:19:30.4573472Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Using.cs' does not exist (any more).
2026-12-18T16:19:30.4573727Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Using_2.html'
2026-12-18T16:19:30.4583408Z 2026-12-18T11:19:30: Creating report 892/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Where`1)
2026-12-18T16:19:30.4584421Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Where.cs' does not exist (any more).
2026-12-18T16:19:30.4584719Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Where_1.html'
2026-12-18T16:19:30.4593408Z 2026-12-18T11:19:30: Creating report 893/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.While`1)
2026-12-18T16:19:30.4593726Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/While.cs' does not exist (any more).
2026-12-18T16:19:30.4593936Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_While_1.html'
2026-12-18T16:19:30.4604578Z 2026-12-18T11:19:30: Creating report 894/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Window`1)
2026-12-18T16:19:30.4605004Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Window.cs' does not exist (any more).
2026-12-18T16:19:30.4605340Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Window_1.html'
2026-12-18T16:19:30.4623948Z 2026-12-18T11:19:30: Creating report 895/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Window`2)
2026-12-18T16:19:30.4624337Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Window.cs' does not exist (any more).
2026-12-18T16:19:30.4624562Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Window_2.html'
2026-12-18T16:19:30.4628140Z 2026-12-18T11:19:30: Creating report 896/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.WindowObservable`1)
2026-12-18T16:19:30.4628444Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Window.cs' does not exist (any more).
2026-12-18T16:19:30.4628712Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_WindowObservable_1.html'
2026-12-18T16:19:30.4654484Z 2026-12-18T11:19:30: Creating report 897/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.WithLatestFrom`3)
2026-12-18T16:19:30.4654770Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/WithLatestFrom.cs' does not exist (any more).
2026-12-18T16:19:30.4655254Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_WithLatestFrom_3.html'
2026-12-18T16:19:30.4655524Z 2026-12-18T11:19:30: Creating report 898/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`1)
2026-12-18T16:19:30.4655773Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.cs' does not exist (any more).
2026-12-18T16:19:30.4656112Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Zip_1.html'
2026-12-18T16:19:30.4660086Z 2026-12-18T11:19:30: Creating report 899/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`10)
2026-12-18T16:19:30.4660659Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.4661972Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Zip_10.html'
2026-12-18T16:19:30.4670991Z 2026-12-18T11:19:30: Creating report 900/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`11)
2026-12-18T16:19:30.4671311Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.4673591Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Zip_11.html'
2026-12-18T16:19:30.4683057Z 2026-12-18T11:19:30: Creating report 901/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`12)
2026-12-18T16:19:30.4683406Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.4683963Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Zip_12.html'
2026-12-18T16:19:30.4693225Z 2026-12-18T11:19:30: Creating report 902/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`13)
2026-12-18T16:19:30.4693626Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.4694342Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Zip_13.html'
2026-12-18T16:19:30.4703819Z 2026-12-18T11:19:30: Creating report 903/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`14)
2026-12-18T16:19:30.4704144Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.4705926Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Zip_14.html'
2026-12-18T16:19:30.4715266Z 2026-12-18T11:19:30: Creating report 904/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`15)
2026-12-18T16:19:30.4715617Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.4717291Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Zip_15.html'
2026-12-18T16:19:30.4726713Z 2026-12-18T11:19:30: Creating report 905/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`16)
2026-12-18T16:19:30.4727031Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.4728075Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Zip_16.html'
2026-12-18T16:19:30.4738062Z 2026-12-18T11:19:30: Creating report 906/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`17)
2026-12-18T16:19:30.4738343Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.4738704Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Zip_17.html'
2026-12-18T16:19:30.4756967Z 2026-12-18T11:19:30: Creating report 907/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`3)
2026-12-18T16:19:30.4757280Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.cs' does not exist (any more).
2026-12-18T16:19:30.4757787Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Zip_3.html'
2026-12-18T16:19:30.4760917Z 2026-12-18T11:19:30: Creating report 908/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`4)
2026-12-18T16:19:30.4761364Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.4761956Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Zip_4.html'
2026-12-18T16:19:30.4773908Z 2026-12-18T11:19:30: Creating report 909/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`5)
2026-12-18T16:19:30.4774348Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.4774685Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Zip_5.html'
2026-12-18T16:19:30.4801257Z 2026-12-18T11:19:30: Creating report 910/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`6)
2026-12-18T16:19:30.4801557Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.4801787Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Zip_6.html'
2026-12-18T16:19:30.4802017Z 2026-12-18T11:19:30: Creating report 911/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`7)
2026-12-18T16:19:30.4803806Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.4804047Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Zip_7.html'
2026-12-18T16:19:30.4813190Z 2026-12-18T11:19:30: Creating report 912/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`8)
2026-12-18T16:19:30.4813549Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.4813795Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Zip_8.html'
2026-12-18T16:19:30.4835367Z 2026-12-18T11:19:30: Creating report 913/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`9)
2026-12-18T16:19:30.4835653Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.4835892Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Zip_9.html'
2026-12-18T16:19:30.4865830Z 2026-12-18T11:19:30: Creating report 914/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ZipObserver`1)
2026-12-18T16:19:30.4866687Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.cs' does not exist (any more).
2026-12-18T16:19:30.4904843Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ZipObserver_1.html'
2026-12-18T16:19:30.4905178Z 2026-12-18T11:19:30: Creating report 915/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ZipSink`1)
2026-12-18T16:19:30.4905544Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.cs' does not exist (any more).
2026-12-18T16:19:30.4905761Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ZipSink_1.html'
2026-12-18T16:19:30.4916496Z 2026-12-18T11:19:30: Creating report 916/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.QbservableEx)
2026-12-18T16:19:30.4917007Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/QbservableEx.cs' does not exist (any more).
2026-12-18T16:19:30.4917248Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/QbservableEx.Generated.cs' does not exist (any more).
2026-12-18T16:19:30.4917523Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_QbservableEx.html'
2026-12-18T16:19:30.4939382Z 2026-12-18T11:19:30: Creating report 917/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.QueryDebugger)
2026-12-18T16:19:30.4940046Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryDebugger.cs' does not exist (any more).
2026-12-18T16:19:30.4940531Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_QueryDebugger.html'
2026-12-18T16:19:30.4940763Z 2026-12-18T11:19:30: Creating report 918/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.QueryLanguage)
2026-12-18T16:19:30.4941008Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Aggregates.cs' does not exist (any more).
2026-12-18T16:19:30.4941372Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Async.cs' does not exist (any more).
2026-12-18T16:19:30.4960055Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Awaiter.cs' does not exist (any more).
2026-12-18T16:19:30.4960377Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Binding.cs' does not exist (any more).
2026-12-18T16:19:30.4960616Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Blocking.cs' does not exist (any more).
2026-12-18T16:19:30.4960855Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Concurrency.cs' does not exist (any more).
2026-12-18T16:19:30.4961076Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Conversions.cs' does not exist (any more).
2026-12-18T16:19:30.4961298Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Creation.cs' does not exist (any more).
2026-12-18T16:19:30.4961524Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Events.cs' does not exist (any more).
2026-12-18T16:19:30.4961777Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Imperative.cs' does not exist (any more).
2026-12-18T16:19:30.4962713Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Joins.cs' does not exist (any more).
2026-12-18T16:19:30.4963065Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Multiple.cs' does not exist (any more).
2026-12-18T16:19:30.4963564Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Single.cs' does not exist (any more).
2026-12-18T16:19:30.4963934Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.StandardSequenceOperators.cs' does not exist (any more).
2026-12-18T16:19:30.4983407Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Time.cs' does not exist (any more).
2026-12-18T16:19:30.4983776Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_QueryLanguage.html'
2026-12-18T16:19:30.5022852Z 2026-12-18T11:19:30: Creating report 919/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.QueryLanguageEx)
2026-12-18T16:19:30.5023288Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguageEx.cs' does not exist (any more).
2026-12-18T16:19:30.5023511Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_QueryLanguageEx.html'
2026-12-18T16:19:30.5036028Z 2026-12-18T11:19:30: Creating report 920/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.QueryServices)
2026-12-18T16:19:30.5036584Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/QueryServices.cs' does not exist (any more).
2026-12-18T16:19:30.5037313Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_QueryServices.html'
2026-12-18T16:19:30.5047099Z 2026-12-18T11:19:30: Creating report 921/984 (Assembly: System.Reactive, Class: System.Reactive.ListObservable`1)
2026-12-18T16:19:30.5047512Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/ListObservable.cs' does not exist (any more).
2026-12-18T16:19:30.5048395Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ListObservable_1.html'
2026-12-18T16:19:30.5057824Z 2026-12-18T11:19:30: Creating report 922/984 (Assembly: System.Reactive, Class: System.Reactive.Lookup`2)
2026-12-18T16:19:30.5058240Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/Lookup.cs' does not exist (any more).
2026-12-18T16:19:30.5058818Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Lookup_2.html'
2026-12-18T16:19:30.5069032Z 2026-12-18T11:19:30: Creating report 923/984 (Assembly: System.Reactive, Class: System.Reactive.NopObserver`1)
2026-12-18T16:19:30.5069298Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/Observers.cs' does not exist (any more).
2026-12-18T16:19:30.5069791Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_NopObserver_1.html'
2026-12-18T16:19:30.5083416Z 2026-12-18T11:19:30: Creating report 924/984 (Assembly: System.Reactive, Class: System.Reactive.Notification)
2026-12-18T16:19:30.5083989Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Notification.cs' does not exist (any more).
2026-12-18T16:19:30.5084275Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Notification.html'
2026-12-18T16:19:30.5096809Z 2026-12-18T11:19:30: Creating report 925/984 (Assembly: System.Reactive, Class: System.Reactive.Notification`1)
2026-12-18T16:19:30.5097188Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Notification.cs' does not exist (any more).
2026-12-18T16:19:30.5097985Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Notification_1.html'
2026-12-18T16:19:30.5109402Z 2026-12-18T11:19:30: Creating report 926/984 (Assembly: System.Reactive, Class: System.Reactive.ObservableBase`1)
2026-12-18T16:19:30.5109749Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/ObservableBase.cs' does not exist (any more).
2026-12-18T16:19:30.5110326Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ObservableBase_1.html'
2026-12-18T16:19:30.5136501Z 2026-12-18T11:19:30: Creating report 927/984 (Assembly: System.Reactive, Class: System.Reactive.ObservableQuery)
2026-12-18T16:19:30.5136912Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/ObservableQuery.cs' does not exist (any more).
2026-12-18T16:19:30.5137215Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ObservableQuery.html'
2026-12-18T16:19:30.5158886Z 2026-12-18T11:19:30: Creating report 928/984 (Assembly: System.Reactive, Class: System.Reactive.ObservableQuery`1)
2026-12-18T16:19:30.5159218Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/ObservableQuery.cs' does not exist (any more).
2026-12-18T16:19:30.5160532Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ObservableQuery_1.html'
2026-12-18T16:19:30.5174629Z 2026-12-18T11:19:30: Creating report 929/984 (Assembly: System.Reactive, Class: System.Reactive.ObservableQueryProvider)
2026-12-18T16:19:30.5176410Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/ObservableQuery.cs' does not exist (any more).
2026-12-18T16:19:30.5176659Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ObservableQueryProvider.html'
2026-12-18T16:19:30.5191167Z 2026-12-18T11:19:30: Creating report 930/984 (Assembly: System.Reactive, Class: System.Reactive.ObserveOnObserver`1)
2026-12-18T16:19:30.5191813Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/ScheduledObserver.cs' does not exist (any more).
2026-12-18T16:19:30.5192119Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ObserveOnObserver_1.html'
2026-12-18T16:19:30.5205013Z 2026-12-18T11:19:30: Creating report 931/984 (Assembly: System.Reactive, Class: System.Reactive.ObserveOnObserverLongRunning`1)
2026-12-18T16:19:30.5205426Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/ScheduledObserver.cs' does not exist (any more).
2026-12-18T16:19:30.5207988Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ObserveOnObserverLongRunning_1.html'
2026-12-18T16:19:30.5220559Z 2026-12-18T11:19:30: Creating report 932/984 (Assembly: System.Reactive, Class: System.Reactive.ObserveOnObserverNew`1)
2026-12-18T16:19:30.5220933Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/ScheduledObserver.cs' does not exist (any more).
2026-12-18T16:19:30.5221661Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ObserveOnObserverNew_1.html'
2026-12-18T16:19:30.5235145Z 2026-12-18T11:19:30: Creating report 933/984 (Assembly: System.Reactive, Class: System.Reactive.Observer)
2026-12-18T16:19:30.5235481Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Observer.Extensions.cs' does not exist (any more).
2026-12-18T16:19:30.5236281Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Observer.html'
2026-12-18T16:19:30.5250631Z 2026-12-18T11:19:30: Creating report 934/984 (Assembly: System.Reactive, Class: System.Reactive.ObserverBase`1)
2026-12-18T16:19:30.5250938Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/ObserverBase.cs' does not exist (any more).
2026-12-18T16:19:30.5251574Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ObserverBase_1.html'
2026-12-18T16:19:30.5263674Z 2026-12-18T11:19:30: Creating report 935/984 (Assembly: System.Reactive, Class: System.Reactive.PlatformServices.CurrentPlatformEnlightenmentProvider)
2026-12-18T16:19:30.5264224Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/CurrentPlatformEnlightenmentProvider.cs' does not exist (any more).
2026-12-18T16:19:30.5266372Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_CurrentPlatformEnlightenmentProvider.html'
2026-12-18T16:19:30.5277893Z 2026-12-18T11:19:30: Creating report 936/984 (Assembly: System.Reactive, Class: System.Reactive.PlatformServices.DefaultExceptionServices)
2026-12-18T16:19:30.5278296Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/ExceptionServices.Default.cs' does not exist (any more).
2026-12-18T16:19:30.5278660Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_DefaultExceptionServices.html'
2026-12-18T16:19:30.5300968Z 2026-12-18T11:19:30: Creating report 937/984 (Assembly: System.Reactive, Class: System.Reactive.PlatformServices.DefaultSystemClock)
2026-12-18T16:19:30.5301322Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/SystemClock.Default.cs' does not exist (any more).
2026-12-18T16:19:30.5301563Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_DefaultSystemClock.html'
2026-12-18T16:19:30.5316154Z 2026-12-18T11:19:30: Creating report 938/984 (Assembly: System.Reactive, Class: System.Reactive.PlatformServices.DefaultSystemClockMonitor)
2026-12-18T16:19:30.5316526Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/SystemClock.Default.cs' does not exist (any more).
2026-12-18T16:19:30.5316764Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_DefaultSystemClockMonitor.html'
2026-12-18T16:19:30.5330138Z 2026-12-18T11:19:30: Creating report 939/984 (Assembly: System.Reactive, Class: System.Reactive.PlatformServices.EnlightenmentProvider)
2026-12-18T16:19:30.5330470Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/EnlightenmentProvider.cs' does not exist (any more).
2026-12-18T16:19:30.5330682Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_EnlightenmentProvider.html'
2026-12-18T16:19:30.5346215Z 2026-12-18T11:19:30: Creating report 940/984 (Assembly: System.Reactive, Class: System.Reactive.PlatformServices.ExceptionServicesImpl)
2026-12-18T16:19:30.5346656Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/ExceptionServicesImpl.cs' does not exist (any more).
2026-12-18T16:19:30.5346961Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ExceptionServicesImpl.html'
2026-12-18T16:19:30.5359348Z 2026-12-18T11:19:30: Creating report 941/984 (Assembly: System.Reactive, Class: System.Reactive.PlatformServices.HostLifecycleService)
2026-12-18T16:19:30.5359822Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/HostLifecycleService.cs' does not exist (any more).
2026-12-18T16:19:30.5376715Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_HostLifecycleService.html'
2026-12-18T16:19:30.5384323Z 2026-12-18T11:19:30: Creating report 942/984 (Assembly: System.Reactive, Class: System.Reactive.PlatformServices.PeriodicTimerSystemClockMonitor)
2026-12-18T16:19:30.5384941Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/SystemClock.Default.cs' does not exist (any more).
2026-12-18T16:19:30.5385174Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_PeriodicTimerSystemClockMonitor.html'
2026-12-18T16:19:30.5400278Z 2026-12-18T11:19:30: Creating report 943/984 (Assembly: System.Reactive, Class: System.Reactive.PlatformServices.PlatformEnlightenmentProvider)
2026-12-18T16:19:30.5401307Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/PlatformEnlightenmentProvider.cs' does not exist (any more).
2026-12-18T16:19:30.5401822Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_PlatformEnlightenmentProvider.html'
2026-12-18T16:19:30.5416504Z 2026-12-18T11:19:30: Creating report 944/984 (Assembly: System.Reactive, Class: System.Reactive.PlatformServices.SystemClock)
2026-12-18T16:19:30.5416952Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/SystemClock.cs' does not exist (any more).
2026-12-18T16:19:30.5417260Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_SystemClock.html'
2026-12-18T16:19:30.5428981Z 2026-12-18T11:19:30: Creating report 945/984 (Assembly: System.Reactive, Class: System.Reactive.PlatformServices.SystemClockChangedEventArgs)
2026-12-18T16:19:30.5429369Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/SystemClock.cs' does not exist (any more).
2026-12-18T16:19:30.5429653Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_SystemClockChangedEventArgs.html'
2026-12-18T16:19:30.5443212Z 2026-12-18T11:19:30: Creating report 946/984 (Assembly: System.Reactive, Class: System.Reactive.PriorityQueue`1)
2026-12-18T16:19:30.5444352Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/PriorityQueue.cs' does not exist (any more).
2026-12-18T16:19:30.5444854Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_PriorityQueue_1.html'
2026-12-18T16:19:30.5460855Z 2026-12-18T11:19:30: Creating report 947/984 (Assembly: System.Reactive, Class: System.Reactive.Producer`2)
2026-12-18T16:19:30.5461140Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/Producer.cs' does not exist (any more).
2026-12-18T16:19:30.5461390Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Producer_2.html'
2026-12-18T16:19:30.5484036Z 2026-12-18T11:19:30: Creating report 948/984 (Assembly: System.Reactive, Class: System.Reactive.ReadyToken)
2026-12-18T16:19:30.5484390Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/TailRecursiveSink.cs' does not exist (any more).
2026-12-18T16:19:30.5484612Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ReadyToken.html'
2026-12-18T16:19:30.5495479Z 2026-12-18T11:19:30: Creating report 949/984 (Assembly: System.Reactive, Class: System.Reactive.ReflectionUtils)
2026-12-18T16:19:30.5495744Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/ReflectionUtils.cs' does not exist (any more).
2026-12-18T16:19:30.5495974Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ReflectionUtils.html'
2026-12-18T16:19:30.5508117Z 2026-12-18T11:19:30: Creating report 950/984 (Assembly: System.Reactive, Class: System.Reactive.SafeObserver`1)
2026-12-18T16:19:30.5508429Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/SafeObserver.cs' does not exist (any more).
2026-12-18T16:19:30.5508668Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_SafeObserver_1.html'
2026-12-18T16:19:30.5525615Z 2026-12-18T11:19:30: Creating report 951/984 (Assembly: System.Reactive, Class: System.Reactive.ScheduledObserver`1)
2026-12-18T16:19:30.5526302Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/ScheduledObserver.cs' does not exist (any more).
2026-12-18T16:19:30.5553715Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ScheduledObserver_1.html'
2026-12-18T16:19:30.5556096Z 2026-12-18T11:19:30: Creating report 952/984 (Assembly: System.Reactive, Class: System.Reactive.Sink`1)
2026-12-18T16:19:30.5556940Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/Sink.cs' does not exist (any more).
2026-12-18T16:19:30.5557228Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Sink_1.html'
2026-12-18T16:19:30.5557721Z 2026-12-18T11:19:30: Creating report 953/984 (Assembly: System.Reactive, Class: System.Reactive.Sink`2)
2026-12-18T16:19:30.5558363Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/Sink.cs' does not exist (any more).
2026-12-18T16:19:30.5558586Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Sink_2.html'
2026-12-18T16:19:30.5570676Z 2026-12-18T11:19:30: Creating report 954/984 (Assembly: System.Reactive, Class: System.Reactive.Strings_Core)
2026-12-18T16:19:30.5571061Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Strings_Core.Designer.cs' does not exist (any more).
2026-12-18T16:19:30.5571359Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Strings_Core.html'
2026-12-18T16:19:30.5585175Z 2026-12-18T11:19:30: Creating report 955/984 (Assembly: System.Reactive, Class: System.Reactive.Strings_Linq)
2026-12-18T16:19:30.5585487Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Strings_Linq.Designer.cs' does not exist (any more).
2026-12-18T16:19:30.5586859Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Strings_Linq.html'
2026-12-18T16:19:30.5610582Z 2026-12-18T11:19:30: Creating report 956/984 (Assembly: System.Reactive, Class: System.Reactive.Strings_PlatformServices)
2026-12-18T16:19:30.5610909Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Strings_PlatformServices.Designer.cs' does not exist (any more).
2026-12-18T16:19:30.5611128Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Strings_PlatformServices.html'
2026-12-18T16:19:30.5613126Z 2026-12-18T11:19:30: Creating report 957/984 (Assembly: System.Reactive, Class: System.Reactive.Strings_Providers)
2026-12-18T16:19:30.5614158Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Strings_Providers.Designer.cs' does not exist (any more).
2026-12-18T16:19:30.5614407Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Strings_Providers.html'
2026-12-18T16:19:30.5627578Z 2026-12-18T11:19:30: Creating report 958/984 (Assembly: System.Reactive, Class: System.Reactive.Stubs)
2026-12-18T16:19:30.5627931Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/Stubs.cs' does not exist (any more).
2026-12-18T16:19:30.5628284Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Stubs.html'
2026-12-18T16:19:30.5639919Z 2026-12-18T11:19:30: Creating report 959/984 (Assembly: System.Reactive, Class: System.Reactive.Stubs`1)
2026-12-18T16:19:30.5640225Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/Stubs.cs' does not exist (any more).
2026-12-18T16:19:30.5640443Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Stubs_1.html'
2026-12-18T16:19:30.5653251Z 2026-12-18T11:19:30: Creating report 960/984 (Assembly: System.Reactive, Class: System.Reactive.Subjects.AsyncSubject`1)
2026-12-18T16:19:30.5653592Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Subjects/AsyncSubject.cs' does not exist (any more).
2026-12-18T16:19:30.5655414Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_AsyncSubject_1.html'
2026-12-18T16:19:30.5671149Z 2026-12-18T11:19:30: Creating report 961/984 (Assembly: System.Reactive, Class: System.Reactive.Subjects.BehaviorSubject`1)
2026-12-18T16:19:30.5671469Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Subjects/BehaviorSubject.cs' does not exist (any more).
2026-12-18T16:19:30.5671831Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_BehaviorSubject_1.html'
2026-12-18T16:19:30.5690023Z 2026-12-18T11:19:30: Creating report 962/984 (Assembly: System.Reactive, Class: System.Reactive.Subjects.ConnectableObservable`2)
2026-12-18T16:19:30.5690295Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Subjects/ConnectableObservable.cs' does not exist (any more).
2026-12-18T16:19:30.5690786Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ConnectableObservable_2.html'
2026-12-18T16:19:30.5704024Z 2026-12-18T11:19:30: Creating report 963/984 (Assembly: System.Reactive, Class: System.Reactive.Subjects.FastImmediateObserver`1)
2026-12-18T16:19:30.5704348Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Subjects/ReplaySubject.cs' does not exist (any more).
2026-12-18T16:19:30.5707137Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_FastImmediateObserver_1.html'
2026-12-18T16:19:30.5721689Z 2026-12-18T11:19:30: Creating report 964/984 (Assembly: System.Reactive, Class: System.Reactive.Subjects.ReplaySubject`1)
2026-12-18T16:19:30.5722384Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Subjects/ReplaySubject.cs' does not exist (any more).
2026-12-18T16:19:30.5723105Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_ReplaySubject_1.html'
2026-12-18T16:19:30.5744366Z 2026-12-18T11:19:30: Creating report 965/984 (Assembly: System.Reactive, Class: System.Reactive.Subjects.Subject)
2026-12-18T16:19:30.5744704Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Subjects/Subject.Extensions.cs' does not exist (any more).
2026-12-18T16:19:30.5744927Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Subject.html'
2026-12-18T16:19:30.5753269Z 2026-12-18T11:19:30: Creating report 966/984 (Assembly: System.Reactive, Class: System.Reactive.Subjects.Subject`1)
2026-12-18T16:19:30.5753660Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Subjects/Subject.cs' does not exist (any more).
2026-12-18T16:19:30.5755792Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Subject_1.html'
2026-12-18T16:19:30.5770606Z 2026-12-18T11:19:30: Creating report 967/984 (Assembly: System.Reactive, Class: System.Reactive.SynchronizedObserver`1)
2026-12-18T16:19:30.5771032Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/SynchronizedObserver.cs' does not exist (any more).
2026-12-18T16:19:30.5771396Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_SynchronizedObserver_1.html'
2026-12-18T16:19:30.5786069Z 2026-12-18T11:19:30: Creating report 968/984 (Assembly: System.Reactive, Class: System.Reactive.TailRecursiveSink`1)
2026-12-18T16:19:30.5786394Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/TailRecursiveSink.cs' does not exist (any more).
2026-12-18T16:19:30.5786931Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_TailRecursiveSink_1.html'
2026-12-18T16:19:30.5800505Z 2026-12-18T11:19:30: Creating report 969/984 (Assembly: System.Reactive, Class: System.Reactive.Threading.Tasks.TaskObservableExtensions)
2026-12-18T16:19:30.5801093Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Threading/Tasks/TaskObservableExtensions.cs' does not exist (any more).
2026-12-18T16:19:30.5834392Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_TaskObservableExtensions.html'
2026-12-18T16:19:30.5844653Z 2026-12-18T11:19:30: Creating report 970/984 (Assembly: System.Reactive, Class: System.Reactive.TimeInterval`1)
2026-12-18T16:19:30.5845534Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/TimeInterval.cs' does not exist (any more).
2026-12-18T16:19:30.5846145Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_TimeInterval_1.2.html'
2026-12-18T16:19:30.5846503Z 2026-12-18T11:19:30: Creating report 971/984 (Assembly: System.Reactive, Class: System.Reactive.TimerStubs)
2026-12-18T16:19:30.5846812Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/Stubs.cs' does not exist (any more).
2026-12-18T16:19:30.5847086Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_TimerStubs.html'
2026-12-18T16:19:30.5847378Z 2026-12-18T11:19:30: Creating report 972/984 (Assembly: System.Reactive, Class: System.Reactive.Timestamped)
2026-12-18T16:19:30.5847675Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Timestamped.cs' does not exist (any more).
2026-12-18T16:19:30.5847950Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Timestamped.html'
2026-12-18T16:19:30.5858919Z 2026-12-18T11:19:30: Creating report 973/984 (Assembly: System.Reactive, Class: System.Reactive.Timestamped`1)
2026-12-18T16:19:30.5859184Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Timestamped.cs' does not exist (any more).
2026-12-18T16:19:30.5859658Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Timestamped_1.html'
2026-12-18T16:19:30.5872296Z 2026-12-18T11:19:30: Creating report 974/984 (Assembly: System.Reactive, Class: System.Reactive.Unit)
2026-12-18T16:19:30.5872857Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Unit.cs' does not exist (any more).
2026-12-18T16:19:30.5873121Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_Unit.html'
2026-12-18T16:19:30.5886570Z 2026-12-18T11:19:30: Creating report 975/984 (Assembly: System.Reactive, Class: System.Runtime.CompilerServices.TaskObservableMethodBuilder`1)
2026-12-18T16:19:30.5886896Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Runtime/CompilerServices/TaskObservableMethodBuilder.cs' does not exist (any more).
2026-12-18T16:19:30.5888140Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_TaskObservableMethodBuilder_1.html'
2026-12-18T16:19:30.5900819Z 2026-12-18T11:19:30: Creating report 976/984 (Assembly: System.Reactive, Class: System.Threading.Tasks.TaskExtensions)
2026-12-18T16:19:30.5901159Z 2026-12-18T11:19:30: File 'Rx.NET/Source/src/System.Reactive/Internal/TaskExtensions.cs' does not exist (any more).
2026-12-18T16:19:30.5902396Z 2026-12-18T11:19:30: Writing report file 'System.Reactive_TaskExtensions.html'
2026-12-18T16:19:30.5915298Z 2026-12-18T11:19:30: Creating report 977/984 (Assembly: testhost, Class: Microsoft.VisualStudio.TestPlatform.Execution.DebuggerBreakpoint)
2026-12-18T16:19:30.5915955Z 2026-12-18T11:19:30: File 'src/Microsoft.TestPlatform.Execution.Shared/DebuggerBreakpoint.cs' does not exist (any more).
2026-12-18T16:19:30.5916293Z 2026-12-18T11:19:30: Writing report file 'testhost_DebuggerBreakpoint.html'
2026-12-18T16:19:30.5936650Z 2026-12-18T11:19:30: Creating report 978/984 (Assembly: testhost, Class: Microsoft.VisualStudio.TestPlatform.Execution.ProcDumpExecutableHelper)
2026-12-18T16:19:30.5936975Z 2026-12-18T11:19:30: File 'src/Microsoft.TestPlatform.Execution.Shared/ProcDumpExecutableHelper.cs' does not exist (any more).
2026-12-18T16:19:30.5937216Z 2026-12-18T11:19:30: Writing report file 'testhost_ProcDumpExecutableHelper.html'
2026-12-18T16:19:30.5946558Z 2026-12-18T11:19:30: Creating report 979/984 (Assembly: testhost, Class: Microsoft.VisualStudio.TestPlatform.Execution.UiLanguageOverride)
2026-12-18T16:19:30.5947042Z 2026-12-18T11:19:30: File 'src/Microsoft.TestPlatform.Execution.Shared/UILanguageOverride.cs' does not exist (any more).
2026-12-18T16:19:30.5947659Z 2026-12-18T11:19:30: Writing report file 'testhost_UiLanguageOverride.html'
2026-12-18T16:19:30.5956473Z 2026-12-18T11:19:30: Creating report 980/984 (Assembly: testhost, Class: Microsoft.VisualStudio.TestPlatform.TestExecutor.UnitTestClient)
2026-12-18T16:19:30.5956979Z 2026-12-18T11:19:30: File 'src/testhost.x86/UnitTestClient.cs' does not exist (any more).
2026-12-18T16:19:30.5957316Z 2026-12-18T11:19:30: Writing report file 'testhost_UnitTestClient.html'
2026-12-18T16:19:30.5996658Z 2026-12-18T11:19:30: Creating report 981/984 (Assembly: testhost, Class: Microsoft.VisualStudio.TestPlatform.TestHost.DebugAssertException)
2026-12-18T16:19:30.5996999Z 2026-12-18T11:19:30: File 'src/testhost.x86/DebugAssertException.cs' does not exist (any more).
2026-12-18T16:19:30.5997220Z 2026-12-18T11:19:30: Writing report file 'testhost_DebugAssertException.html'
2026-12-18T16:19:30.6011991Z 2026-12-18T11:19:30: Creating report 982/984 (Assembly: testhost, Class: Microsoft.VisualStudio.TestPlatform.TestHost.DefaultEngineInvoker)
2026-12-18T16:19:30.6013009Z 2026-12-18T11:19:30: File 'src/testhost.x86/DefaultEngineInvoker.cs' does not exist (any more).
2026-12-18T16:19:30.6018500Z 2026-12-18T11:19:30: Writing report file 'testhost_DefaultEngineInvoker.html'
2026-12-18T16:19:30.6035120Z 2026-12-18T11:19:30: Creating report 983/984 (Assembly: testhost, Class: Microsoft.VisualStudio.TestPlatform.TestHost.Program)
2026-12-18T16:19:30.6035550Z 2026-12-18T11:19:30: File 'src/testhost.x86/Program.cs' does not exist (any more).
2026-12-18T16:19:30.6036011Z 2026-12-18T11:19:30: Writing report file 'testhost_Program.html'
2026-12-18T16:19:30.6050444Z 2026-12-18T11:19:30: Creating report 984/984 (Assembly: testhost, Class: Microsoft.VisualStudio.TestPlatform.TestHost.TestHostTraceListener)
2026-12-18T16:19:30.6050773Z 2026-12-18T11:19:30: File 'src/testhost.x86/TestHostTraceListener.cs' does not exist (any more).
2026-12-18T16:19:30.6051005Z 2026-12-18T11:19:30: Writing report file 'testhost_TestHostTraceListener.html'
2026-12-18T16:19:30.6069666Z 2026-12-18T11:19:30: Creating summary
2026-12-18T16:19:30.6115070Z 2026-12-18T11:19:30: Writing report file 'C:\AG\dev\d_1\_work\_temp\c950a04f-5c78-4143-ad4f-9dffbf942599\index.html'
2026-12-18T16:19:30.7913880Z ##_vso[task.debug]Parser.GenerateHTMLReport: Creating summary file directory: C:\AG\dev\d_1\_work\_temp\c950a04f-5c78-4143-ad4f-9dffbf942599\Summary_4a5a1228
2026-12-18T16:19:30.7921196Z ##_vso[task.debug]Parser.GenerateHTMLReport: Copying summary file C:\AG\dev\d_1\_work\11\a\coverage\coverage.cobertura.xml
2026-12-18T16:19:30.8023538Z ##_vso[task.debug]PERF : Parser.ReportGeneration : took 10710,4423 ms.
2026-12-18T16:19:30.8046570Z ##_vso[task.debug]ReportGeneratorTool.GetFileCoverageInfos: Generating file coverage info from coverage files.
2026-12-18T16:19:34.0109229Z ##_vso[task.debug]ReportGeneratorTool.CreateHTMLReportFromParserResult: Creating HTML report.
2026-12-18T16:19:34.0114508Z ##_vso[task.debug]ReportGeneratorTool.ParseCoverageFiles: Parsing coverage files.
2026-12-18T16:19:34.0117779Z 2026-12-18T11:19:34: Loading report 'C:\AG\dev\d_1\_work\11\a\coverage\coverage.cobertura.xml' 1/1 in memory
2026-12-18T16:19:34.4791521Z 2026-12-18T11:19:34: Preprocessing report
2026-12-18T16:19:42.9125599Z 2026-12-18T11:19:42: Initiating parser for Cobertura
2026-12-18T16:19:42.9297121Z 2026-12-18T11:19:42: Current Assembly: DurableTask.Core
2026-12-18T16:19:42.9441671Z 2026-12-18T11:19:42: Current Assembly: Microsoft.Azure.Functions.Worker.Core
2026-12-18T16:19:42.9455841Z 2026-12-18T11:19:42: Current Assembly: Microsoft.Azure.Functions.Worker
2026-12-18T16:19:42.9461370Z 2026-12-18T11:19:42: Current Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions
2026-12-18T16:19:42.9463761Z 2026-12-18T11:19:42: Current Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask
2026-12-18T16:19:42.9475833Z 2026-12-18T11:19:42: Current Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore
2026-12-18T16:19:42.9480525Z 2026-12-18T11:19:42: Current Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http
2026-12-18T16:19:42.9483140Z 2026-12-18T11:19:42: Current Assembly: Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues
2026-12-18T16:19:42.9487765Z 2026-12-18T11:19:42: Current Assembly: Microsoft.Azure.Functions.Worker.Grpc
2026-12-18T16:19:42.9923137Z 2026-12-18T11:19:42: Current Assembly: Microsoft.Azure.Functions.Worker.OpenTelemetry
2026-12-18T16:19:42.9923654Z 2026-12-18T11:19:42: Current Assembly: Moq
2026-12-18T16:19:42.9966404Z 2026-12-18T11:19:42: Current Assembly: System.Reactive.Core
2026-12-18T16:19:42.9966781Z 2026-12-18T11:19:42: Current Assembly: System.Reactive
2026-12-18T16:19:43.0357447Z 2026-12-18T11:19:43: Current Assembly: System.Reactive.Interfaces
2026-12-18T16:19:43.0357706Z 2026-12-18T11:19:43: Current Assembly: System.Reactive.Linq
2026-12-18T16:19:43.0357902Z 2026-12-18T11:19:43: Current Assembly: System.Reactive.PlatformServices
2026-12-18T16:19:43.0358099Z 2026-12-18T11:19:43: Current Assembly: System.Reactive.Providers
2026-12-18T16:19:43.0358365Z 2026-12-18T11:19:43: Current Assembly: testhost
2026-12-18T16:19:43.0369926Z 2026-12-18T11:19:43: Finished parsing 'C:\AG\dev\d_1\_work\11\a\coverage\coverage.cobertura.xml' 1/1
2026-12-18T16:19:43.0371436Z 2026-12-18T11:19:43: Parsing of 1 files completed
2026-12-18T16:19:43.0372027Z 2026-12-18T11:19:43: Starting merging result 1
2026-12-18T16:19:43.0372985Z 2026-12-18T11:19:43: Finished merging result 1
2026-12-18T16:19:43.0933955Z 2026-12-18T11:19:43: Initializing report builders for report types: HtmlInline_AzurePipelines
2026-12-18T16:19:43.0940625Z 2026-12-18T11:19:43: Analyzing 984 classes
2026-12-18T16:19:43.0940907Z 2026-12-18T11:19:43: Creating report 1/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.ActivityExecutionResult)
2026-12-18T16:19:43.0946400Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/ActivityExecutionResult.cs' does not exist (any more).
2026-12-18T16:19:43.0946956Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_ActivityExecutionResult.html'
2026-12-18T16:19:43.0973252Z 2026-12-18T11:19:43: Creating report 2/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.AsyncTaskActivity`2)
2026-12-18T16:19:43.0973620Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/TaskActivity.cs' does not exist (any more).
2026-12-18T16:19:43.0973837Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_AsyncTaskActivity_2.html'
2026-12-18T16:19:43.0994628Z 2026-12-18T11:19:43: Creating report 3/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Command.CreateSubOrchestrationAction)
2026-12-18T16:19:43.0998070Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Command/CreateSubOrchestrationAction.cs' does not exist (any more).
2026-12-18T16:19:43.0998371Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_CreateSubOrchestrationAction.html'
2026-12-18T16:19:43.1014243Z 2026-12-18T11:19:43: Creating report 4/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Command.CreateTimerOrchestratorAction)
2026-12-18T16:19:43.1014686Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Command/CreateTimerOrchestratorAction.cs' does not exist (any more).
2026-12-18T16:19:43.1015015Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_CreateTimerOrchestratorAction.html'
2026-12-18T16:19:43.1029671Z 2026-12-18T11:19:43: Creating report 5/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Command.OrchestrationActionConverter)
2026-12-18T16:19:43.1030083Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Command/OrchestratorActionConverter.cs' does not exist (any more).
2026-12-18T16:19:43.1030405Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestrationActionConverter.html'
2026-12-18T16:19:43.1047224Z 2026-12-18T11:19:43: Creating report 6/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Command.OrchestrationCompleteOrchestratorAction)
2026-12-18T16:19:43.1047623Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Command/OrchestrationCompleteOrchestratorAction.cs' does not exist (any more).
2026-12-18T16:19:43.1047935Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestrationCompleteOrchestratorAction.html'
2026-12-18T16:19:43.1066892Z 2026-12-18T11:19:43: Creating report 7/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Command.OrchestratorAction)
2026-12-18T16:19:43.1067810Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Command/OrchestratorAction.cs' does not exist (any more).
2026-12-18T16:19:43.1068311Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestratorAction.html'
2026-12-18T16:19:43.1080502Z 2026-12-18T11:19:43: Creating report 8/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Command.RewindOrchestrationAction)
2026-12-18T16:19:43.1080922Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Command/RewindOrchestrationAction.cs' does not exist (any more).
2026-12-18T16:19:43.1081225Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_RewindOrchestrationAction.html'
2026-12-18T16:19:43.1101424Z 2026-12-18T11:19:43: Creating report 9/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Command.ScheduleTaskOrchestratorAction)
2026-12-18T16:19:43.1101752Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Command/ScheduleTaskOrchestratorAction.cs' does not exist (any more).
2026-12-18T16:19:43.1102297Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_ScheduleTaskOrchestratorAction.html'
2026-12-18T16:19:43.1108507Z 2026-12-18T11:19:43: Creating report 10/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Command.SendEventOrchestratorAction)
2026-12-18T16:19:43.1109007Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Command/SendEventOrchestratorAction.cs' does not exist (any more).
2026-12-18T16:19:43.1109258Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_SendEventOrchestratorAction.html'
2026-12-18T16:19:43.1122604Z 2026-12-18T11:19:43: Creating report 11/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Common.DateTimeUtils)
2026-12-18T16:19:43.1122958Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Common/DateTimeUtils.cs' does not exist (any more).
2026-12-18T16:19:43.1123180Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_DateTimeUtils.html'
2026-12-18T16:19:43.1134540Z 2026-12-18T11:19:43: Creating report 12/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Common.Entities)
2026-12-18T16:19:43.1134785Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Common/Entities.cs' does not exist (any more).
2026-12-18T16:19:43.1134980Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_Entities.html'
2026-12-18T16:19:43.1147950Z 2026-12-18T11:19:43: Creating report 13/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Common.Fnv1aHashHelper)
2026-12-18T16:19:43.1148255Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Common/Fnv1aHashHelper.cs' does not exist (any more).
2026-12-18T16:19:43.1148474Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_Fnv1aHashHelper.html'
2026-12-18T16:19:43.1158133Z 2026-12-18T11:19:43: Creating report 14/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Common.Utils)
2026-12-18T16:19:43.1160100Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Common/Utils.cs' does not exist (any more).
2026-12-18T16:19:43.1161722Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_Utils.html'
2026-12-18T16:19:43.1189071Z 2026-12-18T11:19:43: Creating report 15/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.ContinueAsNewOptions)
2026-12-18T16:19:43.1189651Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/ContinueAsNewOptions.cs' does not exist (any more).
2026-12-18T16:19:43.1190137Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_ContinueAsNewOptions.html'
2026-12-18T16:19:43.1190649Z 2026-12-18T11:19:43: Creating report 16/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.CorrelatedExceptionDetails)
2026-12-18T16:19:43.1191015Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/CorrelatedExceptionDetails.cs' does not exist (any more).
2026-12-18T16:19:43.1191353Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_CorrelatedExceptionDetails.html'
2026-12-18T16:19:43.1197171Z 2026-12-18T11:19:43: Creating report 17/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.CorrelationTraceClient)
2026-12-18T16:19:43.1197506Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/CorrelationTraceClient.cs' does not exist (any more).
2026-12-18T16:19:43.1197727Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_CorrelationTraceClient.html'
2026-12-18T16:19:43.1208515Z 2026-12-18T11:19:43: Creating report 18/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.CorrelationTraceContext)
2026-12-18T16:19:43.1208854Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/CorrelationTraceContext.cs' does not exist (any more).
2026-12-18T16:19:43.1209124Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_CorrelationTraceContext.html'
2026-12-18T16:19:43.1218684Z 2026-12-18T11:19:43: Creating report 19/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.DefaultObjectCreator`1)
2026-12-18T16:19:43.1219082Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/DefaultObjectCreator.cs' does not exist (any more).
2026-12-18T16:19:43.1220348Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_DefaultObjectCreator_1.html'
2026-12-18T16:19:43.1230790Z 2026-12-18T11:19:43: Creating report 20/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.DurableTraceContextWrapperExtensions)
2026-12-18T16:19:43.1231655Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/ISupportsDurableTraceContext.cs' does not exist (any more).
2026-12-18T16:19:43.1232797Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_DurableTraceContextWrapperExtensions.html'
2026-12-18T16:19:43.1245687Z 2026-12-18T11:19:43: Creating report 21/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.ClientEntityHelpers)
2026-12-18T16:19:43.1246658Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Entities/ClientEntityHelpers.cs' does not exist (any more).
2026-12-18T16:19:43.1247228Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_ClientEntityHelpers.html'
2026-12-18T16:19:43.1256681Z 2026-12-18T11:19:43: Creating report 22/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.EntityBackendProperties)
2026-12-18T16:19:43.1257192Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Entities/EntityBackendProperties.cs' does not exist (any more).
2026-12-18T16:19:43.1257542Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_EntityBackendProperties.html'
2026-12-18T16:19:43.1266515Z 2026-12-18T11:19:43: Creating report 23/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.EntityBackendQueries)
2026-12-18T16:19:43.1267435Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Entities/EntityBackendQueries.cs' does not exist (any more).
2026-12-18T16:19:43.1268336Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_EntityBackendQueries.html'
2026-12-18T16:19:43.1283507Z 2026-12-18T11:19:43: Creating report 24/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.EntityId)
2026-12-18T16:19:43.1283774Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Entities/EntityId.cs' does not exist (any more).
2026-12-18T16:19:43.1284411Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_EntityId.html'
2026-12-18T16:19:43.1310544Z 2026-12-18T11:19:43: Creating report 25/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.EntityMessageEvent)
2026-12-18T16:19:43.1312987Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Entities/EntityMessageEvent.cs' does not exist (any more).
2026-12-18T16:19:43.1332464Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_EntityMessageEvent.html'
2026-12-18T16:19:43.1332711Z 2026-12-18T11:19:43: Creating report 26/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.EntityStatus)
2026-12-18T16:19:43.1332972Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Entities/StateFormat/EntityStatus.cs' does not exist (any more).
2026-12-18T16:19:43.1333189Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_EntityStatus.html'
2026-12-18T16:19:43.1356132Z 2026-12-18T11:19:43: Creating report 27/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.EventFormat.EntityMessage)
2026-12-18T16:19:43.1356402Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Entities/EventFormat/EntityMessage.cs' does not exist (any more).
2026-12-18T16:19:43.1360113Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_EntityMessage.html'
2026-12-18T16:19:43.1376820Z 2026-12-18T11:19:43: Creating report 28/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.EventFormat.EntityMessageEventNames)
2026-12-18T16:19:43.1377340Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Entities/EventFormat/EntityMessageEventNames.cs' does not exist (any more).
2026-12-18T16:19:43.1377857Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_EntityMessageEventNames.html'
2026-12-18T16:19:43.1391382Z 2026-12-18T11:19:43: Creating report 29/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.EventFormat.ReleaseMessage)
2026-12-18T16:19:43.1391913Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Entities/EventFormat/ReleaseMessage.cs' does not exist (any more).
2026-12-18T16:19:43.1393295Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_ReleaseMessage.html'
2026-12-18T16:19:43.1410149Z 2026-12-18T11:19:43: Creating report 30/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.EventFormat.RequestMessage)
2026-12-18T16:19:43.1410555Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Entities/EventFormat/RequestMessage.cs' does not exist (any more).
2026-12-18T16:19:43.1411359Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_RequestMessage.html'
2026-12-18T16:19:43.1428597Z 2026-12-18T11:19:43: Creating report 31/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.EventFormat.ResponseMessage)
2026-12-18T16:19:43.1429140Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Entities/EventFormat/ResponseMessage.cs' does not exist (any more).
2026-12-18T16:19:43.1429528Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_ResponseMessage.html'
2026-12-18T16:19:43.1443250Z 2026-12-18T11:19:43: Creating report 32/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.MessageSorter)
2026-12-18T16:19:43.1444593Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Entities/StateFormat/MessageSorter.cs' does not exist (any more).
2026-12-18T16:19:43.1445251Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_MessageSorter.html'
2026-12-18T16:19:43.1457769Z 2026-12-18T11:19:43: Creating report 33/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.OperationFormat.EntityBatchRequest)
2026-12-18T16:19:43.1461294Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Entities/OperationFormat/EntityBatchRequest.cs' does not exist (any more).
2026-12-18T16:19:43.1461876Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_EntityBatchRequest.html'
2026-12-18T16:19:43.1467166Z 2026-12-18T11:19:43: Creating report 34/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.OperationFormat.EntityBatchResult)
2026-12-18T16:19:43.1467950Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Entities/OperationFormat/EntityBatchResult.cs' does not exist (any more).
2026-12-18T16:19:43.1468511Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_EntityBatchResult.html'
2026-12-18T16:19:43.1482272Z 2026-12-18T11:19:43: Creating report 35/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.OperationFormat.OperationActionConverter)
2026-12-18T16:19:43.1487281Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Entities/OperationFormat/OperationActionConverter.cs' does not exist (any more).
2026-12-18T16:19:43.1488478Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OperationActionConverter.html'
2026-12-18T16:19:43.1490515Z 2026-12-18T11:19:43: Creating report 36/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.OperationFormat.OperationRequest)
2026-12-18T16:19:43.1491435Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Entities/OperationFormat/OperationRequest.cs' does not exist (any more).
2026-12-18T16:19:43.1492212Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OperationRequest.html'
2026-12-18T16:19:43.1506302Z 2026-12-18T11:19:43: Creating report 37/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.OperationFormat.OperationResult)
2026-12-18T16:19:43.1508546Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Entities/OperationFormat/OperationResult.cs' does not exist (any more).
2026-12-18T16:19:43.1509582Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OperationResult.html'
2026-12-18T16:19:43.1516738Z 2026-12-18T11:19:43: Creating report 38/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.OperationFormat.SendSignalOperationAction)
2026-12-18T16:19:43.1517921Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Entities/OperationFormat/SendSignalOperationAction.cs' does not exist (any more).
2026-12-18T16:19:43.1518629Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_SendSignalOperationAction.html'
2026-12-18T16:19:43.1531998Z 2026-12-18T11:19:43: Creating report 39/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.OperationFormat.StartNewOrchestrationOperationAction)
2026-12-18T16:19:43.1534557Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Entities/OperationFormat/StartNewOrchestrationOperationAction.cs' does not exist (any more).
2026-12-18T16:19:43.1536523Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_StartNewOrchestrationOperationAction.html'
2026-12-18T16:19:43.1538042Z 2026-12-18T11:19:43: Creating report 40/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.OrchestrationEntityContext)
2026-12-18T16:19:43.1539661Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Entities/OrchestrationEntityContext.cs' does not exist (any more).
2026-12-18T16:19:43.1540624Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestrationEntityContext.html'
2026-12-18T16:19:43.1548316Z 2026-12-18T11:19:43: Creating report 41/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.SchedulerState)
2026-12-18T16:19:43.1550031Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Entities/StateFormat/SchedulerState.cs' does not exist (any more).
2026-12-18T16:19:43.1550884Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_SchedulerState.html'
2026-12-18T16:19:43.1561725Z 2026-12-18T11:19:43: Creating report 42/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.Serializer)
2026-12-18T16:19:43.1562727Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Entities/Serializer.cs' does not exist (any more).
2026-12-18T16:19:43.1563383Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_Serializer.html'
2026-12-18T16:19:43.1567748Z 2026-12-18T11:19:43: Creating report 43/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Entities.TaskOrchestrationEntityParameters)
2026-12-18T16:19:43.1569843Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Entities/TaskOrchestrationEntityParameters.cs' does not exist (any more).
2026-12-18T16:19:43.1570606Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TaskOrchestrationEntityParameters.html'
2026-12-18T16:19:43.1576382Z 2026-12-18T11:19:43: Creating report 44/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.ExceptionPropertiesProviderExtensions)
2026-12-18T16:19:43.1576972Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/ExceptionPropertiesProviderExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.1577541Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_ExceptionPropertiesProviderExtensions.html'
2026-12-18T16:19:43.1602009Z 2026-12-18T11:19:43: Creating report 45/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Exceptions.EntitySchedulerException)
2026-12-18T16:19:43.1603938Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Exceptions/EntitySchedulerException.cs' does not exist (any more).
2026-12-18T16:19:43.1604219Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_EntitySchedulerException.html'
2026-12-18T16:19:43.1626355Z 2026-12-18T11:19:43: Creating report 46/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Exceptions.NonDeterministicOrchestrationException)
2026-12-18T16:19:43.1626667Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Exceptions/NonDeterministicOrchestrationException.cs' does not exist (any more).
2026-12-18T16:19:43.1626908Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_NonDeterministicOrchestrationException.html'
2026-12-18T16:19:43.1627287Z 2026-12-18T11:19:43: Creating report 47/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Exceptions.OrchestrationAlreadyExistsException)
2026-12-18T16:19:43.1627545Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Exceptions/OrchestrationAlreadyExistsException.cs' does not exist (any more).
2026-12-18T16:19:43.1627783Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestrationAlreadyExistsException.html'
2026-12-18T16:19:43.1635955Z 2026-12-18T11:19:43: Creating report 48/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Exceptions.OrchestrationException)
2026-12-18T16:19:43.1636484Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Exceptions/OrchestrationException.cs' does not exist (any more).
2026-12-18T16:19:43.1636741Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestrationException.html'
2026-12-18T16:19:43.1659028Z 2026-12-18T11:19:43: Creating report 49/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Exceptions.OrchestrationFailureException)
2026-12-18T16:19:43.1661391Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Exceptions/OrchestrationFailureException.cs' does not exist (any more).
2026-12-18T16:19:43.1661954Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestrationFailureException.html'
2026-12-18T16:19:43.1677193Z 2026-12-18T11:19:43: Creating report 50/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Exceptions.OrchestrationFrameworkException)
2026-12-18T16:19:43.1677515Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Exceptions/OrchestrationFrameworkException.cs' does not exist (any more).
2026-12-18T16:19:43.1677774Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestrationFrameworkException.html'
2026-12-18T16:19:43.1689638Z 2026-12-18T11:19:43: Creating report 51/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Exceptions.SessionAbortedException)
2026-12-18T16:19:43.1689946Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Exceptions/SessionAbortedException.cs' does not exist (any more).
2026-12-18T16:19:43.1690204Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_SessionAbortedException.html'
2026-12-18T16:19:43.1697632Z 2026-12-18T11:19:43: Creating report 52/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Exceptions.SubOrchestrationFailedException)
2026-12-18T16:19:43.1697899Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Exceptions/SubOrchestrationFailedException.cs' does not exist (any more).
2026-12-18T16:19:43.1698141Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_SubOrchestrationFailedException.html'
2026-12-18T16:19:43.1705273Z 2026-12-18T11:19:43: Creating report 53/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Exceptions.TaskFailedException)
2026-12-18T16:19:43.1705894Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Exceptions/TaskFailedException.cs' does not exist (any more).
2026-12-18T16:19:43.1706127Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TaskFailedException.html'
2026-12-18T16:19:43.1713486Z 2026-12-18T11:19:43: Creating report 54/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Exceptions.TaskFailedExceptionDeserializationException)
2026-12-18T16:19:43.1713784Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Exceptions/TaskFailedExceptionDeserializationException.cs' does not exist (any more).
2026-12-18T16:19:43.1714011Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TaskFailedExceptionDeserializationException.html'
2026-12-18T16:19:43.1724645Z 2026-12-18T11:19:43: Creating report 55/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Exceptions.TaskFailureException)
2026-12-18T16:19:43.1725032Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Exceptions/TaskFailureException.cs' does not exist (any more).
2026-12-18T16:19:43.1725330Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TaskFailureException.html'
2026-12-18T16:19:43.1729227Z 2026-12-18T11:19:43: Creating report 56/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Exceptions.TypeMissingException)
2026-12-18T16:19:43.1729494Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Exceptions/TypeMissingException.cs' does not exist (any more).
2026-12-18T16:19:43.1729986Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TypeMissingException.html'
2026-12-18T16:19:43.1739155Z 2026-12-18T11:19:43: Creating report 57/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.FailureDetails)
2026-12-18T16:19:43.1739398Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/FailureDetails.cs' does not exist (any more).
2026-12-18T16:19:43.1739626Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_FailureDetails.html'
2026-12-18T16:19:43.1748009Z 2026-12-18T11:19:43: Creating report 58/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.FrameworkConstants)
2026-12-18T16:19:43.1748656Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/FrameworkConstants.cs' does not exist (any more).
2026-12-18T16:19:43.1748883Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_FrameworkConstants.html'
2026-12-18T16:19:43.1757451Z 2026-12-18T11:19:43: Creating report 59/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.ContinueAsNewEvent)
2026-12-18T16:19:43.1757729Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/History/ContinueAsNewEvent.cs' does not exist (any more).
2026-12-18T16:19:43.1757942Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_ContinueAsNewEvent.html'
2026-12-18T16:19:43.1768944Z 2026-12-18T11:19:43: Creating report 60/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.EventRaisedEvent)
2026-12-18T16:19:43.1771155Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/History/EventRaisedEvent.cs' does not exist (any more).
2026-12-18T16:19:43.1771613Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_EventRaisedEvent.html'
2026-12-18T16:19:43.1772807Z 2026-12-18T11:19:43: Creating report 61/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.EventSentEvent)
2026-12-18T16:19:43.1773251Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/History/EventSentEvent.cs' does not exist (any more).
2026-12-18T16:19:43.1773668Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_EventSentEvent.html'
2026-12-18T16:19:43.1803450Z 2026-12-18T11:19:43: Creating report 62/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.ExecutionCompletedEvent)
2026-12-18T16:19:43.1803759Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/History/ExecutionCompletedEvent.cs' does not exist (any more).
2026-12-18T16:19:43.1804045Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_ExecutionCompletedEvent.html'
2026-12-18T16:19:43.1804293Z 2026-12-18T11:19:43: Creating report 63/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.ExecutionResumedEvent)
2026-12-18T16:19:43.1804536Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/History/ExecutionResumedEvent.cs' does not exist (any more).
2026-12-18T16:19:43.1804757Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_ExecutionResumedEvent.html'
2026-12-18T16:19:43.1804996Z 2026-12-18T11:19:43: Creating report 64/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.ExecutionRewoundEvent)
2026-12-18T16:19:43.1805231Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/History/ExecutionRewoundEvent.cs' does not exist (any more).
2026-12-18T16:19:43.1805477Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_ExecutionRewoundEvent.html'
2026-12-18T16:19:43.1805739Z 2026-12-18T11:19:43: Creating report 65/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.ExecutionStartedEvent)
2026-12-18T16:19:43.1805980Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/History/ExecutionStartedEvent.cs' does not exist (any more).
2026-12-18T16:19:43.1806201Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_ExecutionStartedEvent.html'
2026-12-18T16:19:43.1813601Z 2026-12-18T11:19:43: Creating report 66/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.ExecutionSuspendedEvent)
2026-12-18T16:19:43.1813903Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/History/ExecutionSuspendedEvent.cs' does not exist (any more).
2026-12-18T16:19:43.1814127Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_ExecutionSuspendedEvent.html'
2026-12-18T16:19:43.1820746Z 2026-12-18T11:19:43: Creating report 67/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.ExecutionTerminatedEvent)
2026-12-18T16:19:43.1820987Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/History/ExecutionTerminatedEvent.cs' does not exist (any more).
2026-12-18T16:19:43.1821193Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_ExecutionTerminatedEvent.html'
2026-12-18T16:19:43.1829457Z 2026-12-18T11:19:43: Creating report 68/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.GenericEvent)
2026-12-18T16:19:43.1829882Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/History/GenericEvent.cs' does not exist (any more).
2026-12-18T16:19:43.1830179Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_GenericEvent.html'
2026-12-18T16:19:43.1838796Z 2026-12-18T11:19:43: Creating report 69/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.HistoryEvent)
2026-12-18T16:19:43.1839184Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/History/HistoryEvent.cs' does not exist (any more).
2026-12-18T16:19:43.1840493Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_HistoryEvent.html'
2026-12-18T16:19:43.1846085Z 2026-12-18T11:19:43: Creating report 70/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.HistoryStateEvent)
2026-12-18T16:19:43.1846803Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/History/HistoryStateEvent.cs' does not exist (any more).
2026-12-18T16:19:43.1847079Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_HistoryStateEvent.html'
2026-12-18T16:19:43.1854122Z 2026-12-18T11:19:43: Creating report 71/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.OrchestratorCompletedEvent)
2026-12-18T16:19:43.1854399Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/History/OrchestratorCompletedEvent.cs' does not exist (any more).
2026-12-18T16:19:43.1854626Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestratorCompletedEvent.html'
2026-12-18T16:19:43.1867728Z 2026-12-18T11:19:43: Creating report 72/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.OrchestratorStartedEvent)
2026-12-18T16:19:43.1868343Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/History/OrchestratorStartedEvent.cs' does not exist (any more).
2026-12-18T16:19:43.1868563Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestratorStartedEvent.html'
2026-12-18T16:19:43.1869899Z 2026-12-18T11:19:43: Creating report 73/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.SubOrchestrationInstanceCompletedEvent)
2026-12-18T16:19:43.1870202Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/History/SubOrchestrationInstanceCompletedEvent.cs' does not exist (any more).
2026-12-18T16:19:43.1871025Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_SubOrchestrationInstanceCompletedEvent.html'
2026-12-18T16:19:43.1878181Z 2026-12-18T11:19:43: Creating report 74/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.SubOrchestrationInstanceCreatedEvent)
2026-12-18T16:19:43.1878443Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/History/SubOrchestrationInstanceCreatedEvent.cs' does not exist (any more).
2026-12-18T16:19:43.1878698Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_SubOrchestrationInstanceCreatedEvent.html'
2026-12-18T16:19:43.1887104Z 2026-12-18T11:19:43: Creating report 75/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.SubOrchestrationInstanceFailedEvent)
2026-12-18T16:19:43.1887672Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/History/SubOrchestrationInstanceFailedEvent.cs' does not exist (any more).
2026-12-18T16:19:43.1888077Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_SubOrchestrationInstanceFailedEvent.html'
2026-12-18T16:19:43.1894115Z 2026-12-18T11:19:43: Creating report 76/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.TaskCompletedEvent)
2026-12-18T16:19:43.1894574Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/History/TaskCompletedEvent.cs' does not exist (any more).
2026-12-18T16:19:43.1894945Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TaskCompletedEvent.html'
2026-12-18T16:19:43.1902822Z 2026-12-18T11:19:43: Creating report 77/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.TaskFailedEvent)
2026-12-18T16:19:43.1903265Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/History/TaskFailedEvent.cs' does not exist (any more).
2026-12-18T16:19:43.1903785Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TaskFailedEvent.html'
2026-12-18T16:19:43.1914474Z 2026-12-18T11:19:43: Creating report 78/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.TaskScheduledEvent)
2026-12-18T16:19:43.1914994Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/History/TaskScheduledEvent.cs' does not exist (any more).
2026-12-18T16:19:43.1916164Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TaskScheduledEvent.html'
2026-12-18T16:19:43.1922742Z 2026-12-18T11:19:43: Creating report 79/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.TimerCreatedEvent)
2026-12-18T16:19:43.1923372Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/History/TimerCreatedEvent.cs' does not exist (any more).
2026-12-18T16:19:43.1923938Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TimerCreatedEvent.html'
2026-12-18T16:19:43.1932208Z 2026-12-18T11:19:43: Creating report 80/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.History.TimerFiredEvent)
2026-12-18T16:19:43.1932688Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/History/TimerFiredEvent.cs' does not exist (any more).
2026-12-18T16:19:43.1939445Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TimerFiredEvent.html'
2026-12-18T16:19:43.1939798Z 2026-12-18T11:19:43: Creating report 81/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.HttpCorrelationProtocolTraceContext)
2026-12-18T16:19:43.1941190Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/HttpCorrelationProtocolTraceContext.cs' does not exist (any more).
2026-12-18T16:19:43.1941495Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_HttpCorrelationProtocolTraceContext.html'
2026-12-18T16:19:43.1948601Z 2026-12-18T11:19:43: Creating report 82/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Logging.LogEvents)
2026-12-18T16:19:43.1948918Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Logging/LogEvents.cs' does not exist (any more).
2026-12-18T16:19:43.1949142Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_LogEvents.html'
2026-12-18T16:19:43.2006736Z 2026-12-18T11:19:43: Creating report 83/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Logging.LoggingExtensions)
2026-12-18T16:19:43.2007338Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Logging/LoggingExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.2007851Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_LoggingExtensions.html'
2026-12-18T16:19:43.2017085Z 2026-12-18T11:19:43: Creating report 84/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Logging.LogHelper)
2026-12-18T16:19:43.2017470Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Logging/LogHelper.cs' does not exist (any more).
2026-12-18T16:19:43.2017749Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_LogHelper.html'
2026-12-18T16:19:43.2031692Z 2026-12-18T11:19:43: Creating report 85/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Logging.StructuredEventSource)
2026-12-18T16:19:43.2032073Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Logging/StructuredEventSource.cs' does not exist (any more).
2026-12-18T16:19:43.2032301Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_StructuredEventSource.html'
2026-12-18T16:19:43.2047706Z 2026-12-18T11:19:43: Creating report 86/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Logging.StructuredLogEvent)
2026-12-18T16:19:43.2048087Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Logging/StructuredLogEvent.cs' does not exist (any more).
2026-12-18T16:19:43.2048430Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_StructuredLogEvent.html'
2026-12-18T16:19:43.2068204Z 2026-12-18T11:19:43: Creating report 87/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Logging.StructuredLogFieldAttribute)
2026-12-18T16:19:43.2068602Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Logging/StructuredLogFieldAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.2069235Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_StructuredLogFieldAttribute.html'
2026-12-18T16:19:43.2071126Z 2026-12-18T11:19:43: Creating report 88/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Middleware.DispatchMiddlewareContext)
2026-12-18T16:19:43.2071673Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Middleware/DispatchMiddlewareContext.cs' does not exist (any more).
2026-12-18T16:19:43.2072241Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_DispatchMiddlewareContext.html'
2026-12-18T16:19:43.2076227Z 2026-12-18T11:19:43: Creating report 89/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Middleware.DispatchMiddlewarePipeline)
2026-12-18T16:19:43.2076621Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Middleware/DispatchMiddlewarePipeline.cs' does not exist (any more).
2026-12-18T16:19:43.2076932Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_DispatchMiddlewarePipeline.html'
2026-12-18T16:19:43.2084216Z 2026-12-18T11:19:43: Creating report 90/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.NameValueObjectCreator`1)
2026-12-18T16:19:43.2084539Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/NameValueObjectCreator.cs' does not exist (any more).
2026-12-18T16:19:43.2084762Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_NameValueObjectCreator_1.html'
2026-12-18T16:19:43.2092559Z 2026-12-18T11:19:43: Creating report 91/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.NameVersionHelper)
2026-12-18T16:19:43.2092820Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/NameVersionHelper.cs' does not exist (any more).
2026-12-18T16:19:43.2093075Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_NameVersionHelper.html'
2026-12-18T16:19:43.2100868Z 2026-12-18T11:19:43: Creating report 92/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.NameVersionObjectManager`1)
2026-12-18T16:19:43.2101153Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/NameVersionObjectManager.cs' does not exist (any more).
2026-12-18T16:19:43.2101372Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_NameVersionObjectManager_1.html'
2026-12-18T16:19:43.2110702Z 2026-12-18T11:19:43: Creating report 93/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.NullObjectTraceContext)
2026-12-18T16:19:43.2110961Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/NullObjectTraceContext.cs' does not exist (any more).
2026-12-18T16:19:43.2111180Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_NullObjectTraceContext.html'
2026-12-18T16:19:43.2119038Z 2026-12-18T11:19:43: Creating report 94/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.ObjectCreator`1)
2026-12-18T16:19:43.2119305Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/ObjectCreator.cs' does not exist (any more).
2026-12-18T16:19:43.2119510Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_ObjectCreator_1.html'
2026-12-18T16:19:43.2128531Z 2026-12-18T11:19:43: Creating report 95/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationContext)
2026-12-18T16:19:43.2128800Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/OrchestrationContext.cs' does not exist (any more).
2026-12-18T16:19:43.2145799Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestrationContext.html'
2026-12-18T16:19:43.2151448Z 2026-12-18T11:19:43: Creating report 96/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationExecutionContext)
2026-12-18T16:19:43.2151806Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/OrchestrationExecutionContext.cs' does not exist (any more).
2026-12-18T16:19:43.2152036Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestrationExecutionContext.html'
2026-12-18T16:19:43.2172059Z 2026-12-18T11:19:43: Creating report 97/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationExecutionCursor)
2026-12-18T16:19:43.2172376Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/OrchestrationExecutionCursor.cs' does not exist (any more).
2026-12-18T16:19:43.2172608Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestrationExecutionCursor.html'
2026-12-18T16:19:43.2191720Z 2026-12-18T11:19:43: Creating report 98/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationInstance)
2026-12-18T16:19:43.2192132Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/OrchestrationInstance.cs' does not exist (any more).
2026-12-18T16:19:43.2192774Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestrationInstance.html'
2026-12-18T16:19:43.2208843Z 2026-12-18T11:19:43: Creating report 99/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationRuntimeState)
2026-12-18T16:19:43.2209152Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/OrchestrationRuntimeState.cs' does not exist (any more).
2026-12-18T16:19:43.2209905Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestrationRuntimeState.html'
2026-12-18T16:19:43.2231661Z 2026-12-18T11:19:43: Creating report 100/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationRuntimeStateDump)
2026-12-18T16:19:43.2232020Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/OrchestrationRuntimeStateDump.cs' does not exist (any more).
2026-12-18T16:19:43.2232257Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestrationRuntimeStateDump.html'
2026-12-18T16:19:43.2250226Z 2026-12-18T11:19:43: Creating report 101/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationSessionState)
2026-12-18T16:19:43.2250604Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/OrchestrationSessionState.cs' does not exist (any more).
2026-12-18T16:19:43.2250956Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestrationSessionState.html'
2026-12-18T16:19:43.2262746Z 2026-12-18T11:19:43: Creating report 102/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationState)
2026-12-18T16:19:43.2263137Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/OrchestrationState.cs' does not exist (any more).
2026-12-18T16:19:43.2263429Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestrationState.html'
2026-12-18T16:19:43.2273098Z 2026-12-18T11:19:43: Creating report 103/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationStateInstanceFilter)
2026-12-18T16:19:43.2273411Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/OrchestrationStateInstanceFilter.cs' does not exist (any more).
2026-12-18T16:19:43.2273652Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestrationStateInstanceFilter.html'
2026-12-18T16:19:43.2283267Z 2026-12-18T11:19:43: Creating report 104/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationStateNameVersionFilter)
2026-12-18T16:19:43.2283548Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/OrchestrationStateNameVersionFilter.cs' does not exist (any more).
2026-12-18T16:19:43.2283782Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestrationStateNameVersionFilter.html'
2026-12-18T16:19:43.2295283Z 2026-12-18T11:19:43: Creating report 105/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationStateQuery)
2026-12-18T16:19:43.2295934Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/OrchestrationStateQuery.cs' does not exist (any more).
2026-12-18T16:19:43.2296465Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestrationStateQuery.html'
2026-12-18T16:19:43.2311330Z 2026-12-18T11:19:43: Creating report 106/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationStateStatusFilter)
2026-12-18T16:19:43.2311605Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/OrchestrationStateStatusFilter.cs' does not exist (any more).
2026-12-18T16:19:43.2311825Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestrationStateStatusFilter.html'
2026-12-18T16:19:43.2319887Z 2026-12-18T11:19:43: Creating report 107/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationStateTimeRangeFilter)
2026-12-18T16:19:43.2320155Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/OrchestrationStateTimeRangeFilter.cs' does not exist (any more).
2026-12-18T16:19:43.2320677Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestrationStateTimeRangeFilter.html'
2026-12-18T16:19:43.2373782Z 2026-12-18T11:19:43: Creating report 108/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestrationTags)
2026-12-18T16:19:43.2374183Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/OrchestrationTags.cs' does not exist (any more).
2026-12-18T16:19:43.2374799Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestrationTags.html'
2026-12-18T16:19:43.2382127Z 2026-12-18T11:19:43: Creating report 109/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.OrchestratorExecutionResult)
2026-12-18T16:19:43.2382508Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/OrchestratorExecutionResult.cs' does not exist (any more).
2026-12-18T16:19:43.2382808Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestratorExecutionResult.html'
2026-12-18T16:19:43.2390229Z 2026-12-18T11:19:43: Creating report 110/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.ParentInstance)
2026-12-18T16:19:43.2390632Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/ParentInstance.cs' does not exist (any more).
2026-12-18T16:19:43.2390945Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_ParentInstance.html'
2026-12-18T16:19:43.2399430Z 2026-12-18T11:19:43: Creating report 111/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.PurgeInstanceFilter)
2026-12-18T16:19:43.2399876Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/PurgeInstanceFilter.cs' does not exist (any more).
2026-12-18T16:19:43.2400171Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_PurgeInstanceFilter.html'
2026-12-18T16:19:43.2412329Z 2026-12-18T11:19:43: Creating report 112/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.PurgeResult)
2026-12-18T16:19:43.2412696Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/PurgeResult.cs' does not exist (any more).
2026-12-18T16:19:43.2412982Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_PurgeResult.html'
2026-12-18T16:19:43.2418131Z 2026-12-18T11:19:43: Creating report 113/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Query.OrchestrationQuery)
2026-12-18T16:19:43.2418543Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Query/OrchestrationQuery.cs' does not exist (any more).
2026-12-18T16:19:43.2418849Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestrationQuery.html'
2026-12-18T16:19:43.2429421Z 2026-12-18T11:19:43: Creating report 114/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Query.OrchestrationQueryResult)
2026-12-18T16:19:43.2429867Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Query/OrchestrationQueryResult.cs' does not exist (any more).
2026-12-18T16:19:43.2430177Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_OrchestrationQueryResult.html'
2026-12-18T16:19:43.2431989Z 2026-12-18T11:19:43: Creating report 115/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.ReflectionBasedTaskActivity)
2026-12-18T16:19:43.2432381Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/ReflectionBasedTaskActivity.cs' does not exist (any more).
2026-12-18T16:19:43.2433302Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_ReflectionBasedTaskActivity.html'
2026-12-18T16:19:43.2442299Z 2026-12-18T11:19:43: Creating report 116/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.RetryInterceptor`1)
2026-12-18T16:19:43.2442712Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/RetryInterceptor.cs' does not exist (any more).
2026-12-18T16:19:43.2443083Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_RetryInterceptor_1.html'
2026-12-18T16:19:43.2453809Z 2026-12-18T11:19:43: Creating report 117/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.RetryOptions)
2026-12-18T16:19:43.2454487Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/RetryOptions.cs' does not exist (any more).
2026-12-18T16:19:43.2454777Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_RetryOptions.html'
2026-12-18T16:19:43.2459392Z 2026-12-18T11:19:43: Creating report 118/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.RetryProxy)
2026-12-18T16:19:43.2459705Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/RetryProxy.cs' does not exist (any more).
2026-12-18T16:19:43.2459946Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_RetryProxy.html'
2026-12-18T16:19:43.2469206Z 2026-12-18T11:19:43: Creating report 119/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.ScheduleProxy)
2026-12-18T16:19:43.2469740Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/ScheduleProxy.cs' does not exist (any more).
2026-12-18T16:19:43.2470117Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_ScheduleProxy.html'
2026-12-18T16:19:43.2476064Z 2026-12-18T11:19:43: Creating report 120/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.ScheduleProxyV2)
2026-12-18T16:19:43.2476574Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/ScheduleProxyV2.cs' does not exist (any more).
2026-12-18T16:19:43.2476905Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_ScheduleProxyV2.html'
2026-12-18T16:19:43.2482863Z 2026-12-18T11:19:43: Creating report 121/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.ScheduleTaskOptions)
2026-12-18T16:19:43.2483283Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/ScheduleTaskOptions.cs' does not exist (any more).
2026-12-18T16:19:43.2483734Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_ScheduleTaskOptions.html'
2026-12-18T16:19:43.2539949Z 2026-12-18T11:19:43: Creating report 122/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Serializing.DataConverter)
2026-12-18T16:19:43.2540562Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Serializing/DataConverter.cs' does not exist (any more).
2026-12-18T16:19:43.2540934Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_DataConverter.html'
2026-12-18T16:19:43.2541330Z 2026-12-18T11:19:43: Creating report 123/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Serializing.Internal.RawInput)
2026-12-18T16:19:43.2541774Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Serializing/Internal/RawInput.cs' does not exist (any more).
2026-12-18T16:19:43.2542132Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_RawInput.html'
2026-12-18T16:19:43.2542509Z 2026-12-18T11:19:43: Creating report 124/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Serializing.JsonCreationConverter`1)
2026-12-18T16:19:43.2542926Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Serializing/JsonCreationConverter.cs' does not exist (any more).
2026-12-18T16:19:43.2543301Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_JsonCreationConverter_1.html'
2026-12-18T16:19:43.2543686Z 2026-12-18T11:19:43: Creating report 125/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Serializing.JsonDataConverter)
2026-12-18T16:19:43.2544093Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Serializing/JsonDataConverter.cs' does not exist (any more).
2026-12-18T16:19:43.2544452Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_JsonDataConverter.html'
2026-12-18T16:19:43.2544848Z 2026-12-18T11:19:43: Creating report 126/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Serializing.PackageUpgradeSerializationBinder)
2026-12-18T16:19:43.2545278Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Serializing/PackageUpgradeSerializationBinder.cs' does not exist (any more).
2026-12-18T16:19:43.2545971Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_PackageUpgradeSerializationBinder.html'
2026-12-18T16:19:43.2569324Z 2026-12-18T11:19:43: Creating report 127/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Serializing.RuntimeStateStreamConverter)
2026-12-18T16:19:43.2569686Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Serializing/RuntimeStateStreamConverter.cs' does not exist (any more).
2026-12-18T16:19:43.2569983Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_RuntimeStateStreamConverter.html'
2026-12-18T16:19:43.2577717Z 2026-12-18T11:19:43: Creating report 128/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Settings.CompressionSettings)
2026-12-18T16:19:43.2578352Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Settings/CompressionSettings.cs' does not exist (any more).
2026-12-18T16:19:43.2578580Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_CompressionSettings.html'
2026-12-18T16:19:43.2602222Z 2026-12-18T11:19:43: Creating report 129/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Settings.CorrelationSettings)
2026-12-18T16:19:43.2602600Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Settings/CorrelationSettings.cs' does not exist (any more).
2026-12-18T16:19:43.2602954Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_CorrelationSettings.html'
2026-12-18T16:19:43.2610481Z 2026-12-18T11:19:43: Creating report 130/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Settings.TaskActivityDispatcherSettings)
2026-12-18T16:19:43.2611162Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Settings/TaskActivityDispatcherSettings.cs' does not exist (any more).
2026-12-18T16:19:43.2611662Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TaskActivityDispatcherSettings.html'
2026-12-18T16:19:43.2619568Z 2026-12-18T11:19:43: Creating report 131/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Settings.TaskOrchestrationDispatcherSettings)
2026-12-18T16:19:43.2619948Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Settings/TaskOrchestrationDispatcherSettings.cs' does not exist (any more).
2026-12-18T16:19:43.2620603Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TaskOrchestrationDispatcherSettings.html'
2026-12-18T16:19:43.2627782Z 2026-12-18T11:19:43: Creating report 132/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Settings.TrackingDispatcherSettings)
2026-12-18T16:19:43.2628046Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Settings/TrackingDispatcherSettings.cs' does not exist (any more).
2026-12-18T16:19:43.2628276Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TrackingDispatcherSettings.html'
2026-12-18T16:19:43.2639617Z 2026-12-18T11:19:43: Creating report 133/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Settings.VersioningSettings)
2026-12-18T16:19:43.2639929Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Settings/VersioningSettings.cs' does not exist (any more).
2026-12-18T16:19:43.2640148Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_VersioningSettings.html'
2026-12-18T16:19:43.2645246Z 2026-12-18T11:19:43: Creating report 134/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.StackExtensions)
2026-12-18T16:19:43.2645546Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/StackExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.2645807Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_StackExtensions.html'
2026-12-18T16:19:43.2652692Z 2026-12-18T11:19:43: Creating report 135/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Stats.Counter)
2026-12-18T16:19:43.2652933Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Stats/Counter.cs' does not exist (any more).
2026-12-18T16:19:43.2653131Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_Counter.html'
2026-12-18T16:19:43.2663496Z 2026-12-18T11:19:43: Creating report 136/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.SynchronousTaskScheduler)
2026-12-18T16:19:43.2663825Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/SynchronousTaskScheduler.cs' does not exist (any more).
2026-12-18T16:19:43.2664055Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_SynchronousTaskScheduler.html'
2026-12-18T16:19:43.2681821Z 2026-12-18T11:19:43: Creating report 137/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskActivity)
2026-12-18T16:19:43.2682163Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/TaskActivity.cs' does not exist (any more).
2026-12-18T16:19:43.2682442Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TaskActivity.html'
2026-12-18T16:19:43.2682745Z 2026-12-18T11:19:43: Creating report 138/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskActivity`2)
2026-12-18T16:19:43.2683356Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/TaskActivity.cs' does not exist (any more).
2026-12-18T16:19:43.2683686Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TaskActivity_2.html'
2026-12-18T16:19:43.2694198Z 2026-12-18T11:19:43: Creating report 139/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskActivityDispatcher)
2026-12-18T16:19:43.2694560Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/TaskActivityDispatcher.cs' does not exist (any more).
2026-12-18T16:19:43.2696549Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TaskActivityDispatcher.html'
2026-12-18T16:19:43.2702849Z 2026-12-18T11:19:43: Creating report 140/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskContext)
2026-12-18T16:19:43.2703099Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/TaskContext.cs' does not exist (any more).
2026-12-18T16:19:43.2704357Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TaskContext.html'
2026-12-18T16:19:43.2711486Z 2026-12-18T11:19:43: Creating report 141/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskEntityDispatcher)
2026-12-18T16:19:43.2711908Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/TaskEntityDispatcher.cs' does not exist (any more).
2026-12-18T16:19:43.2712674Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TaskEntityDispatcher.html'
2026-12-18T16:19:43.2750783Z 2026-12-18T11:19:43: Creating report 142/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskHubClient)
2026-12-18T16:19:43.2751052Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/TaskHubClient.cs' does not exist (any more).
2026-12-18T16:19:43.2751324Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TaskHubClient.html'
2026-12-18T16:19:43.2751544Z 2026-12-18T11:19:43: Creating report 143/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskHubWorker)
2026-12-18T16:19:43.2751786Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/TaskHubWorker.cs' does not exist (any more).
2026-12-18T16:19:43.2751995Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TaskHubWorker.html'
2026-12-18T16:19:43.2752213Z 2026-12-18T11:19:43: Creating report 144/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskMessage)
2026-12-18T16:19:43.2752439Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/TaskMessage.cs' does not exist (any more).
2026-12-18T16:19:43.2752647Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TaskMessage.html'
2026-12-18T16:19:43.2762287Z 2026-12-18T11:19:43: Creating report 145/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskOrchestration`4)
2026-12-18T16:19:43.2762702Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/TaskOrchestration.cs' does not exist (any more).
2026-12-18T16:19:43.2762993Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TaskOrchestration_4.html'
2026-12-18T16:19:43.2763299Z 2026-12-18T11:19:43: Creating report 146/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskOrchestrationContext)
2026-12-18T16:19:43.2763630Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/TaskOrchestrationContext.cs' does not exist (any more).
2026-12-18T16:19:43.2763925Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TaskOrchestrationContext.html'
2026-12-18T16:19:43.2774895Z 2026-12-18T11:19:43: Creating report 147/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskOrchestrationDispatcher)
2026-12-18T16:19:43.2775906Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/TaskOrchestrationDispatcher.cs' does not exist (any more).
2026-12-18T16:19:43.2776256Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TaskOrchestrationDispatcher.html'
2026-12-18T16:19:43.2786675Z 2026-12-18T11:19:43: Creating report 148/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskOrchestrationExecutor)
2026-12-18T16:19:43.2787044Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/TaskOrchestrationExecutor.cs' does not exist (any more).
2026-12-18T16:19:43.2789255Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TaskOrchestrationExecutor.html'
2026-12-18T16:19:43.2795042Z 2026-12-18T11:19:43: Creating report 149/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TaskOrchestrationWorkItem)
2026-12-18T16:19:43.2796091Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/TaskOrchestrationWorkItem.cs' does not exist (any more).
2026-12-18T16:19:43.2796611Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TaskOrchestrationWorkItem.html'
2026-12-18T16:19:43.2807643Z 2026-12-18T11:19:43: Creating report 150/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TraceContextBase)
2026-12-18T16:19:43.2815813Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/TraceContextBase.cs' does not exist (any more).
2026-12-18T16:19:43.2816135Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TraceContextBase.html'
2026-12-18T16:19:43.2816423Z 2026-12-18T11:19:43: Creating report 151/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TraceContextFactory)
2026-12-18T16:19:43.2816724Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/TraceContextFactory.cs' does not exist (any more).
2026-12-18T16:19:43.2816990Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TraceContextFactory.html'
2026-12-18T16:19:43.2821259Z 2026-12-18T11:19:43: Creating report 152/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.TraceParentObject)
2026-12-18T16:19:43.2821570Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/W3CTraceContext.cs' does not exist (any more).
2026-12-18T16:19:43.2822076Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TraceParentObject.html'
2026-12-18T16:19:43.2829462Z 2026-12-18T11:19:43: Creating report 153/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Tracing.DefaultEventSource)
2026-12-18T16:19:43.2829809Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Tracing/DefaultEventSource.cs' does not exist (any more).
2026-12-18T16:19:43.2830263Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_DefaultEventSource.html'
2026-12-18T16:19:43.2840071Z 2026-12-18T11:19:43: Creating report 154/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Tracing.DiagnosticActivityExtensions)
2026-12-18T16:19:43.2840960Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Tracing/DiagnosticActivityExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.2841603Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_DiagnosticActivityExtensions.html'
2026-12-18T16:19:43.2848607Z 2026-12-18T11:19:43: Creating report 155/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Tracing.DistributedTraceActivity)
2026-12-18T16:19:43.2849030Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Tracing/DistributedTraceActivity.cs' does not exist (any more).
2026-12-18T16:19:43.2849332Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_DistributedTraceActivity.html'
2026-12-18T16:19:43.2856424Z 2026-12-18T11:19:43: Creating report 156/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Tracing.DistributedTraceContext)
2026-12-18T16:19:43.2856712Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Tracing/DistributedTraceContext.cs' does not exist (any more).
2026-12-18T16:19:43.2856941Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_DistributedTraceContext.html'
2026-12-18T16:19:43.2866137Z 2026-12-18T11:19:43: Creating report 157/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Tracing.FieldInfoExtensionMethods)
2026-12-18T16:19:43.2866537Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Tracing/FieldInfoExtensionMethods.cs' does not exist (any more).
2026-12-18T16:19:43.2866840Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_FieldInfoExtensionMethods.html'
2026-12-18T16:19:43.2871629Z 2026-12-18T11:19:43: Creating report 158/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.Tracing.TraceHelper)
2026-12-18T16:19:43.2871955Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/Tracing/TraceHelper.cs' does not exist (any more).
2026-12-18T16:19:43.2872968Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_TraceHelper.html'
2026-12-18T16:19:43.2883969Z 2026-12-18T11:19:43: Creating report 159/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.W3CTraceContext)
2026-12-18T16:19:43.2884413Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/W3CTraceContext.cs' does not exist (any more).
2026-12-18T16:19:43.2885058Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_W3CTraceContext.html'
2026-12-18T16:19:43.2891672Z 2026-12-18T11:19:43: Creating report 160/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.WorkItemDispatcher`1)
2026-12-18T16:19:43.2891999Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/WorkItemDispatcher.cs' does not exist (any more).
2026-12-18T16:19:43.2892628Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_WorkItemDispatcher_1.html'
2026-12-18T16:19:43.2901284Z 2026-12-18T11:19:43: Creating report 161/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.WorkItemDispatcherContext)
2026-12-18T16:19:43.2901733Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/WorkItemDispatcherContext.cs' does not exist (any more).
2026-12-18T16:19:43.2902096Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_WorkItemDispatcherContext.html'
2026-12-18T16:19:43.2910002Z 2026-12-18T11:19:43: Creating report 162/984 (Assembly: DurableTask.Core, Class: DurableTask.Core.WorkItemMetadata)
2026-12-18T16:19:43.2910338Z 2026-12-18T11:19:43: File 'src/DurableTask.Core/WorkItemMetadata.cs' does not exist (any more).
2026-12-18T16:19:43.2910637Z 2026-12-18T11:19:43: Writing report file 'DurableTask.Core_WorkItemMetadata.html'
2026-12-18T16:19:43.2919094Z 2026-12-18T11:19:43: Creating report 163/984 (Assembly: Microsoft.Azure.Functions.Worker, Class: Microsoft.Azure.Functions.Worker.Builder.BootstrapHostBuilder)
2026-12-18T16:19:43.2919521Z 2026-12-18T11:19:43: File 'src/DotNetWorker/Builder/BootstrapHostBuilder.cs' does not exist (any more).
2026-12-18T16:19:43.2919877Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker_BootstrapHostBuilder.html'
2026-12-18T16:19:43.2928832Z 2026-12-18T11:19:43: Creating report 164/984 (Assembly: Microsoft.Azure.Functions.Worker, Class: Microsoft.Azure.Functions.Worker.Builder.FunctionsApplication)
2026-12-18T16:19:43.2929293Z 2026-12-18T11:19:43: File 'src/DotNetWorker/Builder/FunctionsApplication.cs' does not exist (any more).
2026-12-18T16:19:43.2929694Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker_FunctionsApplication.html'
2026-12-18T16:19:43.2937717Z 2026-12-18T11:19:43: Creating report 165/984 (Assembly: Microsoft.Azure.Functions.Worker, Class: Microsoft.Azure.Functions.Worker.Builder.FunctionsApplicationBuilder)
2026-12-18T16:19:43.2939369Z 2026-12-18T11:19:43: File 'src/DotNetWorker/Builder/FunctionsApplicationBuilder.cs' does not exist (any more).
2026-12-18T16:19:43.2939747Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker_FunctionsApplicationBuilder.html'
2026-12-18T16:19:43.2958908Z 2026-12-18T11:19:43: Creating report 166/984 (Assembly: Microsoft.Azure.Functions.Worker, Class: Microsoft.Azure.Functions.Worker.FunctionsWorkerHost)
2026-12-18T16:19:43.2959363Z 2026-12-18T11:19:43: File 'src/DotNetWorker/Hosting/FunctionsWorkerHost.cs' does not exist (any more).
2026-12-18T16:19:43.2959723Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker_FunctionsWorkerHost.html'
2026-12-18T16:19:43.2968941Z 2026-12-18T11:19:43: Creating report 167/984 (Assembly: Microsoft.Azure.Functions.Worker, Class: Microsoft.Extensions.DependencyInjection.ServiceCollectionExtensions)
2026-12-18T16:19:43.2969383Z 2026-12-18T11:19:43: File 'src/DotNetWorker/Hosting/ServiceCollectionExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.2969657Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker_ServiceCollectionExtensions.html'
2026-12-18T16:19:43.2985207Z 2026-12-18T11:19:43: Creating report 168/984 (Assembly: Microsoft.Azure.Functions.Worker, Class: Microsoft.Extensions.Hosting.WorkerHostBuilderExtensions)
2026-12-18T16:19:43.2986088Z 2026-12-18T11:19:43: File 'src/DotNetWorker/Hosting/WorkerHostBuilderExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.2986657Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker_WorkerHostBuilderExtensions.html'
2026-12-18T16:19:43.3004659Z 2026-12-18T11:19:43: Creating report 169/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Configuration.FunctionsWorkerApplicationBuilder)
2026-12-18T16:19:43.3006307Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Hosting/FunctionsWorkerApplicationBuilder.cs' does not exist (any more).
2026-12-18T16:19:43.3006593Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionsWorkerApplicationBuilder.html'
2026-12-18T16:19:43.3025342Z 2026-12-18T11:19:43: Creating report 170/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Context.Features.DefaultBindingFeatureProvider)
2026-12-18T16:19:43.3026573Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Context/Features/DefaultBindingFeatureProvider.cs' does not exist (any more).
2026-12-18T16:19:43.3026917Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultBindingFeatureProvider.html'
2026-12-18T16:19:43.3042698Z 2026-12-18T11:19:43: Creating report 171/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Context.Features.DefaultFunctionInputBindingFeature)
2026-12-18T16:19:43.3043032Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Context/Features/DefaultFunctionInputBindingFeature.cs' does not exist (any more).
2026-12-18T16:19:43.3046939Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultFunctionInputBindingFeature.html'
2026-12-18T16:19:43.3058145Z 2026-12-18T11:19:43: Creating report 172/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Context.Features.DefaultInputConversionFeature)
2026-12-18T16:19:43.3059058Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Context/Features/DefaultInputConversionFeature.cs' does not exist (any more).
2026-12-18T16:19:43.3059869Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultInputConversionFeature.html'
2026-12-18T16:19:43.3075784Z 2026-12-18T11:19:43: Creating report 173/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Context.Features.DefaultInputConversionFeatureProvider)
2026-12-18T16:19:43.3076303Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Context/Features/DefaultInputConversionFeatureProvider.cs' does not exist (any more).
2026-12-18T16:19:43.3076645Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultInputConversionFeatureProvider.html'
2026-12-18T16:19:43.3090798Z 2026-12-18T11:19:43: Creating report 174/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Context.Features.FunctionInputBindingResult)
2026-12-18T16:19:43.3091373Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Context/Features/FunctionInputBindingResult.cs' does not exist (any more).
2026-12-18T16:19:43.3100959Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionInputBindingResult.html'
2026-12-18T16:19:43.3101235Z 2026-12-18T11:19:43: Creating report 175/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.ArrayConverter)
2026-12-18T16:19:43.3101503Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Converters/ArrayConverter.cs' does not exist (any more).
2026-12-18T16:19:43.3102265Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_ArrayConverter.html'
2026-12-18T16:19:43.3116325Z 2026-12-18T11:19:43: Creating report 176/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.CancellationTokenConverter)
2026-12-18T16:19:43.3117333Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Converters/CancellationTokenConverter.cs' does not exist (any more).
2026-12-18T16:19:43.3117772Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_CancellationTokenConverter.html'
2026-12-18T16:19:43.3133506Z 2026-12-18T11:19:43: Creating report 177/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.ConversionResult)
2026-12-18T16:19:43.3134030Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Converters/Converter/ConversionResult.cs' does not exist (any more).
2026-12-18T16:19:43.3134459Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_ConversionResult.html'
2026-12-18T16:19:43.3140773Z 2026-12-18T11:19:43: Creating report 178/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.ConverterContextExtensions)
2026-12-18T16:19:43.3141142Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Converters/Converter/ConverterContextExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.3141401Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_ConverterContextExtensions.html'
2026-12-18T16:19:43.3156018Z 2026-12-18T11:19:43: Creating report 179/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.ConverterFallbackBehaviorAttribute)
2026-12-18T16:19:43.3156499Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Converters/Converter/ConverterFallbackBehaviorAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.3156825Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_ConverterFallbackBehaviorAttribute.html'
2026-12-18T16:19:43.3168604Z 2026-12-18T11:19:43: Creating report 180/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.DateTimeConverter)
2026-12-18T16:19:43.3169054Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Converters/DateTimeConverter.cs' does not exist (any more).
2026-12-18T16:19:43.3169368Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DateTimeConverter.html'
2026-12-18T16:19:43.3180799Z 2026-12-18T11:19:43: Creating report 181/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.DefaultConverterContext)
2026-12-18T16:19:43.3181241Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Converters/Converter/DefaultConverterContext.cs' does not exist (any more).
2026-12-18T16:19:43.3181570Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultConverterContext.html'
2026-12-18T16:19:43.3192096Z 2026-12-18T11:19:43: Creating report 182/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.DefaultConverterContextFactory)
2026-12-18T16:19:43.3192472Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Converters/Converter/DefaultConverterContextFactory.cs' does not exist (any more).
2026-12-18T16:19:43.3203109Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultConverterContextFactory.html'
2026-12-18T16:19:43.3215866Z 2026-12-18T11:19:43: Creating report 183/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.DefaultInputConverterProvider)
2026-12-18T16:19:43.3216809Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Converters/Converter/DefaultInputConverterProvider.cs' does not exist (any more).
2026-12-18T16:19:43.3217448Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultInputConverterProvider.html'
2026-12-18T16:19:43.3230203Z 2026-12-18T11:19:43: Creating report 184/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.FunctionContextConverter)
2026-12-18T16:19:43.3231436Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Converters/FunctionContextConverter.cs' does not exist (any more).
2026-12-18T16:19:43.3231847Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionContextConverter.html'
2026-12-18T16:19:43.3239222Z 2026-12-18T11:19:43: Creating report 185/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.GuidConverter)
2026-12-18T16:19:43.3239826Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Converters/GuidConverter.cs' does not exist (any more).
2026-12-18T16:19:43.3240067Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_GuidConverter.html'
2026-12-18T16:19:43.3250540Z 2026-12-18T11:19:43: Creating report 186/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.InputConverterAttribute)
2026-12-18T16:19:43.3251001Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Converters/Converter/InputConverterAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.3252181Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_InputConverterAttribute.html'
2026-12-18T16:19:43.3267520Z 2026-12-18T11:19:43: Creating report 187/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.JsonPocoConverter)
2026-12-18T16:19:43.3267961Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Converters/JsonPocoConverter.cs' does not exist (any more).
2026-12-18T16:19:43.3268268Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_JsonPocoConverter.html'
2026-12-18T16:19:43.3277447Z 2026-12-18T11:19:43: Creating report 188/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.MemoryConverter)
2026-12-18T16:19:43.3277901Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Converters/MemoryConverter.cs' does not exist (any more).
2026-12-18T16:19:43.3279431Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_MemoryConverter.html'
2026-12-18T16:19:43.3292413Z 2026-12-18T11:19:43: Creating report 189/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.StringToByteConverter)
2026-12-18T16:19:43.3292866Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Converters/StringToByteConverter.cs' does not exist (any more).
2026-12-18T16:19:43.3293115Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_StringToByteConverter.html'
2026-12-18T16:19:43.3304056Z 2026-12-18T11:19:43: Creating report 190/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.SupportedTargetTypeAttribute)
2026-12-18T16:19:43.3307428Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Converters/Converter/SupportedTargetTypeAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.3307878Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_SupportedTargetTypeAttribute.html'
2026-12-18T16:19:43.3315225Z 2026-12-18T11:19:43: Creating report 191/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Converters.TypeConverter)
2026-12-18T16:19:43.3315887Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Converters/TypeConverter.cs' does not exist (any more).
2026-12-18T16:19:43.3316204Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_TypeConverter.html'
2026-12-18T16:19:43.3326385Z 2026-12-18T11:19:43: Creating report 192/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Core.DefaultInputConverterInitializer)
2026-12-18T16:19:43.3328578Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Hosting/DefaultInputConverterInitializer.cs' does not exist (any more).
2026-12-18T16:19:43.3328870Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultInputConverterInitializer.html'
2026-12-18T16:19:43.3343247Z 2026-12-18T11:19:43: Creating report 193/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Core.Diagnostics.Telemetry.NullBaggagePropagator)
2026-12-18T16:19:43.3343599Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Diagnostics/Telemetry/NullBaggagePropagator.cs' does not exist (any more).
2026-12-18T16:19:43.3344100Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_NullBaggagePropagator.html'
2026-12-18T16:19:43.3358232Z 2026-12-18T11:19:43: Creating report 194/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Core.ExceptionExtensions)
2026-12-18T16:19:43.3358611Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/ExceptionExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.3358923Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_ExceptionExtensions.html'
2026-12-18T16:19:43.3369443Z 2026-12-18T11:19:43: Creating report 195/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Core.FunctionMetadata.DefaultFunctionMetadata)
2026-12-18T16:19:43.3369887Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/FunctionMetadata/DefaultFunctionMetadata.cs' does not exist (any more).
2026-12-18T16:19:43.3370202Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultFunctionMetadata.html'
2026-12-18T16:19:43.3381957Z 2026-12-18T11:19:43: Creating report 196/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Core.FunctionMetadata.DefaultFunctionMetadataManager)
2026-12-18T16:19:43.3382355Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/FunctionMetadata/DefaultFunctionMetadataManager.cs' does not exist (any more).
2026-12-18T16:19:43.3382724Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultFunctionMetadataManager.html'
2026-12-18T16:19:43.3392979Z 2026-12-18T11:19:43: Creating report 197/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Core.FunctionMetadata.DefaultRetryOptions)
2026-12-18T16:19:43.3393360Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/FunctionMetadata/DefaultRetryOptions.cs' does not exist (any more).
2026-12-18T16:19:43.3393761Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultRetryOptions.html'
2026-12-18T16:19:43.3412191Z 2026-12-18T11:19:43: Creating report 198/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Core.Invocation.FunctionActivatorExtensions)
2026-12-18T16:19:43.3412579Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Invocation/FunctionActivatorExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.3412866Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionActivatorExtensions.html'
2026-12-18T16:19:43.3418354Z 2026-12-18T11:19:43: Creating report 199/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Core.WorkerExtensionStartupAttribute)
2026-12-18T16:19:43.3418793Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/ExtensionStartup/WorkerExtensionStartupAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.3419115Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_WorkerExtensionStartupAttribute.html'
2026-12-18T16:19:43.3429465Z 2026-12-18T11:19:43: Creating report 200/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Core.WorkerExtensionStartupCodeExecutorInfoAttribute)
2026-12-18T16:19:43.3430316Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/ExtensionStartup/WorkerExtensionStartupCodeExecutorInfoAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.3430936Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_WorkerExtensionStartupCodeExecutorInfoAttribute.html'
2026-12-18T16:19:43.3440522Z 2026-12-18T11:19:43: Creating report 201/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.DefaultBindingCache`1)
2026-12-18T16:19:43.3441125Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Context/DefaultBindingCache.cs' does not exist (any more).
2026-12-18T16:19:43.3441365Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultBindingCache_1.html'
2026-12-18T16:19:43.3451428Z 2026-12-18T11:19:43: Creating report 202/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.DefaultBindingContext)
2026-12-18T16:19:43.3451742Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Context/DefaultBindingContext.cs' does not exist (any more).
2026-12-18T16:19:43.3451993Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultBindingContext.html'
2026-12-18T16:19:43.3466427Z 2026-12-18T11:19:43: Creating report 203/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.DefaultFunctionActivator)
2026-12-18T16:19:43.3466882Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Invocation/DefaultFunctionActivator.cs' does not exist (any more).
2026-12-18T16:19:43.3467140Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultFunctionActivator.html'
2026-12-18T16:19:43.3478039Z 2026-12-18T11:19:43: Creating report 204/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.DefaultFunctionContext)
2026-12-18T16:19:43.3478590Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Context/DefaultFunctionContext.cs' does not exist (any more).
2026-12-18T16:19:43.3478917Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultFunctionContext.html'
2026-12-18T16:19:43.3492979Z 2026-12-18T11:19:43: Creating report 205/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.DefaultInputBindingData`1)
2026-12-18T16:19:43.3493491Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/OutputBindings/DefaultInputBindingData.cs' does not exist (any more).
2026-12-18T16:19:43.3493896Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultInputBindingData_1.html'
2026-12-18T16:19:43.3504642Z 2026-12-18T11:19:43: Creating report 206/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.DefaultInvocationFeaturesFactory)
2026-12-18T16:19:43.3505180Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Context/Features/DefaultInvocationFeaturesFactory.cs' does not exist (any more).
2026-12-18T16:19:43.3505834Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultInvocationFeaturesFactory.html'
2026-12-18T16:19:43.3513540Z 2026-12-18T11:19:43: Creating report 207/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.DefaultInvocationResult)
2026-12-18T16:19:43.3514198Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Invocation/DefaultInvocationResult.cs' does not exist (any more).
2026-12-18T16:19:43.3514561Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultInvocationResult.html'
2026-12-18T16:19:43.3524673Z 2026-12-18T11:19:43: Creating report 208/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.DefaultInvocationResult`1)
2026-12-18T16:19:43.3525968Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Invocation/DefaultInvocationResult.cs' does not exist (any more).
2026-12-18T16:19:43.3526318Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultInvocationResult_1.html'
2026-12-18T16:19:43.3545253Z 2026-12-18T11:19:43: Creating report 209/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.DefaultOutputBindingData`1)
2026-12-18T16:19:43.3546135Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/OutputBindings/DefaultOutputBindingData.cs' does not exist (any more).
2026-12-18T16:19:43.3546879Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultOutputBindingData_1.html'
2026-12-18T16:19:43.3547220Z 2026-12-18T11:19:43: Creating report 210/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.DefaultTraceContext)
2026-12-18T16:19:43.3548224Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Context/DefaultTraceContext.cs' does not exist (any more).
2026-12-18T16:19:43.3548594Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultTraceContext.html'
2026-12-18T16:19:43.3558165Z 2026-12-18T11:19:43: Creating report 211/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Diagnostics.TelemetryProvider)
2026-12-18T16:19:43.3558593Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Diagnostics/Telemetry/TelemetryProvider.cs' does not exist (any more).
2026-12-18T16:19:43.3558912Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_TelemetryProvider.html'
2026-12-18T16:19:43.3569495Z 2026-12-18T11:19:43: Creating report 212/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Diagnostics.TelemetryProviderV1_17_0)
2026-12-18T16:19:43.3570195Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Diagnostics/Telemetry/TelemetryProviderV1_17_0.cs' does not exist (any more).
2026-12-18T16:19:43.3570534Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_TelemetryProviderV1_17_0.html'
2026-12-18T16:19:43.3581632Z 2026-12-18T11:19:43: Creating report 213/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Diagnostics.TelemetryProviderV1_37_0)
2026-12-18T16:19:43.3582061Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Diagnostics/Telemetry/TelemetryProviderV1_37_0.cs' does not exist (any more).
2026-12-18T16:19:43.3582367Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_TelemetryProviderV1_37_0.html'
2026-12-18T16:19:43.3592457Z 2026-12-18T11:19:43: Creating report 214/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Diagnostics.TraceConstants)
2026-12-18T16:19:43.3592858Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Diagnostics/TraceConstants.cs' does not exist (any more).
2026-12-18T16:19:43.3593163Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_TraceConstants.html'
2026-12-18T16:19:43.3606025Z 2026-12-18T11:19:43: Creating report 215/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.FunctionContext)
2026-12-18T16:19:43.3606357Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Context/FunctionContext.cs' does not exist (any more).
2026-12-18T16:19:43.3606597Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionContext.html'
2026-12-18T16:19:43.3620953Z 2026-12-18T11:19:43: Creating report 216/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.FunctionContextBindingFeatureExtensions)
2026-12-18T16:19:43.3621425Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Context/FunctionContextBindingFeatureExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.3622057Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionContextBindingFeatureExtensions.html'
2026-12-18T16:19:43.3630846Z 2026-12-18T11:19:43: Creating report 217/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.FunctionContextFunctionBindingExtensions)
2026-12-18T16:19:43.3631549Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Context/FunctionContextFunctionBindingExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.3632018Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionContextFunctionBindingExtensions.html'
2026-12-18T16:19:43.3642385Z 2026-12-18T11:19:43: Creating report 218/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.FunctionContextHttpRequestExtensions)
2026-12-18T16:19:43.3643517Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Context/FunctionContextHttpRequestExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.3645004Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionContextHttpRequestExtensions.html'
2026-12-18T16:19:43.3658363Z 2026-12-18T11:19:43: Creating report 219/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.FunctionContextLoggerExtensions)
2026-12-18T16:19:43.3658668Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Context/FunctionContextLoggerExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.3658916Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionContextLoggerExtensions.html'
2026-12-18T16:19:43.3666813Z 2026-12-18T11:19:43: Creating report 220/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.FunctionInputConverterException)
2026-12-18T16:19:43.3667331Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Diagnostics/Exceptions/FunctionInputConverterException.cs' does not exist (any more).
2026-12-18T16:19:43.3667660Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionInputConverterException.html'
2026-12-18T16:19:43.3685948Z 2026-12-18T11:19:43: Creating report 221/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.FunctionParameter)
2026-12-18T16:19:43.3686426Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Definition/FunctionParameter.cs' does not exist (any more).
2026-12-18T16:19:43.3686737Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionParameter.html'
2026-12-18T16:19:43.3699399Z 2026-12-18T11:19:43: Creating report 222/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.FunctionsApplication)
2026-12-18T16:19:43.3699923Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/FunctionsApplication.cs' does not exist (any more).
2026-12-18T16:19:43.3700291Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/FunctionsApplication.Log.cs' does not exist (any more).
2026-12-18T16:19:43.3700665Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionsApplication.html'
2026-12-18T16:19:43.3731484Z 2026-12-18T11:19:43: Creating report 223/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.FunctionWorkerException)
2026-12-18T16:19:43.3731920Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Diagnostics/Exceptions/FunctionWorkerException.cs' does not exist (any more).
2026-12-18T16:19:43.3732804Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionWorkerException.html'
2026-12-18T16:19:43.3753045Z 2026-12-18T11:19:43: Creating report 224/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Http.DefaultHttpRequestDataFeature)
2026-12-18T16:19:43.3753391Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Http/DefaultHttpRequestDataFeature.cs' does not exist (any more).
2026-12-18T16:19:43.3753645Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultHttpRequestDataFeature.html'
2026-12-18T16:19:43.3768066Z 2026-12-18T11:19:43: Creating report 225/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Http.HttpCookie)
2026-12-18T16:19:43.3768346Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Http/HttpCookie.cs' does not exist (any more).
2026-12-18T16:19:43.3768573Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_HttpCookie.html'
2026-12-18T16:19:43.3783158Z 2026-12-18T11:19:43: Creating report 226/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Http.HttpHeadersCollection)
2026-12-18T16:19:43.3783757Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Http/HttpHeadersCollection.cs' does not exist (any more).
2026-12-18T16:19:43.3784029Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_HttpHeadersCollection.html'
2026-12-18T16:19:43.3798309Z 2026-12-18T11:19:43: Creating report 227/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Http.HttpRequestData)
2026-12-18T16:19:43.3798878Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Http/HttpRequestData.cs' does not exist (any more).
2026-12-18T16:19:43.3799107Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_HttpRequestData.html'
2026-12-18T16:19:43.3813809Z 2026-12-18T11:19:43: Creating report 228/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Http.HttpRequestDataExtensions)
2026-12-18T16:19:43.3838976Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Http/HttpRequestDataExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.3839371Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_HttpRequestDataExtensions.html'
2026-12-18T16:19:43.3839720Z 2026-12-18T11:19:43: Creating report 229/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Http.HttpResponseData)
2026-12-18T16:19:43.3840075Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Http/HttpResponseData.cs' does not exist (any more).
2026-12-18T16:19:43.3840372Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_HttpResponseData.html'
2026-12-18T16:19:43.3846982Z 2026-12-18T11:19:43: Creating report 230/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Http.HttpResponseDataExtensions)
2026-12-18T16:19:43.3847590Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Http/HttpResponseDataExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.3848365Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_HttpResponseDataExtensions.html'
2026-12-18T16:19:43.3862268Z 2026-12-18T11:19:43: Creating report 231/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.InitializationResponse)
2026-12-18T16:19:43.3862676Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/InitializationResponse.cs' does not exist (any more).
2026-12-18T16:19:43.3862985Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_InitializationResponse.html'
2026-12-18T16:19:43.3877844Z 2026-12-18T11:19:43: Creating report 232/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.InputConverterCollection)
2026-12-18T16:19:43.3878852Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Hosting/InputConverterCollection.cs' does not exist (any more).
2026-12-18T16:19:43.3879177Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_InputConverterCollection.html'
2026-12-18T16:19:43.3891967Z 2026-12-18T11:19:43: Creating report 233/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Invocation.DefaultFunctionExecutor)
2026-12-18T16:19:43.3892379Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Invocation/DefaultFunctionExecutor.cs' does not exist (any more).
2026-12-18T16:19:43.3892770Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Invocation/DefaultFunctionExecutor.Log.cs' does not exist (any more).
2026-12-18T16:19:43.3893092Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultFunctionExecutor.html'
2026-12-18T16:19:43.3903192Z 2026-12-18T11:19:43: Creating report 234/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Invocation.DefaultFunctionInvoker`2)
2026-12-18T16:19:43.3903729Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Invocation/DefaultFunctionInvoker.cs' does not exist (any more).
2026-12-18T16:19:43.3904512Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultFunctionInvoker_2.html'
2026-12-18T16:19:43.3915630Z 2026-12-18T11:19:43: Creating report 235/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Invocation.DefaultFunctionInvokerFactory)
2026-12-18T16:19:43.3917305Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Invocation/DefaultFunctionInvokerFactory.cs' does not exist (any more).
2026-12-18T16:19:43.3917944Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultFunctionInvokerFactory.html'
2026-12-18T16:19:43.3926106Z 2026-12-18T11:19:43: Creating report 236/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Invocation.DefaultMethodInfoLocator)
2026-12-18T16:19:43.3926467Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Invocation/DefaultMethodInfoLocator.cs' does not exist (any more).
2026-12-18T16:19:43.3926768Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/obj/Release/net10.0/System.Text.RegularExpressions.Generator/System.Text.RegularExpressions.Generator.RegexGenerator/RegexGenerator.g.cs' does not exist (any more).
2026-12-18T16:19:43.3927107Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultMethodInfoLocator.html'
2026-12-18T16:19:43.3939184Z 2026-12-18T11:19:43: Creating report 237/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Invocation.DefaultMethodInvokerFactory)
2026-12-18T16:19:43.3940152Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Invocation/DefaultMethodInvokerFactory.cs' does not exist (any more).
2026-12-18T16:19:43.3940839Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultMethodInvokerFactory.html'
2026-12-18T16:19:43.3948243Z 2026-12-18T11:19:43: Creating report 238/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Invocation.MethodInvokerWithReturnValue`2)
2026-12-18T16:19:43.3948624Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Invocation/MethodInvokerWithReturnValue.cs' does not exist (any more).
2026-12-18T16:19:43.3948875Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_MethodInvokerWithReturnValue_2.html'
2026-12-18T16:19:43.3960509Z 2026-12-18T11:19:43: Creating report 239/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Invocation.TaskMethodInvoker`2)
2026-12-18T16:19:43.3961178Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Invocation/TaskMethodInvoker.cs' does not exist (any more).
2026-12-18T16:19:43.3961676Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_TaskMethodInvoker_2.html'
2026-12-18T16:19:43.4005725Z 2026-12-18T11:19:43: Creating report 240/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Invocation.VoidMethodInvoker`2)
2026-12-18T16:19:43.4006277Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Invocation/VoidMethodInvoker.cs' does not exist (any more).
2026-12-18T16:19:43.4006956Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_VoidMethodInvoker_2.html'
2026-12-18T16:19:43.4015999Z 2026-12-18T11:19:43: Creating report 241/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Invocation.VoidTaskMethodInvoker`2)
2026-12-18T16:19:43.4016846Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Invocation/VoidTaskMethodInvoker.cs' does not exist (any more).
2026-12-18T16:19:43.4017438Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_VoidTaskMethodInvoker_2.html'
2026-12-18T16:19:43.4027502Z 2026-12-18T11:19:43: Creating report 242/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.InvocationFeatures)
2026-12-18T16:19:43.4027855Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Context/Features/InvocationFeatures.cs' does not exist (any more).
2026-12-18T16:19:43.4028462Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_InvocationFeatures.html'
2026-12-18T16:19:43.4058024Z 2026-12-18T11:19:43: Creating report 243/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.InvocationsFeaturesExtensions)
2026-12-18T16:19:43.4060968Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Context/Features/InvocationFeaturesExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.4061814Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_InvocationsFeaturesExtensions.html'
2026-12-18T16:19:43.4062649Z 2026-12-18T11:19:43: Creating report 244/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Logging.ApplicationInsights.LogConstants)
2026-12-18T16:19:43.4063456Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Logging/LogConstants.cs' does not exist (any more).
2026-12-18T16:19:43.4064158Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_LogConstants.html'
2026-12-18T16:19:43.4064992Z 2026-12-18T11:19:43: Creating report 245/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Logging.NullLogWriter)
2026-12-18T16:19:43.4066363Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Logging/NullLogWriter.cs' does not exist (any more).
2026-12-18T16:19:43.4067332Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_NullLogWriter.html'
2026-12-18T16:19:43.4073984Z 2026-12-18T11:19:43: Creating report 246/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Logging.WorkerLogger)
2026-12-18T16:19:43.4074312Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Logging/WorkerLogger.cs' does not exist (any more).
2026-12-18T16:19:43.4074547Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_WorkerLogger.html'
2026-12-18T16:19:43.4085712Z 2026-12-18T11:19:43: Creating report 247/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Logging.WorkerLoggerProvider)
2026-12-18T16:19:43.4086388Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Logging/WorkerLoggerProvider.cs' does not exist (any more).
2026-12-18T16:19:43.4086672Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_WorkerLoggerProvider.html'
2026-12-18T16:19:43.4098586Z 2026-12-18T11:19:43: Creating report 248/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.NullFunctionActivator)
2026-12-18T16:19:43.4099307Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/NullFunctionActivator.cs' does not exist (any more).
2026-12-18T16:19:43.4099820Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_NullFunctionActivator.html'
2026-12-18T16:19:43.4111830Z 2026-12-18T11:19:43: Creating report 249/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.ObjectDisposedThrowHelper)
2026-12-18T16:19:43.4112269Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Helpers/ThrowHelpers/ObjectDisposedThrowHelper.cs' does not exist (any more).
2026-12-18T16:19:43.4112592Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_ObjectDisposedThrowHelper.html'
2026-12-18T16:19:43.4121375Z 2026-12-18T11:19:43: Creating report 250/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.OutputBindings.DefaultOutputBindingsInfoProvider)
2026-12-18T16:19:43.4121776Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/OutputBindings/DefaultOutputBindingsInfoProvider.cs' does not exist (any more).
2026-12-18T16:19:43.4122300Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultOutputBindingsInfoProvider.html'
2026-12-18T16:19:43.4139161Z 2026-12-18T11:19:43: Creating report 251/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.OutputBindings.EmptyOutputBindingsInfo)
2026-12-18T16:19:43.4139759Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/OutputBindings/EmptyOutputBindingsInfo.cs' does not exist (any more).
2026-12-18T16:19:43.4140002Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_EmptyOutputBindingsInfo.html'
2026-12-18T16:19:43.4143823Z 2026-12-18T11:19:43: Creating report 252/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.OutputBindings.MethodReturnOutputBindingsInfo)
2026-12-18T16:19:43.4144117Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/OutputBindings/MethodReturnOutputBindingsInfo.cs' does not exist (any more).
2026-12-18T16:19:43.4144477Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_MethodReturnOutputBindingsInfo.html'
2026-12-18T16:19:43.4162149Z 2026-12-18T11:19:43: Creating report 253/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.OutputBindings.OutputBindingsMiddleware)
2026-12-18T16:19:43.4163308Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/OutputBindings/OutputBindingsMiddleware.cs' does not exist (any more).
2026-12-18T16:19:43.4164122Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_OutputBindingsMiddleware.html'
2026-12-18T16:19:43.4168333Z 2026-12-18T11:19:43: Creating report 254/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.OutputBindings.PropertyOutputBindingsInfo)
2026-12-18T16:19:43.4168793Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/OutputBindings/PropertyOutputBindingsInfo.cs' does not exist (any more).
2026-12-18T16:19:43.4169130Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_PropertyOutputBindingsInfo.html'
2026-12-18T16:19:43.4181158Z 2026-12-18T11:19:43: Creating report 255/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Pipeline.DefaultFunctionContextFactory)
2026-12-18T16:19:43.4181547Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Context/DefaultFunctionContextFactory.cs' does not exist (any more).
2026-12-18T16:19:43.4181864Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultFunctionContextFactory.html'
2026-12-18T16:19:43.4191203Z 2026-12-18T11:19:43: Creating report 256/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Pipeline.DefaultInvocationPipelineBuilder`1)
2026-12-18T16:19:43.4191611Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Pipeline/DefaultInvocationPipelineBuilder.cs' does not exist (any more).
2026-12-18T16:19:43.4191924Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_DefaultInvocationPipelineBuilder_1.html'
2026-12-18T16:19:43.4206175Z 2026-12-18T11:19:43: Creating report 257/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.Pipeline.FunctionExecutionMiddleware)
2026-12-18T16:19:43.4206598Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Pipeline/FunctionExecutionMiddleware.cs' does not exist (any more).
2026-12-18T16:19:43.4207009Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionExecutionMiddleware.html'
2026-12-18T16:19:43.4219933Z 2026-12-18T11:19:43: Creating report 258/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.TraceContext)
2026-12-18T16:19:43.4220237Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Context/TraceContext.cs' does not exist (any more).
2026-12-18T16:19:43.4220507Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_TraceContext.html'
2026-12-18T16:19:43.4247024Z 2026-12-18T11:19:43: Creating report 259/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.WorkerHostedService)
2026-12-18T16:19:43.4247490Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/WorkerHostedService.cs' does not exist (any more).
2026-12-18T16:19:43.4248082Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_WorkerHostedService.html'
2026-12-18T16:19:43.4248452Z 2026-12-18T11:19:43: Creating report 260/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.WorkerInformation)
2026-12-18T16:19:43.4248919Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/WorkerInformation.cs' does not exist (any more).
2026-12-18T16:19:43.4249219Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_WorkerInformation.html'
2026-12-18T16:19:43.4252687Z 2026-12-18T11:19:43: Creating report 261/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.WorkerMessage)
2026-12-18T16:19:43.4253029Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Diagnostics/WorkerMessage.cs' does not exist (any more).
2026-12-18T16:19:43.4253392Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_WorkerMessage.html'
2026-12-18T16:19:43.4263817Z 2026-12-18T11:19:43: Creating report 262/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Azure.Functions.Worker.WorkerOptions)
2026-12-18T16:19:43.4264276Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Hosting/WorkerOptions.cs' does not exist (any more).
2026-12-18T16:19:43.4264604Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_WorkerOptions.html'
2026-12-18T16:19:43.4274389Z 2026-12-18T11:19:43: Creating report 263/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Extensions.DependencyInjection.ServiceCollectionExtensions)
2026-12-18T16:19:43.4274939Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Hosting/ServiceCollectionExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.4276063Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_ServiceCollectionExtensions.html'
2026-12-18T16:19:43.4292141Z 2026-12-18T11:19:43: Creating report 264/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Extensions.Hosting.CoreWorkerHostBuilderExtensions)
2026-12-18T16:19:43.4292822Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Hosting/CoreWorkerHostBuilderExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.4293333Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_CoreWorkerHostBuilderExtensions.html'
2026-12-18T16:19:43.4298635Z 2026-12-18T11:19:43: Creating report 265/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Extensions.Hosting.MiddlewareWorkerApplicationBuilderExtensions)
2026-12-18T16:19:43.4299356Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Hosting/WorkerMiddlewareWorkerApplicationBuilderExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.4299932Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_MiddlewareWorkerApplicationBuilderExtensions.html'
2026-12-18T16:19:43.4309698Z 2026-12-18T11:19:43: Creating report 266/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: Microsoft.Extensions.Logging.FunctionsLoggerExtensions)
2026-12-18T16:19:43.4310771Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/Logging/FunctionsLoggerExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.4311525Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_FunctionsLoggerExtensions.html'
2026-12-18T16:19:43.4320594Z 2026-12-18T11:19:43: Creating report 267/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: StartupHook)
2026-12-18T16:19:43.4321315Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/StartupHook.cs' does not exist (any more).
2026-12-18T16:19:43.4321931Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_StartupHook.html'
2026-12-18T16:19:43.4339060Z 2026-12-18T11:19:43: Creating report 268/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: System.Text.RegularExpressions.Generated)
2026-12-18T16:19:43.4340004Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/obj/Release/net10.0/System.Text.RegularExpressions.Generator/System.Text.RegularExpressions.Generator.RegexGenerator/RegexGenerator.g.cs' does not exist (any more).
2026-12-18T16:19:43.4340713Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core_Generated.html'
2026-12-18T16:19:43.4374236Z 2026-12-18T11:19:43: Creating report 269/984 (Assembly: Microsoft.Azure.Functions.Worker.Core, Class: System.Text.RegularExpressions.Generated.<RegexGenerator_g>F3C7A7B2F9DB258BF0A7063BB5503AA92C8B65F02726391D66D53F7A6E09382AA__EntryPointRegex_0)
2026-12-18T16:19:43.4375147Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Core/obj/Release/net10.0/System.Text.RegularExpressions.Generator/System.Text.RegularExpressions.Generator.RegexGenerator/RegexGenerator.g.cs' does not exist (any more).
2026-12-18T16:19:43.4375805Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Core__RegexGenera391D66D53F7A6E09382AA__EntryPointRegex_0.html'
2026-12-18T16:19:43.4379065Z 2026-12-18T11:19:43: Creating report 270/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions, Class: Microsoft.Azure.Functions.Worker.ExponentialBackoffRetryAttribute)
2026-12-18T16:19:43.4379737Z 2026-12-18T11:19:43: File 'Worker.Extensions.Abstractions/src/ExponentialBackoffRetryAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.4380305Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Abstractions_ExponentialBackoffRetryAttribute.html'
2026-12-18T16:19:43.4394343Z 2026-12-18T11:19:43: Creating report 271/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions, Class: Microsoft.Azure.Functions.Worker.Extensions.Abstractions.BindingAttribute)
2026-12-18T16:19:43.4395285Z 2026-12-18T11:19:43: File 'Worker.Extensions.Abstractions/src/BindingAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.4395980Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Abstractions_BindingAttribute.html'
2026-12-18T16:19:43.4423527Z 2026-12-18T11:19:43: Creating report 272/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions, Class: Microsoft.Azure.Functions.Worker.Extensions.Abstractions.BindingCapabilitiesAttribute)
2026-12-18T16:19:43.4423866Z 2026-12-18T11:19:43: File 'Worker.Extensions.Abstractions/src/BindingCapabilitiesAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.4426020Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Abstractions_BindingCapabilitiesAttribute.html'
2026-12-18T16:19:43.4436538Z 2026-12-18T11:19:43: Creating report 273/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions, Class: Microsoft.Azure.Functions.Worker.Extensions.Abstractions.BindingPropertyNameAttribute)
2026-12-18T16:19:43.4437054Z 2026-12-18T11:19:43: File 'Worker.Extensions.Abstractions/src/BindingPropertyNameAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.4437440Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Abstractions_BindingPropertyNameAttribute.html'
2026-12-18T16:19:43.4449005Z 2026-12-18T11:19:43: Creating report 274/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions, Class: Microsoft.Azure.Functions.Worker.Extensions.Abstractions.DefaultValueAttribute)
2026-12-18T16:19:43.4449819Z 2026-12-18T11:19:43: File 'Worker.Extensions.Abstractions/src/DefaultValueAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.4450452Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Abstractions_DefaultValueAttribute.html'
2026-12-18T16:19:43.4462814Z 2026-12-18T11:19:43: Creating report 275/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions, Class: Microsoft.Azure.Functions.Worker.Extensions.Abstractions.ExtensionInformationAttribute)
2026-12-18T16:19:43.4463647Z 2026-12-18T11:19:43: File 'Worker.Extensions.Abstractions/src/ExtensionInformationAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.4464221Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Abstractions_ExtensionInformationAttribute.html'
2026-12-18T16:19:43.4476489Z 2026-12-18T11:19:43: Creating report 276/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions, Class: Microsoft.Azure.Functions.Worker.Extensions.Abstractions.InputBindingAttribute)
2026-12-18T16:19:43.4477360Z 2026-12-18T11:19:43: File 'Worker.Extensions.Abstractions/src/InputBindingAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.4477749Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Abstractions_InputBindingAttribute.html'
2026-12-18T16:19:43.4486597Z 2026-12-18T11:19:43: Creating report 277/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions, Class: Microsoft.Azure.Functions.Worker.Extensions.Abstractions.OutputBindingAttribute)
2026-12-18T16:19:43.4487145Z 2026-12-18T11:19:43: File 'Worker.Extensions.Abstractions/src/OutputBindingAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.4487552Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Abstractions_OutputBindingAttribute.html'
2026-12-18T16:19:43.4497918Z 2026-12-18T11:19:43: Creating report 278/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions, Class: Microsoft.Azure.Functions.Worker.Extensions.Abstractions.TriggerBindingAttribute)
2026-12-18T16:19:43.4498316Z 2026-12-18T11:19:43: File 'Worker.Extensions.Abstractions/src/TriggerBindingAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.4498573Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Abstractions_TriggerBindingAttribute.html'
2026-12-18T16:19:43.4520337Z 2026-12-18T11:19:43: Creating report 279/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions, Class: Microsoft.Azure.Functions.Worker.FixedDelayRetryAttribute)
2026-12-18T16:19:43.4520684Z 2026-12-18T11:19:43: File 'Worker.Extensions.Abstractions/src/FixedDelayRetryAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.4521125Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Abstractions_FixedDelayRetryAttribute.html'
2026-12-18T16:19:43.4521702Z 2026-12-18T11:19:43: Creating report 280/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions, Class: Microsoft.Azure.Functions.Worker.FunctionAttribute)
2026-12-18T16:19:43.4521986Z 2026-12-18T11:19:43: File 'Worker.Extensions.Abstractions/src/FunctionAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.4522230Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Abstractions_FunctionAttribute.html'
2026-12-18T16:19:43.4528342Z 2026-12-18T11:19:43: Creating report 281/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Abstractions, Class: Microsoft.Azure.Functions.Worker.RetryAttribute)
2026-12-18T16:19:43.4528698Z 2026-12-18T11:19:43: File 'Worker.Extensions.Abstractions/src/RetryAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.4530107Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Abstractions_RetryAttribute.html'
2026-12-18T16:19:43.4540704Z 2026-12-18T11:19:43: Creating report 282/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.ActivityTriggerAttribute)
2026-12-18T16:19:43.4541067Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/ActivityTriggerAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.4541325Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_ActivityTriggerAttribute.html'
2026-12-18T16:19:43.4548483Z 2026-12-18T11:19:43: Creating report 283/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.DurableClientAttribute)
2026-12-18T16:19:43.4549476Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/DurableClientAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.4550107Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableClientAttribute.html'
2026-12-18T16:19:43.4566185Z 2026-12-18T11:19:43: Creating report 284/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.DurableTaskClientExtensions)
2026-12-18T16:19:43.4566810Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/DurableTaskClientExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.4567073Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableTaskClientExtensions.html'
2026-12-18T16:19:43.4570630Z 2026-12-18T11:19:43: Creating report 285/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.EntityTriggerAttribute)
2026-12-18T16:19:43.4572032Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/EntityTriggerAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.4572334Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_EntityTriggerAttribute.html'
2026-12-18T16:19:43.4580938Z 2026-12-18T11:19:43: Creating report 286/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.ActivityInputConverter)
2026-12-18T16:19:43.4581289Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/ActivityInputConverter.cs' does not exist (any more).
2026-12-18T16:19:43.4581530Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_ActivityInputConverter.html'
2026-12-18T16:19:43.4594684Z 2026-12-18T11:19:43: Creating report 287/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.DurableTaskClientConverter)
2026-12-18T16:19:43.4595019Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/DurableTaskClientConverter.cs' does not exist (any more).
2026-12-18T16:19:43.4595286Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableTaskClientConverter.html'
2026-12-18T16:19:43.4604849Z 2026-12-18T11:19:43: Creating report 288/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.DurableTaskExtensionStartup)
2026-12-18T16:19:43.4605168Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/DurableTaskExtensionStartup.cs' does not exist (any more).
2026-12-18T16:19:43.4606565Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableTaskExtensionStartup.html'
2026-12-18T16:19:43.4613535Z 2026-12-18T11:19:43: Creating report 289/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.DurableTaskFunctionsMiddleware)
2026-12-18T16:19:43.4614155Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/DurableTaskFunctionsMiddleware.cs' does not exist (any more).
2026-12-18T16:19:43.4614594Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableTaskFunctionsMiddleware.html'
2026-12-18T16:19:43.4621164Z 2026-12-18T11:19:43: Creating report 290/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.Exceptions.DurableSerializationException)
2026-12-18T16:19:43.4621734Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/Exceptions/DurableSerializationException.cs' does not exist (any more).
2026-12-18T16:19:43.4622177Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableSerializationException.html'
2026-12-18T16:19:43.4631907Z 2026-12-18T11:19:43: Creating report 291/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.Execution.DurableFunctionExecutor)
2026-12-18T16:19:43.4633321Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/Execution/DurableFunctionExecutor.Activity.cs' does not exist (any more).
2026-12-18T16:19:43.4633955Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/Execution/DurableFunctionExecutor.cs' does not exist (any more).
2026-12-18T16:19:43.4634376Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/Execution/DurableFunctionExecutor.Entity.cs' does not exist (any more).
2026-12-18T16:19:43.4634812Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/Execution/DurableFunctionExecutor.Orchestration.cs' does not exist (any more).
2026-12-18T16:19:43.4635239Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableFunctionExecutor.html'
2026-12-18T16:19:43.4640810Z 2026-12-18T11:19:43: Creating report 292/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.Execution.DurableFunctionMetadata)
2026-12-18T16:19:43.4641376Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/Execution/DurableFunctionMetadata.cs' does not exist (any more).
2026-12-18T16:19:43.4641812Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableFunctionMetadata.html'
2026-12-18T16:19:43.4649859Z 2026-12-18T11:19:43: Creating report 293/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.Execution.DurableMetadataTransformer)
2026-12-18T16:19:43.4650469Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/Execution/DurableMetadataTransformer.cs' does not exist (any more).
2026-12-18T16:19:43.4650919Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableMetadataTransformer.html'
2026-12-18T16:19:43.4672378Z 2026-12-18T11:19:43: Creating report 294/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.Execution.DurableTaskRegistryExtensions)
2026-12-18T16:19:43.4673557Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/Execution/DurableTaskRegistryExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.4674172Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableTaskRegistryExtensions.html'
2026-12-18T16:19:43.4674876Z 2026-12-18T11:19:43: Creating report 295/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.Execution.DurableWorkerBuilderExtensions)
2026-12-18T16:19:43.4675592Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/Execution/DurableWorkerBuilderExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.4676284Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableWorkerBuilderExtensions.html'
2026-12-18T16:19:43.4676988Z 2026-12-18T11:19:43: Creating report 296/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.Execution.WrapperOrchestrator)
2026-12-18T16:19:43.4677676Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/Execution/WrapperOrchestrator.cs' does not exist (any more).
2026-12-18T16:19:43.4678252Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_WrapperOrchestrator.html'
2026-12-18T16:19:43.4681991Z 2026-12-18T11:19:43: Creating report 297/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.FunctionContextExtensions)
2026-12-18T16:19:43.4682330Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/FunctionContextExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.4682835Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_FunctionContextExtensions.html'
2026-12-18T16:19:43.4690522Z 2026-12-18T11:19:43: Creating report 298/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.FunctionsDurableClientProvider)
2026-12-18T16:19:43.4691684Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/FunctionsDurableClientProvider.cs' does not exist (any more).
2026-12-18T16:19:43.4692262Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/FunctionsDurableClientProvider.net6.cs' does not exist (any more).
2026-12-18T16:19:43.4692854Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_FunctionsDurableClientProvider.html'
2026-12-18T16:19:43.4700229Z 2026-12-18T11:19:43: Creating report 299/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.FunctionsOrchestrationContext)
2026-12-18T16:19:43.4700729Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/FunctionsOrchestrationContext.cs' does not exist (any more).
2026-12-18T16:19:43.4701095Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/FunctionsOrchestrationContext.EntityFeature.cs' does not exist (any more).
2026-12-18T16:19:43.4701435Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/FunctionsOrchestrationContext.InputConverter.cs' does not exist (any more).
2026-12-18T16:19:43.4701769Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_FunctionsOrchestrationContext.html'
2026-12-18T16:19:43.4719039Z 2026-12-18T11:19:43: Creating report 300/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.FunctionsOrchestrator)
2026-12-18T16:19:43.4719484Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/Execution/FunctionsOrchestrator.cs' does not exist (any more).
2026-12-18T16:19:43.4719798Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_FunctionsOrchestrator.html'
2026-12-18T16:19:43.4720173Z 2026-12-18T11:19:43: Creating report 301/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.Http.DurableHttpRequest)
2026-12-18T16:19:43.4720524Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/HTTP/DurableHttpRequest.cs' does not exist (any more).
2026-12-18T16:19:43.4720816Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableHttpRequest.html'
2026-12-18T16:19:43.4726732Z 2026-12-18T11:19:43: Creating report 302/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.Http.DurableHttpResponse)
2026-12-18T16:19:43.4727187Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/HTTP/DurableHttpResponse.cs' does not exist (any more).
2026-12-18T16:19:43.4727506Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_DurableHttpResponse.html'
2026-12-18T16:19:43.4734281Z 2026-12-18T11:19:43: Creating report 303/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.Http.HttpHeadersConverter)
2026-12-18T16:19:43.4739928Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/HTTP/HttpHeadersConverter.cs' does not exist (any more).
2026-12-18T16:19:43.4740619Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_HttpHeadersConverter.html'
2026-12-18T16:19:43.4742616Z 2026-12-18T11:19:43: Creating report 304/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.Http.HttpMethodConverter)
2026-12-18T16:19:43.4744045Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/HTTP/HttpMethodConverter.cs' does not exist (any more).
2026-12-18T16:19:43.4744377Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_HttpMethodConverter.html'
2026-12-18T16:19:43.4763237Z 2026-12-18T11:19:43: Creating report 305/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.Http.HttpRetryOptions)
2026-12-18T16:19:43.4763591Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/HTTP/HttpRetryOptions.cs' does not exist (any more).
2026-12-18T16:19:43.4764868Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_HttpRetryOptions.html'
2026-12-18T16:19:43.4789404Z 2026-12-18T11:19:43: Creating report 306/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.InvocationIdCallInvoker)
2026-12-18T16:19:43.4790695Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/InvocationIdCallInvoker.cs' does not exist (any more).
2026-12-18T16:19:43.4790972Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_InvocationIdCallInvoker.html'
2026-12-18T16:19:43.4814309Z 2026-12-18T11:19:43: Creating report 307/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.ManagedIdentityOptions)
2026-12-18T16:19:43.4815019Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/ManagedIdentityOptions.cs' does not exist (any more).
2026-12-18T16:19:43.4815436Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_ManagedIdentityOptions.html'
2026-12-18T16:19:43.4831246Z 2026-12-18T11:19:43: Creating report 308/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.ManagedIdentityTokenSource)
2026-12-18T16:19:43.4831635Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/ManagedIdentityTokenSource.cs' does not exist (any more).
2026-12-18T16:19:43.4831903Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_ManagedIdentityTokenSource.html'
2026-12-18T16:19:43.4845683Z 2026-12-18T11:19:43: Creating report 309/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.ObjectConverterShim)
2026-12-18T16:19:43.4846063Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/ObjectConverterShim.cs' does not exist (any more).
2026-12-18T16:19:43.4848339Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_ObjectConverterShim.html'
2026-12-18T16:19:43.4863087Z 2026-12-18T11:19:43: Creating report 310/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.OrchestrationInputConverter)
2026-12-18T16:19:43.4863425Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/OrchestrationInputConverter.cs' does not exist (any more).
2026-12-18T16:19:43.4863680Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_OrchestrationInputConverter.html'
2026-12-18T16:19:43.4881363Z 2026-12-18T11:19:43: Creating report 311/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.TaskFailureDetailsConverter)
2026-12-18T16:19:43.4882468Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/TaskFailureDetailsConverter.cs' does not exist (any more).
2026-12-18T16:19:43.4883308Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_TaskFailureDetailsConverter.html'
2026-12-18T16:19:43.4905068Z 2026-12-18T11:19:43: Creating report 312/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.TokenSource)
2026-12-18T16:19:43.4905561Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/TokenSource.cs' does not exist (any more).
2026-12-18T16:19:43.4906446Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_TokenSource.html'
2026-12-18T16:19:43.4914898Z 2026-12-18T11:19:43: Creating report 313/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.Extensions.DurableTask.TokenSourceConverter)
2026-12-18T16:19:43.4915203Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/TokenSourceConverter.cs' does not exist (any more).
2026-12-18T16:19:43.4915453Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_TokenSourceConverter.html'
2026-12-18T16:19:43.4924563Z 2026-12-18T11:19:43: Creating report 314/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.FunctionsDurableTaskClient)
2026-12-18T16:19:43.4939221Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/FunctionsDurableTaskClient.cs' does not exist (any more).
2026-12-18T16:19:43.4939529Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_FunctionsDurableTaskClient.html'
2026-12-18T16:19:43.4939814Z 2026-12-18T11:19:43: Creating report 315/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.FunctionsWorkerApplicationBuilderExtensions)
2026-12-18T16:19:43.4940095Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/FunctionsWorkerApplicationBuilderExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.4940351Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurablctionsWorkerApplicationBuilderExtensions.html'
2026-12-18T16:19:43.4950870Z 2026-12-18T11:19:43: Creating report 316/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.HttpManagementPayload)
2026-12-18T16:19:43.4951183Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/HttpManagementPayload.cs' does not exist (any more).
2026-12-18T16:19:43.4951623Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_HttpManagementPayload.html'
2026-12-18T16:19:43.4964192Z 2026-12-18T11:19:43: Creating report 317/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.OrchestrationTriggerAttribute)
2026-12-18T16:19:43.4964520Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/OrchestrationTriggerAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.4964781Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_OrchestrationTriggerAttribute.html'
2026-12-18T16:19:43.4995341Z 2026-12-18T11:19:43: Creating report 318/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.Azure.Functions.Worker.TaskEntityDispatcher)
2026-12-18T16:19:43.4995843Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/TaskEntityDispatcher.cs' does not exist (any more).
2026-12-18T16:19:43.4996169Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurableTask_TaskEntityDispatcher.html'
2026-12-18T16:19:43.4996448Z 2026-12-18T11:19:43: Creating report 319/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.DurableTask, Class: Microsoft.DurableTask.TaskOrchestrationContextExtensionMethods)
2026-12-18T16:19:43.4996731Z 2026-12-18T11:19:43: File 'src/Worker.Extensions.DurableTask/TaskOrchestrationContextExtensionMethods.cs' does not exist (any more).
2026-12-18T16:19:43.4997999Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.DurablTaskOrchestrationContextExtensionMethods.html'
2026-12-18T16:19:43.5003927Z 2026-12-18T11:19:43: Creating report 320/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.Converters.FromBodyConverter)
2026-12-18T16:19:43.5004826Z 2026-12-18T11:19:43: File 'Worker.Extensions.Http/src/FromBodyConverter.cs' does not exist (any more).
2026-12-18T16:19:43.5005210Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http_FromBodyConverter.html'
2026-12-18T16:19:43.5015311Z 2026-12-18T11:19:43: Creating report 321/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.DefaultFromBodyConversionFeature)
2026-12-18T16:19:43.5016741Z 2026-12-18T11:19:43: File 'Worker.Extensions.Http/src/DefaultFromBodyConversionFeature.cs' does not exist (any more).
2026-12-18T16:19:43.5017040Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http_DefaultFromBodyConversionFeature.html'
2026-12-18T16:19:43.5028217Z 2026-12-18T11:19:43: Creating report 322/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.KeyValuePairExtensions)
2026-12-18T16:19:43.5028559Z 2026-12-18T11:19:43: File 'Worker.Extensions.Http/src/KeyValuePairExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.5028841Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http_KeyValuePairExtensions.html'
2026-12-18T16:19:43.5038294Z 2026-12-18T11:19:43: Creating report 323/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http, Class: Microsoft.Azure.Functions.Worker.Http.FromBodyAttribute)
2026-12-18T16:19:43.5038683Z 2026-12-18T11:19:43: File 'Worker.Extensions.Http/src/FromBodyAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.5038952Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http_FromBodyAttribute.html'
2026-12-18T16:19:43.5049832Z 2026-12-18T11:19:43: Creating report 324/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http, Class: Microsoft.Azure.Functions.Worker.HttpTriggerAttribute)
2026-12-18T16:19:43.5050316Z 2026-12-18T11:19:43: File 'Worker.Extensions.Http/src/HttpTriggerAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.5050656Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http_HttpTriggerAttribute.html'
2026-12-18T16:19:43.5063553Z 2026-12-18T11:19:43: Creating report 325/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.AspNetCore.Http.FunctionsHttpContextExtensions)
2026-12-18T16:19:43.5064242Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/AspNetMiddleware/FunctionsHttpContextExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.5064771Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_FunctionsHttpContextExtensions.html'
2026-12-18T16:19:43.5073892Z 2026-12-18T11:19:43: Creating report 326/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Builder.FunctionsApplicationBuilderAspNetCoreExtensions)
2026-12-18T16:19:43.5074737Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/FunctionsApplicationBuilderAspNetCoreExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.5075347Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AnsApplicationBuilderAspNetCoreExtensions.html'
2026-12-18T16:19:43.5084987Z 2026-12-18T11:19:43: Creating report 327/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.AspNetCoreHttpHeadersCollection)
2026-12-18T16:19:43.5086505Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/HttpDataModel/AspNetCoreHttpHeadersCollection.cs' does not exist (any more).
2026-12-18T16:19:43.5087132Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_AspNetCoreHttpHeadersCollection.html'
2026-12-18T16:19:43.5101857Z 2026-12-18T11:19:43: Creating report 328/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.AspNetCoreHttpRequestData)
2026-12-18T16:19:43.5107956Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/HttpDataModel/AspNetCoreHttpRequestData.cs' does not exist (any more).
2026-12-18T16:19:43.5108354Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_AspNetCoreHttpRequestData.html'
2026-12-18T16:19:43.5111144Z 2026-12-18T11:19:43: Creating report 329/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.AspNetCoreHttpRequestDataFeature)
2026-12-18T16:19:43.5111554Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/HttpDataModel/AspNetCoreHttpRequestDataFeature.cs' does not exist (any more).
2026-12-18T16:19:43.5113736Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_AspNetCoreHttpRequestDataFeature.html'
2026-12-18T16:19:43.5122498Z 2026-12-18T11:19:43: Creating report 330/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.AspNetCoreHttpRequestHeadersCollection)
2026-12-18T16:19:43.5122950Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/HttpDataModel/AspNetCoreHttpHeadersCollection.cs' does not exist (any more).
2026-12-18T16:19:43.5123265Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.Ae_AspNetCoreHttpRequestHeadersCollection.html'
2026-12-18T16:19:43.5142579Z 2026-12-18T11:19:43: Creating report 331/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.AspNetCoreHttpResponseData)
2026-12-18T16:19:43.5143026Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/HttpDataModel/AspNetCoreHttpResponseData.cs' does not exist (any more).
2026-12-18T16:19:43.5143337Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_AspNetCoreHttpResponseData.html'
2026-12-18T16:19:43.5147432Z 2026-12-18T11:19:43: Creating report 332/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.AspNetCoreHttpResponseHeadersCollection)
2026-12-18T16:19:43.5148106Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/HttpDataModel/AspNetCoreHttpHeadersCollection.cs' does not exist (any more).
2026-12-18T16:19:43.5148602Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.A_AspNetCoreHttpResponseHeadersCollection.html'
2026-12-18T16:19:43.5173328Z 2026-12-18T11:19:43: Creating report 333/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.AspNetCoreResponseCookies)
2026-12-18T16:19:43.5173731Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/HttpDataModel/AspNetCoreResponseCookies.cs' does not exist (any more).
2026-12-18T16:19:43.5174011Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_AspNetCoreResponseCookies.html'
2026-12-18T16:19:43.5174314Z 2026-12-18T11:19:43: Creating report 334/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.AspNetMiddleware.FunctionsEndpointDataSource)
2026-12-18T16:19:43.5174865Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/AspNetMiddleware/FunctionsEndpointDataSource.cs' does not exist (any more).
2026-12-18T16:19:43.5175141Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_FunctionsEndpointDataSource.html'
2026-12-18T16:19:43.5186734Z 2026-12-18T11:19:43: Creating report 335/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.ContextReference)
2026-12-18T16:19:43.5187152Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/Coordinator/ContextReference.cs' does not exist (any more).
2026-12-18T16:19:43.5187438Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_ContextReference.html'
2026-12-18T16:19:43.5195390Z 2026-12-18T11:19:43: Creating report 336/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.DefaultHttpCoordinator)
2026-12-18T16:19:43.5195795Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/Coordinator/DefaultHttpCoordinator.cs' does not exist (any more).
2026-12-18T16:19:43.5196097Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_DefaultHttpCoordinator.html'
2026-12-18T16:19:43.5206365Z 2026-12-18T11:19:43: Creating report 337/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.FromBodyConversionFeature)
2026-12-18T16:19:43.5207384Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/FromBodyConversionFeature.cs' does not exist (any more).
2026-12-18T16:19:43.5210258Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_FromBodyConversionFeature.html'
2026-12-18T16:19:43.5219982Z 2026-12-18T11:19:43: Creating report 338/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.FunctionHttpBinding)
2026-12-18T16:19:43.5220380Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/AspNetMiddleware/FunctionHttpBinding.cs' does not exist (any more).
2026-12-18T16:19:43.5220660Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_FunctionHttpBinding.html'
2026-12-18T16:19:43.5231798Z 2026-12-18T11:19:43: Creating report 339/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.FunctionsHttpProxyingMiddleware)
2026-12-18T16:19:43.5232832Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/FunctionsMiddleware/FunctionsHttpProxyingMiddleware.cs' does not exist (any more).
2026-12-18T16:19:43.5233568Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_FunctionsHttpProxyingMiddleware.html'
2026-12-18T16:19:43.5243208Z 2026-12-18T11:19:43: Creating report 340/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.HostJsonExtensionHttpModel)
2026-12-18T16:19:43.5243810Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/AspNetMiddleware/HostJsonModel.cs' does not exist (any more).
2026-12-18T16:19:43.5244193Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_HostJsonExtensionHttpModel.html'
2026-12-18T16:19:43.5254188Z 2026-12-18T11:19:43: Creating report 341/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.HostJsonExtensionModel)
2026-12-18T16:19:43.5254864Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/AspNetMiddleware/HostJsonModel.cs' does not exist (any more).
2026-12-18T16:19:43.5255193Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_HostJsonExtensionModel.html'
2026-12-18T16:19:43.5269442Z 2026-12-18T11:19:43: Creating report 342/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.HostJsonModel)
2026-12-18T16:19:43.5270229Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/AspNetMiddleware/HostJsonModel.cs' does not exist (any more).
2026-12-18T16:19:43.5270765Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_HostJsonModel.html'
2026-12-18T16:19:43.5277383Z 2026-12-18T11:19:43: Creating report 343/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.HttpContextConverter)
2026-12-18T16:19:43.5277916Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/HttpContextConverter.cs' does not exist (any more).
2026-12-18T16:19:43.5278835Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_HttpContextConverter.html'
2026-12-18T16:19:43.5288844Z 2026-12-18T11:19:43: Creating report 344/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.HttpUriProvider)
2026-12-18T16:19:43.5289210Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/HttpUriProvider.cs' does not exist (any more).
2026-12-18T16:19:43.5289472Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_HttpUriProvider.html'
2026-12-18T16:19:43.5304086Z 2026-12-18T11:19:43: Creating report 345/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.Infrastructure.ExtensionTrace)
2026-12-18T16:19:43.5304490Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/Infrastructure/ExtensionTrace.cs' does not exist (any more).
2026-12-18T16:19:43.5304777Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/Infrastructure/ExtensionTrace.General.cs' does not exist (any more).
2026-12-18T16:19:43.5305113Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/obj/release/net8.0/Microsoft.Extensions.Logging.Generators/Microsoft.Extensions.Logging.Generators.LoggerMessageGenerator/LoggerMessage.g.cs' does not exist (any more).
2026-12-18T16:19:43.5305427Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_ExtensionTrace.html'
2026-12-18T16:19:43.5323444Z 2026-12-18T11:19:43: Creating report 346/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.Utilities)
2026-12-18T16:19:43.5325971Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/Utilities.cs' does not exist (any more).
2026-12-18T16:19:43.5326672Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_Utilities.html'
2026-12-18T16:19:43.5340389Z 2026-12-18T11:19:43: Creating report 347/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore.WorkerRequestServicesMiddleware)
2026-12-18T16:19:43.5341260Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/AspNetMiddleware/WorkerRequestServicesMiddleware.cs' does not exist (any more).
2026-12-18T16:19:43.5341981Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_WorkerRequestServicesMiddleware.html'
2026-12-18T16:19:43.5346018Z 2026-12-18T11:19:43: Creating report 348/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.FunctionContextExtensions)
2026-12-18T16:19:43.5346424Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/FunctionContext/FunctionContextExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.5347002Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_FunctionContextExtensions.html'
2026-12-18T16:19:43.5358753Z 2026-12-18T11:19:43: Creating report 349/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Azure.Functions.Worker.WorkerBuilderExtensions)
2026-12-18T16:19:43.5359110Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/WorkerBuilderExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.5359363Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_WorkerBuilderExtensions.html'
2026-12-18T16:19:43.5384776Z 2026-12-18T11:19:43: Creating report 350/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore, Class: Microsoft.Extensions.Hosting.FunctionsHostBuilderExtensions)
2026-12-18T16:19:43.5385500Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Http.AspNetCore/src/FunctionsHostBuilderExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.5386111Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore_FunctionsHostBuilderExtensions.html'
2026-12-18T16:19:43.5400870Z 2026-12-18T11:19:43: Creating report 351/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues, Class: Microsoft.Azure.Functions.Worker.Extensions.ConfigurationExtensions)
2026-12-18T16:19:43.5401324Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Shared/Configuration/ConfigurationExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.5401756Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues_ConfigurationExtensions.html'
2026-12-18T16:19:43.5447624Z 2026-12-18T11:19:43: Creating report 352/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues, Class: Microsoft.Azure.Functions.Worker.Extensions.InvalidBindingSourceException)
2026-12-18T16:19:43.5449082Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Shared/Exceptions/InvalidBindingSourceException.cs' does not exist (any more).
2026-12-18T16:19:43.5449833Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues_InvalidBindingSourceException.html'
2026-12-18T16:19:43.5450478Z 2026-12-18T11:19:43: Creating report 353/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues, Class: Microsoft.Azure.Functions.Worker.Extensions.InvalidContentTypeException)
2026-12-18T16:19:43.5451114Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Shared/Exceptions/InvalidContentTypeException.cs' does not exist (any more).
2026-12-18T16:19:43.5452307Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues_InvalidContentTypeException.html'
2026-12-18T16:19:43.5453041Z 2026-12-18T11:19:43: Creating report 354/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues, Class: Microsoft.Azure.Functions.Worker.Extensions.ParameterBinder)
2026-12-18T16:19:43.5454118Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Shared/Reflection/ParameterBinder.cs' does not exist (any more).
2026-12-18T16:19:43.5454703Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues_ParameterBinder.html'
2026-12-18T16:19:43.5455320Z 2026-12-18T11:19:43: Creating report 355/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues, Class: Microsoft.Azure.Functions.Worker.Extensions.TypeExtensions)
2026-12-18T16:19:43.5456796Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Shared/Reflection/TypeExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.5457355Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues_TypeExtensions.html'
2026-12-18T16:19:43.5463847Z 2026-12-18T11:19:43: Creating report 356/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues, Class: Microsoft.Azure.Functions.Worker.QueueConverterBase`1)
2026-12-18T16:19:43.5464477Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Storage.Queues/src/TypeConverters/QueueConverterBase.cs' does not exist (any more).
2026-12-18T16:19:43.5464738Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues_QueueConverterBase_1.html'
2026-12-18T16:19:43.5477604Z 2026-12-18T11:19:43: Creating report 357/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues, Class: Microsoft.Azure.Functions.Worker.QueueMessageBinaryDataConverter)
2026-12-18T16:19:43.5477973Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Storage.Queues/src/TypeConverters/QueueMessageBinaryDataConverter.cs' does not exist (any more).
2026-12-18T16:19:43.5478287Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues_QueueMessageBinaryDataConverter.html'
2026-12-18T16:19:43.5512562Z 2026-12-18T11:19:43: Creating report 358/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues, Class: Microsoft.Azure.Functions.Worker.QueueMessageConverter)
2026-12-18T16:19:43.5513200Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Storage.Queues/src/TypeConverters/QueueMessageConverter.cs' does not exist (any more).
2026-12-18T16:19:43.5513659Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues_QueueMessageConverter.html'
2026-12-18T16:19:43.5514128Z 2026-12-18T11:19:43: Creating report 359/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues, Class: Microsoft.Azure.Functions.Worker.QueueOutputAttribute)
2026-12-18T16:19:43.5514614Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Storage.Queues/src/QueueOutputAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.5515036Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues_QueueOutputAttribute.html'
2026-12-18T16:19:43.5515721Z 2026-12-18T11:19:43: Creating report 360/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues, Class: Microsoft.Azure.Functions.Worker.QueueTriggerAttribute)
2026-12-18T16:19:43.5516256Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Storage.Queues/src/QueueTriggerAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.5516676Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues_QueueTriggerAttribute.html'
2026-12-18T16:19:43.5524864Z 2026-12-18T11:19:43: Creating report 361/984 (Assembly: Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues, Class: Microsoft.Azure.Functions.Worker.Storage.Queues.QueueMessageJsonConverter)
2026-12-18T16:19:43.5525448Z 2026-12-18T11:19:43: File 'extensions/Worker.Extensions.Storage.Queues/src/JsonConverters/QueueMessageJsonConverter.cs' does not exist (any more).
2026-12-18T16:19:43.5526215Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues_QueueMessageJsonConverter.html'
2026-12-18T16:19:43.5543314Z 2026-12-18T11:19:43: Creating report 362/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: ClaimsIdentityRpcReflection)
2026-12-18T16:19:43.5543621Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/identity/ClaimsIdentityRpc.cs' does not exist (any more).
2026-12-18T16:19:43.5543865Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_ClaimsIdentityRpcReflection.html'
2026-12-18T16:19:43.5557025Z 2026-12-18T11:19:43: Creating report 363/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.DefaultFunctionMetadataProvider)
2026-12-18T16:19:43.5558865Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/FunctionMetadata/DefaultFunctionMetadataProvider.cs' does not exist (any more).
2026-12-18T16:19:43.5559413Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_DefaultFunctionMetadataProvider.html'
2026-12-18T16:19:43.5563944Z 2026-12-18T11:19:43: Creating report 364/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Definition.GrpcFunctionDefinition)
2026-12-18T16:19:43.5564526Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/Definition/GrpcFunctionDefinition.cs' does not exist (any more).
2026-12-18T16:19:43.5565007Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcFunctionDefinition.html'
2026-12-18T16:19:43.5575285Z 2026-12-18T11:19:43: Creating report 365/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Features.GrpcFunctionBindingsFeature)
2026-12-18T16:19:43.5577367Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/Features/GrpcFunctionBindingsFeature.cs' does not exist (any more).
2026-12-18T16:19:43.5578055Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcFunctionBindingsFeature.html'
2026-12-18T16:19:43.5592649Z 2026-12-18T11:19:43: Creating report 366/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.FunctionMetadata.FunctionMetadataRpcExtensions)
2026-12-18T16:19:43.5593290Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/FunctionMetadata/FunctionMetadataRpcExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.5593810Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_FunctionMetadataRpcExtensions.html'
2026-12-18T16:19:43.5607035Z 2026-12-18T11:19:43: Creating report 367/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.GrpcFunctionInvocation)
2026-12-18T16:19:43.5607851Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/GrpcFunctionInvocation.cs' does not exist (any more).
2026-12-18T16:19:43.5608358Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcFunctionInvocation.html'
2026-12-18T16:19:43.5636633Z 2026-12-18T11:19:43: Creating report 368/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.GrpcRetryContext)
2026-12-18T16:19:43.5637290Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/GrpcRetryContext.cs' does not exist (any more).
2026-12-18T16:19:43.5637682Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcRetryContext.html'
2026-12-18T16:19:43.5645071Z 2026-12-18T11:19:43: Creating report 369/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.GrpcWorkerClientFactory)
2026-12-18T16:19:43.5645413Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/GrpcWorkerClientFactory.cs' does not exist (any more).
2026-12-18T16:19:43.5645827Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcWorkerClientFactory.html'
2026-12-18T16:19:43.5665619Z 2026-12-18T11:19:43: Creating report 370/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.GrpcWorkerDiagnostics)
2026-12-18T16:19:43.5666007Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/Http/GrpcWorkerDiagnostics.cs' does not exist (any more).
2026-12-18T16:19:43.5666292Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcWorkerDiagnostics.html'
2026-12-18T16:19:43.5681806Z 2026-12-18T11:19:43: Creating report 371/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.BindingInfo)
2026-12-18T16:19:43.5682517Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.5696987Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_BindingInfo.html'
2026-12-18T16:19:43.5707353Z 2026-12-18T11:19:43: Creating report 372/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.CloseSharedMemoryResourcesRequest)
2026-12-18T16:19:43.5708530Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.5715004Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_CloseSharedMemoryResourcesRequest.html'
2026-12-18T16:19:43.5734506Z 2026-12-18T11:19:43: Creating report 373/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.CloseSharedMemoryResourcesResponse)
2026-12-18T16:19:43.5734852Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.5735113Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_CloseSharedMemoryResourcesResponse.html'
2026-12-18T16:19:43.5746177Z 2026-12-18T11:19:43: Creating report 374/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.CollectionBytes)
2026-12-18T16:19:43.5746739Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.5784135Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_CollectionBytes.html'
2026-12-18T16:19:43.5784946Z 2026-12-18T11:19:43: Creating report 375/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.CollectionDouble)
2026-12-18T16:19:43.5786164Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.5786787Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_CollectionDouble.html'
2026-12-18T16:19:43.5802878Z 2026-12-18T11:19:43: Creating report 376/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.CollectionModelBindingData)
2026-12-18T16:19:43.5803183Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.5828865Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_CollectionModelBindingData.html'
2026-12-18T16:19:43.5839058Z 2026-12-18T11:19:43: Creating report 377/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.CollectionSInt64)
2026-12-18T16:19:43.5839887Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.5854563Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_CollectionSInt64.html'
2026-12-18T16:19:43.5896412Z 2026-12-18T11:19:43: Creating report 378/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.CollectionString)
2026-12-18T16:19:43.5896808Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.6007997Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_CollectionString.html'
2026-12-18T16:19:43.6008831Z 2026-12-18T11:19:43: Creating report 379/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.FileChangeEventRequest)
2026-12-18T16:19:43.6018571Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.6019172Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_FileChangeEventRequest.html'
2026-12-18T16:19:43.6031098Z 2026-12-18T11:19:43: Creating report 380/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.FunctionEnvironmentReloadRequest)
2026-12-18T16:19:43.6031726Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.6038180Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_FunctionEnvironmentReloadRequest.html'
2026-12-18T16:19:43.6052614Z 2026-12-18T11:19:43: Creating report 381/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.FunctionEnvironmentReloadResponse)
2026-12-18T16:19:43.6053067Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.6062032Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_FunctionEnvironmentReloadResponse.html'
2026-12-18T16:19:43.6098221Z 2026-12-18T11:19:43: Creating report 382/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.FunctionLoadRequest)
2026-12-18T16:19:43.6100275Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.6121325Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_FunctionLoadRequest.html'
2026-12-18T16:19:43.6167205Z 2026-12-18T11:19:43: Creating report 383/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.FunctionLoadRequestCollection)
2026-12-18T16:19:43.6169912Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.6184829Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_FunctionLoadRequestCollection.html'
2026-12-18T16:19:43.6215442Z 2026-12-18T11:19:43: Creating report 384/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.FunctionLoadResponse)
2026-12-18T16:19:43.6216184Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.6229926Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_FunctionLoadResponse.html'
2026-12-18T16:19:43.6235435Z 2026-12-18T11:19:43: Creating report 385/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.FunctionLoadResponseCollection)
2026-12-18T16:19:43.6236814Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.6250867Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_FunctionLoadResponseCollection.html'
2026-12-18T16:19:43.6260320Z 2026-12-18T11:19:43: Creating report 386/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.FunctionMetadataResponse)
2026-12-18T16:19:43.6260677Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.6277751Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_FunctionMetadataResponse.html'
2026-12-18T16:19:43.6291315Z 2026-12-18T11:19:43: Creating report 387/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.FunctionRpc)
2026-12-18T16:19:43.6291785Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpcGrpc.cs' does not exist (any more).
2026-12-18T16:19:43.6292115Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_FunctionRpc.html'
2026-12-18T16:19:43.6311589Z 2026-12-18T11:19:43: Creating report 388/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.FunctionRpcReflection)
2026-12-18T16:19:43.6311908Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.6312420Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_FunctionRpcReflection.html'
2026-12-18T16:19:43.6363998Z 2026-12-18T11:19:43: Creating report 389/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.FunctionsMetadataRequest)
2026-12-18T16:19:43.6364803Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.6365367Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_FunctionsMetadataRequest.html'
2026-12-18T16:19:43.6365648Z 2026-12-18T11:19:43: Creating report 390/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.GrpcCollectionModelBindingData)
2026-12-18T16:19:43.6365915Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/GrpcCollectionModelBindingData.cs' does not exist (any more).
2026-12-18T16:19:43.6366159Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcCollectionModelBindingData.html'
2026-12-18T16:19:43.6366521Z 2026-12-18T11:19:43: Creating report 391/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.GrpcModelBindingData)
2026-12-18T16:19:43.6369823Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/GrpcModelBindingData.cs' does not exist (any more).
2026-12-18T16:19:43.6370201Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcModelBindingData.html'
2026-12-18T16:19:43.6372547Z 2026-12-18T11:19:43: Creating report 392/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.InvocationCancel)
2026-12-18T16:19:43.6373218Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.6509022Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_InvocationCancel.html'
2026-12-18T16:19:43.6518534Z 2026-12-18T11:19:43: Creating report 393/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.InvocationRequest)
2026-12-18T16:19:43.6519048Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.6536287Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_InvocationRequest.html'
2026-12-18T16:19:43.6549797Z 2026-12-18T11:19:43: Creating report 394/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.InvocationResponse)
2026-12-18T16:19:43.6550114Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.6569975Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_InvocationResponse.html'
2026-12-18T16:19:43.6580838Z 2026-12-18T11:19:43: Creating report 395/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.ModelBindingData)
2026-12-18T16:19:43.6581155Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.6616937Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_ModelBindingData.html'
2026-12-18T16:19:43.6627130Z 2026-12-18T11:19:43: Creating report 396/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.ParameterBinding)
2026-12-18T16:19:43.6633237Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.6652518Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_ParameterBinding.html'
2026-12-18T16:19:43.6662744Z 2026-12-18T11:19:43: Creating report 397/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.RetryContext)
2026-12-18T16:19:43.6664017Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.6687524Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_RetryContext.html'
2026-12-18T16:19:43.6696970Z 2026-12-18T11:19:43: Creating report 398/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.RpcException)
2026-12-18T16:19:43.6697790Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.6724990Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_RpcException.html'
2026-12-18T16:19:43.6748631Z 2026-12-18T11:19:43: Creating report 399/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.RpcFunctionMetadata)
2026-12-18T16:19:43.6749009Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/FunctionMetadata/RpcFunctionMetadata.cs' does not exist (any more).
2026-12-18T16:19:43.6749262Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.6762019Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_RpcFunctionMetadata.html'
2026-12-18T16:19:43.6775701Z 2026-12-18T11:19:43: Creating report 400/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.RpcHttp)
2026-12-18T16:19:43.6776127Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.6924882Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_RpcHttp.html'
2026-12-18T16:19:43.6937059Z 2026-12-18T11:19:43: Creating report 401/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.RpcHttpCookie)
2026-12-18T16:19:43.6937460Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/Http/RpcHttpCookie.cs' does not exist (any more).
2026-12-18T16:19:43.6937799Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.6954430Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_RpcHttpCookie.html'
2026-12-18T16:19:43.6969135Z 2026-12-18T11:19:43: Creating report 402/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.RpcLog)
2026-12-18T16:19:43.6969487Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.6984704Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_RpcLog.html'
2026-12-18T16:19:43.6995712Z 2026-12-18T11:19:43: Creating report 403/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.RpcRetryOptions)
2026-12-18T16:19:43.6996104Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/FunctionMetadata/RpcRetryOptions.cs' does not exist (any more).
2026-12-18T16:19:43.6996531Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.7042050Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_RpcRetryOptions.html'
2026-12-18T16:19:43.7055062Z 2026-12-18T11:19:43: Creating report 404/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.RpcSharedMemory)
2026-12-18T16:19:43.7056063Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.7069389Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_RpcSharedMemory.html'
2026-12-18T16:19:43.7078827Z 2026-12-18T11:19:43: Creating report 405/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.RpcTraceContext)
2026-12-18T16:19:43.7079613Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.7090842Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_RpcTraceContext.html'
2026-12-18T16:19:43.7112902Z 2026-12-18T11:19:43: Creating report 406/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.StartStream)
2026-12-18T16:19:43.7113636Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.7113953Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_StartStream.html'
2026-12-18T16:19:43.7114291Z 2026-12-18T11:19:43: Creating report 407/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.StatusResult)
2026-12-18T16:19:43.7114645Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.7115194Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/StatusResult.cs' does not exist (any more).
2026-12-18T16:19:43.7115467Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_StatusResult.html'
2026-12-18T16:19:43.7126046Z 2026-12-18T11:19:43: Creating report 408/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.StreamingMessage)
2026-12-18T16:19:43.7126516Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.7236851Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_StreamingMessage.html'
2026-12-18T16:19:43.7252075Z 2026-12-18T11:19:43: Creating report 409/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.TypedData)
2026-12-18T16:19:43.7252459Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.7264883Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_TypedData.html'
2026-12-18T16:19:43.7276897Z 2026-12-18T11:19:43: Creating report 410/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.WorkerActionResponse)
2026-12-18T16:19:43.7277241Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.7284169Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_WorkerActionResponse.html'
2026-12-18T16:19:43.7294974Z 2026-12-18T11:19:43: Creating report 411/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.WorkerHeartbeat)
2026-12-18T16:19:43.7295359Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.7305136Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_WorkerHeartbeat.html'
2026-12-18T16:19:43.7314582Z 2026-12-18T11:19:43: Creating report 412/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.WorkerInitRequest)
2026-12-18T16:19:43.7315045Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.7320814Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_WorkerInitRequest.html'
2026-12-18T16:19:43.7332237Z 2026-12-18T11:19:43: Creating report 413/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.WorkerInitResponse)
2026-12-18T16:19:43.7333123Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.7339142Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_WorkerInitResponse.html'
2026-12-18T16:19:43.7349960Z 2026-12-18T11:19:43: Creating report 414/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.WorkerMetadata)
2026-12-18T16:19:43.7350570Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.7366997Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_WorkerMetadata.html'
2026-12-18T16:19:43.7370778Z 2026-12-18T11:19:43: Creating report 415/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.WorkerStatusRequest)
2026-12-18T16:19:43.7371065Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.7378543Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_WorkerStatusRequest.html'
2026-12-18T16:19:43.7388275Z 2026-12-18T11:19:43: Creating report 416/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.WorkerStatusResponse)
2026-12-18T16:19:43.7389308Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.7400129Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_WorkerStatusResponse.html'
2026-12-18T16:19:43.7409614Z 2026-12-18T11:19:43: Creating report 417/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.WorkerTerminate)
2026-12-18T16:19:43.7409985Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.7421396Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_WorkerTerminate.html'
2026-12-18T16:19:43.7429028Z 2026-12-18T11:19:43: Creating report 418/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.WorkerWarmupRequest)
2026-12-18T16:19:43.7429397Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.7448973Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_WorkerWarmupRequest.html'
2026-12-18T16:19:43.7459298Z 2026-12-18T11:19:43: Creating report 419/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.Messages.WorkerWarmupResponse)
2026-12-18T16:19:43.7459717Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/FunctionRpc.cs' does not exist (any more).
2026-12-18T16:19:43.7480990Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_WorkerWarmupResponse.html'
2026-12-18T16:19:43.7492368Z 2026-12-18T11:19:43: Creating report 420/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.NativeHostIntegration.NativeLibraryLinux)
2026-12-18T16:19:43.7492866Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/NativeHostIntegration/Shim/NativeLibrary.Linux.cs' does not exist (any more).
2026-12-18T16:19:43.7493205Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_NativeLibraryLinux.html'
2026-12-18T16:19:43.7502159Z 2026-12-18T11:19:43: Creating report 421/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.NativeHostIntegration.NativeMethods)
2026-12-18T16:19:43.7502539Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/NativeHostIntegration/NativeMethods.cs' does not exist (any more).
2026-12-18T16:19:43.7502879Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_NativeMethods.html'
2026-12-18T16:19:43.7514972Z 2026-12-18T11:19:43: Creating report 422/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.NativeHostIntegration.NativeSafeHandle)
2026-12-18T16:19:43.7515891Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/NativeHostIntegration/NativeSafeHandle.cs' does not exist (any more).
2026-12-18T16:19:43.7516521Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_NativeSafeHandle.html'
2026-12-18T16:19:43.7522049Z 2026-12-18T11:19:43: Creating report 423/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.NativeHostIntegration.NativeWorkerClient)
2026-12-18T16:19:43.7525071Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/NativeHostIntegration/NativeWorkerClient.cs' does not exist (any more).
2026-12-18T16:19:43.7526065Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_NativeWorkerClient.html'
2026-12-18T16:19:43.7537718Z 2026-12-18T11:19:43: Creating report 424/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Grpc.NativeHostIntegration.NativeWorkerClientFactory)
2026-12-18T16:19:43.7538196Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/NativeHostIntegration/NativeWorkerClientFactory.cs' does not exist (any more).
2026-12-18T16:19:43.7538524Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_NativeWorkerClientFactory.html'
2026-12-18T16:19:43.7541638Z 2026-12-18T11:19:43: Creating report 425/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.GrpcBindingMetadata)
2026-12-18T16:19:43.7542099Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/Definition/GrpcBindingMetadata.cs' does not exist (any more).
2026-12-18T16:19:43.7542409Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcBindingMetadata.html'
2026-12-18T16:19:43.7550873Z 2026-12-18T11:19:43: Creating report 426/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.GrpcHostChannel)
2026-12-18T16:19:43.7551280Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/GrpcHostChannel.cs' does not exist (any more).
2026-12-18T16:19:43.7551585Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcHostChannel.html'
2026-12-18T16:19:43.7568940Z 2026-12-18T11:19:43: Creating report 427/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.GrpcHttpCookies)
2026-12-18T16:19:43.7569367Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/Http/GrpcHttpCookies.cs' does not exist (any more).
2026-12-18T16:19:43.7569664Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcHttpCookies.html'
2026-12-18T16:19:43.7572338Z 2026-12-18T11:19:43: Creating report 428/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.GrpcHttpRequestData)
2026-12-18T16:19:43.7572692Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/Http/GrpcHttpRequestData.cs' does not exist (any more).
2026-12-18T16:19:43.7573031Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcHttpRequestData.html'
2026-12-18T16:19:43.7584189Z 2026-12-18T11:19:43: Creating report 429/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.GrpcHttpResponseData)
2026-12-18T16:19:43.7588306Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/Http/GrpcHttpResponseData.cs' does not exist (any more).
2026-12-18T16:19:43.7588653Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcHttpResponseData.html'
2026-12-18T16:19:43.7590616Z 2026-12-18T11:19:43: Creating report 430/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.GrpcWorker)
2026-12-18T16:19:43.7590954Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/GrpcWorker.cs' does not exist (any more).
2026-12-18T16:19:43.7592542Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/System.Text.RegularExpressions.Generator/System.Text.RegularExpressions.Generator.RegexGenerator/RegexGenerator.g.cs' does not exist (any more).
2026-12-18T16:19:43.7604101Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcWorker.html'
2026-12-18T16:19:43.7604717Z 2026-12-18T11:19:43: Creating report 431/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.GrpcWorkerStartupOptions)
2026-12-18T16:19:43.7605071Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/GrpcStartupOptions.cs' does not exist (any more).
2026-12-18T16:19:43.7605380Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcWorkerStartupOptions.html'
2026-12-18T16:19:43.7612873Z 2026-12-18T11:19:43: Creating report 432/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Handlers.InvocationHandler)
2026-12-18T16:19:43.7613355Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/Handlers/InvocationHandler.cs' does not exist (any more).
2026-12-18T16:19:43.7771135Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_InvocationHandler.html'
2026-12-18T16:19:43.7781022Z 2026-12-18T11:19:43: Creating report 433/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Logging.GrpcFunctionsHostLogWriter)
2026-12-18T16:19:43.7781566Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/GrpcFunctionsHostLogWriter.cs' does not exist (any more).
2026-12-18T16:19:43.7781939Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcFunctionsHostLogWriter.html'
2026-12-18T16:19:43.7791652Z 2026-12-18T11:19:43: Creating report 434/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Azure.Functions.Worker.Rpc.RpcExtensions)
2026-12-18T16:19:43.7792128Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/RpcExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.7792451Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_RpcExtensions.html'
2026-12-18T16:19:43.7836095Z 2026-12-18T11:19:43: Creating report 435/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Extensions.DependencyInjection.GrpcServiceCollectionExtensions)
2026-12-18T16:19:43.7836476Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/GrpcServiceCollectionExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.7836710Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcServiceCollectionExtensions.html'
2026-12-18T16:19:43.7846682Z 2026-12-18T11:19:43: Creating report 436/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: Microsoft.Extensions.DependencyInjection.GrpcWorkerApplicationBuilderExtensions)
2026-12-18T16:19:43.7847756Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/Hosting/GrpcWorkerApplicationBuilderExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.7848994Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_GrpcWorkerApplicationBuilderExtensions.html'
2026-12-18T16:19:43.7869130Z 2026-12-18T11:19:43: Creating report 437/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: NullableBool)
2026-12-18T16:19:43.7869592Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/shared/NullableTypes.cs' does not exist (any more).
2026-12-18T16:19:43.7869918Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_NullableBool.html'
2026-12-18T16:19:43.7883929Z 2026-12-18T11:19:43: Creating report 438/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: NullableDouble)
2026-12-18T16:19:43.7884349Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/shared/NullableTypes.cs' does not exist (any more).
2026-12-18T16:19:43.7887005Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_NullableDouble.html'
2026-12-18T16:19:43.7905334Z 2026-12-18T11:19:43: Creating report 439/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: NullableString)
2026-12-18T16:19:43.7905988Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/shared/NullableTypes.cs' does not exist (any more).
2026-12-18T16:19:43.7907936Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_NullableString.html'
2026-12-18T16:19:43.7929204Z 2026-12-18T11:19:43: Creating report 440/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: NullableTimestamp)
2026-12-18T16:19:43.7929645Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/shared/NullableTypes.cs' does not exist (any more).
2026-12-18T16:19:43.7936449Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_NullableTimestamp.html'
2026-12-18T16:19:43.7945995Z 2026-12-18T11:19:43: Creating report 441/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: NullableTypesReflection)
2026-12-18T16:19:43.7947170Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/shared/NullableTypes.cs' does not exist (any more).
2026-12-18T16:19:43.7947698Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_NullableTypesReflection.html'
2026-12-18T16:19:43.7958498Z 2026-12-18T11:19:43: Creating report 442/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: RpcClaim)
2026-12-18T16:19:43.7959096Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/identity/ClaimsIdentityRpc.cs' does not exist (any more).
2026-12-18T16:19:43.7959832Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_RpcClaim.html'
2026-12-18T16:19:43.7978138Z 2026-12-18T11:19:43: Creating report 443/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: RpcClaimsIdentity)
2026-12-18T16:19:43.7978511Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/identity/ClaimsIdentityRpc.cs' does not exist (any more).
2026-12-18T16:19:43.7978755Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_RpcClaimsIdentity.html'
2026-12-18T16:19:43.7993625Z 2026-12-18T11:19:43: Creating report 444/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: System.Text.RegularExpressions.Generated)
2026-12-18T16:19:43.7994007Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/System.Text.RegularExpressions.Generator/System.Text.RegularExpressions.Generator.RegexGenerator/RegexGenerator.g.cs' does not exist (any more).
2026-12-18T16:19:43.7994315Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc_Generated.html'
2026-12-18T16:19:43.8013837Z 2026-12-18T11:19:43: Creating report 445/984 (Assembly: Microsoft.Azure.Functions.Worker.Grpc, Class: System.Text.RegularExpressions.Generated.<RegexGenerator_g>FC6CDC32D279694B59128A376167277B4F04431C7F132ADA7D700E1D1C0DE3D0F__FrameworkDescriptionRegex_0)
2026-12-18T16:19:43.8014477Z 2026-12-18T11:19:43: File 'src/DotNetWorker.Grpc/obj/Release/net10.0/System.Text.RegularExpressions.Generator/System.Text.RegularExpressions.Generator.RegexGenerator/RegexGenerator.g.cs' does not exist (any more).
2026-12-18T16:19:43.8015094Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.Grpc__RegexGenera1D1C0DE3D0F__FrameworkDescriptionRegex_0.html'
2026-12-18T16:19:43.8024730Z 2026-12-18T11:19:43: Creating report 446/984 (Assembly: Microsoft.Azure.Functions.Worker.OpenTelemetry, Class: Microsoft.Azure.Functions.Worker.OpenTelemetry.ConfigureFunctionsOpenTelemetry)
2026-12-18T16:19:43.8025057Z 2026-12-18T11:19:43: File 'src/DotNetWorker.OpenTelemetry/ConfigureFunctionsOpenTelemetry.cs' does not exist (any more).
2026-12-18T16:19:43.8025320Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.OpenTelemetry_ConfigureFunctionsOpenTelemetry.html'
2026-12-18T16:19:43.8041712Z 2026-12-18T11:19:43: Creating report 447/984 (Assembly: Microsoft.Azure.Functions.Worker.OpenTelemetry, Class: Microsoft.Azure.Functions.Worker.OpenTelemetry.DefaultBaggagePropagator)
2026-12-18T16:19:43.8042347Z 2026-12-18T11:19:43: File 'src/DotNetWorker.OpenTelemetry/DefaultBaggagePropagator.cs' does not exist (any more).
2026-12-18T16:19:43.8042596Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.OpenTelemetry_DefaultBaggagePropagator.html'
2026-12-18T16:19:43.8047021Z 2026-12-18T11:19:43: Creating report 448/984 (Assembly: Microsoft.Azure.Functions.Worker.OpenTelemetry, Class: Microsoft.Azure.Functions.Worker.OpenTelemetry.FunctionsResourceDetector)
2026-12-18T16:19:43.8047779Z 2026-12-18T11:19:43: File 'src/DotNetWorker.OpenTelemetry/FunctionsResourceDetector.cs' does not exist (any more).
2026-12-18T16:19:43.8048107Z 2026-12-18T11:19:43: Writing report file 'Microsoft.Azure.Functions.Worker.OpenTelemetry_FunctionsResourceDetector.html'
2026-12-18T16:19:43.8058600Z 2026-12-18T11:19:43: Creating report 449/984 (Assembly: Moq, Class: Moq.ActionObserver)
2026-12-18T16:19:43.8058948Z 2026-12-18T11:19:43: File 'src/Moq/ActionObserver.cs' does not exist (any more).
2026-12-18T16:19:43.8059231Z 2026-12-18T11:19:43: Writing report file 'Moq_ActionObserver.html'
2026-12-18T16:19:43.8067428Z 2026-12-18T11:19:43: Creating report 450/984 (Assembly: Moq, Class: Moq.AsInterface`1)
2026-12-18T16:19:43.8067771Z 2026-12-18T11:19:43: File 'src/Moq/AsInterface.cs' does not exist (any more).
2026-12-18T16:19:43.8068047Z 2026-12-18T11:19:43: Writing report file 'Moq_AsInterface_1.html'
2026-12-18T16:19:43.8077391Z 2026-12-18T11:19:43: Creating report 451/984 (Assembly: Moq, Class: Moq.Async.Awaitable)
2026-12-18T16:19:43.8077806Z 2026-12-18T11:19:43: File 'src/Moq/Async/Awaitable.cs' does not exist (any more).
2026-12-18T16:19:43.8078098Z 2026-12-18T11:19:43: Writing report file 'Moq_Awaitable.html'
2026-12-18T16:19:43.8089107Z 2026-12-18T11:19:43: Creating report 452/984 (Assembly: Moq, Class: Moq.Async.AwaitableFactory)
2026-12-18T16:19:43.8089442Z 2026-12-18T11:19:43: File 'src/Moq/Async/AwaitableFactory.cs' does not exist (any more).
2026-12-18T16:19:43.8089711Z 2026-12-18T11:19:43: Writing report file 'Moq_AwaitableFactory.html'
2026-12-18T16:19:43.8095189Z 2026-12-18T11:19:43: Creating report 453/984 (Assembly: Moq, Class: Moq.Async.AwaitableFactory`1)
2026-12-18T16:19:43.8101291Z 2026-12-18T11:19:43: File 'src/Moq/Async/AwaitableFactory`1.cs' does not exist (any more).
2026-12-18T16:19:43.8101582Z 2026-12-18T11:19:43: Writing report file 'Moq_AwaitableFactory_1.html'
2026-12-18T16:19:43.8112228Z 2026-12-18T11:19:43: Creating report 454/984 (Assembly: Moq, Class: Moq.Async.AwaitableFactory`2)
2026-12-18T16:19:43.8112553Z 2026-12-18T11:19:43: File 'src/Moq/Async/AwaitableFactory`2.cs' does not exist (any more).
2026-12-18T16:19:43.8112821Z 2026-12-18T11:19:43: Writing report file 'Moq_AwaitableFactory_2.html'
2026-12-18T16:19:43.8123743Z 2026-12-18T11:19:43: Creating report 455/984 (Assembly: Moq, Class: Moq.Async.AwaitExpression)
2026-12-18T16:19:43.8124000Z 2026-12-18T11:19:43: File 'src/Moq/Async/AwaitExpression.cs' does not exist (any more).
2026-12-18T16:19:43.8124223Z 2026-12-18T11:19:43: Writing report file 'Moq_AwaitExpression.html'
2026-12-18T16:19:43.8135111Z 2026-12-18T11:19:43: Creating report 456/984 (Assembly: Moq, Class: Moq.Async.TaskFactory)
2026-12-18T16:19:43.8135333Z 2026-12-18T11:19:43: File 'src/Moq/Async/TaskFactory.cs' does not exist (any more).
2026-12-18T16:19:43.8135531Z 2026-12-18T11:19:43: Writing report file 'Moq_TaskFactory.html'
2026-12-18T16:19:43.8144469Z 2026-12-18T11:19:43: Creating report 457/984 (Assembly: Moq, Class: Moq.Async.TaskFactory`1)
2026-12-18T16:19:43.8144834Z 2026-12-18T11:19:43: File 'src/Moq/Async/TaskFactory`1.cs' does not exist (any more).
2026-12-18T16:19:43.8145106Z 2026-12-18T11:19:43: Writing report file 'Moq_TaskFactory_1.html'
2026-12-18T16:19:43.8158410Z 2026-12-18T11:19:43: Creating report 458/984 (Assembly: Moq, Class: Moq.Async.ValueTaskFactory)
2026-12-18T16:19:43.8158722Z 2026-12-18T11:19:43: File 'src/Moq/Async/ValueTaskFactory.cs' does not exist (any more).
2026-12-18T16:19:43.8159390Z 2026-12-18T11:19:43: Writing report file 'Moq_ValueTaskFactory.html'
2026-12-18T16:19:43.8166775Z 2026-12-18T11:19:43: Creating report 459/984 (Assembly: Moq, Class: Moq.Async.ValueTaskFactory`1)
2026-12-18T16:19:43.8167054Z 2026-12-18T11:19:43: File 'src/Moq/Async/ValueTaskFactory`1.cs' does not exist (any more).
2026-12-18T16:19:43.8167556Z 2026-12-18T11:19:43: Writing report file 'Moq_ValueTaskFactory_1.html'
2026-12-18T16:19:43.8178136Z 2026-12-18T11:19:43: Creating report 460/984 (Assembly: Moq, Class: Moq.Behavior)
2026-12-18T16:19:43.8178547Z 2026-12-18T11:19:43: File 'src/Moq/Behavior.cs' does not exist (any more).
2026-12-18T16:19:43.8178779Z 2026-12-18T11:19:43: Writing report file 'Moq_Behavior.html'
2026-12-18T16:19:43.8183471Z 2026-12-18T11:19:43: Creating report 461/984 (Assembly: Moq, Class: Moq.Behaviors.Callback)
2026-12-18T16:19:43.8183719Z 2026-12-18T11:19:43: File 'src/Moq/Behaviors/Callback.cs' does not exist (any more).
2026-12-18T16:19:43.8183907Z 2026-12-18T11:19:43: Writing report file 'Moq_Callback.html'
2026-12-18T16:19:43.8207360Z 2026-12-18T11:19:43: Creating report 462/984 (Assembly: Moq, Class: Moq.Behaviors.NoOp)
2026-12-18T16:19:43.8208657Z 2026-12-18T11:19:43: File 'src/Moq/Behaviors/NoOp.cs' does not exist (any more).
2026-12-18T16:19:43.8209003Z 2026-12-18T11:19:43: Writing report file 'Moq_NoOp.html'
2026-12-18T16:19:43.8209412Z 2026-12-18T11:19:43: Creating report 463/984 (Assembly: Moq, Class: Moq.Behaviors.RaiseEvent)
2026-12-18T16:19:43.8209763Z 2026-12-18T11:19:43: File 'src/Moq/Behaviors/RaiseEvent.cs' does not exist (any more).
2026-12-18T16:19:43.8210084Z 2026-12-18T11:19:43: Writing report file 'Moq_RaiseEvent.html'
2026-12-18T16:19:43.8210421Z 2026-12-18T11:19:43: Creating report 464/984 (Assembly: Moq, Class: Moq.Behaviors.ReturnBase)
2026-12-18T16:19:43.8210759Z 2026-12-18T11:19:43: File 'src/Moq/Behaviors/ReturnBase.cs' does not exist (any more).
2026-12-18T16:19:43.8211327Z 2026-12-18T11:19:43: Writing report file 'Moq_ReturnBase.html'
2026-12-18T16:19:43.8217167Z 2026-12-18T11:19:43: Creating report 465/984 (Assembly: Moq, Class: Moq.Behaviors.ReturnBaseOrDefaultValue)
2026-12-18T16:19:43.8217711Z 2026-12-18T11:19:43: File 'src/Moq/Behaviors/ReturnBaseOrDefaultValue.cs' does not exist (any more).
2026-12-18T16:19:43.8218103Z 2026-12-18T11:19:43: Writing report file 'Moq_ReturnBaseOrDefaultValue.html'
2026-12-18T16:19:43.8249231Z 2026-12-18T11:19:43: Creating report 466/984 (Assembly: Moq, Class: Moq.Behaviors.ReturnComputedValue)
2026-12-18T16:19:43.8249578Z 2026-12-18T11:19:43: File 'src/Moq/Behaviors/ReturnComputedValue.cs' does not exist (any more).
2026-12-18T16:19:43.8249921Z 2026-12-18T11:19:43: Writing report file 'Moq_ReturnComputedValue.html'
2026-12-18T16:19:43.8250222Z 2026-12-18T11:19:43: Creating report 467/984 (Assembly: Moq, Class: Moq.Behaviors.ReturnValue)
2026-12-18T16:19:43.8250512Z 2026-12-18T11:19:43: File 'src/Moq/Behaviors/ReturnValue.cs' does not exist (any more).
2026-12-18T16:19:43.8250793Z 2026-12-18T11:19:43: Writing report file 'Moq_ReturnValue.html'
2026-12-18T16:19:43.8251081Z 2026-12-18T11:19:43: Creating report 468/984 (Assembly: Moq, Class: Moq.Behaviors.ThrowComputedException)
2026-12-18T16:19:43.8251386Z 2026-12-18T11:19:43: File 'src/Moq/Behaviors/ThrowComputedException.cs' does not exist (any more).
2026-12-18T16:19:43.8251684Z 2026-12-18T11:19:43: Writing report file 'Moq_ThrowComputedException.html'
2026-12-18T16:19:43.8251967Z 2026-12-18T11:19:43: Creating report 469/984 (Assembly: Moq, Class: Moq.Behaviors.ThrowException)
2026-12-18T16:19:43.8252257Z 2026-12-18T11:19:43: File 'src/Moq/Behaviors/ThrowException.cs' does not exist (any more).
2026-12-18T16:19:43.8252530Z 2026-12-18T11:19:43: Writing report file 'Moq_ThrowException.html'
2026-12-18T16:19:43.8259000Z 2026-12-18T11:19:43: Creating report 470/984 (Assembly: Moq, Class: Moq.Behaviors.VerifyInvocationCount)
2026-12-18T16:19:43.8269157Z 2026-12-18T11:19:43: File 'src/Moq/Behaviors/VerifyInvocationCount.cs' does not exist (any more).
2026-12-18T16:19:43.8270735Z 2026-12-18T11:19:43: Writing report file 'Moq_VerifyInvocationCount.html'
2026-12-18T16:19:43.8271450Z 2026-12-18T11:19:43: Creating report 471/984 (Assembly: Moq, Class: Moq.Capture)
2026-12-18T16:19:43.8272128Z 2026-12-18T11:19:43: File 'src/Moq/Capture.cs' does not exist (any more).
2026-12-18T16:19:43.8273054Z 2026-12-18T11:19:43: Writing report file 'Moq_Capture.html'
2026-12-18T16:19:43.8273836Z 2026-12-18T11:19:43: Creating report 472/984 (Assembly: Moq, Class: Moq.CaptureMatch`1)
2026-12-18T16:19:43.8274532Z 2026-12-18T11:19:43: File 'src/Moq/CaptureMatch.cs' does not exist (any more).
2026-12-18T16:19:43.8275197Z 2026-12-18T11:19:43: Writing report file 'Moq_CaptureMatch_1.html'
2026-12-18T16:19:43.8285027Z 2026-12-18T11:19:43: Creating report 473/984 (Assembly: Moq, Class: Moq.CastleProxyFactory)
2026-12-18T16:19:43.8285658Z 2026-12-18T11:19:43: File 'src/Moq/Interception/CastleProxyFactory.cs' does not exist (any more).
2026-12-18T16:19:43.8286260Z 2026-12-18T11:19:43: Writing report file 'Moq_CastleProxyFactory.html'
2026-12-18T16:19:43.8294385Z 2026-12-18T11:19:43: Creating report 474/984 (Assembly: Moq, Class: Moq.Condition)
2026-12-18T16:19:43.8294692Z 2026-12-18T11:19:43: File 'src/Moq/Condition.cs' does not exist (any more).
2026-12-18T16:19:43.8294979Z 2026-12-18T11:19:43: Writing report file 'Moq_Condition.html'
2026-12-18T16:19:43.8304686Z 2026-12-18T11:19:43: Creating report 475/984 (Assembly: Moq, Class: Moq.DefaultExpressionCompiler)
2026-12-18T16:19:43.8305746Z 2026-12-18T11:19:43: File 'src/Moq/DefaultExpressionCompiler.cs' does not exist (any more).
2026-12-18T16:19:43.8306503Z 2026-12-18T11:19:43: Writing report file 'Moq_DefaultExpressionCompiler.html'
2026-12-18T16:19:43.8310764Z 2026-12-18T11:19:43: Creating report 476/984 (Assembly: Moq, Class: Moq.DefaultValueProvider)
2026-12-18T16:19:43.8311607Z 2026-12-18T11:19:43: File 'src/Moq/DefaultValueProvider.cs' does not exist (any more).
2026-12-18T16:19:43.8312324Z 2026-12-18T11:19:43: Writing report file 'Moq_DefaultValueProvider.html'
2026-12-18T16:19:43.8318953Z 2026-12-18T11:19:43: Creating report 477/984 (Assembly: Moq, Class: Moq.EmptyDefaultValueProvider)
2026-12-18T16:19:43.8319348Z 2026-12-18T11:19:43: File 'src/Moq/EmptyDefaultValueProvider.cs' does not exist (any more).
2026-12-18T16:19:43.8319628Z 2026-12-18T11:19:43: Writing report file 'Moq_EmptyDefaultValueProvider.html'
2026-12-18T16:19:43.8327839Z 2026-12-18T11:19:43: Creating report 478/984 (Assembly: Moq, Class: Moq.Evaluator)
2026-12-18T16:19:43.8328167Z 2026-12-18T11:19:43: File 'src/Moq/Evaluator.cs' does not exist (any more).
2026-12-18T16:19:43.8328437Z 2026-12-18T11:19:43: Writing report file 'Moq_Evaluator.html'
2026-12-18T16:19:43.8345439Z 2026-12-18T11:19:43: Creating report 479/984 (Assembly: Moq, Class: Moq.EventHandlerCollection)
2026-12-18T16:19:43.8345714Z 2026-12-18T11:19:43: File 'src/Moq/EventHandlerCollection.cs' does not exist (any more).
2026-12-18T16:19:43.8345927Z 2026-12-18T11:19:43: Writing report file 'Moq_EventHandlerCollection.html'
2026-12-18T16:19:43.8346210Z 2026-12-18T11:19:43: Creating report 480/984 (Assembly: Moq, Class: Moq.Expectation)
2026-12-18T16:19:43.8346879Z 2026-12-18T11:19:43: File 'src/Moq/Expectation.cs' does not exist (any more).
2026-12-18T16:19:43.8347506Z 2026-12-18T11:19:43: Writing report file 'Moq_Expectation.html'
2026-12-18T16:19:43.8359889Z 2026-12-18T11:19:43: Creating report 481/984 (Assembly: Moq, Class: Moq.ExpressionComparer)
2026-12-18T16:19:43.8360275Z 2026-12-18T11:19:43: File 'src/Moq/ExpressionComparer.cs' does not exist (any more).
2026-12-18T16:19:43.8407208Z 2026-12-18T11:19:43: Writing report file 'Moq_ExpressionComparer.html'
2026-12-18T16:19:43.8407543Z 2026-12-18T11:19:43: Creating report 482/984 (Assembly: Moq, Class: Moq.ExpressionCompiler)
2026-12-18T16:19:43.8407762Z 2026-12-18T11:19:43: File 'src/Moq/ExpressionCompiler.cs' does not exist (any more).
2026-12-18T16:19:43.8407964Z 2026-12-18T11:19:43: Writing report file 'Moq_ExpressionCompiler.html'
2026-12-18T16:19:43.8408432Z 2026-12-18T11:19:43: Creating report 483/984 (Assembly: Moq, Class: Moq.ExpressionExtensions)
2026-12-18T16:19:43.8408630Z 2026-12-18T11:19:43: File 'src/Moq/ExpressionExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.8408834Z 2026-12-18T11:19:43: File 'src/Moq/Expressions/Visitors/Apply.cs' does not exist (any more).
2026-12-18T16:19:43.8409146Z 2026-12-18T11:19:43: Writing report file 'Moq_ExpressionExtensions.html'
2026-12-18T16:19:43.8409359Z 2026-12-18T11:19:43: Creating report 484/984 (Assembly: Moq, Class: Moq.ExpressionReconstructor)
2026-12-18T16:19:43.8409564Z 2026-12-18T11:19:43: File 'src/Moq/ExpressionReconstructor.cs' does not exist (any more).
2026-12-18T16:19:43.8409757Z 2026-12-18T11:19:43: Writing report file 'Moq_ExpressionReconstructor.html'
2026-12-18T16:19:43.8409981Z 2026-12-18T11:19:43: Creating report 485/984 (Assembly: Moq, Class: Moq.Expressions.Visitors.ConstructorCallVisitor)
2026-12-18T16:19:43.8410219Z 2026-12-18T11:19:43: File 'src/Moq/Expressions/Visitors/ConstructorCallVisitor.cs' does not exist (any more).
2026-12-18T16:19:43.8410422Z 2026-12-18T11:19:43: Writing report file 'Moq_ConstructorCallVisitor.html'
2026-12-18T16:19:43.8428311Z 2026-12-18T11:19:43: Creating report 486/984 (Assembly: Moq, Class: Moq.Expressions.Visitors.EvaluateCaptures)
2026-12-18T16:19:43.8428767Z 2026-12-18T11:19:43: File 'src/Moq/Expressions/Visitors/EvaluateCaptures.cs' does not exist (any more).
2026-12-18T16:19:43.8429047Z 2026-12-18T11:19:43: Writing report file 'Moq_EvaluateCaptures.html'
2026-12-18T16:19:43.8429340Z 2026-12-18T11:19:43: Creating report 487/984 (Assembly: Moq, Class: Moq.Expressions.Visitors.UpgradePropertyAccessorMethods)
2026-12-18T16:19:43.8429668Z 2026-12-18T11:19:43: File 'src/Moq/Expressions/Visitors/UpgradePropertyAccessorMethods.cs' does not exist (any more).
2026-12-18T16:19:43.8429966Z 2026-12-18T11:19:43: Writing report file 'Moq_UpgradePropertyAccessorMethods.html'
2026-12-18T16:19:43.8430253Z 2026-12-18T11:19:43: Creating report 488/984 (Assembly: Moq, Class: Moq.Extensions)
2026-12-18T16:19:43.8430522Z 2026-12-18T11:19:43: File 'src/Moq/Extensions.cs' does not exist (any more).
2026-12-18T16:19:43.8430770Z 2026-12-18T11:19:43: Writing report file 'Moq_Extensions.html'
2026-12-18T16:19:43.8437963Z 2026-12-18T11:19:43: Creating report 489/984 (Assembly: Moq, Class: Moq.FailForStrictMock)
2026-12-18T16:19:43.8438513Z 2026-12-18T11:19:43: File 'src/Moq/Interception/InterceptionAspects.cs' does not exist (any more).
2026-12-18T16:19:43.8438762Z 2026-12-18T11:19:43: Writing report file 'Moq_FailForStrictMock.html'
2026-12-18T16:19:43.8446435Z 2026-12-18T11:19:43: Creating report 490/984 (Assembly: Moq, Class: Moq.FindAndExecuteMatchingSetup)
2026-12-18T16:19:43.8446859Z 2026-12-18T11:19:43: File 'src/Moq/Interception/InterceptionAspects.cs' does not exist (any more).
2026-12-18T16:19:43.8447214Z 2026-12-18T11:19:43: Writing report file 'Moq_FindAndExecuteMatchingSetup.html'
2026-12-18T16:19:43.8454062Z 2026-12-18T11:19:43: Creating report 491/984 (Assembly: Moq, Class: Moq.GeneratedReturnsExtensions)
2026-12-18T16:19:43.8454301Z 2026-12-18T11:19:43: File 'src/Moq/ReturnsExtensions.Generated.cs' does not exist (any more).
2026-12-18T16:19:43.8454533Z 2026-12-18T11:19:43: Writing report file 'Moq_GeneratedReturnsExtensions.html'
2026-12-18T16:19:43.8465852Z 2026-12-18T11:19:43: Creating report 492/984 (Assembly: Moq, Class: Moq.Guard)
2026-12-18T16:19:43.8466145Z 2026-12-18T11:19:43: File 'src/Moq/Guard.cs' does not exist (any more).
2026-12-18T16:19:43.8466344Z 2026-12-18T11:19:43: Writing report file 'Moq_Guard.html'
2026-12-18T16:19:43.8487938Z 2026-12-18T11:19:43: Creating report 493/984 (Assembly: Moq, Class: Moq.HandleEventSubscription)
2026-12-18T16:19:43.8488224Z 2026-12-18T11:19:43: File 'src/Moq/Interception/InterceptionAspects.cs' does not exist (any more).
2026-12-18T16:19:43.8488449Z 2026-12-18T11:19:43: Writing report file 'Moq_HandleEventSubscription.html'
2026-12-18T16:19:43.8488904Z 2026-12-18T11:19:43: Creating report 494/984 (Assembly: Moq, Class: Moq.HandleWellKnownMethods)
2026-12-18T16:19:43.8489129Z 2026-12-18T11:19:43: File 'src/Moq/Interception/InterceptionAspects.cs' does not exist (any more).
2026-12-18T16:19:43.8489340Z 2026-12-18T11:19:43: Writing report file 'Moq_HandleWellKnownMethods.html'
2026-12-18T16:19:43.8490912Z 2026-12-18T11:19:43: Creating report 495/984 (Assembly: Moq, Class: Moq.ImmutablePopOnlyStack`1)
2026-12-18T16:19:43.8491197Z 2026-12-18T11:19:43: File 'src/Moq/ImmutablePopOnlyStack.cs' does not exist (any more).
2026-12-18T16:19:43.8491556Z 2026-12-18T11:19:43: Writing report file 'Moq_ImmutablePopOnlyStack_1.html'
2026-12-18T16:19:43.8500481Z 2026-12-18T11:19:43: Creating report 496/984 (Assembly: Moq, Class: Moq.InnerMockSetup)
2026-12-18T16:19:43.8500732Z 2026-12-18T11:19:43: File 'src/Moq/InnerMockSetup.cs' does not exist (any more).
2026-12-18T16:19:43.8500919Z 2026-12-18T11:19:43: Writing report file 'Moq_InnerMockSetup.html'
2026-12-18T16:19:43.8508325Z 2026-12-18T11:19:43: Creating report 497/984 (Assembly: Moq, Class: Moq.Internals.InterfaceProxy)
2026-12-18T16:19:43.8508649Z 2026-12-18T11:19:43: File 'src/Moq/Interception/InterfaceProxy.cs' does not exist (any more).
2026-12-18T16:19:43.8508863Z 2026-12-18T11:19:43: Writing report file 'Moq_InterfaceProxy.html'
2026-12-18T16:19:43.8517967Z 2026-12-18T11:19:43: Creating report 498/984 (Assembly: Moq, Class: Moq.Invocation)
2026-12-18T16:19:43.8518275Z 2026-12-18T11:19:43: File 'src/Moq/Invocation.cs' does not exist (any more).
2026-12-18T16:19:43.8518460Z 2026-12-18T11:19:43: Writing report file 'Moq_Invocation.html'
2026-12-18T16:19:43.8528725Z 2026-12-18T11:19:43: Creating report 499/984 (Assembly: Moq, Class: Moq.InvocationAction)
2026-12-18T16:19:43.8529270Z 2026-12-18T11:19:43: File 'src/Moq/InvocationAction.cs' does not exist (any more).
2026-12-18T16:19:43.8530050Z 2026-12-18T11:19:43: Writing report file 'Moq_InvocationAction.html'
2026-12-18T16:19:43.8539171Z 2026-12-18T11:19:43: Creating report 500/984 (Assembly: Moq, Class: Moq.InvocationCollection)
2026-12-18T16:19:43.8539674Z 2026-12-18T11:19:43: File 'src/Moq/InvocationCollection.cs' does not exist (any more).
2026-12-18T16:19:43.8540056Z 2026-12-18T11:19:43: Writing report file 'Moq_InvocationCollection.html'
2026-12-18T16:19:43.8546707Z 2026-12-18T11:19:43: Creating report 501/984 (Assembly: Moq, Class: Moq.InvocationFunc)
2026-12-18T16:19:43.8547627Z 2026-12-18T11:19:43: File 'src/Moq/InvocationFunc.cs' does not exist (any more).
2026-12-18T16:19:43.8548099Z 2026-12-18T11:19:43: Writing report file 'Moq_InvocationFunc.html'
2026-12-18T16:19:43.8559213Z 2026-12-18T11:19:43: Creating report 502/984 (Assembly: Moq, Class: Moq.It)
2026-12-18T16:19:43.8559667Z 2026-12-18T11:19:43: File 'src/Moq/It.cs' does not exist (any more).
2026-12-18T16:19:43.8559967Z 2026-12-18T11:19:43: Writing report file 'Moq_It.html'
2026-12-18T16:19:43.8567646Z 2026-12-18T11:19:43: Creating report 503/984 (Assembly: Moq, Class: Moq.Language.Flow.NonVoidSetupPhrase`2)
2026-12-18T16:19:43.8568124Z 2026-12-18T11:19:43: File 'src/Moq/Language/Flow/NonVoidSetupPhrase.cs' does not exist (any more).
2026-12-18T16:19:43.8568461Z 2026-12-18T11:19:43: Writing report file 'Moq_NonVoidSetupPhrase_2.html'
2026-12-18T16:19:43.8580103Z 2026-12-18T11:19:43: Creating report 504/984 (Assembly: Moq, Class: Moq.Language.Flow.SetterSetupPhrase`2)
2026-12-18T16:19:43.8580506Z 2026-12-18T11:19:43: File 'src/Moq/Language/Flow/SetterSetupPhrase.cs' does not exist (any more).
2026-12-18T16:19:43.8580877Z 2026-12-18T11:19:43: Writing report file 'Moq_SetterSetupPhrase_2.html'
2026-12-18T16:19:43.8588794Z 2026-12-18T11:19:43: Creating report 505/984 (Assembly: Moq, Class: Moq.Language.Flow.SetupPhrase)
2026-12-18T16:19:43.8589143Z 2026-12-18T11:19:43: File 'src/Moq/Language/Flow/SetupPhrase.cs' does not exist (any more).
2026-12-18T16:19:43.8589458Z 2026-12-18T11:19:43: Writing report file 'Moq_SetupPhrase.html'
2026-12-18T16:19:43.8599515Z 2026-12-18T11:19:43: Creating report 506/984 (Assembly: Moq, Class: Moq.Language.Flow.SetupSequencePhrase)
2026-12-18T16:19:43.8599785Z 2026-12-18T11:19:43: File 'src/Moq/Language/Flow/SetupSequencePhrase.cs' does not exist (any more).
2026-12-18T16:19:43.8600037Z 2026-12-18T11:19:43: Writing report file 'Moq_SetupSequencePhrase.html'
2026-12-18T16:19:43.8610972Z 2026-12-18T11:19:43: Creating report 507/984 (Assembly: Moq, Class: Moq.Language.Flow.SetupSequencePhrase`1)
2026-12-18T16:19:43.8611321Z 2026-12-18T11:19:43: File 'src/Moq/Language/Flow/SetupSequencePhrase.cs' does not exist (any more).
2026-12-18T16:19:43.8611643Z 2026-12-18T11:19:43: Writing report file 'Moq_SetupSequencePhrase_1.html'
2026-12-18T16:19:43.8625429Z 2026-12-18T11:19:43: Creating report 508/984 (Assembly: Moq, Class: Moq.Language.Flow.VoidSetupPhrase`1)
2026-12-18T16:19:43.8626358Z 2026-12-18T11:19:43: File 'src/Moq/Language/Flow/VoidSetupPhrase.cs' does not exist (any more).
2026-12-18T16:19:43.8626800Z 2026-12-18T11:19:43: Writing report file 'Moq_VoidSetupPhrase_1.html'
2026-12-18T16:19:43.8634290Z 2026-12-18T11:19:43: Creating report 509/984 (Assembly: Moq, Class: Moq.Language.Flow.WhenPhrase`1)
2026-12-18T16:19:43.8634625Z 2026-12-18T11:19:43: File 'src/Moq/Language/Flow/WhenPhrase.cs' does not exist (any more).
2026-12-18T16:19:43.8634897Z 2026-12-18T11:19:43: Writing report file 'Moq_WhenPhrase_1.html'
2026-12-18T16:19:43.8643798Z 2026-12-18T11:19:43: Creating report 510/984 (Assembly: Moq, Class: Moq.Linq.MockQueryable`1)
2026-12-18T16:19:43.8644045Z 2026-12-18T11:19:43: File 'src/Moq/Linq/MockQuery.cs' does not exist (any more).
2026-12-18T16:19:43.8644252Z 2026-12-18T11:19:43: Writing report file 'Moq_MockQueryable_1.html'
2026-12-18T16:19:43.8653408Z 2026-12-18T11:19:43: Creating report 511/984 (Assembly: Moq, Class: Moq.Linq.MockSetupsBuilder)
2026-12-18T16:19:43.8653807Z 2026-12-18T11:19:43: File 'src/Moq/Linq/MockSetupsBuilder.cs' does not exist (any more).
2026-12-18T16:19:43.8654816Z 2026-12-18T11:19:43: Writing report file 'Moq_MockSetupsBuilder.html'
2026-12-18T16:19:43.8662865Z 2026-12-18T11:19:43: Creating report 512/984 (Assembly: Moq, Class: Moq.LookupOrFallbackDefaultValueProvider)
2026-12-18T16:19:43.8663238Z 2026-12-18T11:19:43: File 'src/Moq/LookupOrFallbackDefaultValueProvider.cs' does not exist (any more).
2026-12-18T16:19:43.8663600Z 2026-12-18T11:19:43: Writing report file 'Moq_LookupOrFallbackDefaultValueProvider.html'
2026-12-18T16:19:43.8675325Z 2026-12-18T11:19:43: Creating report 513/984 (Assembly: Moq, Class: Moq.Match)
2026-12-18T16:19:43.8676978Z 2026-12-18T11:19:43: File 'src/Moq/Match.cs' does not exist (any more).
2026-12-18T16:19:43.8677706Z 2026-12-18T11:19:43: Writing report file 'Moq_Match.html'
2026-12-18T16:19:43.8686706Z 2026-12-18T11:19:43: Creating report 514/984 (Assembly: Moq, Class: Moq.Match`1)
2026-12-18T16:19:43.8687050Z 2026-12-18T11:19:43: File 'src/Moq/Match.cs' does not exist (any more).
2026-12-18T16:19:43.8687362Z 2026-12-18T11:19:43: Writing report file 'Moq_Match_1.html'
2026-12-18T16:19:43.8696470Z 2026-12-18T11:19:43: Creating report 515/984 (Assembly: Moq, Class: Moq.MatcherFactory)
2026-12-18T16:19:43.8696707Z 2026-12-18T11:19:43: File 'src/Moq/MatcherFactory.cs' does not exist (any more).
2026-12-18T16:19:43.8696932Z 2026-12-18T11:19:43: Writing report file 'Moq_MatcherFactory.html'
2026-12-18T16:19:43.8712039Z 2026-12-18T11:19:43: Creating report 516/984 (Assembly: Moq, Class: Moq.MatcherObserver)
2026-12-18T16:19:43.8712299Z 2026-12-18T11:19:43: File 'src/Moq/MatcherObserver.cs' does not exist (any more).
2026-12-18T16:19:43.8712608Z 2026-12-18T11:19:43: Writing report file 'Moq_MatcherObserver.html'
2026-12-18T16:19:43.8723986Z 2026-12-18T11:19:43: Creating report 517/984 (Assembly: Moq, Class: Moq.Matchers.AnyMatcher)
2026-12-18T16:19:43.8724281Z 2026-12-18T11:19:43: File 'src/Moq/Matchers/AnyMatcher.cs' does not exist (any more).
2026-12-18T16:19:43.8724554Z 2026-12-18T11:19:43: Writing report file 'Moq_AnyMatcher.html'
2026-12-18T16:19:43.8725077Z 2026-12-18T11:19:43: Creating report 518/984 (Assembly: Moq, Class: Moq.Matchers.ConstantMatcher)
2026-12-18T16:19:43.8725302Z 2026-12-18T11:19:43: File 'src/Moq/Matchers/ConstantMatcher.cs' does not exist (any more).
2026-12-18T16:19:43.8731245Z 2026-12-18T11:19:43: Writing report file 'Moq_ConstantMatcher.html'
2026-12-18T16:19:43.8737157Z 2026-12-18T11:19:43: Creating report 519/984 (Assembly: Moq, Class: Moq.Matchers.ExpressionMatcher)
2026-12-18T16:19:43.8737521Z 2026-12-18T11:19:43: File 'src/Moq/Matchers/ExpressionMatcher.cs' does not exist (any more).
2026-12-18T16:19:43.8737835Z 2026-12-18T11:19:43: Writing report file 'Moq_ExpressionMatcher.html'
2026-12-18T16:19:43.8774279Z 2026-12-18T11:19:43: Creating report 520/984 (Assembly: Moq, Class: Moq.Matchers.LazyEvalMatcher)
2026-12-18T16:19:43.8774695Z 2026-12-18T11:19:43: File 'src/Moq/Matchers/LazyEvalMatcher.cs' does not exist (any more).
2026-12-18T16:19:43.8775015Z 2026-12-18T11:19:43: Writing report file 'Moq_LazyEvalMatcher.html'
2026-12-18T16:19:43.8775362Z 2026-12-18T11:19:43: Creating report 521/984 (Assembly: Moq, Class: Moq.Matchers.MatcherAttributeMatcher)
2026-12-18T16:19:43.8775617Z 2026-12-18T11:19:43: File 'src/Moq/Matchers/MatcherAttributeMatcher.cs' does not exist (any more).
2026-12-18T16:19:43.8775858Z 2026-12-18T11:19:43: Writing report file 'Moq_MatcherAttributeMatcher.html'
2026-12-18T16:19:43.8776114Z 2026-12-18T11:19:43: Creating report 522/984 (Assembly: Moq, Class: Moq.Matchers.ParamArrayMatcher)
2026-12-18T16:19:43.8776361Z 2026-12-18T11:19:43: File 'src/Moq/Matchers/ParamArrayMatcher.cs' does not exist (any more).
2026-12-18T16:19:43.8776598Z 2026-12-18T11:19:43: Writing report file 'Moq_ParamArrayMatcher.html'
2026-12-18T16:19:43.8787567Z 2026-12-18T11:19:43: Creating report 523/984 (Assembly: Moq, Class: Moq.Matchers.RefMatcher)
2026-12-18T16:19:43.8788106Z 2026-12-18T11:19:43: File 'src/Moq/Matchers/RefMatcher.cs' does not exist (any more).
2026-12-18T16:19:43.8788510Z 2026-12-18T11:19:43: Writing report file 'Moq_RefMatcher.html'
2026-12-18T16:19:43.8792211Z 2026-12-18T11:19:43: Creating report 524/984 (Assembly: Moq, Class: Moq.MatchExpression)
2026-12-18T16:19:43.8792643Z 2026-12-18T11:19:43: File 'src/Moq/MatchExpression.cs' does not exist (any more).
2026-12-18T16:19:43.8793033Z 2026-12-18T11:19:43: Writing report file 'Moq_MatchExpression.html'
2026-12-18T16:19:43.8800820Z 2026-12-18T11:19:43: Creating report 525/984 (Assembly: Moq, Class: Moq.MatchFactory)
2026-12-18T16:19:43.8801493Z 2026-12-18T11:19:43: File 'src/Moq/Match.cs' does not exist (any more).
2026-12-18T16:19:43.8802694Z 2026-12-18T11:19:43: Writing report file 'Moq_MatchFactory.html'
2026-12-18T16:19:43.8813622Z 2026-12-18T11:19:43: Creating report 526/984 (Assembly: Moq, Class: Moq.MethodCall)
2026-12-18T16:19:43.8814189Z 2026-12-18T11:19:43: File 'src/Moq/MethodCall.cs' does not exist (any more).
2026-12-18T16:19:43.8814595Z 2026-12-18T11:19:43: Writing report file 'Moq_MethodCall.html'
2026-12-18T16:19:43.8824253Z 2026-12-18T11:19:43: Creating report 527/984 (Assembly: Moq, Class: Moq.MethodExpectation)
2026-12-18T16:19:43.8824542Z 2026-12-18T11:19:43: File 'src/Moq/MethodExpectation.cs' does not exist (any more).
2026-12-18T16:19:43.8827255Z 2026-12-18T11:19:43: Writing report file 'Moq_MethodExpectation.html'
2026-12-18T16:19:43.8834112Z 2026-12-18T11:19:43: Creating report 528/984 (Assembly: Moq, Class: Moq.MethodSetup)
2026-12-18T16:19:43.8834639Z 2026-12-18T11:19:43: File 'src/Moq/MethodSetup.cs' does not exist (any more).
2026-12-18T16:19:43.8834877Z 2026-12-18T11:19:43: Writing report file 'Moq_MethodSetup.html'
2026-12-18T16:19:43.8841925Z 2026-12-18T11:19:43: Creating report 529/984 (Assembly: Moq, Class: Moq.Mock)
2026-12-18T16:19:43.8842397Z 2026-12-18T11:19:43: File 'src/Moq/Interception/Mock.cs' does not exist (any more).
2026-12-18T16:19:43.8842737Z 2026-12-18T11:19:43: File 'src/Moq/Linq/Mock.cs' does not exist (any more).
2026-12-18T16:19:43.8843012Z 2026-12-18T11:19:43: File 'src/Moq/Mock.cs' does not exist (any more).
2026-12-18T16:19:43.8843632Z 2026-12-18T11:19:43: Writing report file 'Moq_Mock.html'
2026-12-18T16:19:43.8853888Z 2026-12-18T11:19:43: Creating report 530/984 (Assembly: Moq, Class: Moq.Mock`1)
2026-12-18T16:19:43.8854181Z 2026-12-18T11:19:43: File 'src/Moq/Mock`1.cs' does not exist (any more).
2026-12-18T16:19:43.8857881Z 2026-12-18T11:19:43: File 'src/Moq/Obsolete/Mock.Generic.Legacy.cs' does not exist (any more).
2026-12-18T16:19:43.8858433Z 2026-12-18T11:19:43: Writing report file 'Moq_Mock_1.html'
2026-12-18T16:19:43.8867093Z 2026-12-18T11:19:43: Creating report 531/984 (Assembly: Moq, Class: Moq.MockDefaultValueProvider)
2026-12-18T16:19:43.8867364Z 2026-12-18T11:19:43: File 'src/Moq/MockDefaultValueProvider.cs' does not exist (any more).
2026-12-18T16:19:43.8867576Z 2026-12-18T11:19:43: Writing report file 'Moq_MockDefaultValueProvider.html'
2026-12-18T16:19:43.8877368Z 2026-12-18T11:19:43: Creating report 532/984 (Assembly: Moq, Class: Moq.MockException)
2026-12-18T16:19:43.8877822Z 2026-12-18T11:19:43: File 'src/Moq/MockException.cs' does not exist (any more).
2026-12-18T16:19:43.8878003Z 2026-12-18T11:19:43: Writing report file 'Moq_MockException.html'
2026-12-18T16:19:43.8885874Z 2026-12-18T11:19:43: Creating report 533/984 (Assembly: Moq, Class: Moq.MockExtensions)
2026-12-18T16:19:43.8886121Z 2026-12-18T11:19:43: File 'src/Moq/MockExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.8886338Z 2026-12-18T11:19:43: File 'src/Moq/Obsolete/MockExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.8886533Z 2026-12-18T11:19:43: Writing report file 'Moq_MockExtensions.html'
2026-12-18T16:19:43.8893846Z 2026-12-18T11:19:43: Creating report 534/984 (Assembly: Moq, Class: Moq.MockFactory)
2026-12-18T16:19:43.8894075Z 2026-12-18T11:19:43: File 'src/Moq/Obsolete/MockFactory.cs' does not exist (any more).
2026-12-18T16:19:43.8894254Z 2026-12-18T11:19:43: Writing report file 'Moq_MockFactory.html'
2026-12-18T16:19:43.8904303Z 2026-12-18T11:19:43: Creating report 535/984 (Assembly: Moq, Class: Moq.MockLegacyExtensions)
2026-12-18T16:19:43.8906187Z 2026-12-18T11:19:43: File 'src/Moq/Obsolete/Mock.Generic.Legacy.cs' does not exist (any more).
2026-12-18T16:19:43.8906779Z 2026-12-18T11:19:43: Writing report file 'Moq_MockLegacyExtensions.html'
2026-12-18T16:19:43.8913258Z 2026-12-18T11:19:43: Creating report 536/984 (Assembly: Moq, Class: Moq.MockRepository)
2026-12-18T16:19:43.8916519Z 2026-12-18T11:19:43: File 'src/Moq/Linq/MockRepository.cs' does not exist (any more).
2026-12-18T16:19:43.8918173Z 2026-12-18T11:19:43: File 'src/Moq/MockRepository.cs' does not exist (any more).
2026-12-18T16:19:43.8919876Z 2026-12-18T11:19:43: Writing report file 'Moq_MockRepository.html'
2026-12-18T16:19:43.8922096Z 2026-12-18T11:19:43: Creating report 537/984 (Assembly: Moq, Class: Moq.Mocks)
2026-12-18T16:19:43.8922391Z 2026-12-18T11:19:43: File 'src/Moq/Linq/Mocks.cs' does not exist (any more).
2026-12-18T16:19:43.8922662Z 2026-12-18T11:19:43: Writing report file 'Moq_Mocks.html'
2026-12-18T16:19:43.8929371Z 2026-12-18T11:19:43: Creating report 538/984 (Assembly: Moq, Class: Moq.MockSequence)
2026-12-18T16:19:43.8929658Z 2026-12-18T11:19:43: File 'src/Moq/MockSequence.cs' does not exist (any more).
2026-12-18T16:19:43.8929864Z 2026-12-18T11:19:43: Writing report file 'Moq_MockSequence.html'
2026-12-18T16:19:43.8944383Z 2026-12-18T11:19:43: Creating report 539/984 (Assembly: Moq, Class: Moq.MockSequenceHelper)
2026-12-18T16:19:43.8944712Z 2026-12-18T11:19:43: File 'src/Moq/MockSequence.cs' does not exist (any more).
2026-12-18T16:19:43.8944981Z 2026-12-18T11:19:43: Writing report file 'Moq_MockSequenceHelper.html'
2026-12-18T16:19:43.8954283Z 2026-12-18T11:19:43: Creating report 540/984 (Assembly: Moq, Class: Moq.ObsoleteMockExtensions)
2026-12-18T16:19:43.8954538Z 2026-12-18T11:19:43: File 'src/Moq/Obsolete/ObsoleteMockExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.8954782Z 2026-12-18T11:19:43: Writing report file 'Moq_ObsoleteMockExtensions.html'
2026-12-18T16:19:43.8962938Z 2026-12-18T11:19:43: Creating report 541/984 (Assembly: Moq, Class: Moq.Pair`2)
2026-12-18T16:19:43.8963274Z 2026-12-18T11:19:43: File 'src/Moq/Pair.cs' does not exist (any more).
2026-12-18T16:19:43.8963569Z 2026-12-18T11:19:43: Writing report file 'Moq_Pair_2.html'
2026-12-18T16:19:43.8971785Z 2026-12-18T11:19:43: Creating report 542/984 (Assembly: Moq, Class: Moq.ParameterTypes)
2026-12-18T16:19:43.8972365Z 2026-12-18T11:19:43: File 'src/Moq/ParameterTypes.cs' does not exist (any more).
2026-12-18T16:19:43.8973731Z 2026-12-18T11:19:43: Writing report file 'Moq_ParameterTypes.html'
2026-12-18T16:19:43.8979852Z 2026-12-18T11:19:43: Creating report 543/984 (Assembly: Moq, Class: Moq.Properties.Resources)
2026-12-18T16:19:43.8980242Z 2026-12-18T11:19:43: File 'src/Moq/Properties/Resources.Designer.cs' does not exist (any more).
2026-12-18T16:19:43.8980516Z 2026-12-18T11:19:43: Writing report file 'Moq_Resources.html'
2026-12-18T16:19:43.9015244Z 2026-12-18T11:19:43: Creating report 544/984 (Assembly: Moq, Class: Moq.Protected.ItExpr)
2026-12-18T16:19:43.9016360Z 2026-12-18T11:19:43: File 'src/Moq/Protected/ItExpr.cs' does not exist (any more).
2026-12-18T16:19:43.9016751Z 2026-12-18T11:19:43: Writing report file 'Moq_ItExpr.html'
2026-12-18T16:19:43.9017023Z 2026-12-18T11:19:43: Creating report 545/984 (Assembly: Moq, Class: Moq.Protected.ProtectedAsMock`2)
2026-12-18T16:19:43.9017321Z 2026-12-18T11:19:43: File 'src/Moq/Protected/ProtectedAsMock.cs' does not exist (any more).
2026-12-18T16:19:43.9017606Z 2026-12-18T11:19:43: Writing report file 'Moq_ProtectedAsMock_2.html'
2026-12-18T16:19:43.9017879Z 2026-12-18T11:19:43: Creating report 546/984 (Assembly: Moq, Class: Moq.Protected.ProtectedExtension)
2026-12-18T16:19:43.9018229Z 2026-12-18T11:19:43: File 'src/Moq/Protected/ProtectedExtension.cs' does not exist (any more).
2026-12-18T16:19:43.9018500Z 2026-12-18T11:19:43: Writing report file 'Moq_ProtectedExtension.html'
2026-12-18T16:19:43.9020381Z 2026-12-18T11:19:43: Creating report 547/984 (Assembly: Moq, Class: Moq.Protected.ProtectedMock`1)
2026-12-18T16:19:43.9020680Z 2026-12-18T11:19:43: File 'src/Moq/Protected/ProtectedMock.cs' does not exist (any more).
2026-12-18T16:19:43.9020943Z 2026-12-18T11:19:43: Writing report file 'Moq_ProtectedMock_1.html'
2026-12-18T16:19:43.9037539Z 2026-12-18T11:19:43: Creating report 548/984 (Assembly: Moq, Class: Moq.ProxyFactory)
2026-12-18T16:19:43.9040542Z 2026-12-18T11:19:43: File 'src/Moq/Interception/ProxyFactory.cs' does not exist (any more).
2026-12-18T16:19:43.9040844Z 2026-12-18T11:19:43: Writing report file 'Moq_ProxyFactory.html'
2026-12-18T16:19:43.9041103Z 2026-12-18T11:19:43: Creating report 549/984 (Assembly: Moq, Class: Moq.RecordInvocation)
2026-12-18T16:19:43.9041387Z 2026-12-18T11:19:43: File 'src/Moq/Interception/InterceptionAspects.cs' does not exist (any more).
2026-12-18T16:19:43.9041653Z 2026-12-18T11:19:43: Writing report file 'Moq_RecordInvocation.html'
2026-12-18T16:19:43.9047049Z 2026-12-18T11:19:43: Creating report 550/984 (Assembly: Moq, Class: Moq.Return)
2026-12-18T16:19:43.9047394Z 2026-12-18T11:19:43: File 'src/Moq/Interception/InterceptionAspects.cs' does not exist (any more).
2026-12-18T16:19:43.9047663Z 2026-12-18T11:19:43: Writing report file 'Moq_Return.html'
2026-12-18T16:19:43.9058546Z 2026-12-18T11:19:43: Creating report 551/984 (Assembly: Moq, Class: Moq.ReturnsExtensions)
2026-12-18T16:19:43.9060159Z 2026-12-18T11:19:43: File 'src/Moq/ReturnsExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.9061351Z 2026-12-18T11:19:43: Writing report file 'Moq_ReturnsExtensions.html'
2026-12-18T16:19:43.9068704Z 2026-12-18T11:19:43: Creating report 552/984 (Assembly: Moq, Class: Moq.SequenceExtensions)
2026-12-18T16:19:43.9069581Z 2026-12-18T11:19:43: File 'src/Moq/Obsolete/SequenceExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.9069914Z 2026-12-18T11:19:43: File 'src/Moq/SequenceExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.9070566Z 2026-12-18T11:19:43: Writing report file 'Moq_SequenceExtensions.html'
2026-12-18T16:19:43.9074942Z 2026-12-18T11:19:43: Creating report 553/984 (Assembly: Moq, Class: Moq.SequenceSetup)
2026-12-18T16:19:43.9075284Z 2026-12-18T11:19:43: File 'src/Moq/SequenceSetup.cs' does not exist (any more).
2026-12-18T16:19:43.9075874Z 2026-12-18T11:19:43: Writing report file 'Moq_SequenceSetup.html'
2026-12-18T16:19:43.9086350Z 2026-12-18T11:19:43: Creating report 554/984 (Assembly: Moq, Class: Moq.Setup)
2026-12-18T16:19:43.9086735Z 2026-12-18T11:19:43: File 'src/Moq/Setup.cs' does not exist (any more).
2026-12-18T16:19:43.9088398Z 2026-12-18T11:19:43: Writing report file 'Moq_Setup.html'
2026-12-18T16:19:43.9094154Z 2026-12-18T11:19:43: Creating report 555/984 (Assembly: Moq, Class: Moq.SetupCollection)
2026-12-18T16:19:43.9094581Z 2026-12-18T11:19:43: File 'src/Moq/SetupCollection.cs' does not exist (any more).
2026-12-18T16:19:43.9094847Z 2026-12-18T11:19:43: Writing report file 'Moq_SetupCollection.html'
2026-12-18T16:19:43.9104572Z 2026-12-18T11:19:43: Creating report 556/984 (Assembly: Moq, Class: Moq.SetupWithOutParameterSupport)
2026-12-18T16:19:43.9104877Z 2026-12-18T11:19:43: File 'src/Moq/SetupWithOutParameterSupport.cs' does not exist (any more).
2026-12-18T16:19:43.9105094Z 2026-12-18T11:19:43: Writing report file 'Moq_SetupWithOutParameterSupport.html'
2026-12-18T16:19:43.9114832Z 2026-12-18T11:19:43: Creating report 557/984 (Assembly: Moq, Class: Moq.StringBuilderExtensions)
2026-12-18T16:19:43.9115082Z 2026-12-18T11:19:43: File 'src/Moq/StringBuilderExtensions.AppendExpression.cs' does not exist (any more).
2026-12-18T16:19:43.9117836Z 2026-12-18T11:19:43: File 'src/Moq/StringBuilderExtensions.cs' does not exist (any more).
2026-12-18T16:19:43.9118398Z 2026-12-18T11:19:43: Writing report file 'Moq_StringBuilderExtensions.html'
2026-12-18T16:19:43.9130346Z 2026-12-18T11:19:43: Creating report 558/984 (Assembly: Moq, Class: Moq.StubbedPropertiesSetup)
2026-12-18T16:19:43.9130563Z 2026-12-18T11:19:43: File 'src/Moq/StubbedPropertiesSetup.cs' does not exist (any more).
2026-12-18T16:19:43.9130770Z 2026-12-18T11:19:43: Writing report file 'Moq_StubbedPropertiesSetup.html'
2026-12-18T16:19:43.9157921Z 2026-12-18T11:19:43: Creating report 559/984 (Assembly: Moq, Class: Moq.StubbedPropertySetup)
2026-12-18T16:19:43.9158343Z 2026-12-18T11:19:43: File 'src/Moq/StubbedPropertySetup.cs' does not exist (any more).
2026-12-18T16:19:43.9160248Z 2026-12-18T11:19:43: Writing report file 'Moq_StubbedPropertySetup.html'
2026-12-18T16:19:43.9180432Z 2026-12-18T11:19:43: Creating report 560/984 (Assembly: Moq, Class: Moq.Times)
2026-12-18T16:19:43.9182030Z 2026-12-18T11:19:43: File 'src/Moq/Times.cs' does not exist (any more).
2026-12-18T16:19:43.9182331Z 2026-12-18T11:19:43: Writing report file 'Moq_Times.html'
2026-12-18T16:19:43.9211549Z 2026-12-18T11:19:43: Creating report 561/984 (Assembly: Moq, Class: Moq.TypeMatcherAttribute)
2026-12-18T16:19:43.9211850Z 2026-12-18T11:19:43: File 'src/Moq/TypeMatcherAttribute.cs' does not exist (any more).
2026-12-18T16:19:43.9212083Z 2026-12-18T11:19:43: Writing report file 'Moq_TypeMatcherAttribute.html'
2026-12-18T16:19:43.9212298Z 2026-12-18T11:19:43: Creating report 562/984 (Assembly: Moq, Class: TypeNameFormatter.TypeName)
2026-12-18T16:19:43.9212524Z 2026-12-18T11:19:43: File 'src/Moq/obj/TypeNameFormatter.cs' does not exist (any more).
2026-12-18T16:19:43.9213086Z 2026-12-18T11:19:43: Writing report file 'Moq_TypeName.html'
2026-12-18T16:19:43.9230999Z 2026-12-18T11:19:43: Creating report 563/984 (Assembly: System.Reactive, Class: System.ObservableExtensions)
2026-12-18T16:19:43.9231393Z 2026-12-18T11:19:43: File 'Rx.NET/Source/src/System.Reactive/Observable.Extensions.cs' does not exist (any more).
2026-12-18T16:19:43.9231718Z 2026-12-18T11:19:43: Writing report file 'System.Reactive_ObservableExtensions.html'
2026-12-18T16:19:43.9249532Z 2026-12-18T11:19:43: Creating report 564/984 (Assembly: System.Reactive, Class: System.Reactive.AnonymousEnumerable`1)
2026-12-18T16:19:43.9250327Z 2026-12-18T11:19:43: File 'Rx.NET/Source/src/System.Reactive/Internal/AnonymousEnumerable.cs' does not exist (any more).
2026-12-18T16:19:43.9250640Z 2026-12-18T11:19:43: Writing report file 'System.Reactive_AnonymousEnumerable_1.html'
2026-12-18T16:19:43.9263038Z 2026-12-18T11:19:43: Creating report 565/984 (Assembly: System.Reactive, Class: System.Reactive.AnonymousObservable`1)
2026-12-18T16:19:43.9263843Z 2026-12-18T11:19:43: File 'Rx.NET/Source/src/System.Reactive/AnonymousObservable.cs' does not exist (any more).
2026-12-18T16:19:43.9264168Z 2026-12-18T11:19:43: Writing report file 'System.Reactive_AnonymousObservable_1.html'
2026-12-18T16:19:43.9277259Z 2026-12-18T11:19:43: Creating report 566/984 (Assembly: System.Reactive, Class: System.Reactive.AnonymousObserver`1)
2026-12-18T16:19:43.9277572Z 2026-12-18T11:19:43: File 'Rx.NET/Source/src/System.Reactive/AnonymousObserver.cs' does not exist (any more).
2026-12-18T16:19:43.9277837Z 2026-12-18T11:19:43: Writing report file 'System.Reactive_AnonymousObserver_1.html'
2026-12-18T16:19:43.9287097Z 2026-12-18T11:19:43: Creating report 567/984 (Assembly: System.Reactive, Class: System.Reactive.AnonymousSafeObserver`1)
2026-12-18T16:19:43.9287403Z 2026-12-18T11:19:43: File 'Rx.NET/Source/src/System.Reactive/AnonymousSafeObserver.cs' does not exist (any more).
2026-12-18T16:19:43.9288072Z 2026-12-18T11:19:43: Writing report file 'System.Reactive_AnonymousSafeObserver_1.html'
2026-12-18T16:19:43.9297227Z 2026-12-18T11:19:43: Creating report 568/984 (Assembly: System.Reactive, Class: System.Reactive.AsyncLockObserver`1)
2026-12-18T16:19:43.9297566Z 2026-12-18T11:19:43: File 'Rx.NET/Source/src/System.Reactive/Internal/AsyncLockObserver.cs' does not exist (any more).
2026-12-18T16:19:43.9297793Z 2026-12-18T11:19:43: Writing report file 'System.Reactive_AsyncLockObserver_1.html'
2026-12-18T16:19:43.9305261Z 2026-12-18T11:19:43: Creating report 569/984 (Assembly: System.Reactive, Class: System.Reactive.AutoDetachObserver`1)
2026-12-18T16:19:43.9305777Z 2026-12-18T11:19:43: File 'Rx.NET/Source/src/System.Reactive/Internal/AutoDetachObserver.cs' does not exist (any more).
2026-12-18T16:19:43.9306034Z 2026-12-18T11:19:43: Writing report file 'System.Reactive_AutoDetachObserver_1.html'
2026-12-18T16:19:43.9313672Z 2026-12-18T11:19:43: Creating report 570/984 (Assembly: System.Reactive, Class: System.Reactive.BasicProducer`1)
2026-12-18T16:19:43.9314469Z 2026-12-18T11:19:43: File 'Rx.NET/Source/src/System.Reactive/Internal/Producer.cs' does not exist (any more).
2026-12-18T16:19:43.9314695Z 2026-12-18T11:19:43: Writing report file 'System.Reactive_BasicProducer_1.html'
2026-12-18T16:19:43.9321689Z 2026-12-18T11:19:43: Creating report 571/984 (Assembly: System.Reactive, Class: System.Reactive.BinaryObserver`2)
2026-12-18T16:19:43.9321969Z 2026-12-18T11:19:43: File 'Rx.NET/Source/src/System.Reactive/Internal/BinaryObserver.cs' does not exist (any more).
2026-12-18T16:19:43.9322176Z 2026-12-18T11:19:43: Writing report file 'System.Reactive_BinaryObserver_2.html'
2026-12-18T16:19:43.9331966Z 2026-12-18T11:19:43: Creating report 572/984 (Assembly: System.Reactive, Class: System.Reactive.CheckedObserver`1)
2026-12-18T16:19:43.9332363Z 2026-12-18T11:19:43: File 'Rx.NET/Source/src/System.Reactive/Internal/CheckedObserver.cs' does not exist (any more).
2026-12-18T16:19:43.9332603Z 2026-12-18T11:19:43: Writing report file 'System.Reactive_CheckedObserver_1.html'
2026-12-18T16:19:43.9343170Z 2026-12-18T11:19:43: Creating report 573/984 (Assembly: System.Reactive, Class: System.Reactive.ConcatSink`1)
2026-12-18T16:19:43.9345860Z 2026-12-18T11:19:43: File 'Rx.NET/Source/src/System.Reactive/Internal/ConcatSink.cs' does not exist (any more).
2026-12-18T16:19:43.9346314Z 2026-12-18T11:19:43: Writing report file 'System.Reactive_ConcatSink_1.html'
2026-12-18T16:19:43.9353208Z 2026-12-18T11:19:43: Creating report 574/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.AsyncLock)
2026-12-18T16:19:43.9353656Z 2026-12-18T11:19:43: File 'Rx.NET/Source/src/System.Reactive/Concurrency/AsyncLock.cs' does not exist (any more).
2026-12-18T16:19:43.9355121Z 2026-12-18T11:19:43: Writing report file 'System.Reactive_AsyncLock.html'
2026-12-18T16:19:43.9361125Z 2026-12-18T11:19:43: Creating report 575/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.CatchScheduler`1)
2026-12-18T16:19:43.9361857Z 2026-12-18T11:19:43: File 'Rx.NET/Source/src/System.Reactive/Concurrency/CatchScheduler.cs' does not exist (any more).
2026-12-18T16:19:43.9362242Z 2026-12-18T11:19:43: Writing report file 'System.Reactive_CatchScheduler_1.html'
2026-12-18T16:19:43.9369463Z 2026-12-18T11:19:43: Creating report 576/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.ConcurrencyAbstractionLayer)
2026-12-18T16:19:43.9369971Z 2026-12-18T11:19:43: File 'Rx.NET/Source/src/System.Reactive/Concurrency/ConcurrencyAbstractionLayer.cs' does not exist (any more).
2026-12-18T16:19:43.9370383Z 2026-12-18T11:19:43: Writing report file 'System.Reactive_ConcurrencyAbstractionLayer.html'
2026-12-18T16:19:43.9387472Z 2026-12-18T11:19:43: Creating report 577/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.ConcurrencyAbstractionLayerImpl)
2026-12-18T16:19:43.9388950Z 2026-12-18T11:19:43: File 'Rx.NET/Source/src/System.Reactive/Concurrency/ConcurrencyAbstractionLayerImpl.cs' does not exist (any more).
2026-12-18T16:19:43.9389901Z 2026-12-18T11:19:43: Writing report file 'System.Reactive_ConcurrencyAbstractionLayerImpl.html'
2026-12-18T16:19:43.9421809Z 2026-12-18T11:19:43: Creating report 578/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.CurrentThreadScheduler)
2026-12-18T16:19:43.9423396Z 2026-12-18T11:19:43: File 'Rx.NET/Source/src/System.Reactive/Concurrency/CurrentThreadScheduler.cs' does not exist (any more).
2026-12-18T16:19:43.9423966Z 2026-12-18T11:19:43: Writing report file 'System.Reactive_CurrentThreadScheduler.html'
2026-12-18T16:19:43.9424548Z 2026-12-18T11:19:43: Creating report 579/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.DefaultScheduler)
2026-12-18T16:19:43.9425192Z 2026-12-18T11:19:43: File 'Rx.NET/Source/src/System.Reactive/Concurrency/DefaultScheduler.cs' does not exist (any more).
2026-12-18T16:19:43.9426202Z 2026-12-18T11:19:43: Writing report file 'System.Reactive_DefaultScheduler.html'
2026-12-18T16:19:43.9426820Z 2026-12-18T11:19:43: Creating report 580/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.DisableOptimizationsScheduler)
2026-12-18T16:19:43.9427423Z 2026-12-18T11:19:43: File 'Rx.NET/Source/src/System.Reactive/Concurrency/DisableOptimizationsScheduler.cs' does not exist (any more).
2026-12-18T16:19:43.9427976Z 2026-12-18T11:19:43: Writing report file 'System.Reactive_DisableOptimizationsScheduler.html'
2026-12-18T16:19:43.9434204Z 2026-12-18T11:19:43: Creating report 581/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.EventLoopScheduler)
2026-12-18T16:19:43.9434826Z 2026-12-18T11:19:43: File 'Rx.NET/Source/src/System.Reactive/Concurrency/EventLoopScheduler.cs' does not exist (any more).
2026-12-18T16:19:43.9435951Z 2026-12-18T11:19:43: Writing report file 'System.Reactive_EventLoopScheduler.html'
2026-12-18T16:19:43.9443061Z 2026-12-18T11:19:43: Creating report 582/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.HistoricalScheduler)
2026-12-18T16:19:43.9444123Z 2026-12-18T11:19:43: File 'Rx.NET/Source/src/System.Reactive/Concurrency/HistoricalScheduler.cs' does not exist (any more).
2026-12-18T16:19:43.9444694Z 2026-12-18T11:19:43: Writing report file 'System.Reactive_HistoricalScheduler.html'
2026-12-18T16:19:43.9450881Z 2026-12-18T11:19:43: Creating report 583/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.HistoricalSchedulerBase)
2026-12-18T16:19:43.9451610Z 2026-12-18T11:19:43: File 'Rx.NET/Source/src/System.Reactive/Concurrency/HistoricalScheduler.cs' does not exist (any more).
2026-12-18T16:19:43.9452201Z 2026-12-18T11:19:43: Writing report file 'System.Reactive_HistoricalSchedulerBase.html'
2026-12-18T16:19:43.9458397Z 2026-12-18T11:19:43: Creating report 584/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.ImmediateScheduler)
2026-12-18T16:19:43.9459023Z 2026-12-18T11:19:43: File 'Rx.NET/Source/src/System.Reactive/Concurrency/ImmediateScheduler.cs' does not exist (any more).
2026-12-18T16:19:43.9459855Z 2026-12-18T11:19:43: Writing report file 'System.Reactive_ImmediateScheduler.html'
2026-12-18T16:19:43.9481275Z 2026-12-18T11:19:43: Creating report 585/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.LocalScheduler)
2026-12-18T16:19:43.9481623Z 2026-12-18T11:19:43: File 'Rx.NET/Source/src/System.Reactive/Concurrency/LocalScheduler.cs' does not exist (any more).
2026-12-18T16:19:43.9481868Z 2026-12-18T11:19:43: File 'Rx.NET/Source/src/System.Reactive/Concurrency/LocalScheduler.TimerQueue.cs' does not exist (any more).
2026-12-18T16:19:43.9482130Z 2026-12-18T11:19:43: Writing report file 'System.Reactive_LocalScheduler.html'
2026-12-18T16:19:44.7021767Z 2026-12-18T11:19:44: Creating report 586/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.NewThreadScheduler)
2026-12-18T16:19:44.7029195Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/NewThreadScheduler.cs' does not exist (any more).
2026-12-18T16:19:44.7037423Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_NewThreadScheduler.html'
2026-12-18T16:19:44.7200419Z 2026-12-18T11:19:44: Creating report 587/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.ObserveOn`1)
2026-12-18T16:19:44.7200904Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/Synchronization.ObserveOn.cs' does not exist (any more).
2026-12-18T16:19:44.7201250Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ObserveOn_1.html'
2026-12-18T16:19:44.7201689Z 2026-12-18T11:19:44: Creating report 588/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.ScheduledItem`1)
2026-12-18T16:19:44.7202080Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/ScheduledItem.cs' does not exist (any more).
2026-12-18T16:19:44.7202414Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ScheduledItem_1.html'
2026-12-18T16:19:44.7202749Z 2026-12-18T11:19:44: Creating report 589/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.ScheduledItem`2)
2026-12-18T16:19:44.7203123Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/ScheduledItem.cs' does not exist (any more).
2026-12-18T16:19:44.7203448Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ScheduledItem_2.html'
2026-12-18T16:19:44.7229932Z 2026-12-18T11:19:44: Creating report 590/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.Scheduler)
2026-12-18T16:19:44.7230577Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/Scheduler.Async.cs' does not exist (any more).
2026-12-18T16:19:44.7231072Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/Scheduler.cs' does not exist (any more).
2026-12-18T16:19:44.7231585Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/Scheduler.Recursive.cs' does not exist (any more).
2026-12-18T16:19:44.7232080Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/Scheduler.Services.cs' does not exist (any more).
2026-12-18T16:19:44.7232602Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/Scheduler.Services.Emulation.cs' does not exist (any more).
2026-12-18T16:19:44.7233066Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/Scheduler.Simple.cs' does not exist (any more).
2026-12-18T16:19:44.7233537Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/Scheduler.Wrappers.cs' does not exist (any more).
2026-12-18T16:19:44.7233960Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Scheduler.html'
2026-12-18T16:19:44.7242405Z 2026-12-18T11:19:44: Creating report 591/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.SchedulerDefaults)
2026-12-18T16:19:44.7242973Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/SchedulerDefaults.cs' does not exist (any more).
2026-12-18T16:19:44.7243201Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_SchedulerDefaults.html'
2026-12-18T16:19:44.7256343Z 2026-12-18T11:19:44: Creating report 592/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.SchedulerOperation)
2026-12-18T16:19:44.7257049Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/SchedulerOperation.cs' does not exist (any more).
2026-12-18T16:19:44.7274903Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_SchedulerOperation.html'
2026-12-18T16:19:44.7275576Z 2026-12-18T11:19:44: Creating report 593/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.SchedulerOperationAwaiter)
2026-12-18T16:19:44.7276597Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/SchedulerOperation.cs' does not exist (any more).
2026-12-18T16:19:44.7277269Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_SchedulerOperationAwaiter.html'
2026-12-18T16:19:44.7278083Z 2026-12-18T11:19:44: Creating report 594/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.SchedulerQueue`1)
2026-12-18T16:19:44.7278967Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/SchedulerQueue.cs' does not exist (any more).
2026-12-18T16:19:44.7279805Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_SchedulerQueue_1.html'
2026-12-18T16:19:44.7290756Z 2026-12-18T11:19:44: Creating report 595/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.SchedulerWrapper)
2026-12-18T16:19:44.7293267Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/SchedulerWrapper.cs' does not exist (any more).
2026-12-18T16:19:44.7297862Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_SchedulerWrapper.html'
2026-12-18T16:19:44.7306895Z 2026-12-18T11:19:44: Creating report 596/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.StopwatchImpl)
2026-12-18T16:19:44.7307171Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Internal/StopwatchImpl.cs' does not exist (any more).
2026-12-18T16:19:44.7307379Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_StopwatchImpl.html'
2026-12-18T16:19:44.7320397Z 2026-12-18T11:19:44: Creating report 597/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.Synchronization)
2026-12-18T16:19:44.7320669Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/Synchronization.cs' does not exist (any more).
2026-12-18T16:19:44.7321040Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Synchronization.html'
2026-12-18T16:19:44.7330764Z 2026-12-18T11:19:44: Creating report 598/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.SynchronizationContextExtensions)
2026-12-18T16:19:44.7331234Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Internal/SynchronizationContextExtensions.cs' does not exist (any more).
2026-12-18T16:19:44.7331606Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_SynchronizationContextExtensions.html'
2026-12-18T16:19:44.7351958Z 2026-12-18T11:19:44: Creating report 599/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.SynchronizationContextScheduler)
2026-12-18T16:19:44.7352584Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/SynchronizationContextScheduler.cs' does not exist (any more).
2026-12-18T16:19:44.7353146Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_SynchronizationContextScheduler.html'
2026-12-18T16:19:44.7357102Z 2026-12-18T11:19:44: Creating report 600/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.Synchronize`1)
2026-12-18T16:19:44.7357527Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/Synchronization.Synchronize.cs' does not exist (any more).
2026-12-18T16:19:44.7358675Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Synchronize_1.html'
2026-12-18T16:19:44.7398584Z 2026-12-18T11:19:44: Creating report 601/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.TaskHelpers)
2026-12-18T16:19:44.7398872Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/TaskHelpers.cs' does not exist (any more).
2026-12-18T16:19:44.7399387Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_TaskHelpers.html'
2026-12-18T16:19:44.7407747Z 2026-12-18T11:19:44: Creating report 602/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.TaskPoolScheduler)
2026-12-18T16:19:44.7408149Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/TaskPoolScheduler.cs' does not exist (any more).
2026-12-18T16:19:44.7408431Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_TaskPoolScheduler.html'
2026-12-18T16:19:44.7419580Z 2026-12-18T11:19:44: Creating report 603/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.ThreadPoolScheduler)
2026-12-18T16:19:44.7419938Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/ThreadPoolScheduler.cs' does not exist (any more).
2026-12-18T16:19:44.7420171Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ThreadPoolScheduler.html'
2026-12-18T16:19:44.7436305Z 2026-12-18T11:19:44: Creating report 604/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.UserWorkItem`1)
2026-12-18T16:19:44.7436586Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/UserWorkItem.cs' does not exist (any more).
2026-12-18T16:19:44.7436818Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_UserWorkItem_1.html'
2026-12-18T16:19:44.7447369Z 2026-12-18T11:19:44: Creating report 605/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.VirtualTimeScheduler`2)
2026-12-18T16:19:44.7466401Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/VirtualTimeScheduler.cs' does not exist (any more).
2026-12-18T16:19:44.7466761Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_VirtualTimeScheduler_2.html'
2026-12-18T16:19:44.7467032Z 2026-12-18T11:19:44: Creating report 606/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.VirtualTimeSchedulerBase`2)
2026-12-18T16:19:44.7467316Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/VirtualTimeScheduler.cs' does not exist (any more).
2026-12-18T16:19:44.7468036Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_VirtualTimeSchedulerBase_2.html'
2026-12-18T16:19:44.7489944Z 2026-12-18T11:19:44: Creating report 607/984 (Assembly: System.Reactive, Class: System.Reactive.Concurrency.VirtualTimeSchedulerExtensions)
2026-12-18T16:19:44.7491564Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Concurrency/VirtualTimeScheduler.Extensions.cs' does not exist (any more).
2026-12-18T16:19:44.7492952Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_VirtualTimeSchedulerExtensions.html'
2026-12-18T16:19:44.7495856Z 2026-12-18T11:19:44: Creating report 608/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.AnonymousDisposable)
2026-12-18T16:19:44.7496148Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Disposables/AnonymousDisposable.cs' does not exist (any more).
2026-12-18T16:19:44.7496426Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_AnonymousDisposable.html'
2026-12-18T16:19:44.7507824Z 2026-12-18T11:19:44: Creating report 609/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.AnonymousDisposable`1)
2026-12-18T16:19:44.7508193Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Disposables/AnonymousDisposable.cs' does not exist (any more).
2026-12-18T16:19:44.7508483Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_AnonymousDisposable_1.html'
2026-12-18T16:19:44.7519548Z 2026-12-18T11:19:44: Creating report 610/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.BooleanDisposable)
2026-12-18T16:19:44.7520742Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Disposables/BooleanDisposable.cs' does not exist (any more).
2026-12-18T16:19:44.7521198Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_BooleanDisposable.html'
2026-12-18T16:19:44.7547566Z 2026-12-18T11:19:44: Creating report 611/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.CancellationDisposable)
2026-12-18T16:19:44.7548297Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Disposables/CancellationDisposable.cs' does not exist (any more).
2026-12-18T16:19:44.7548668Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_CancellationDisposable.html'
2026-12-18T16:19:44.7575655Z 2026-12-18T11:19:44: Creating report 612/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.CompositeDisposable)
2026-12-18T16:19:44.7576145Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Disposables/CompositeDisposable.cs' does not exist (any more).
2026-12-18T16:19:44.7686148Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_CompositeDisposable.html'
2026-12-18T16:19:44.7835718Z 2026-12-18T11:19:44: Creating report 613/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.ContextDisposable)
2026-12-18T16:19:44.7836037Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Disposables/ContextDisposable.cs' does not exist (any more).
2026-12-18T16:19:44.7836356Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ContextDisposable.html'
2026-12-18T16:19:44.7848931Z 2026-12-18T11:19:44: Creating report 614/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.Disposable)
2026-12-18T16:19:44.7849375Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Disposables/Disposable.cs' does not exist (any more).
2026-12-18T16:19:44.7849661Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Disposable.html'
2026-12-18T16:19:44.7862879Z 2026-12-18T11:19:44: Creating report 615/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.MultipleAssignmentDisposable)
2026-12-18T16:19:44.7864441Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Disposables/MultipleAssignmentDisposable.cs' does not exist (any more).
2026-12-18T16:19:44.7865532Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_MultipleAssignmentDisposable.html'
2026-12-18T16:19:44.7878033Z 2026-12-18T11:19:44: Creating report 616/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.RefCountDisposable)
2026-12-18T16:19:44.7909702Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Disposables/RefCountDisposable.cs' does not exist (any more).
2026-12-18T16:19:44.7909968Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_RefCountDisposable.html'
2026-12-18T16:19:44.7910217Z 2026-12-18T11:19:44: Creating report 617/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.ScheduledDisposable)
2026-12-18T16:19:44.7910469Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Disposables/ScheduledDisposable.cs' does not exist (any more).
2026-12-18T16:19:44.7910708Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ScheduledDisposable.html'
2026-12-18T16:19:44.7910942Z 2026-12-18T11:19:44: Creating report 618/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.SerialDisposable)
2026-12-18T16:19:44.7911376Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Disposables/SerialDisposable.cs' does not exist (any more).
2026-12-18T16:19:44.7911621Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_SerialDisposable.html'
2026-12-18T16:19:44.7918693Z 2026-12-18T11:19:44: Creating report 619/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.SingleAssignmentDisposable)
2026-12-18T16:19:44.7919398Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Disposables/SingleAssignmentDisposable.cs' does not exist (any more).
2026-12-18T16:19:44.7919840Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_SingleAssignmentDisposable.html'
2026-12-18T16:19:44.7932959Z 2026-12-18T11:19:44: Creating report 620/984 (Assembly: System.Reactive, Class: System.Reactive.Disposables.StableCompositeDisposable)
2026-12-18T16:19:44.7933563Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Disposables/StableCompositeDisposable.cs' does not exist (any more).
2026-12-18T16:19:44.7934181Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_StableCompositeDisposable.html'
2026-12-18T16:19:44.7966275Z 2026-12-18T11:19:44: Creating report 621/984 (Assembly: System.Reactive, Class: System.Reactive.Either`2)
2026-12-18T16:19:44.7966654Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Internal/Either.Generic.cs' does not exist (any more).
2026-12-18T16:19:44.7966970Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Either_2.html'
2026-12-18T16:19:44.7992260Z 2026-12-18T11:19:44: Creating report 622/984 (Assembly: System.Reactive, Class: System.Reactive.EventPattern`1)
2026-12-18T16:19:44.7992567Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/EventPattern.cs' does not exist (any more).
2026-12-18T16:19:44.7992809Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_EventPattern_1.html'
2026-12-18T16:19:44.7993033Z 2026-12-18T11:19:44: Creating report 623/984 (Assembly: System.Reactive, Class: System.Reactive.EventPattern`2)
2026-12-18T16:19:44.7993320Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/EventPattern.cs' does not exist (any more).
2026-12-18T16:19:44.7993747Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_EventPattern_2.html'
2026-12-18T16:19:44.7993986Z 2026-12-18T11:19:44: Creating report 624/984 (Assembly: System.Reactive, Class: System.Reactive.EventPatternSource`1)
2026-12-18T16:19:44.7994234Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/EventPatternSource.cs' does not exist (any more).
2026-12-18T16:19:44.7994453Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_EventPatternSource_1.html'
2026-12-18T16:19:44.7994687Z 2026-12-18T11:19:44: Creating report 625/984 (Assembly: System.Reactive, Class: System.Reactive.EventPatternSourceBase`2)
2026-12-18T16:19:44.7994928Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/EventPatternSourceBase.cs' does not exist (any more).
2026-12-18T16:19:44.7995159Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_EventPatternSourceBase_2.html'
2026-12-18T16:19:44.8003877Z 2026-12-18T11:19:44: Creating report 626/984 (Assembly: System.Reactive, Class: System.Reactive.EventSource`1)
2026-12-18T16:19:44.8004132Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/EventSource.cs' does not exist (any more).
2026-12-18T16:19:44.8004355Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_EventSource_1.html'
2026-12-18T16:19:44.8004602Z 2026-12-18T11:19:44: Creating report 627/984 (Assembly: System.Reactive, Class: System.Reactive.ExceptionHelper)
2026-12-18T16:19:44.8004843Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Internal/ExceptionHelper.cs' does not exist (any more).
2026-12-18T16:19:44.8005441Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ExceptionHelper.html'
2026-12-18T16:19:44.8012773Z 2026-12-18T11:19:44: Creating report 628/984 (Assembly: System.Reactive, Class: System.Reactive.ExceptionHelpers)
2026-12-18T16:19:44.8014086Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Internal/ExceptionServices.cs' does not exist (any more).
2026-12-18T16:19:44.8014343Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ExceptionHelpers.html'
2026-12-18T16:19:44.8022814Z 2026-12-18T11:19:44: Creating report 629/984 (Assembly: System.Reactive, Class: System.Reactive.HalfSerializer)
2026-12-18T16:19:44.8023112Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Internal/HalfSerializer.cs' does not exist (any more).
2026-12-18T16:19:44.8023340Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_HalfSerializer.html'
2026-12-18T16:19:44.8029077Z 2026-12-18T11:19:44: Creating report 630/984 (Assembly: System.Reactive, Class: System.Reactive.Helpers)
2026-12-18T16:19:44.8030652Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Internal/Helpers.cs' does not exist (any more).
2026-12-18T16:19:44.8030883Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Helpers.html'
2026-12-18T16:19:44.8038141Z 2026-12-18T11:19:44: Creating report 631/984 (Assembly: System.Reactive, Class: System.Reactive.IdentitySink`1)
2026-12-18T16:19:44.8038439Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Internal/IdentitySink.cs' does not exist (any more).
2026-12-18T16:19:44.8038665Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_IdentitySink_1.html'
2026-12-18T16:19:44.8045589Z 2026-12-18T11:19:44: Creating report 632/984 (Assembly: System.Reactive, Class: System.Reactive.ImmutableList`1)
2026-12-18T16:19:44.8046068Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Internal/ImmutableList.cs' does not exist (any more).
2026-12-18T16:19:44.8047358Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ImmutableList_1.html'
2026-12-18T16:19:44.8054320Z 2026-12-18T11:19:44: Creating report 633/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan)
2026-12-18T16:19:44.8054614Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:44.8055254Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ActivePlan.html'
2026-12-18T16:19:44.8062462Z 2026-12-18T11:19:44: Creating report 634/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`1)
2026-12-18T16:19:44.8062730Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:44.8064537Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ActivePlan_1.html'
2026-12-18T16:19:44.8071353Z 2026-12-18T11:19:44: Creating report 635/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`10)
2026-12-18T16:19:44.8071783Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:44.8072077Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ActivePlan_10.html'
2026-12-18T16:19:44.8079812Z 2026-12-18T11:19:44: Creating report 636/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`11)
2026-12-18T16:19:44.8080371Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:44.8080643Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ActivePlan_11.html'
2026-12-18T16:19:44.8089412Z 2026-12-18T11:19:44: Creating report 637/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`12)
2026-12-18T16:19:44.8089816Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:44.8090107Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ActivePlan_12.html'
2026-12-18T16:19:44.8102823Z 2026-12-18T11:19:44: Creating report 638/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`13)
2026-12-18T16:19:44.8103181Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:44.8103470Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ActivePlan_13.html'
2026-12-18T16:19:44.8109813Z 2026-12-18T11:19:44: Creating report 639/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`14)
2026-12-18T16:19:44.8110232Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:44.8110524Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ActivePlan_14.html'
2026-12-18T16:19:44.8118232Z 2026-12-18T11:19:44: Creating report 640/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`15)
2026-12-18T16:19:44.8118594Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:44.8119234Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ActivePlan_15.html'
2026-12-18T16:19:44.8127140Z 2026-12-18T11:19:44: Creating report 641/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`16)
2026-12-18T16:19:44.8127917Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:44.8128472Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ActivePlan_16.html'
2026-12-18T16:19:44.8137223Z 2026-12-18T11:19:44: Creating report 642/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`2)
2026-12-18T16:19:44.8137703Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:44.8138013Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ActivePlan_2.html'
2026-12-18T16:19:44.8145376Z 2026-12-18T11:19:44: Creating report 643/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`3)
2026-12-18T16:19:44.8145898Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:44.8146239Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ActivePlan_3.html'
2026-12-18T16:19:44.8154030Z 2026-12-18T11:19:44: Creating report 644/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`4)
2026-12-18T16:19:44.8154441Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:44.8154719Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ActivePlan_4.html'
2026-12-18T16:19:44.8161379Z 2026-12-18T11:19:44: Creating report 645/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`5)
2026-12-18T16:19:44.8161749Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:44.8162083Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ActivePlan_5.html'
2026-12-18T16:19:44.8172448Z 2026-12-18T11:19:44: Creating report 646/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`6)
2026-12-18T16:19:44.8172837Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:44.8173129Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ActivePlan_6.html'
2026-12-18T16:19:44.8180602Z 2026-12-18T11:19:44: Creating report 647/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`7)
2026-12-18T16:19:44.8180971Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:44.8181268Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ActivePlan_7.html'
2026-12-18T16:19:44.8188520Z 2026-12-18T11:19:44: Creating report 648/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`8)
2026-12-18T16:19:44.8188993Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:44.8189425Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ActivePlan_8.html'
2026-12-18T16:19:44.8196772Z 2026-12-18T11:19:44: Creating report 649/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.ActivePlan`9)
2026-12-18T16:19:44.8197082Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/ActivePlan.cs' does not exist (any more).
2026-12-18T16:19:44.8197338Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ActivePlan_9.html'
2026-12-18T16:19:44.8205146Z 2026-12-18T11:19:44: Creating report 650/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.JoinObserver`1)
2026-12-18T16:19:44.8206154Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/JoinObserver.cs' does not exist (any more).
2026-12-18T16:19:44.8206728Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_JoinObserver_1.html'
2026-12-18T16:19:44.8213675Z 2026-12-18T11:19:44: Creating report 651/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern)
2026-12-18T16:19:44.8213985Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:44.8214200Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Pattern.html'
2026-12-18T16:19:44.8220555Z 2026-12-18T11:19:44: Creating report 652/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`1)
2026-12-18T16:19:44.8220833Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:44.8221043Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Pattern_1.html'
2026-12-18T16:19:44.8228234Z 2026-12-18T11:19:44: Creating report 653/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`10)
2026-12-18T16:19:44.8228519Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:44.8228737Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Pattern_10.html'
2026-12-18T16:19:44.8236141Z 2026-12-18T11:19:44: Creating report 654/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`11)
2026-12-18T16:19:44.8236386Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:44.8237013Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Pattern_11.html'
2026-12-18T16:19:44.8244751Z 2026-12-18T11:19:44: Creating report 655/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`12)
2026-12-18T16:19:44.8245510Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:44.8245958Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Pattern_12.html'
2026-12-18T16:19:44.8253240Z 2026-12-18T11:19:44: Creating report 656/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`13)
2026-12-18T16:19:44.8253598Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:44.8253931Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Pattern_13.html'
2026-12-18T16:19:44.8263180Z 2026-12-18T11:19:44: Creating report 657/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`14)
2026-12-18T16:19:44.8263524Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:44.8264022Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Pattern_14.html'
2026-12-18T16:19:44.8273295Z 2026-12-18T11:19:44: Creating report 658/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`15)
2026-12-18T16:19:44.8273571Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:44.8273804Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Pattern_15.html'
2026-12-18T16:19:44.8286072Z 2026-12-18T11:19:44: Creating report 659/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`16)
2026-12-18T16:19:44.8286337Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:44.8286656Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Pattern_16.html'
2026-12-18T16:19:44.8302707Z 2026-12-18T11:19:44: Creating report 660/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`2)
2026-12-18T16:19:44.8318392Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:44.8320647Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Pattern_2.html'
2026-12-18T16:19:44.8321748Z 2026-12-18T11:19:44: Creating report 661/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`3)
2026-12-18T16:19:44.8322640Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:44.8324203Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Pattern_3.html'
2026-12-18T16:19:44.8325134Z 2026-12-18T11:19:44: Creating report 662/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`4)
2026-12-18T16:19:44.8331028Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:44.8339147Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Pattern_4.html'
2026-12-18T16:19:44.8342084Z 2026-12-18T11:19:44: Creating report 663/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`5)
2026-12-18T16:19:44.8344735Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:44.8348035Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Pattern_5.html'
2026-12-18T16:19:44.8351990Z 2026-12-18T11:19:44: Creating report 664/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`6)
2026-12-18T16:19:44.8353081Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:44.8353897Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Pattern_6.html'
2026-12-18T16:19:44.8354705Z 2026-12-18T11:19:44: Creating report 665/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`7)
2026-12-18T16:19:44.8359440Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:44.8360833Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Pattern_7.html'
2026-12-18T16:19:44.8361986Z 2026-12-18T11:19:44: Creating report 666/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`8)
2026-12-18T16:19:44.8362897Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:44.8363677Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Pattern_8.html'
2026-12-18T16:19:44.8365448Z 2026-12-18T11:19:44: Creating report 667/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Pattern`9)
2026-12-18T16:19:44.8367509Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Pattern.cs' does not exist (any more).
2026-12-18T16:19:44.8368720Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Pattern_9.html'
2026-12-18T16:19:44.8374347Z 2026-12-18T11:19:44: Creating report 668/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`1)
2026-12-18T16:19:44.8375309Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:44.8376670Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Plan_1.html'
2026-12-18T16:19:44.8382889Z 2026-12-18T11:19:44: Creating report 669/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`10)
2026-12-18T16:19:44.8383166Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:44.8383392Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Plan_10.html'
2026-12-18T16:19:44.8390186Z 2026-12-18T11:19:44: Creating report 670/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`11)
2026-12-18T16:19:44.8390414Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:44.8390645Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Plan_11.html'
2026-12-18T16:19:44.8402937Z 2026-12-18T11:19:44: Creating report 671/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`12)
2026-12-18T16:19:44.8403216Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:44.8403462Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Plan_12.html'
2026-12-18T16:19:44.8409718Z 2026-12-18T11:19:44: Creating report 672/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`13)
2026-12-18T16:19:44.8410243Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:44.8425340Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Plan_13.html'
2026-12-18T16:19:44.8425910Z 2026-12-18T11:19:44: Creating report 673/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`14)
2026-12-18T16:19:44.8441115Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:44.8441647Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Plan_14.html'
2026-12-18T16:19:44.8451993Z 2026-12-18T11:19:44: Creating report 674/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`15)
2026-12-18T16:19:44.8452372Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:44.8452635Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Plan_15.html'
2026-12-18T16:19:44.8460134Z 2026-12-18T11:19:44: Creating report 675/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`16)
2026-12-18T16:19:44.8461484Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:44.8462334Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Plan_16.html'
2026-12-18T16:19:44.8474021Z 2026-12-18T11:19:44: Creating report 676/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`17)
2026-12-18T16:19:44.8475691Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:44.8476384Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Plan_17.html'
2026-12-18T16:19:44.8478480Z 2026-12-18T11:19:44: Creating report 677/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`2)
2026-12-18T16:19:44.8479189Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:44.8479827Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Plan_2.html'
2026-12-18T16:19:44.8517854Z 2026-12-18T11:19:44: Creating report 678/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`3)
2026-12-18T16:19:44.8518193Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:44.8518414Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Plan_3.html'
2026-12-18T16:19:44.8518651Z 2026-12-18T11:19:44: Creating report 679/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`4)
2026-12-18T16:19:44.8518899Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:44.8519119Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Plan_4.html'
2026-12-18T16:19:44.8519352Z 2026-12-18T11:19:44: Creating report 680/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`5)
2026-12-18T16:19:44.8519589Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:44.8519807Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Plan_5.html'
2026-12-18T16:19:44.8520021Z 2026-12-18T11:19:44: Creating report 681/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`6)
2026-12-18T16:19:44.8520248Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:44.8520456Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Plan_6.html'
2026-12-18T16:19:44.8524179Z 2026-12-18T11:19:44: Creating report 682/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`7)
2026-12-18T16:19:44.8524425Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:44.8524638Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Plan_7.html'
2026-12-18T16:19:44.8531382Z 2026-12-18T11:19:44: Creating report 683/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`8)
2026-12-18T16:19:44.8531906Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:44.8532110Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Plan_8.html'
2026-12-18T16:19:44.8539186Z 2026-12-18T11:19:44: Creating report 684/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.Plan`9)
2026-12-18T16:19:44.8539629Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/Plan.cs' does not exist (any more).
2026-12-18T16:19:44.8539850Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Plan_9.html'
2026-12-18T16:19:44.8550562Z 2026-12-18T11:19:44: Creating report 685/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern)
2026-12-18T16:19:44.8550980Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:44.8551277Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_QueryablePattern.html'
2026-12-18T16:19:44.8561922Z 2026-12-18T11:19:44: Creating report 686/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`10)
2026-12-18T16:19:44.8562332Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:44.8562646Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_QueryablePattern_10.html'
2026-12-18T16:19:44.8562958Z 2026-12-18T11:19:44: Creating report 687/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`11)
2026-12-18T16:19:44.8563274Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:44.8563577Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_QueryablePattern_11.html'
2026-12-18T16:19:44.8578560Z 2026-12-18T11:19:44: Creating report 688/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`12)
2026-12-18T16:19:44.8578968Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:44.8579291Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_QueryablePattern_12.html'
2026-12-18T16:19:44.8579584Z 2026-12-18T11:19:44: Creating report 689/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`13)
2026-12-18T16:19:44.8579896Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:44.8580400Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_QueryablePattern_13.html'
2026-12-18T16:19:44.8589960Z 2026-12-18T11:19:44: Creating report 690/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`14)
2026-12-18T16:19:44.8590665Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:44.8597447Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_QueryablePattern_14.html'
2026-12-18T16:19:44.8612346Z 2026-12-18T11:19:44: Creating report 691/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`15)
2026-12-18T16:19:44.8613790Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:44.8614288Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_QueryablePattern_15.html'
2026-12-18T16:19:44.8614770Z 2026-12-18T11:19:44: Creating report 692/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`16)
2026-12-18T16:19:44.8615250Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:44.8615699Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_QueryablePattern_16.html'
2026-12-18T16:19:44.8616864Z 2026-12-18T11:19:44: Creating report 693/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`2)
2026-12-18T16:19:44.8629982Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:44.8630978Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_QueryablePattern_2.html'
2026-12-18T16:19:44.8631437Z 2026-12-18T11:19:44: Creating report 694/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`3)
2026-12-18T16:19:44.8632111Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:44.8632549Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_QueryablePattern_3.html'
2026-12-18T16:19:44.8634779Z 2026-12-18T11:19:44: Creating report 695/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`4)
2026-12-18T16:19:44.8635496Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:44.8636479Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_QueryablePattern_4.html'
2026-12-18T16:19:44.8643597Z 2026-12-18T11:19:44: Creating report 696/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`5)
2026-12-18T16:19:44.8643960Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:44.8645551Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_QueryablePattern_5.html'
2026-12-18T16:19:44.8660679Z 2026-12-18T11:19:44: Creating report 697/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`6)
2026-12-18T16:19:44.8661046Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:44.8661299Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_QueryablePattern_6.html'
2026-12-18T16:19:44.8665574Z 2026-12-18T11:19:44: Creating report 698/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`7)
2026-12-18T16:19:44.8665892Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:44.8666163Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_QueryablePattern_7.html'
2026-12-18T16:19:44.8668746Z 2026-12-18T11:19:44: Creating report 699/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`8)
2026-12-18T16:19:44.8669082Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:44.8669349Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_QueryablePattern_8.html'
2026-12-18T16:19:44.8677433Z 2026-12-18T11:19:44: Creating report 700/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePattern`9)
2026-12-18T16:19:44.8677759Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePattern.cs' does not exist (any more).
2026-12-18T16:19:44.8678043Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_QueryablePattern_9.html'
2026-12-18T16:19:44.8686028Z 2026-12-18T11:19:44: Creating report 701/984 (Assembly: System.Reactive, Class: System.Reactive.Joins.QueryablePlan`1)
2026-12-18T16:19:44.8686769Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Joins/QueryablePlan.cs' does not exist (any more).
2026-12-18T16:19:44.8687185Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_QueryablePlan_1.html'
2026-12-18T16:19:44.8693065Z 2026-12-18T11:19:44: Creating report 702/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.DefaultQueryServices)
2026-12-18T16:19:44.8693457Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Internal/QueryServices.cs' does not exist (any more).
2026-12-18T16:19:44.8693764Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_DefaultQueryServices.html'
2026-12-18T16:19:44.8701382Z 2026-12-18T11:19:44: Creating report 703/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.GroupedObservable`2)
2026-12-18T16:19:44.8701726Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/GroupedObservable.cs' does not exist (any more).
2026-12-18T16:19:44.8702418Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_GroupedObservable_2.html'
2026-12-18T16:19:44.8709483Z 2026-12-18T11:19:44: Creating report 704/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.LocalQueryMethodImplementationTypeAttribute)
2026-12-18T16:19:44.8710132Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/LocalQueryMethodImplementationTypeAttribute.cs' does not exist (any more).
2026-12-18T16:19:44.8710479Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_LocalQueryMethodImplementationTypeAttribute.html'
2026-12-18T16:19:44.8717855Z 2026-12-18T11:19:44: Creating report 705/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.Observable)
2026-12-18T16:19:44.8718172Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable_.cs' does not exist (any more).
2026-12-18T16:19:44.8718501Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Aggregates.cs' does not exist (any more).
2026-12-18T16:19:44.8722583Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Async.cs' does not exist (any more).
2026-12-18T16:19:44.8737195Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Awaiter.cs' does not exist (any more).
2026-12-18T16:19:44.8737613Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Binding.cs' does not exist (any more).
2026-12-18T16:19:44.8737975Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Blocking.cs' does not exist (any more).
2026-12-18T16:19:44.8738305Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Concurrency.cs' does not exist (any more).
2026-12-18T16:19:44.8738626Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Conversions.cs' does not exist (any more).
2026-12-18T16:19:44.8738944Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Creation.cs' does not exist (any more).
2026-12-18T16:19:44.8739260Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Events.cs' does not exist (any more).
2026-12-18T16:19:44.8739571Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Imperative.cs' does not exist (any more).
2026-12-18T16:19:44.8739886Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Joins.cs' does not exist (any more).
2026-12-18T16:19:44.8740201Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Multiple.cs' does not exist (any more).
2026-12-18T16:19:44.8740516Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Single.cs' does not exist (any more).
2026-12-18T16:19:44.8740860Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.StandardSequenceOperators.cs' does not exist (any more).
2026-12-18T16:19:44.8741466Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable.Time.cs' does not exist (any more).
2026-12-18T16:19:44.8746986Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Observable.html'
2026-12-18T16:19:44.8797027Z 2026-12-18T11:19:44: Creating report 706/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableEx)
2026-12-18T16:19:44.8797444Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/ObservableEx.cs' does not exist (any more).
2026-12-18T16:19:44.8798677Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ObservableEx.html'
2026-12-18T16:19:44.8808518Z 2026-12-18T11:19:44: Creating report 707/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AddRef`1)
2026-12-18T16:19:44.8809218Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/AddRef.cs' does not exist (any more).
2026-12-18T16:19:44.8809659Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_AddRef_1.html'
2026-12-18T16:19:44.8819112Z 2026-12-18T11:19:44: Creating report 708/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Aggregate`1)
2026-12-18T16:19:44.8819480Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Aggregate.cs' does not exist (any more).
2026-12-18T16:19:44.8821164Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Aggregate_1.html'
2026-12-18T16:19:44.8834380Z 2026-12-18T11:19:44: Creating report 709/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Aggregate`2)
2026-12-18T16:19:44.8834874Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Aggregate.cs' does not exist (any more).
2026-12-18T16:19:44.8835256Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Aggregate_2.html'
2026-12-18T16:19:44.8843787Z 2026-12-18T11:19:44: Creating report 710/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Aggregate`3)
2026-12-18T16:19:44.8844266Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Aggregate.cs' does not exist (any more).
2026-12-18T16:19:44.8844640Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Aggregate_3.html'
2026-12-18T16:19:44.8850228Z 2026-12-18T11:19:44: Creating report 711/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.All`1)
2026-12-18T16:19:44.8850593Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/All.cs' does not exist (any more).
2026-12-18T16:19:44.8850875Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_All_1.html'
2026-12-18T16:19:44.8860826Z 2026-12-18T11:19:44: Creating report 712/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Amb`1)
2026-12-18T16:19:44.8861169Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Amb.cs' does not exist (any more).
2026-12-18T16:19:44.8861479Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Amb_1.html'
2026-12-18T16:19:44.8867444Z 2026-12-18T11:19:44: Creating report 713/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AmbCoordinator`1)
2026-12-18T16:19:44.8867794Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/AmbMany.cs' does not exist (any more).
2026-12-18T16:19:44.8868100Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_AmbCoordinator_1.html'
2026-12-18T16:19:44.8888667Z 2026-12-18T11:19:44: Creating report 714/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AmbManyArray`1)
2026-12-18T16:19:44.8889325Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/AmbMany.cs' does not exist (any more).
2026-12-18T16:19:44.8889788Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_AmbManyArray_1.html'
2026-12-18T16:19:44.8917217Z 2026-12-18T11:19:44: Creating report 715/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AmbManyEnumerable`1)
2026-12-18T16:19:44.8917743Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/AmbMany.cs' does not exist (any more).
2026-12-18T16:19:44.8918044Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_AmbManyEnumerable_1.html'
2026-12-18T16:19:44.8918361Z 2026-12-18T11:19:44: Creating report 716/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Any`1)
2026-12-18T16:19:44.8918684Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Any.cs' does not exist (any more).
2026-12-18T16:19:44.8918961Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Any_1.html'
2026-12-18T16:19:44.8919332Z 2026-12-18T11:19:44: Creating report 717/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AppendPrepend`1)
2026-12-18T16:19:44.8919675Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/AppendPrepend.cs' does not exist (any more).
2026-12-18T16:19:44.8919968Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_AppendPrepend_1.html'
2026-12-18T16:19:44.8926003Z 2026-12-18T11:19:44: Creating report 718/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AsObservable`1)
2026-12-18T16:19:44.8926292Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/AsObservable.cs' does not exist (any more).
2026-12-18T16:19:44.8926822Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_AsObservable_1.html'
2026-12-18T16:19:44.8935653Z 2026-12-18T11:19:44: Creating report 719/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AutoConnect`1)
2026-12-18T16:19:44.8936051Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/AutoConnect.cs' does not exist (any more).
2026-12-18T16:19:44.8962176Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_AutoConnect_1.html'
2026-12-18T16:19:44.8963205Z 2026-12-18T11:19:44: Creating report 720/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AverageDecimal)
2026-12-18T16:19:44.8963734Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Average.cs' does not exist (any more).
2026-12-18T16:19:44.8964125Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_AverageDecimal.html'
2026-12-18T16:19:44.8964590Z 2026-12-18T11:19:44: Creating report 721/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AverageDecimalNullable)
2026-12-18T16:19:44.8965024Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Average.cs' does not exist (any more).
2026-12-18T16:19:44.8965399Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_AverageDecimalNullable.html'
2026-12-18T16:19:44.8972542Z 2026-12-18T11:19:44: Creating report 722/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AverageDouble)
2026-12-18T16:19:44.8973027Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Average.cs' does not exist (any more).
2026-12-18T16:19:44.8973414Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_AverageDouble.html'
2026-12-18T16:19:44.8981087Z 2026-12-18T11:19:44: Creating report 723/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AverageDoubleNullable)
2026-12-18T16:19:44.8981598Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Average.cs' does not exist (any more).
2026-12-18T16:19:44.8982039Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_AverageDoubleNullable.html'
2026-12-18T16:19:44.9000946Z 2026-12-18T11:19:44: Creating report 724/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AverageInt32)
2026-12-18T16:19:44.9001713Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Average.cs' does not exist (any more).
2026-12-18T16:19:44.9002041Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_AverageInt32.html'
2026-12-18T16:19:44.9010744Z 2026-12-18T11:19:44: Creating report 725/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AverageInt32Nullable)
2026-12-18T16:19:44.9011271Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Average.cs' does not exist (any more).
2026-12-18T16:19:44.9011718Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_AverageInt32Nullable.html'
2026-12-18T16:19:44.9018673Z 2026-12-18T11:19:44: Creating report 726/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AverageInt64)
2026-12-18T16:19:44.9019149Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Average.cs' does not exist (any more).
2026-12-18T16:19:44.9019565Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_AverageInt64.html'
2026-12-18T16:19:44.9027338Z 2026-12-18T11:19:44: Creating report 727/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AverageInt64Nullable)
2026-12-18T16:19:44.9028021Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Average.cs' does not exist (any more).
2026-12-18T16:19:44.9028601Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_AverageInt64Nullable.html'
2026-12-18T16:19:44.9058057Z 2026-12-18T11:19:44: Creating report 728/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AverageSingle)
2026-12-18T16:19:44.9059997Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Average.cs' does not exist (any more).
2026-12-18T16:19:44.9060598Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_AverageSingle.html'
2026-12-18T16:19:44.9060919Z 2026-12-18T11:19:44: Creating report 729/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.AverageSingleNullable)
2026-12-18T16:19:44.9061252Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Average.cs' does not exist (any more).
2026-12-18T16:19:44.9061549Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_AverageSingleNullable.html'
2026-12-18T16:19:44.9061871Z 2026-12-18T11:19:44: Creating report 730/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.BaseBlocking`1)
2026-12-18T16:19:44.9062207Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/FirstLastBlocking.cs' does not exist (any more).
2026-12-18T16:19:44.9062507Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_BaseBlocking_1.html'
2026-12-18T16:19:44.9069046Z 2026-12-18T11:19:44: Creating report 731/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Buffer`1)
2026-12-18T16:19:44.9069434Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Buffer.cs' does not exist (any more).
2026-12-18T16:19:44.9069740Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Buffer_1.html'
2026-12-18T16:19:44.9074543Z 2026-12-18T11:19:44: Creating report 732/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Buffer`2)
2026-12-18T16:19:44.9074928Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Buffer.cs' does not exist (any more).
2026-12-18T16:19:44.9075407Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Buffer_2.html'
2026-12-18T16:19:44.9096256Z 2026-12-18T11:19:44: Creating report 733/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Case`2)
2026-12-18T16:19:44.9096996Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Case.cs' does not exist (any more).
2026-12-18T16:19:44.9097343Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Case_2.html'
2026-12-18T16:19:44.9098074Z 2026-12-18T11:19:44: Creating report 734/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Cast`2)
2026-12-18T16:19:44.9098519Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Cast.cs' does not exist (any more).
2026-12-18T16:19:44.9098873Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Cast_2.html'
2026-12-18T16:19:44.9102339Z 2026-12-18T11:19:44: Creating report 735/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Catch`1)
2026-12-18T16:19:44.9102799Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Catch.cs' does not exist (any more).
2026-12-18T16:19:44.9103085Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Catch_1.html'
2026-12-18T16:19:44.9110397Z 2026-12-18T11:19:44: Creating report 736/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Catch`2)
2026-12-18T16:19:44.9110766Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Catch.cs' does not exist (any more).
2026-12-18T16:19:44.9111053Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Catch_2.html'
2026-12-18T16:19:44.9119185Z 2026-12-18T11:19:44: Creating report 737/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ClassicEventProducer`2)
2026-12-18T16:19:44.9119560Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/FromEvent.cs' does not exist (any more).
2026-12-18T16:19:44.9120195Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ClassicEventProducer_2.html'
2026-12-18T16:19:44.9140330Z 2026-12-18T11:19:44: Creating report 738/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Collect`2)
2026-12-18T16:19:44.9141256Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Collect.cs' does not exist (any more).
2026-12-18T16:19:44.9141615Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Collect_2.html'
2026-12-18T16:19:44.9148181Z 2026-12-18T11:19:44: Creating report 739/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`10)
2026-12-18T16:19:44.9148654Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:44.9149449Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_CombineLatest_10.html'
2026-12-18T16:19:44.9157910Z 2026-12-18T11:19:44: Creating report 740/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`11)
2026-12-18T16:19:44.9158390Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:44.9158769Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_CombineLatest_11.html'
2026-12-18T16:19:44.9167176Z 2026-12-18T11:19:44: Creating report 741/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`12)
2026-12-18T16:19:44.9167636Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:44.9169506Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_CombineLatest_12.html'
2026-12-18T16:19:44.9185685Z 2026-12-18T11:19:44: Creating report 742/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`13)
2026-12-18T16:19:44.9186480Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:44.9186898Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_CombineLatest_13.html'
2026-12-18T16:19:44.9195057Z 2026-12-18T11:19:44: Creating report 743/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`14)
2026-12-18T16:19:44.9196440Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:44.9197058Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_CombineLatest_14.html'
2026-12-18T16:19:44.9203841Z 2026-12-18T11:19:44: Creating report 744/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`15)
2026-12-18T16:19:44.9204333Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:44.9204759Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_CombineLatest_15.html'
2026-12-18T16:19:44.9213178Z 2026-12-18T11:19:44: Creating report 745/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`16)
2026-12-18T16:19:44.9214364Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:44.9214959Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_CombineLatest_16.html'
2026-12-18T16:19:44.9222862Z 2026-12-18T11:19:44: Creating report 746/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`17)
2026-12-18T16:19:44.9223499Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:44.9224202Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_CombineLatest_17.html'
2026-12-18T16:19:44.9257110Z 2026-12-18T11:19:44: Creating report 747/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`2)
2026-12-18T16:19:44.9257973Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.cs' does not exist (any more).
2026-12-18T16:19:44.9258527Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_CombineLatest_2.html'
2026-12-18T16:19:44.9259505Z 2026-12-18T11:19:44: Creating report 748/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`3)
2026-12-18T16:19:44.9260058Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.cs' does not exist (any more).
2026-12-18T16:19:44.9260796Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_CombineLatest_3.html'
2026-12-18T16:19:44.9274059Z 2026-12-18T11:19:44: Creating report 749/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`4)
2026-12-18T16:19:44.9274615Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:44.9275030Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_CombineLatest_4.html'
2026-12-18T16:19:44.9290125Z 2026-12-18T11:19:44: Creating report 750/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`5)
2026-12-18T16:19:44.9291109Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:44.9291671Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_CombineLatest_5.html'
2026-12-18T16:19:44.9297894Z 2026-12-18T11:19:44: Creating report 751/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`6)
2026-12-18T16:19:44.9298191Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:44.9298437Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_CombineLatest_6.html'
2026-12-18T16:19:44.9314554Z 2026-12-18T11:19:44: Creating report 752/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`7)
2026-12-18T16:19:44.9316895Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:44.9318438Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_CombineLatest_7.html'
2026-12-18T16:19:44.9343229Z 2026-12-18T11:19:44: Creating report 753/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`8)
2026-12-18T16:19:44.9344956Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:44.9347755Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_CombineLatest_8.html'
2026-12-18T16:19:44.9372521Z 2026-12-18T11:19:44: Creating report 754/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatest`9)
2026-12-18T16:19:44.9373446Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.Generated.cs' does not exist (any more).
2026-12-18T16:19:44.9375228Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_CombineLatest_9.html'
2026-12-18T16:19:44.9412741Z 2026-12-18T11:19:44: Creating report 755/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatestObserver`1)
2026-12-18T16:19:44.9413620Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.cs' does not exist (any more).
2026-12-18T16:19:44.9414278Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_CombineLatestObserver_1.html'
2026-12-18T16:19:44.9423214Z 2026-12-18T11:19:44: Creating report 756/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.CombineLatestSink`1)
2026-12-18T16:19:44.9424903Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/CombineLatest.cs' does not exist (any more).
2026-12-18T16:19:44.9425450Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_CombineLatestSink_1.html'
2026-12-18T16:19:44.9442241Z 2026-12-18T11:19:44: Creating report 757/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Concat`1)
2026-12-18T16:19:44.9442802Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Concat.cs' does not exist (any more).
2026-12-18T16:19:44.9443083Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Concat_1.html'
2026-12-18T16:19:44.9459094Z 2026-12-18T11:19:44: Creating report 758/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ConcatMany`1)
2026-12-18T16:19:44.9459381Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/ConcatMany.cs' does not exist (any more).
2026-12-18T16:19:44.9459647Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ConcatMany_1.html'
2026-12-18T16:19:44.9478431Z 2026-12-18T11:19:44: Creating report 759/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Contains`1)
2026-12-18T16:19:44.9478743Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Contains.cs' does not exist (any more).
2026-12-18T16:19:44.9478964Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Contains_1.html'
2026-12-18T16:19:44.9492571Z 2026-12-18T11:19:44: Creating report 760/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Count`1)
2026-12-18T16:19:44.9492842Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Count.cs' does not exist (any more).
2026-12-18T16:19:44.9493084Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Count_1.html'
2026-12-18T16:19:44.9503113Z 2026-12-18T11:19:44: Creating report 761/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.DefaultIfEmpty`1)
2026-12-18T16:19:44.9503690Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/DefaultIfEmpty.cs' does not exist (any more).
2026-12-18T16:19:44.9504289Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_DefaultIfEmpty_1.html'
2026-12-18T16:19:44.9523203Z 2026-12-18T11:19:44: Creating report 762/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Defer`1)
2026-12-18T16:19:44.9523830Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Defer.cs' does not exist (any more).
2026-12-18T16:19:44.9524256Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Defer_1.html'
2026-12-18T16:19:44.9525577Z 2026-12-18T11:19:44: Creating report 763/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Delay`1)
2026-12-18T16:19:44.9526635Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Delay.cs' does not exist (any more).
2026-12-18T16:19:44.9527054Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Delay_1.html'
2026-12-18T16:19:44.9533990Z 2026-12-18T11:19:44: Creating report 764/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Delay`2)
2026-12-18T16:19:44.9535048Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Delay.cs' does not exist (any more).
2026-12-18T16:19:44.9535348Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Delay_2.html'
2026-12-18T16:19:44.9559844Z 2026-12-18T11:19:44: Creating report 765/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.DelaySubscription`1)
2026-12-18T16:19:44.9560375Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/DelaySubscription.cs' does not exist (any more).
2026-12-18T16:19:44.9560736Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_DelaySubscription_1.html'
2026-12-18T16:19:44.9561182Z 2026-12-18T11:19:44: Creating report 766/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Dematerialize`1)
2026-12-18T16:19:44.9563096Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Dematerialize.cs' does not exist (any more).
2026-12-18T16:19:44.9563453Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Dematerialize_1.html'
2026-12-18T16:19:44.9572277Z 2026-12-18T11:19:44: Creating report 767/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Distinct`2)
2026-12-18T16:19:44.9573013Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Distinct.cs' does not exist (any more).
2026-12-18T16:19:44.9573304Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Distinct_2.html'
2026-12-18T16:19:44.9584270Z 2026-12-18T11:19:44: Creating report 768/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.DistinctUntilChanged`2)
2026-12-18T16:19:44.9584749Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/DistinctUntilChanged.cs' does not exist (any more).
2026-12-18T16:19:44.9585173Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_DistinctUntilChanged_2.html'
2026-12-18T16:19:44.9593738Z 2026-12-18T11:19:44: Creating report 769/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Do`1)
2026-12-18T16:19:44.9594459Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Do.cs' does not exist (any more).
2026-12-18T16:19:44.9594986Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Do_1.html'
2026-12-18T16:19:44.9602780Z 2026-12-18T11:19:44: Creating report 770/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.DoWhile`1)
2026-12-18T16:19:44.9603447Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/DoWhile.cs' does not exist (any more).
2026-12-18T16:19:44.9631728Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_DoWhile_1.html'
2026-12-18T16:19:44.9632629Z 2026-12-18T11:19:44: Creating report 771/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ElementAt`1)
2026-12-18T16:19:44.9632927Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/ElementAt.cs' does not exist (any more).
2026-12-18T16:19:44.9633198Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ElementAt_1.html'
2026-12-18T16:19:44.9633431Z 2026-12-18T11:19:44: Creating report 772/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ElementAtOrDefault`1)
2026-12-18T16:19:44.9633692Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/ElementAtOrDefault.cs' does not exist (any more).
2026-12-18T16:19:44.9633922Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ElementAtOrDefault_1.html'
2026-12-18T16:19:44.9634159Z 2026-12-18T11:19:44: Creating report 773/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Empty`1)
2026-12-18T16:19:44.9634398Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Empty.cs' does not exist (any more).
2026-12-18T16:19:44.9634616Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Empty_1.html'
2026-12-18T16:19:44.9635893Z 2026-12-18T11:19:44: Creating report 774/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.EmptyDirect`1)
2026-12-18T16:19:44.9646976Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Empty.cs' does not exist (any more).
2026-12-18T16:19:44.9650199Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_EmptyDirect_1.html'
2026-12-18T16:19:44.9650954Z 2026-12-18T11:19:44: Creating report 775/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.EventProducer`2)
2026-12-18T16:19:44.9651340Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/FromEvent.cs' does not exist (any more).
2026-12-18T16:19:44.9651637Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_EventProducer_2.html'
2026-12-18T16:19:44.9653297Z 2026-12-18T11:19:44: Creating report 776/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Finally`1)
2026-12-18T16:19:44.9653987Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Finally.cs' does not exist (any more).
2026-12-18T16:19:44.9654282Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Finally_1.html'
2026-12-18T16:19:44.9661548Z 2026-12-18T11:19:44: Creating report 777/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.FirstAsync`1)
2026-12-18T16:19:44.9662309Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/FirstAsync.cs' does not exist (any more).
2026-12-18T16:19:44.9662615Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_FirstAsync_1.html'
2026-12-18T16:19:44.9670597Z 2026-12-18T11:19:44: Creating report 778/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.FirstBlocking`1)
2026-12-18T16:19:44.9670967Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/FirstLastBlocking.cs' does not exist (any more).
2026-12-18T16:19:44.9671322Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_FirstBlocking_1.html'
2026-12-18T16:19:44.9678479Z 2026-12-18T11:19:44: Creating report 779/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.FirstOrDefaultAsync`1)
2026-12-18T16:19:44.9678894Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/FirstOrDefaultAsync.cs' does not exist (any more).
2026-12-18T16:19:44.9679214Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_FirstOrDefaultAsync_1.html'
2026-12-18T16:19:44.9688276Z 2026-12-18T11:19:44: Creating report 780/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.For`2)
2026-12-18T16:19:44.9688615Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/For.cs' does not exist (any more).
2026-12-18T16:19:44.9688897Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_For_2.html'
2026-12-18T16:19:44.9697218Z 2026-12-18T11:19:44: Creating report 781/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ForEach`1)
2026-12-18T16:19:44.9697683Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/ForEach.cs' does not exist (any more).
2026-12-18T16:19:44.9698097Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_ForEach_1.html'
2026-12-18T16:19:44.9711608Z 2026-12-18T11:19:44: Creating report 782/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.FromEvent`2)
2026-12-18T16:19:44.9712738Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/FromEvent.cs' does not exist (any more).
2026-12-18T16:19:44.9713844Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_FromEvent_2.html'
2026-12-18T16:19:44.9715670Z 2026-12-18T11:19:44: Creating report 783/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.FromEventPattern)
2026-12-18T16:19:44.9716497Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/FromEventPattern.cs' does not exist (any more).
2026-12-18T16:19:44.9716963Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_FromEventPattern.html'
2026-12-18T16:19:44.9725098Z 2026-12-18T11:19:44: Creating report 784/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Generate`2)
2026-12-18T16:19:44.9727176Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Generate.cs' does not exist (any more).
2026-12-18T16:19:44.9727652Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Generate_2.html'
2026-12-18T16:19:44.9738548Z 2026-12-18T11:19:44: Creating report 785/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.GetEnumerator`1)
2026-12-18T16:19:44.9739573Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/GetEnumerator.cs' does not exist (any more).
2026-12-18T16:19:44.9739915Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_GetEnumerator_1.html'
2026-12-18T16:19:44.9748047Z 2026-12-18T11:19:44: Creating report 786/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.GroupBy`3)
2026-12-18T16:19:44.9748603Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/GroupBy.cs' does not exist (any more).
2026-12-18T16:19:44.9749041Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_GroupBy_3.html'
2026-12-18T16:19:44.9758303Z 2026-12-18T11:19:44: Creating report 787/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.GroupByUntil`4)
2026-12-18T16:19:44.9758885Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/GroupByUntil.cs' does not exist (any more).
2026-12-18T16:19:44.9759352Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_GroupByUntil_4.html'
2026-12-18T16:19:44.9767889Z 2026-12-18T11:19:44: Creating report 788/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.GroupJoin`5)
2026-12-18T16:19:44.9768455Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/GroupJoin.cs' does not exist (any more).
2026-12-18T16:19:44.9769243Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_GroupJoin_5.html'
2026-12-18T16:19:44.9777972Z 2026-12-18T11:19:44: Creating report 789/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.If`1)
2026-12-18T16:19:44.9778376Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/If.cs' does not exist (any more).
2026-12-18T16:19:44.9778653Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_If_1.html'
2026-12-18T16:19:44.9787559Z 2026-12-18T11:19:44: Creating report 790/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.IgnoreElements`1)
2026-12-18T16:19:44.9788075Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/IgnoreElements.cs' does not exist (any more).
2026-12-18T16:19:44.9788453Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_IgnoreElements_1.html'
2026-12-18T16:19:44.9796967Z 2026-12-18T11:19:44: Creating report 791/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.IsEmpty`1)
2026-12-18T16:19:44.9797345Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/IsEmpty.cs' does not exist (any more).
2026-12-18T16:19:44.9797634Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_IsEmpty_1.html'
2026-12-18T16:19:44.9805900Z 2026-12-18T11:19:44: Creating report 792/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Join`5)
2026-12-18T16:19:44.9806266Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Join.cs' does not exist (any more).
2026-12-18T16:19:44.9807400Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Join_5.html'
2026-12-18T16:19:44.9818190Z 2026-12-18T11:19:44: Creating report 793/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.LastAsync`1)
2026-12-18T16:19:44.9818565Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/LastAsync.cs' does not exist (any more).
2026-12-18T16:19:44.9818922Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_LastAsync_1.html'
2026-12-18T16:19:44.9828557Z 2026-12-18T11:19:44: Creating report 794/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.LastBlocking`1)
2026-12-18T16:19:44.9828912Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/FirstLastBlocking.cs' does not exist (any more).
2026-12-18T16:19:44.9829144Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_LastBlocking_1.html'
2026-12-18T16:19:44.9835961Z 2026-12-18T11:19:44: Creating report 795/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.LastOrDefaultAsync`1)
2026-12-18T16:19:44.9836267Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/LastOrDefaultAsync.cs' does not exist (any more).
2026-12-18T16:19:44.9838883Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_LastOrDefaultAsync_1.html'
2026-12-18T16:19:44.9869369Z 2026-12-18T11:19:44: Creating report 796/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Latest`1)
2026-12-18T16:19:44.9870211Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Latest.cs' does not exist (any more).
2026-12-18T16:19:44.9871316Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Latest_1.html'
2026-12-18T16:19:44.9894243Z 2026-12-18T11:19:44: Creating report 797/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.LongCount`1)
2026-12-18T16:19:44.9894576Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/LongCount.cs' does not exist (any more).
2026-12-18T16:19:44.9894818Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_LongCount_1.html'
2026-12-18T16:19:44.9933390Z 2026-12-18T11:19:44: Creating report 798/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Map`2)
2026-12-18T16:19:44.9933779Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/GroupByUntil.cs' does not exist (any more).
2026-12-18T16:19:44.9934671Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Map_2.html'
2026-12-18T16:19:44.9955106Z 2026-12-18T11:19:44: Creating report 799/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Materialize`1)
2026-12-18T16:19:44.9957138Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Materialize.cs' does not exist (any more).
2026-12-18T16:19:44.9957737Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Materialize_1.html'
2026-12-18T16:19:44.9966346Z 2026-12-18T11:19:44: Creating report 800/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Max`1)
2026-12-18T16:19:44.9967887Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Max.cs' does not exist (any more).
2026-12-18T16:19:44.9968230Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_Max_1.html'
2026-12-18T16:19:44.9981462Z 2026-12-18T11:19:44: Creating report 801/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MaxBy`2)
2026-12-18T16:19:44.9981811Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/MaxBy.cs' does not exist (any more).
2026-12-18T16:19:44.9982029Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_MaxBy_2.html'
2026-12-18T16:19:44.9998299Z 2026-12-18T11:19:44: Creating report 802/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MaxDecimal)
2026-12-18T16:19:44.9998976Z 2026-12-18T11:19:44: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Max.cs' does not exist (any more).
2026-12-18T16:19:44.9999467Z 2026-12-18T11:19:44: Writing report file 'System.Reactive_MaxDecimal.html'
2026-12-18T16:19:45.0074253Z 2026-12-18T11:19:45: Creating report 803/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MaxDecimalNullable)
2026-12-18T16:19:45.0074904Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Max.cs' does not exist (any more).
2026-12-18T16:19:45.0075333Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_MaxDecimalNullable.html'
2026-12-18T16:19:45.0075744Z 2026-12-18T11:19:45: Creating report 804/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MaxDouble)
2026-12-18T16:19:45.0076188Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Max.cs' does not exist (any more).
2026-12-18T16:19:45.0076566Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_MaxDouble.html'
2026-12-18T16:19:45.0078357Z 2026-12-18T11:19:45: Creating report 805/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MaxDoubleNullable)
2026-12-18T16:19:45.0078880Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Max.cs' does not exist (any more).
2026-12-18T16:19:45.0079293Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_MaxDoubleNullable.html'
2026-12-18T16:19:45.0080981Z 2026-12-18T11:19:45: Creating report 806/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MaxInt32)
2026-12-18T16:19:45.0081620Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Max.cs' does not exist (any more).
2026-12-18T16:19:45.0082036Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_MaxInt32.html'
2026-12-18T16:19:45.0083304Z 2026-12-18T11:19:45: Creating report 807/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MaxInt32Nullable)
2026-12-18T16:19:45.0083956Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Max.cs' does not exist (any more).
2026-12-18T16:19:45.0084369Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_MaxInt32Nullable.html'
2026-12-18T16:19:45.0141742Z 2026-12-18T11:19:45: Creating report 808/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MaxInt64)
2026-12-18T16:19:45.0142068Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Max.cs' does not exist (any more).
2026-12-18T16:19:45.0142305Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_MaxInt64.html'
2026-12-18T16:19:45.0158736Z 2026-12-18T11:19:45: Creating report 809/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MaxInt64Nullable)
2026-12-18T16:19:45.0159012Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Max.cs' does not exist (any more).
2026-12-18T16:19:45.0159230Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_MaxInt64Nullable.html'
2026-12-18T16:19:45.0191935Z 2026-12-18T11:19:45: Creating report 810/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MaxSingle)
2026-12-18T16:19:45.0192768Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Max.cs' does not exist (any more).
2026-12-18T16:19:45.0193337Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_MaxSingle.html'
2026-12-18T16:19:45.0193943Z 2026-12-18T11:19:45: Creating report 811/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MaxSingleNullable)
2026-12-18T16:19:45.0194630Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Max.cs' does not exist (any more).
2026-12-18T16:19:45.0195248Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_MaxSingleNullable.html'
2026-12-18T16:19:45.0196403Z 2026-12-18T11:19:45: Creating report 812/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Merge`1)
2026-12-18T16:19:45.0197158Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Merge.cs' does not exist (any more).
2026-12-18T16:19:45.0197768Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Merge_1.html'
2026-12-18T16:19:45.0207011Z 2026-12-18T11:19:45: Creating report 813/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Min`1)
2026-12-18T16:19:45.0207374Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Min.cs' does not exist (any more).
2026-12-18T16:19:45.0207606Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Min_1.html'
2026-12-18T16:19:45.0225273Z 2026-12-18T11:19:45: Creating report 814/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MinBy`2)
2026-12-18T16:19:45.0225603Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/MinBy.cs' does not exist (any more).
2026-12-18T16:19:45.0225979Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_MinBy_2.html'
2026-12-18T16:19:45.0230321Z 2026-12-18T11:19:45: Creating report 815/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MinDecimal)
2026-12-18T16:19:45.0230642Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Min.cs' does not exist (any more).
2026-12-18T16:19:45.0230854Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_MinDecimal.html'
2026-12-18T16:19:45.0257352Z 2026-12-18T11:19:45: Creating report 816/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MinDecimalNullable)
2026-12-18T16:19:45.0257978Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Min.cs' does not exist (any more).
2026-12-18T16:19:45.0258234Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_MinDecimalNullable.html'
2026-12-18T16:19:45.0258788Z 2026-12-18T11:19:45: Creating report 817/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MinDouble)
2026-12-18T16:19:45.0259038Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Min.cs' does not exist (any more).
2026-12-18T16:19:45.0259244Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_MinDouble.html'
2026-12-18T16:19:45.0266164Z 2026-12-18T11:19:45: Creating report 818/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MinDoubleNullable)
2026-12-18T16:19:45.0266578Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Min.cs' does not exist (any more).
2026-12-18T16:19:45.0266818Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_MinDoubleNullable.html'
2026-12-18T16:19:45.0277895Z 2026-12-18T11:19:45: Creating report 819/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MinInt32)
2026-12-18T16:19:45.0278188Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Min.cs' does not exist (any more).
2026-12-18T16:19:45.0278412Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_MinInt32.html'
2026-12-18T16:19:45.0290852Z 2026-12-18T11:19:45: Creating report 820/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MinInt32Nullable)
2026-12-18T16:19:45.0291162Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Min.cs' does not exist (any more).
2026-12-18T16:19:45.0291378Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_MinInt32Nullable.html'
2026-12-18T16:19:45.0303077Z 2026-12-18T11:19:45: Creating report 821/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MinInt64)
2026-12-18T16:19:45.0303619Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Min.cs' does not exist (any more).
2026-12-18T16:19:45.0303995Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_MinInt64.html'
2026-12-18T16:19:45.0314601Z 2026-12-18T11:19:45: Creating report 822/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MinInt64Nullable)
2026-12-18T16:19:45.0315289Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Min.cs' does not exist (any more).
2026-12-18T16:19:45.0316007Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_MinInt64Nullable.html'
2026-12-18T16:19:45.0330294Z 2026-12-18T11:19:45: Creating report 823/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MinSingle)
2026-12-18T16:19:45.0330777Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Min.cs' does not exist (any more).
2026-12-18T16:19:45.0331158Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_MinSingle.html'
2026-12-18T16:19:45.0340555Z 2026-12-18T11:19:45: Creating report 824/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MinSingleNullable)
2026-12-18T16:19:45.0340994Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Min.cs' does not exist (any more).
2026-12-18T16:19:45.0341241Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_MinSingleNullable.html'
2026-12-18T16:19:45.0351219Z 2026-12-18T11:19:45: Creating report 825/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.MostRecent`1)
2026-12-18T16:19:45.0351502Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/MostRecent.cs' does not exist (any more).
2026-12-18T16:19:45.0351759Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_MostRecent_1.html'
2026-12-18T16:19:45.0370129Z 2026-12-18T11:19:45: Creating report 826/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Multicast`3)
2026-12-18T16:19:45.0370670Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Multicast.cs' does not exist (any more).
2026-12-18T16:19:45.0371165Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Multicast_3.html'
2026-12-18T16:19:45.0372008Z 2026-12-18T11:19:45: Creating report 827/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Never`1)
2026-12-18T16:19:45.0372844Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Never.cs' does not exist (any more).
2026-12-18T16:19:45.0373272Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Never_1.html'
2026-12-18T16:19:45.0394672Z 2026-12-18T11:19:45: Creating report 828/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Next`1)
2026-12-18T16:19:45.0395411Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Next.cs' does not exist (any more).
2026-12-18T16:19:45.0396354Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Next_1.html'
2026-12-18T16:19:45.0397489Z 2026-12-18T11:19:45: Creating report 829/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.OfType`2)
2026-12-18T16:19:45.0398164Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/OfType.cs' does not exist (any more).
2026-12-18T16:19:45.0398605Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_OfType_2.html'
2026-12-18T16:19:45.0408842Z 2026-12-18T11:19:45: Creating report 830/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.OnErrorResumeNext`1)
2026-12-18T16:19:45.0409199Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/OnErrorResumeNext.cs' does not exist (any more).
2026-12-18T16:19:45.0409432Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_OnErrorResumeNext_1.html'
2026-12-18T16:19:45.0420276Z 2026-12-18T11:19:45: Creating report 831/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.PushToPullAdapter`2)
2026-12-18T16:19:45.0420543Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/PushToPullAdapter.cs' does not exist (any more).
2026-12-18T16:19:45.0420797Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_PushToPullAdapter_2.html'
2026-12-18T16:19:45.0431721Z 2026-12-18T11:19:45: Creating report 832/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.PushToPullSink`2)
2026-12-18T16:19:45.0432009Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/PushToPullAdapter.cs' does not exist (any more).
2026-12-18T16:19:45.0432218Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_PushToPullSink_2.html'
2026-12-18T16:19:45.0450304Z 2026-12-18T11:19:45: Creating report 833/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.RangeLongRunning)
2026-12-18T16:19:45.0450601Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Range.cs' does not exist (any more).
2026-12-18T16:19:45.0450867Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_RangeLongRunning.html'
2026-12-18T16:19:45.0458424Z 2026-12-18T11:19:45: Creating report 834/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.RangeRecursive)
2026-12-18T16:19:45.0458750Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Range.cs' does not exist (any more).
2026-12-18T16:19:45.0458972Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_RangeRecursive.html'
2026-12-18T16:19:45.0469652Z 2026-12-18T11:19:45: Creating report 835/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.RedoSerializedObserver`1)
2026-12-18T16:19:45.0469971Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/RetryWhen.cs' does not exist (any more).
2026-12-18T16:19:45.0470490Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_RedoSerializedObserver_1.html'
2026-12-18T16:19:45.0476835Z 2026-12-18T11:19:45: Creating report 836/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.RefCount`1)
2026-12-18T16:19:45.0477897Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/RefCount.cs' does not exist (any more).
2026-12-18T16:19:45.0479391Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_RefCount_1.html'
2026-12-18T16:19:45.0493399Z 2026-12-18T11:19:45: Creating report 837/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Repeat`1)
2026-12-18T16:19:45.0493768Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Repeat.cs' does not exist (any more).
2026-12-18T16:19:45.0494050Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Repeat_1.html'
2026-12-18T16:19:45.0499908Z 2026-12-18T11:19:45: Creating report 838/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.RepeatWhen`2)
2026-12-18T16:19:45.0500303Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/RepeatWhen.cs' does not exist (any more).
2026-12-18T16:19:45.0500596Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_RepeatWhen_2.html'
2026-12-18T16:19:45.0503963Z 2026-12-18T11:19:45: Creating report 839/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.RetryWhen`2)
2026-12-18T16:19:45.0504247Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/RetryWhen.cs' does not exist (any more).
2026-12-18T16:19:45.0504498Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_RetryWhen_2.html'
2026-12-18T16:19:45.0515115Z 2026-12-18T11:19:45: Creating report 840/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Return`1)
2026-12-18T16:19:45.0515677Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Return.cs' does not exist (any more).
2026-12-18T16:19:45.0517188Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Return_1.html'
2026-12-18T16:19:45.0523098Z 2026-12-18T11:19:45: Creating report 841/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ReturnImmediate`1)
2026-12-18T16:19:45.0523487Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Return.cs' does not exist (any more).
2026-12-18T16:19:45.0523797Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_ReturnImmediate_1.html'
2026-12-18T16:19:45.0530740Z 2026-12-18T11:19:45: Creating report 842/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Sample`1)
2026-12-18T16:19:45.0531106Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Sample.cs' does not exist (any more).
2026-12-18T16:19:45.0531418Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Sample_1.html'
2026-12-18T16:19:45.0541166Z 2026-12-18T11:19:45: Creating report 843/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Sample`2)
2026-12-18T16:19:45.0541967Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Sample.cs' does not exist (any more).
2026-12-18T16:19:45.0542560Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Sample_2.html'
2026-12-18T16:19:45.0549324Z 2026-12-18T11:19:45: Creating report 844/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Scan`1)
2026-12-18T16:19:45.0549682Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Scan.cs' does not exist (any more).
2026-12-18T16:19:45.0549992Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Scan_1.html'
2026-12-18T16:19:45.0557354Z 2026-12-18T11:19:45: Creating report 845/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Scan`2)
2026-12-18T16:19:45.0557851Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Scan.cs' does not exist (any more).
2026-12-18T16:19:45.0558227Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Scan_2.html'
2026-12-18T16:19:45.0565186Z 2026-12-18T11:19:45: Creating report 846/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Select`2)
2026-12-18T16:19:45.0565527Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Select.cs' does not exist (any more).
2026-12-18T16:19:45.0566239Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Select_2.html'
2026-12-18T16:19:45.0574122Z 2026-12-18T11:19:45: Creating report 847/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SelectMany`2)
2026-12-18T16:19:45.0574383Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/SelectMany.cs' does not exist (any more).
2026-12-18T16:19:45.0575056Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_SelectMany_2.html'
2026-12-18T16:19:45.0591643Z 2026-12-18T11:19:45: Creating report 848/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SelectMany`3)
2026-12-18T16:19:45.0592176Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/SelectMany.cs' does not exist (any more).
2026-12-18T16:19:45.0592575Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_SelectMany_3.html'
2026-12-18T16:19:45.0604891Z 2026-12-18T11:19:45: Creating report 849/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SequenceEqual`1)
2026-12-18T16:19:45.0605369Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/SequenceEqual.cs' does not exist (any more).
2026-12-18T16:19:45.0606013Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_SequenceEqual_1.html'
2026-12-18T16:19:45.0607430Z 2026-12-18T11:19:45: Creating report 850/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SingleAsync`1)
2026-12-18T16:19:45.0607713Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/SingleAsync.cs' does not exist (any more).
2026-12-18T16:19:45.0608897Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_SingleAsync_1.html'
2026-12-18T16:19:45.0616916Z 2026-12-18T11:19:45: Creating report 851/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SingleOrDefaultAsync`1)
2026-12-18T16:19:45.0617480Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/SingleOrDefaultAsync.cs' does not exist (any more).
2026-12-18T16:19:45.0617882Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_SingleOrDefaultAsync_1.html'
2026-12-18T16:19:45.0624735Z 2026-12-18T11:19:45: Creating report 852/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Skip`1)
2026-12-18T16:19:45.0625043Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Skip.cs' does not exist (any more).
2026-12-18T16:19:45.0625265Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Skip_1.html'
2026-12-18T16:19:45.0633744Z 2026-12-18T11:19:45: Creating report 853/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SkipLast`1)
2026-12-18T16:19:45.0634139Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/SkipLast.cs' does not exist (any more).
2026-12-18T16:19:45.0634508Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_SkipLast_1.html'
2026-12-18T16:19:45.0642673Z 2026-12-18T11:19:45: Creating report 854/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SkipUntil`1)
2026-12-18T16:19:45.0642951Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/SkipUntil.cs' does not exist (any more).
2026-12-18T16:19:45.0643197Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_SkipUntil_1.html'
2026-12-18T16:19:45.0657713Z 2026-12-18T11:19:45: Creating report 855/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SkipUntil`2)
2026-12-18T16:19:45.0658421Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/SkipUntil.cs' does not exist (any more).
2026-12-18T16:19:45.0659440Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_SkipUntil_2.html'
2026-12-18T16:19:45.0660485Z 2026-12-18T11:19:45: Creating report 856/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SkipWhile`1)
2026-12-18T16:19:45.0660988Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/SkipWhile.cs' does not exist (any more).
2026-12-18T16:19:45.0661641Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_SkipWhile_1.html'
2026-12-18T16:19:45.0668434Z 2026-12-18T11:19:45: Creating report 857/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SumDecimal)
2026-12-18T16:19:45.0668998Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Sum.cs' does not exist (any more).
2026-12-18T16:19:45.0669491Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_SumDecimal.html'
2026-12-18T16:19:45.0675722Z 2026-12-18T11:19:45: Creating report 858/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SumDecimalNullable)
2026-12-18T16:19:45.0676073Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Sum.cs' does not exist (any more).
2026-12-18T16:19:45.0676344Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_SumDecimalNullable.html'
2026-12-18T16:19:45.0685412Z 2026-12-18T11:19:45: Creating report 859/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SumDouble)
2026-12-18T16:19:45.0685690Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Sum.cs' does not exist (any more).
2026-12-18T16:19:45.0686981Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_SumDouble.html'
2026-12-18T16:19:45.0709233Z 2026-12-18T11:19:45: Creating report 860/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SumDoubleNullable)
2026-12-18T16:19:45.0710027Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Sum.cs' does not exist (any more).
2026-12-18T16:19:45.0710628Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_SumDoubleNullable.html'
2026-12-18T16:19:45.0713834Z 2026-12-18T11:19:45: Creating report 861/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SumInt32)
2026-12-18T16:19:45.0714460Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Sum.cs' does not exist (any more).
2026-12-18T16:19:45.0715037Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_SumInt32.html'
2026-12-18T16:19:45.0719670Z 2026-12-18T11:19:45: Creating report 862/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SumInt32Nullable)
2026-12-18T16:19:45.0720048Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Sum.cs' does not exist (any more).
2026-12-18T16:19:45.0720369Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_SumInt32Nullable.html'
2026-12-18T16:19:45.0728712Z 2026-12-18T11:19:45: Creating report 863/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SumInt64)
2026-12-18T16:19:45.0729212Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Sum.cs' does not exist (any more).
2026-12-18T16:19:45.0729548Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_SumInt64.html'
2026-12-18T16:19:45.0737724Z 2026-12-18T11:19:45: Creating report 864/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SumInt64Nullable)
2026-12-18T16:19:45.0738209Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Sum.cs' does not exist (any more).
2026-12-18T16:19:45.0738555Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_SumInt64Nullable.html'
2026-12-18T16:19:45.0746131Z 2026-12-18T11:19:45: Creating report 865/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SumSingle)
2026-12-18T16:19:45.0747289Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Sum.cs' does not exist (any more).
2026-12-18T16:19:45.0748029Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_SumSingle.html'
2026-12-18T16:19:45.0753928Z 2026-12-18T11:19:45: Creating report 866/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.SumSingleNullable)
2026-12-18T16:19:45.0754637Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Sum.cs' does not exist (any more).
2026-12-18T16:19:45.0755555Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_SumSingleNullable.html'
2026-12-18T16:19:45.0761660Z 2026-12-18T11:19:45: Creating report 867/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Switch`1)
2026-12-18T16:19:45.0762050Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Switch.cs' does not exist (any more).
2026-12-18T16:19:45.0762335Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Switch_1.html'
2026-12-18T16:19:45.0770259Z 2026-12-18T11:19:45: Creating report 868/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Synchronize`1)
2026-12-18T16:19:45.0770589Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Synchronize.cs' does not exist (any more).
2026-12-18T16:19:45.0770821Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Synchronize_1.2.html'
2026-12-18T16:19:45.0797104Z 2026-12-18T11:19:45: Creating report 869/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Take`1)
2026-12-18T16:19:45.0797723Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Take.cs' does not exist (any more).
2026-12-18T16:19:45.0798580Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Take_1.html'
2026-12-18T16:19:45.0798947Z 2026-12-18T11:19:45: Creating report 870/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.TakeLast`1)
2026-12-18T16:19:45.0799352Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/TakeLast.cs' does not exist (any more).
2026-12-18T16:19:45.0799711Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_TakeLast_1.html'
2026-12-18T16:19:45.0800077Z 2026-12-18T11:19:45: Creating report 871/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.TakeLastBuffer`1)
2026-12-18T16:19:45.0800468Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/TakeLastBuffer.cs' does not exist (any more).
2026-12-18T16:19:45.0800840Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_TakeLastBuffer_1.html'
2026-12-18T16:19:45.0822554Z 2026-12-18T11:19:45: Creating report 872/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.TakeUntil`1)
2026-12-18T16:19:45.0822893Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/TakeUntil.cs' does not exist (any more).
2026-12-18T16:19:45.0823121Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_TakeUntil_1.html'
2026-12-18T16:19:45.0850052Z 2026-12-18T11:19:45: Creating report 873/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.TakeUntil`2)
2026-12-18T16:19:45.0850461Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/TakeUntil.cs' does not exist (any more).
2026-12-18T16:19:45.0850689Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_TakeUntil_2.html'
2026-12-18T16:19:45.0875499Z 2026-12-18T11:19:45: Creating report 874/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.TakeUntilPredicate`1)
2026-12-18T16:19:45.0875981Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/TakeUntilPredicate.cs' does not exist (any more).
2026-12-18T16:19:45.0876325Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_TakeUntilPredicate_1.html'
2026-12-18T16:19:45.0887397Z 2026-12-18T11:19:45: Creating report 875/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.TakeWhile`1)
2026-12-18T16:19:45.0888863Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/TakeWhile.cs' does not exist (any more).
2026-12-18T16:19:45.0889590Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_TakeWhile_1.html'
2026-12-18T16:19:45.0905402Z 2026-12-18T11:19:45: Creating report 876/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Throttle`1)
2026-12-18T16:19:45.0905999Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Throttle.cs' does not exist (any more).
2026-12-18T16:19:45.0907856Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Throttle_1.html'
2026-12-18T16:19:45.0920966Z 2026-12-18T11:19:45: Creating report 877/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Throttle`2)
2026-12-18T16:19:45.0921340Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Throttle.cs' does not exist (any more).
2026-12-18T16:19:45.0922866Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Throttle_2.html'
2026-12-18T16:19:45.0983840Z 2026-12-18T11:19:45: Creating report 878/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Throw`1)
2026-12-18T16:19:45.0984473Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Throw.cs' does not exist (any more).
2026-12-18T16:19:45.0984704Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Throw_1.html'
2026-12-18T16:19:45.0985038Z 2026-12-18T11:19:45: Creating report 879/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ThrowImmediate`1)
2026-12-18T16:19:45.0985730Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Throw.cs' does not exist (any more).
2026-12-18T16:19:45.0986119Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_ThrowImmediate_1.html'
2026-12-18T16:19:45.0998857Z 2026-12-18T11:19:45: Creating report 880/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.TimeInterval`1)
2026-12-18T16:19:45.1000214Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/TimeInterval.cs' does not exist (any more).
2026-12-18T16:19:45.1001412Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_TimeInterval_1.html'
2026-12-18T16:19:45.1011342Z 2026-12-18T11:19:45: Creating report 881/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Timeout`1)
2026-12-18T16:19:45.1011767Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Timeout.cs' does not exist (any more).
2026-12-18T16:19:45.1016132Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Timeout_1.html'
2026-12-18T16:19:45.1027900Z 2026-12-18T11:19:45: Creating report 882/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Timeout`2)
2026-12-18T16:19:45.1028286Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Timeout.cs' does not exist (any more).
2026-12-18T16:19:45.1029010Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Timeout_2.html'
2026-12-18T16:19:45.1044757Z 2026-12-18T11:19:45: Creating report 883/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Timer)
2026-12-18T16:19:45.1045477Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Timer.cs' does not exist (any more).
2026-12-18T16:19:45.1046396Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Timer.html'
2026-12-18T16:19:45.1060391Z 2026-12-18T11:19:45: Creating report 884/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Timestamp`1)
2026-12-18T16:19:45.1060764Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Timestamp.cs' does not exist (any more).
2026-12-18T16:19:45.1061584Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Timestamp_1.html'
2026-12-18T16:19:45.1076600Z 2026-12-18T11:19:45: Creating report 885/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ToArray`1)
2026-12-18T16:19:45.1077010Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/ToArray.cs' does not exist (any more).
2026-12-18T16:19:45.1090436Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_ToArray_1.html'
2026-12-18T16:19:45.1091777Z 2026-12-18T11:19:45: Creating report 886/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ToDictionary`3)
2026-12-18T16:19:45.1093147Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/ToDictionary.cs' does not exist (any more).
2026-12-18T16:19:45.1093596Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_ToDictionary_3.html'
2026-12-18T16:19:45.1109604Z 2026-12-18T11:19:45: Creating report 887/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ToList`1)
2026-12-18T16:19:45.1109882Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/ToList.cs' does not exist (any more).
2026-12-18T16:19:45.1110619Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_ToList_1.html'
2026-12-18T16:19:45.1122398Z 2026-12-18T11:19:45: Creating report 888/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ToLookup`3)
2026-12-18T16:19:45.1123066Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/ToLookup.cs' does not exist (any more).
2026-12-18T16:19:45.1123308Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_ToLookup_3.html'
2026-12-18T16:19:45.1139539Z 2026-12-18T11:19:45: Creating report 889/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ToObservableLongRunning`1)
2026-12-18T16:19:45.1140046Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/ToObservable.cs' does not exist (any more).
2026-12-18T16:19:45.1140339Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_ToObservableLongRunning_1.html'
2026-12-18T16:19:45.1153314Z 2026-12-18T11:19:45: Creating report 890/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ToObservableRecursive`1)
2026-12-18T16:19:45.1153593Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/ToObservable.cs' does not exist (any more).
2026-12-18T16:19:45.1153814Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_ToObservableRecursive_1.html'
2026-12-18T16:19:45.1168606Z 2026-12-18T11:19:45: Creating report 891/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Using`2)
2026-12-18T16:19:45.1168929Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Using.cs' does not exist (any more).
2026-12-18T16:19:45.1169143Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Using_2.html'
2026-12-18T16:19:45.1202076Z 2026-12-18T11:19:45: Creating report 892/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Where`1)
2026-12-18T16:19:45.1202831Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Where.cs' does not exist (any more).
2026-12-18T16:19:45.1203276Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Where_1.html'
2026-12-18T16:19:45.1217355Z 2026-12-18T11:19:45: Creating report 893/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.While`1)
2026-12-18T16:19:45.1218006Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/While.cs' does not exist (any more).
2026-12-18T16:19:45.1218279Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_While_1.html'
2026-12-18T16:19:45.1231495Z 2026-12-18T11:19:45: Creating report 894/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Window`1)
2026-12-18T16:19:45.1233233Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Window.cs' does not exist (any more).
2026-12-18T16:19:45.1233722Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Window_1.html'
2026-12-18T16:19:45.1251048Z 2026-12-18T11:19:45: Creating report 895/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Window`2)
2026-12-18T16:19:45.1251683Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Window.cs' does not exist (any more).
2026-12-18T16:19:45.1252016Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Window_2.html'
2026-12-18T16:19:45.1267088Z 2026-12-18T11:19:45: Creating report 896/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.WindowObservable`1)
2026-12-18T16:19:45.1268090Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Window.cs' does not exist (any more).
2026-12-18T16:19:45.1269133Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_WindowObservable_1.html'
2026-12-18T16:19:45.1284389Z 2026-12-18T11:19:45: Creating report 897/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.WithLatestFrom`3)
2026-12-18T16:19:45.1285497Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/WithLatestFrom.cs' does not exist (any more).
2026-12-18T16:19:45.1286930Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_WithLatestFrom_3.html'
2026-12-18T16:19:45.1295334Z 2026-12-18T11:19:45: Creating report 898/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`1)
2026-12-18T16:19:45.1296612Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.cs' does not exist (any more).
2026-12-18T16:19:45.1299452Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Zip_1.html'
2026-12-18T16:19:45.1312826Z 2026-12-18T11:19:45: Creating report 899/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`10)
2026-12-18T16:19:45.1313245Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:45.1313535Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Zip_10.html'
2026-12-18T16:19:45.1325658Z 2026-12-18T11:19:45: Creating report 900/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`11)
2026-12-18T16:19:45.1326361Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:45.1326691Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Zip_11.html'
2026-12-18T16:19:45.1341247Z 2026-12-18T11:19:45: Creating report 901/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`12)
2026-12-18T16:19:45.1341681Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:45.1341981Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Zip_12.html'
2026-12-18T16:19:45.1355364Z 2026-12-18T11:19:45: Creating report 902/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`13)
2026-12-18T16:19:45.1356021Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:45.1357622Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Zip_13.html'
2026-12-18T16:19:45.1374715Z 2026-12-18T11:19:45: Creating report 903/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`14)
2026-12-18T16:19:45.1375118Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:45.1375420Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Zip_14.html'
2026-12-18T16:19:45.1389497Z 2026-12-18T11:19:45: Creating report 904/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`15)
2026-12-18T16:19:45.1389826Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:45.1402268Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Zip_15.html'
2026-12-18T16:19:45.1404736Z 2026-12-18T11:19:45: Creating report 905/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`16)
2026-12-18T16:19:45.1406579Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:45.1407134Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Zip_16.html'
2026-12-18T16:19:45.1422683Z 2026-12-18T11:19:45: Creating report 906/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`17)
2026-12-18T16:19:45.1423529Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:45.1426002Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Zip_17.html'
2026-12-18T16:19:45.1439147Z 2026-12-18T11:19:45: Creating report 907/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`3)
2026-12-18T16:19:45.1439457Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.cs' does not exist (any more).
2026-12-18T16:19:45.1439738Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Zip_3.html'
2026-12-18T16:19:45.1453826Z 2026-12-18T11:19:45: Creating report 908/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`4)
2026-12-18T16:19:45.1454179Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:45.1454398Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Zip_4.html'
2026-12-18T16:19:45.1480181Z 2026-12-18T11:19:45: Creating report 909/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`5)
2026-12-18T16:19:45.1481000Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:45.1481412Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Zip_5.html'
2026-12-18T16:19:45.1482341Z 2026-12-18T11:19:45: Creating report 910/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`6)
2026-12-18T16:19:45.1482778Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:45.1483380Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Zip_6.html'
2026-12-18T16:19:45.1498935Z 2026-12-18T11:19:45: Creating report 911/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`7)
2026-12-18T16:19:45.1499438Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:45.1499911Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Zip_7.html'
2026-12-18T16:19:45.1514949Z 2026-12-18T11:19:45: Creating report 912/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`8)
2026-12-18T16:19:45.1515582Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:45.1516257Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Zip_8.html'
2026-12-18T16:19:45.1525280Z 2026-12-18T11:19:45: Creating report 913/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.Zip`9)
2026-12-18T16:19:45.1525555Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.Generated.cs' does not exist (any more).
2026-12-18T16:19:45.1525913Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Zip_9.html'
2026-12-18T16:19:45.1538448Z 2026-12-18T11:19:45: Creating report 914/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ZipObserver`1)
2026-12-18T16:19:45.1538753Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.cs' does not exist (any more).
2026-12-18T16:19:45.1538978Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_ZipObserver_1.html'
2026-12-18T16:19:45.1554601Z 2026-12-18T11:19:45: Creating report 915/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.ObservableImpl.ZipSink`1)
2026-12-18T16:19:45.1555170Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/Observable/Zip.cs' does not exist (any more).
2026-12-18T16:19:45.1557210Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_ZipSink_1.html'
2026-12-18T16:19:45.1564663Z 2026-12-18T11:19:45: Creating report 916/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.QbservableEx)
2026-12-18T16:19:45.1566441Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/QbservableEx.cs' does not exist (any more).
2026-12-18T16:19:45.1567024Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/QbservableEx.Generated.cs' does not exist (any more).
2026-12-18T16:19:45.1567489Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_QbservableEx.html'
2026-12-18T16:19:45.1579907Z 2026-12-18T11:19:45: Creating report 917/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.QueryDebugger)
2026-12-18T16:19:45.1580237Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryDebugger.cs' does not exist (any more).
2026-12-18T16:19:45.1580468Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_QueryDebugger.html'
2026-12-18T16:19:45.1598226Z 2026-12-18T11:19:45: Creating report 918/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.QueryLanguage)
2026-12-18T16:19:45.1598846Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Aggregates.cs' does not exist (any more).
2026-12-18T16:19:45.1600078Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Async.cs' does not exist (any more).
2026-12-18T16:19:45.1606745Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Awaiter.cs' does not exist (any more).
2026-12-18T16:19:45.1607673Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Binding.cs' does not exist (any more).
2026-12-18T16:19:45.1608362Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Blocking.cs' does not exist (any more).
2026-12-18T16:19:45.1609262Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Concurrency.cs' does not exist (any more).
2026-12-18T16:19:45.1609960Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Conversions.cs' does not exist (any more).
2026-12-18T16:19:45.1610626Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Creation.cs' does not exist (any more).
2026-12-18T16:19:45.1611261Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Events.cs' does not exist (any more).
2026-12-18T16:19:45.1611883Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Imperative.cs' does not exist (any more).
2026-12-18T16:19:45.1612530Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Joins.cs' does not exist (any more).
2026-12-18T16:19:45.1637619Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Multiple.cs' does not exist (any more).
2026-12-18T16:19:45.1638172Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Single.cs' does not exist (any more).
2026-12-18T16:19:45.1638673Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.StandardSequenceOperators.cs' does not exist (any more).
2026-12-18T16:19:45.1639250Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguage.Time.cs' does not exist (any more).
2026-12-18T16:19:45.1639800Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_QueryLanguage.html'
2026-12-18T16:19:45.1681300Z 2026-12-18T11:19:45: Creating report 919/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.QueryLanguageEx)
2026-12-18T16:19:45.1682329Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Linq/QueryLanguageEx.cs' does not exist (any more).
2026-12-18T16:19:45.1682670Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_QueryLanguageEx.html'
2026-12-18T16:19:45.1691869Z 2026-12-18T11:19:45: Creating report 920/984 (Assembly: System.Reactive, Class: System.Reactive.Linq.QueryServices)
2026-12-18T16:19:45.1693238Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/QueryServices.cs' does not exist (any more).
2026-12-18T16:19:45.1693840Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_QueryServices.html'
2026-12-18T16:19:45.1705418Z 2026-12-18T11:19:45: Creating report 921/984 (Assembly: System.Reactive, Class: System.Reactive.ListObservable`1)
2026-12-18T16:19:45.1706010Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/ListObservable.cs' does not exist (any more).
2026-12-18T16:19:45.1706473Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_ListObservable_1.html'
2026-12-18T16:19:45.1720804Z 2026-12-18T11:19:45: Creating report 922/984 (Assembly: System.Reactive, Class: System.Reactive.Lookup`2)
2026-12-18T16:19:45.1721205Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/Lookup.cs' does not exist (any more).
2026-12-18T16:19:45.1722290Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Lookup_2.html'
2026-12-18T16:19:45.1737484Z 2026-12-18T11:19:45: Creating report 923/984 (Assembly: System.Reactive, Class: System.Reactive.NopObserver`1)
2026-12-18T16:19:45.1737804Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/Observers.cs' does not exist (any more).
2026-12-18T16:19:45.1738046Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_NopObserver_1.html'
2026-12-18T16:19:45.1754189Z 2026-12-18T11:19:45: Creating report 924/984 (Assembly: System.Reactive, Class: System.Reactive.Notification)
2026-12-18T16:19:45.1754872Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Notification.cs' does not exist (any more).
2026-12-18T16:19:45.1755378Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Notification.html'
2026-12-18T16:19:45.1780880Z 2026-12-18T11:19:45: Creating report 925/984 (Assembly: System.Reactive, Class: System.Reactive.Notification`1)
2026-12-18T16:19:45.1781230Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Notification.cs' does not exist (any more).
2026-12-18T16:19:45.1784649Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Notification_1.html'
2026-12-18T16:19:45.1811119Z 2026-12-18T11:19:45: Creating report 926/984 (Assembly: System.Reactive, Class: System.Reactive.ObservableBase`1)
2026-12-18T16:19:45.1811494Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/ObservableBase.cs' does not exist (any more).
2026-12-18T16:19:45.1811732Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_ObservableBase_1.html'
2026-12-18T16:19:45.1830158Z 2026-12-18T11:19:45: Creating report 927/984 (Assembly: System.Reactive, Class: System.Reactive.ObservableQuery)
2026-12-18T16:19:45.1830492Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/ObservableQuery.cs' does not exist (any more).
2026-12-18T16:19:45.1830735Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_ObservableQuery.html'
2026-12-18T16:19:45.1848528Z 2026-12-18T11:19:45: Creating report 928/984 (Assembly: System.Reactive, Class: System.Reactive.ObservableQuery`1)
2026-12-18T16:19:45.1849534Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/ObservableQuery.cs' does not exist (any more).
2026-12-18T16:19:45.1852649Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_ObservableQuery_1.html'
2026-12-18T16:19:45.1876100Z 2026-12-18T11:19:45: Creating report 929/984 (Assembly: System.Reactive, Class: System.Reactive.ObservableQueryProvider)
2026-12-18T16:19:45.1877493Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/ObservableQuery.cs' does not exist (any more).
2026-12-18T16:19:45.1878462Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_ObservableQueryProvider.html'
2026-12-18T16:19:45.1898040Z 2026-12-18T11:19:45: Creating report 930/984 (Assembly: System.Reactive, Class: System.Reactive.ObserveOnObserver`1)
2026-12-18T16:19:45.1951798Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/ScheduledObserver.cs' does not exist (any more).
2026-12-18T16:19:45.1956543Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_ObserveOnObserver_1.html'
2026-12-18T16:19:45.1978020Z 2026-12-18T11:19:45: Creating report 931/984 (Assembly: System.Reactive, Class: System.Reactive.ObserveOnObserverLongRunning`1)
2026-12-18T16:19:45.1981045Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/ScheduledObserver.cs' does not exist (any more).
2026-12-18T16:19:45.1985412Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_ObserveOnObserverLongRunning_1.html'
2026-12-18T16:19:45.2000087Z 2026-12-18T11:19:45: Creating report 932/984 (Assembly: System.Reactive, Class: System.Reactive.ObserveOnObserverNew`1)
2026-12-18T16:19:45.2000552Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/ScheduledObserver.cs' does not exist (any more).
2026-12-18T16:19:45.2002514Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_ObserveOnObserverNew_1.html'
2026-12-18T16:19:45.2017094Z 2026-12-18T11:19:45: Creating report 933/984 (Assembly: System.Reactive, Class: System.Reactive.Observer)
2026-12-18T16:19:45.2017466Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Observer.Extensions.cs' does not exist (any more).
2026-12-18T16:19:45.2020771Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Observer.html'
2026-12-18T16:19:45.2034894Z 2026-12-18T11:19:45: Creating report 934/984 (Assembly: System.Reactive, Class: System.Reactive.ObserverBase`1)
2026-12-18T16:19:45.2035281Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/ObserverBase.cs' does not exist (any more).
2026-12-18T16:19:45.2036277Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_ObserverBase_1.html'
2026-12-18T16:19:45.2077218Z 2026-12-18T11:19:45: Creating report 935/984 (Assembly: System.Reactive, Class: System.Reactive.PlatformServices.CurrentPlatformEnlightenmentProvider)
2026-12-18T16:19:45.2077942Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/CurrentPlatformEnlightenmentProvider.cs' does not exist (any more).
2026-12-18T16:19:45.2078289Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_CurrentPlatformEnlightenmentProvider.html'
2026-12-18T16:19:45.2092984Z 2026-12-18T11:19:45: Creating report 936/984 (Assembly: System.Reactive, Class: System.Reactive.PlatformServices.DefaultExceptionServices)
2026-12-18T16:19:45.2104883Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/ExceptionServices.Default.cs' does not exist (any more).
2026-12-18T16:19:45.2105281Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_DefaultExceptionServices.html'
2026-12-18T16:19:45.2106107Z 2026-12-18T11:19:45: Creating report 937/984 (Assembly: System.Reactive, Class: System.Reactive.PlatformServices.DefaultSystemClock)
2026-12-18T16:19:45.2106501Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/SystemClock.Default.cs' does not exist (any more).
2026-12-18T16:19:45.2106814Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_DefaultSystemClock.html'
2026-12-18T16:19:45.2116624Z 2026-12-18T11:19:45: Creating report 938/984 (Assembly: System.Reactive, Class: System.Reactive.PlatformServices.DefaultSystemClockMonitor)
2026-12-18T16:19:45.2116959Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/SystemClock.Default.cs' does not exist (any more).
2026-12-18T16:19:45.2117233Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_DefaultSystemClockMonitor.html'
2026-12-18T16:19:45.2128060Z 2026-12-18T11:19:45: Creating report 939/984 (Assembly: System.Reactive, Class: System.Reactive.PlatformServices.EnlightenmentProvider)
2026-12-18T16:19:45.2128478Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/EnlightenmentProvider.cs' does not exist (any more).
2026-12-18T16:19:45.2128775Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_EnlightenmentProvider.html'
2026-12-18T16:19:45.2142705Z 2026-12-18T11:19:45: Creating report 940/984 (Assembly: System.Reactive, Class: System.Reactive.PlatformServices.ExceptionServicesImpl)
2026-12-18T16:19:45.2143340Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/ExceptionServicesImpl.cs' does not exist (any more).
2026-12-18T16:19:45.2143575Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_ExceptionServicesImpl.html'
2026-12-18T16:19:45.2153188Z 2026-12-18T11:19:45: Creating report 941/984 (Assembly: System.Reactive, Class: System.Reactive.PlatformServices.HostLifecycleService)
2026-12-18T16:19:45.2153529Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/HostLifecycleService.cs' does not exist (any more).
2026-12-18T16:19:45.2153751Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_HostLifecycleService.html'
2026-12-18T16:19:45.2163149Z 2026-12-18T11:19:45: Creating report 942/984 (Assembly: System.Reactive, Class: System.Reactive.PlatformServices.PeriodicTimerSystemClockMonitor)
2026-12-18T16:19:45.2163632Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/SystemClock.Default.cs' does not exist (any more).
2026-12-18T16:19:45.2164057Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_PeriodicTimerSystemClockMonitor.html'
2026-12-18T16:19:45.2175436Z 2026-12-18T11:19:45: Creating report 943/984 (Assembly: System.Reactive, Class: System.Reactive.PlatformServices.PlatformEnlightenmentProvider)
2026-12-18T16:19:45.2175742Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/PlatformEnlightenmentProvider.cs' does not exist (any more).
2026-12-18T16:19:45.2176132Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_PlatformEnlightenmentProvider.html'
2026-12-18T16:19:45.2188768Z 2026-12-18T11:19:45: Creating report 944/984 (Assembly: System.Reactive, Class: System.Reactive.PlatformServices.SystemClock)
2026-12-18T16:19:45.2189143Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/SystemClock.cs' does not exist (any more).
2026-12-18T16:19:45.2189401Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_SystemClock.html'
2026-12-18T16:19:45.2200155Z 2026-12-18T11:19:45: Creating report 945/984 (Assembly: System.Reactive, Class: System.Reactive.PlatformServices.SystemClockChangedEventArgs)
2026-12-18T16:19:45.2204313Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/SystemClock.cs' does not exist (any more).
2026-12-18T16:19:45.2205010Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_SystemClockChangedEventArgs.html'
2026-12-18T16:19:45.2214919Z 2026-12-18T11:19:45: Creating report 946/984 (Assembly: System.Reactive, Class: System.Reactive.PriorityQueue`1)
2026-12-18T16:19:45.2215231Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/PriorityQueue.cs' does not exist (any more).
2026-12-18T16:19:45.2215494Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_PriorityQueue_1.html'
2026-12-18T16:19:45.2226723Z 2026-12-18T11:19:45: Creating report 947/984 (Assembly: System.Reactive, Class: System.Reactive.Producer`2)
2026-12-18T16:19:45.2227110Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/Producer.cs' does not exist (any more).
2026-12-18T16:19:45.2227337Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Producer_2.html'
2026-12-18T16:19:45.2241180Z 2026-12-18T11:19:45: Creating report 948/984 (Assembly: System.Reactive, Class: System.Reactive.ReadyToken)
2026-12-18T16:19:45.2241998Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/TailRecursiveSink.cs' does not exist (any more).
2026-12-18T16:19:45.2242617Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_ReadyToken.html'
2026-12-18T16:19:45.2262450Z 2026-12-18T11:19:45: Creating report 949/984 (Assembly: System.Reactive, Class: System.Reactive.ReflectionUtils)
2026-12-18T16:19:45.2262786Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/ReflectionUtils.cs' does not exist (any more).
2026-12-18T16:19:45.2288684Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_ReflectionUtils.html'
2026-12-18T16:19:45.2307387Z 2026-12-18T11:19:45: Creating report 950/984 (Assembly: System.Reactive, Class: System.Reactive.SafeObserver`1)
2026-12-18T16:19:45.2307970Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/SafeObserver.cs' does not exist (any more).
2026-12-18T16:19:45.2308406Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_SafeObserver_1.html'
2026-12-18T16:19:45.2317179Z 2026-12-18T11:19:45: Creating report 951/984 (Assembly: System.Reactive, Class: System.Reactive.ScheduledObserver`1)
2026-12-18T16:19:45.2318011Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/ScheduledObserver.cs' does not exist (any more).
2026-12-18T16:19:45.2318930Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_ScheduledObserver_1.html'
2026-12-18T16:19:45.2333880Z 2026-12-18T11:19:45: Creating report 952/984 (Assembly: System.Reactive, Class: System.Reactive.Sink`1)
2026-12-18T16:19:45.2334482Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/Sink.cs' does not exist (any more).
2026-12-18T16:19:45.2334935Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Sink_1.html'
2026-12-18T16:19:45.2346662Z 2026-12-18T11:19:45: Creating report 953/984 (Assembly: System.Reactive, Class: System.Reactive.Sink`2)
2026-12-18T16:19:45.2347458Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/Sink.cs' does not exist (any more).
2026-12-18T16:19:45.2348729Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Sink_2.html'
2026-12-18T16:19:45.2360041Z 2026-12-18T11:19:45: Creating report 954/984 (Assembly: System.Reactive, Class: System.Reactive.Strings_Core)
2026-12-18T16:19:45.2360438Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Strings_Core.Designer.cs' does not exist (any more).
2026-12-18T16:19:45.2360727Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Strings_Core.html'
2026-12-18T16:19:45.2374442Z 2026-12-18T11:19:45: Creating report 955/984 (Assembly: System.Reactive, Class: System.Reactive.Strings_Linq)
2026-12-18T16:19:45.2374727Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Strings_Linq.Designer.cs' does not exist (any more).
2026-12-18T16:19:45.2375520Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Strings_Linq.html'
2026-12-18T16:19:45.2389063Z 2026-12-18T11:19:45: Creating report 956/984 (Assembly: System.Reactive, Class: System.Reactive.Strings_PlatformServices)
2026-12-18T16:19:45.2389768Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Strings_PlatformServices.Designer.cs' does not exist (any more).
2026-12-18T16:19:45.2390073Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Strings_PlatformServices.html'
2026-12-18T16:19:45.2403577Z 2026-12-18T11:19:45: Creating report 957/984 (Assembly: System.Reactive, Class: System.Reactive.Strings_Providers)
2026-12-18T16:19:45.2404025Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Strings_Providers.Designer.cs' does not exist (any more).
2026-12-18T16:19:45.2404366Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Strings_Providers.html'
2026-12-18T16:19:45.2416580Z 2026-12-18T11:19:45: Creating report 958/984 (Assembly: System.Reactive, Class: System.Reactive.Stubs)
2026-12-18T16:19:45.2416966Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/Stubs.cs' does not exist (any more).
2026-12-18T16:19:45.2418496Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Stubs.html'
2026-12-18T16:19:45.2431396Z 2026-12-18T11:19:45: Creating report 959/984 (Assembly: System.Reactive, Class: System.Reactive.Stubs`1)
2026-12-18T16:19:45.2433060Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/Stubs.cs' does not exist (any more).
2026-12-18T16:19:45.2433703Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Stubs_1.html'
2026-12-18T16:19:45.2446413Z 2026-12-18T11:19:45: Creating report 960/984 (Assembly: System.Reactive, Class: System.Reactive.Subjects.AsyncSubject`1)
2026-12-18T16:19:45.2446695Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Subjects/AsyncSubject.cs' does not exist (any more).
2026-12-18T16:19:45.2447225Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_AsyncSubject_1.html'
2026-12-18T16:19:45.2460269Z 2026-12-18T11:19:45: Creating report 961/984 (Assembly: System.Reactive, Class: System.Reactive.Subjects.BehaviorSubject`1)
2026-12-18T16:19:45.2460713Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Subjects/BehaviorSubject.cs' does not exist (any more).
2026-12-18T16:19:45.2460933Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_BehaviorSubject_1.html'
2026-12-18T16:19:45.2474474Z 2026-12-18T11:19:45: Creating report 962/984 (Assembly: System.Reactive, Class: System.Reactive.Subjects.ConnectableObservable`2)
2026-12-18T16:19:45.2474923Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Subjects/ConnectableObservable.cs' does not exist (any more).
2026-12-18T16:19:45.2475218Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_ConnectableObservable_2.html'
2026-12-18T16:19:45.2487214Z 2026-12-18T11:19:45: Creating report 963/984 (Assembly: System.Reactive, Class: System.Reactive.Subjects.FastImmediateObserver`1)
2026-12-18T16:19:45.2487523Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Subjects/ReplaySubject.cs' does not exist (any more).
2026-12-18T16:19:45.2489411Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_FastImmediateObserver_1.html'
2026-12-18T16:19:45.2506190Z 2026-12-18T11:19:45: Creating report 964/984 (Assembly: System.Reactive, Class: System.Reactive.Subjects.ReplaySubject`1)
2026-12-18T16:19:45.2507939Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Subjects/ReplaySubject.cs' does not exist (any more).
2026-12-18T16:19:45.2508413Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_ReplaySubject_1.html'
2026-12-18T16:19:45.2509306Z 2026-12-18T11:19:45: Creating report 965/984 (Assembly: System.Reactive, Class: System.Reactive.Subjects.Subject)
2026-12-18T16:19:45.2509870Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Subjects/Subject.Extensions.cs' does not exist (any more).
2026-12-18T16:19:45.2510189Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Subject.html'
2026-12-18T16:19:45.2521014Z 2026-12-18T11:19:45: Creating report 966/984 (Assembly: System.Reactive, Class: System.Reactive.Subjects.Subject`1)
2026-12-18T16:19:45.2521407Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Subjects/Subject.cs' does not exist (any more).
2026-12-18T16:19:45.2521694Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Subject_1.html'
2026-12-18T16:19:45.2532351Z 2026-12-18T11:19:45: Creating report 967/984 (Assembly: System.Reactive, Class: System.Reactive.SynchronizedObserver`1)
2026-12-18T16:19:45.2532670Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/SynchronizedObserver.cs' does not exist (any more).
2026-12-18T16:19:45.2532905Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_SynchronizedObserver_1.html'
2026-12-18T16:19:45.2537189Z 2026-12-18T11:19:45: Creating report 968/984 (Assembly: System.Reactive, Class: System.Reactive.TailRecursiveSink`1)
2026-12-18T16:19:45.2537631Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/TailRecursiveSink.cs' does not exist (any more).
2026-12-18T16:19:45.2537938Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_TailRecursiveSink_1.html'
2026-12-18T16:19:45.2548034Z 2026-12-18T11:19:45: Creating report 969/984 (Assembly: System.Reactive, Class: System.Reactive.Threading.Tasks.TaskObservableExtensions)
2026-12-18T16:19:45.2548543Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Threading/Tasks/TaskObservableExtensions.cs' does not exist (any more).
2026-12-18T16:19:45.2548868Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_TaskObservableExtensions.html'
2026-12-18T16:19:45.2561533Z 2026-12-18T11:19:45: Creating report 970/984 (Assembly: System.Reactive, Class: System.Reactive.TimeInterval`1)
2026-12-18T16:19:45.2562103Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/TimeInterval.cs' does not exist (any more).
2026-12-18T16:19:45.2562361Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_TimeInterval_1.2.html'
2026-12-18T16:19:45.2572460Z 2026-12-18T11:19:45: Creating report 971/984 (Assembly: System.Reactive, Class: System.Reactive.TimerStubs)
2026-12-18T16:19:45.2572918Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/Stubs.cs' does not exist (any more).
2026-12-18T16:19:45.2573118Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_TimerStubs.html'
2026-12-18T16:19:45.2575764Z 2026-12-18T11:19:45: Creating report 972/984 (Assembly: System.Reactive, Class: System.Reactive.Timestamped)
2026-12-18T16:19:45.2576271Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Timestamped.cs' does not exist (any more).
2026-12-18T16:19:45.2576493Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Timestamped.html'
2026-12-18T16:19:45.2584655Z 2026-12-18T11:19:45: Creating report 973/984 (Assembly: System.Reactive, Class: System.Reactive.Timestamped`1)
2026-12-18T16:19:45.2585126Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Timestamped.cs' does not exist (any more).
2026-12-18T16:19:45.2585465Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Timestamped_1.html'
2026-12-18T16:19:45.2592104Z 2026-12-18T11:19:45: Creating report 974/984 (Assembly: System.Reactive, Class: System.Reactive.Unit)
2026-12-18T16:19:45.2592533Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Unit.cs' does not exist (any more).
2026-12-18T16:19:45.2592808Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_Unit.html'
2026-12-18T16:19:45.2600446Z 2026-12-18T11:19:45: Creating report 975/984 (Assembly: System.Reactive, Class: System.Runtime.CompilerServices.TaskObservableMethodBuilder`1)
2026-12-18T16:19:45.2602381Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Runtime/CompilerServices/TaskObservableMethodBuilder.cs' does not exist (any more).
2026-12-18T16:19:45.2603897Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_TaskObservableMethodBuilder_1.html'
2026-12-18T16:19:45.2610545Z 2026-12-18T11:19:45: Creating report 976/984 (Assembly: System.Reactive, Class: System.Threading.Tasks.TaskExtensions)
2026-12-18T16:19:45.2611496Z 2026-12-18T11:19:45: File 'Rx.NET/Source/src/System.Reactive/Internal/TaskExtensions.cs' does not exist (any more).
2026-12-18T16:19:45.2612277Z 2026-12-18T11:19:45: Writing report file 'System.Reactive_TaskExtensions.html'
2026-12-18T16:19:45.2619134Z 2026-12-18T11:19:45: Creating report 977/984 (Assembly: testhost, Class: Microsoft.VisualStudio.TestPlatform.Execution.DebuggerBreakpoint)
2026-12-18T16:19:45.2619565Z 2026-12-18T11:19:45: File 'src/Microsoft.TestPlatform.Execution.Shared/DebuggerBreakpoint.cs' does not exist (any more).
2026-12-18T16:19:45.2619884Z 2026-12-18T11:19:45: Writing report file 'testhost_DebuggerBreakpoint.html'
2026-12-18T16:19:45.2627965Z 2026-12-18T11:19:45: Creating report 978/984 (Assembly: testhost, Class: Microsoft.VisualStudio.TestPlatform.Execution.ProcDumpExecutableHelper)
2026-12-18T16:19:45.2628378Z 2026-12-18T11:19:45: File 'src/Microsoft.TestPlatform.Execution.Shared/ProcDumpExecutableHelper.cs' does not exist (any more).
2026-12-18T16:19:45.2629155Z 2026-12-18T11:19:45: Writing report file 'testhost_ProcDumpExecutableHelper.html'
2026-12-18T16:19:45.2709046Z 2026-12-18T11:19:45: Creating report 979/984 (Assembly: testhost, Class: Microsoft.VisualStudio.TestPlatform.Execution.UiLanguageOverride)
2026-12-18T16:19:45.2709353Z 2026-12-18T11:19:45: File 'src/Microsoft.TestPlatform.Execution.Shared/UILanguageOverride.cs' does not exist (any more).
2026-12-18T16:19:45.2709587Z 2026-12-18T11:19:45: Writing report file 'testhost_UiLanguageOverride.html'
2026-12-18T16:19:45.2709826Z 2026-12-18T11:19:45: Creating report 980/984 (Assembly: testhost, Class: Microsoft.VisualStudio.TestPlatform.TestExecutor.UnitTestClient)
2026-12-18T16:19:45.2710355Z 2026-12-18T11:19:45: File 'src/testhost.x86/UnitTestClient.cs' does not exist (any more).
2026-12-18T16:19:45.2710569Z 2026-12-18T11:19:45: Writing report file 'testhost_UnitTestClient.html'
2026-12-18T16:19:45.2710808Z 2026-12-18T11:19:45: Creating report 981/984 (Assembly: testhost, Class: Microsoft.VisualStudio.TestPlatform.TestHost.DebugAssertException)
2026-12-18T16:19:45.2711167Z 2026-12-18T11:19:45: File 'src/testhost.x86/DebugAssertException.cs' does not exist (any more).
2026-12-18T16:19:45.2711383Z 2026-12-18T11:19:45: Writing report file 'testhost_DebugAssertException.html'
2026-12-18T16:19:45.2711619Z 2026-12-18T11:19:45: Creating report 982/984 (Assembly: testhost, Class: Microsoft.VisualStudio.TestPlatform.TestHost.DefaultEngineInvoker)
2026-12-18T16:19:45.2711860Z 2026-12-18T11:19:45: File 'src/testhost.x86/DefaultEngineInvoker.cs' does not exist (any more).
2026-12-18T16:19:45.2712079Z 2026-12-18T11:19:45: Writing report file 'testhost_DefaultEngineInvoker.html'
2026-12-18T16:19:45.2712309Z 2026-12-18T11:19:45: Creating report 983/984 (Assembly: testhost, Class: Microsoft.VisualStudio.TestPlatform.TestHost.Program)
2026-12-18T16:19:45.2712540Z 2026-12-18T11:19:45: File 'src/testhost.x86/Program.cs' does not exist (any more).
2026-12-18T16:19:45.2712744Z 2026-12-18T11:19:45: Writing report file 'testhost_Program.html'
2026-12-18T16:19:45.2713025Z 2026-12-18T11:19:45: Creating report 984/984 (Assembly: testhost, Class: Microsoft.VisualStudio.TestPlatform.TestHost.TestHostTraceListener)
2026-12-18T16:19:45.2713278Z 2026-12-18T11:19:45: File 'src/testhost.x86/TestHostTraceListener.cs' does not exist (any more).
2026-12-18T16:19:45.2713480Z 2026-12-18T11:19:45: Writing report file 'testhost_TestHostTraceListener.html'
2026-12-18T16:19:45.2713659Z 2026-12-18T11:19:45: Creating summary
2026-12-18T16:19:45.2713855Z 2026-12-18T11:19:45: Writing report file 'C:\AG\dev\d_1\_work\_temp\c950a04f-5c78-4143-ad4f-9dffbf942599\index.html'
2026-12-18T16:19:45.3330695Z ##_vso[task.debug]Parser.GenerateHTMLReport: Creating summary file directory: C:\AG\dev\d_1\_work\_temp\c950a04f-5c78-4143-ad4f-9dffbf942599\Summary_b3f7e122
2026-12-18T16:19:45.3331275Z ##_vso[task.debug]Parser.GenerateHTMLReport: Copying summary file C:\AG\dev\d_1\_work\11\a\coverage\coverage.cobertura.xml
2026-12-18T16:19:45.3410099Z ##_vso[task.debug]PERF : Parser.ReportGeneration : took 11329,4912 ms.
2026-12-18T16:19:45.3411399Z ##_vso[task.debug]ReportGeneratorTool.GetCoverageSummary: Generating coverage summary for the coverage files.
2026-12-18T16:19:45.3447400Z ##_vso[task.debug]Publishing code coverage summary supported
2026-12-18T16:19:45.3466866Z Publishing coverage summary data.
2026-12-18T16:19:45.3468128Z line- 1268 of 46435 covered.
2026-12-18T16:19:45.6815794Z ##_vso[task.debug]PERF : AzurePipelinesPublisher.UploadSummary : took 208,761 ms.
2026-12-18T16:19:45.6817585Z ##_vso[task.debug]PERF : CoverageProcesser.PublishCoverageSummary : took 336,9113 ms.
2026-12-18T16:19:45.6829389Z Publishing file coverage data.
2026-12-18T16:19:45.7738840Z ##_vso[task.debug]PublisherTraceSource Verbose: 0 : 
2026-12-18T16:19:45.7739108Z ##_vso[task.debug]Entering UploadTestBuildLogAsync
2026-12-18T16:19:46.0828328Z ##_vso[task.debug]PublisherTraceSource Verbose: 0 : 
2026-12-18T16:19:46.0828738Z ##_vso[task.debug]Blob name: Intermediate/519fbedf-125b-4f3d-9923-31da0d5644a01618614f0a0c59-fc96-4310-9a79-324a7f1334fb.cjson .
2026-12-18T16:19:47.7161709Z ##_vso[task.debug]PublisherTraceSource Verbose: 0 : 
2026-12-18T16:19:47.7162132Z ##_vso[task.debug]File uploaded successsfully on LogStore 519fbedf-125b-4f3d-9923-31da0d5644a0161861.cjson
2026-12-18T16:19:47.7204516Z ##_vso[task.debug]PERF : AzurePipelinesPublisher.UploadFileCoverage : took 1953,2384 ms.
2026-12-18T16:19:47.7212952Z ##_vso[task.debug]PERF : CoverageProcesser.PublishFileCoverage : took 2039,6371 ms.
2026-12-18T16:19:47.7251622Z Publishing code coverage HTML report.
2026-12-18T16:19:47.7567996Z Uploading 988 files.
2026-12-18T16:19:47.7606007Z Processing batch 1: files 1-50 of 988
2026-12-18T16:19:49.9172104Z Processing batch 2: files 51-100 of 988
2026-12-18T16:19:51.7149391Z Processing batch 3: files 101-150 of 988
2026-12-18T16:19:52.7678263Z Total file: 988 ---- Processed file: 127 (12%).
2026-12-18T16:19:53.7189579Z Processing batch 4: files 151-200 of 988
2026-12-18T16:19:55.5234550Z Processing batch 5: files 201-250 of 988
2026-12-18T16:19:57.3192638Z Processing batch 6: files 251-300 of 988
2026-12-18T16:19:58.9821355Z Processing batch 7: files 301-350 of 988
2026-12-18T16:20:00.9072461Z Processing batch 8: files 351-400 of 988
2026-12-18T16:20:02.5754098Z Processing batch 9: files 401-450 of 988
2026-12-18T16:20:02.7807840Z Total file: 988 ---- Processed file: 400 (40%).
2026-12-18T16:20:04.2963067Z Processing batch 10: files 451-500 of 988
2026-12-18T16:20:06.1100364Z Processing batch 11: files 501-550 of 988
2026-12-18T16:20:08.1578680Z Processing batch 12: files 551-600 of 988
2026-12-18T16:20:09.8376894Z Processing batch 13: files 601-650 of 988
2026-12-18T16:20:11.8192236Z Processing batch 14: files 651-700 of 988
2026-12-18T16:20:12.8034712Z Total file: 988 ---- Processed file: 670 (67%).
2026-12-18T16:20:13.7718836Z Processing batch 15: files 701-750 of 988
2026-12-18T16:20:15.4847728Z Processing batch 16: files 751-800 of 988
2026-12-18T16:20:17.1848088Z Processing batch 17: files 801-850 of 988
2026-12-18T16:20:19.9668337Z Processing batch 18: files 851-900 of 988
2026-12-18T16:20:21.9641447Z Processing batch 19: files 901-950 of 988
2026-12-18T16:20:22.8154485Z Total file: 988 ---- Processed file: 918 (92%).
2026-12-18T16:20:23.8466211Z Processing batch 20: files 951-988 of 988
2026-12-18T16:20:26.4317353Z Artifact upload completed: 988 succeeded, 0 failed
2026-12-18T16:20:26.4319511Z File upload succeed.
2026-12-18T16:20:26.5998973Z Published 'C:\AG\dev\d_1\_work\_temp\c950a04f-5c78-4143-ad4f-9dffbf942599' as artifact 'Code Coverage Report_161861'.
2026-12-18T16:20:26.6008391Z ##_vso[task.debug]PERF : CoverageProcesser.PublishHTMLReport : took 38877,8553 ms.
2026-12-18T16:20:26.6133096Z 
2026-12-18T16:20:26.6813748Z ##[section]Finishing: Publicar cobertura
