2026-12-16T14:17:02.3215010Z ##[section]Starting: Publicar cobertura
2026-12-16T14:17:02.3238334Z ==============================================================================
2026-12-16T14:17:02.3238530Z Task         : Publish code coverage results v2
2026-12-16T14:17:02.3238624Z Description  : Publish any of the code coverage results from a build
2026-12-16T14:17:02.3238736Z Version      : 2.283.0
2026-12-16T14:17:02.3238812Z Author       : Microsoft Corporation
2026-12-16T14:17:02.3238896Z Help         : https://docs.microsoft.com/azure/devops/pipelines/tasks/test/publish-code-coverage-results
2026-12-16T14:17:02.3239026Z ==============================================================================
2026-12-16T14:17:02.6680825Z Found 1 result(s) matching pattern: C:\AG\dev\d_4\_work\16\s/TestResults/**/coverage.cobertura.xml
2026-12-16T14:17:02.6691289Z C:\AG\dev\d_4\_work\16\s\TestResults\f4f25d3c-b54d-4e08-85cd-16a24d5e9caa\coverage.cobertura.xml
2026-12-16T14:17:02.6792090Z [command]C:\AG\dev\d_4\_work\_tasks\PublishCodeCoverageResults_2a7ebc54-c13e-490e-81a5-d7561ab7cd97\2.283.0\node_modules\coveragepublisher\CoveragePublisher\CoveragePublisher.Console.exe C:\AG\dev\d_4\_work\16\s\TestResults\f4f25d3c-b54d-4e08-85cd-16a24d5e9caa\coverage.cobertura.xml --reportDirectory C:\AG\dev\d_4\_work\_temp\07635e1a-350f-4005-8cd6-b66895b911d1 --trustedSourceDirectory C:\AG\dev\d_4\_work\16\s;C:\AG\dev\d_4\_work\16\s --enableTrustedSourcePathFiltering
2026-12-16T14:17:06.1640307Z ##_vso[task.debug]PERF : Parser.Parsing : took 1,0734 ms.
2026-12-16T14:17:06.1686922Z ##_vso[task.debug]Publishing file json coverage supported.
2026-12-16T14:17:06.1701427Z ##_vso[task.debug]Publishing native coverage files is supported.
2026-12-16T14:17:06.1749009Z Publishing file coverage data.
2026-12-16T14:17:06.1751811Z ##_vso[task.debug]PERF : AzurePipelinesPublisher.UploadNativeCoverageFiles : took 0,1046 ms.
2026-12-16T14:17:06.1892167Z ##_vso[task.debug]ReportGeneratorTool.ParseCoverageFiles: Parsing coverage files.
2026-12-16T14:17:06.2305138Z 2026-12-16T09:17:06: Loading report 'C:\AG\dev\d_4\_work\16\s\TestResults\f4f25d3c-b54d-4e08-85cd-16a24d5e9caa\coverage.cobertura.xml' 1/1 in memory
2026-12-16T14:17:06.2396883Z 2026-12-16T09:17:06: Preprocessing report
2026-12-16T14:17:06.2415099Z 2026-12-16T09:17:06: Initiating parser for Cobertura
2026-12-16T14:17:06.2437416Z 2026-12-16T09:17:06: Finished parsing 'C:\AG\dev\d_4\_work\16\s\TestResults\f4f25d3c-b54d-4e08-85cd-16a24d5e9caa\coverage.cobertura.xml' 1/1
2026-12-16T14:17:06.2438572Z 2026-12-16T09:17:06: Parsing of 1 files completed
2026-12-16T14:17:06.2464607Z 2026-12-16T09:17:06: Starting merging result 1
2026-12-16T14:17:06.2489486Z 2026-12-16T09:17:06: Finished merging result 1
2026-12-16T14:17:06.2515266Z ##_vso[task.debug]ReportGeneratorTool.CreateHTMLReportFromParserResult: Creating HTML report.
2026-12-16T14:17:06.2534493Z ##_vso[task.debug]ReportGeneratorTool.ParseCoverageFiles: Parsing coverage files.
2026-12-16T14:17:06.2561897Z 2026-12-16T09:17:06: Loading report 'C:\AG\dev\d_4\_work\16\s\TestResults\f4f25d3c-b54d-4e08-85cd-16a24d5e9caa\coverage.cobertura.xml' 1/1 in memory
2026-12-16T14:17:06.2563145Z 2026-12-16T09:17:06: Preprocessing report
2026-12-16T14:17:06.2563822Z 2026-12-16T09:17:06: Initiating parser for Cobertura
2026-12-16T14:17:06.2564569Z 2026-12-16T09:17:06: Finished parsing 'C:\AG\dev\d_4\_work\16\s\TestResults\f4f25d3c-b54d-4e08-85cd-16a24d5e9caa\coverage.cobertura.xml' 1/1
2026-12-16T14:17:06.2565304Z 2026-12-16T09:17:06: Parsing of 1 files completed
2026-12-16T14:17:06.2565871Z 2026-12-16T09:17:06: Starting merging result 1
2026-12-16T14:17:06.2566428Z 2026-12-16T09:17:06: Finished merging result 1
2026-12-16T14:17:06.2885063Z 2026-12-16T09:17:06: Initializing report builders for report types: HtmlInline_AzurePipelines
2026-12-16T14:17:06.2946010Z 2026-12-16T09:17:06: Analyzing 0 classes
2026-12-16T14:17:06.2946875Z 2026-12-16T09:17:06: Creating summary
2026-12-16T14:17:06.3024868Z 2026-12-16T09:17:06: Writing report file 'C:\AG\dev\d_4\_work\_temp\07635e1a-350f-4005-8cd6-b66895b911d1\index.html'
2026-12-16T14:17:06.3443201Z ##_vso[task.debug]Parser.GenerateHTMLReport: Creating summary file directory: C:\AG\dev\d_4\_work\_temp\07635e1a-350f-4005-8cd6-b66895b911d1\Summary_90d14480
2026-12-16T14:17:06.3452787Z ##_vso[task.debug]Parser.GenerateHTMLReport: Copying summary file C:\AG\dev\d_4\_work\16\s\TestResults\f4f25d3c-b54d-4e08-85cd-16a24d5e9caa\coverage.cobertura.xml
2026-12-16T14:17:06.3460424Z ##_vso[task.debug]PERF : Parser.ReportGeneration : took 96,2106 ms.
2026-12-16T14:17:06.3484991Z ##_vso[task.debug]ReportGeneratorTool.GetFileCoverageInfos: Generating file coverage info from coverage files.
2026-12-16T14:17:06.3486699Z ##_vso[task.debug]ReportGeneratorTool.CreateHTMLReportFromParserResult: Creating HTML report.
2026-12-16T14:17:06.3487942Z ##_vso[task.debug]ReportGeneratorTool.ParseCoverageFiles: Parsing coverage files.
2026-12-16T14:17:06.3495223Z 2026-12-16T09:17:06: Loading report 'C:\AG\dev\d_4\_work\16\s\TestResults\f4f25d3c-b54d-4e08-85cd-16a24d5e9caa\coverage.cobertura.xml' 1/1 in memory
2026-12-16T14:17:06.3495941Z 2026-12-16T09:17:06: Preprocessing report
2026-12-16T14:17:06.3501733Z 2026-12-16T09:17:06: Initiating parser for Cobertura
2026-12-16T14:17:06.3502846Z 2026-12-16T09:17:06: Finished parsing 'C:\AG\dev\d_4\_work\16\s\TestResults\f4f25d3c-b54d-4e08-85cd-16a24d5e9caa\coverage.cobertura.xml' 1/1
2026-12-16T14:17:06.3503710Z 2026-12-16T09:17:06: Parsing of 1 files completed
2026-12-16T14:17:06.3504378Z 2026-12-16T09:17:06: Starting merging result 1
2026-12-16T14:17:06.3505124Z 2026-12-16T09:17:06: Finished merging result 1
2026-12-16T14:17:06.3527569Z 2026-12-16T09:17:06: Initializing report builders for report types: HtmlInline_AzurePipelines
2026-12-16T14:17:06.3530137Z 2026-12-16T09:17:06: Analyzing 0 classes
2026-12-16T14:17:06.3530808Z 2026-12-16T09:17:06: Creating summary
2026-12-16T14:17:06.3531566Z 2026-12-16T09:17:06: Writing report file 'C:\AG\dev\d_4\_work\_temp\07635e1a-350f-4005-8cd6-b66895b911d1\index.html'
2026-12-16T14:17:06.3585833Z ##_vso[task.debug]Parser.GenerateHTMLReport: Creating summary file directory: C:\AG\dev\d_4\_work\_temp\07635e1a-350f-4005-8cd6-b66895b911d1\Summary_01ec36a5
2026-12-16T14:17:06.3587129Z ##_vso[task.debug]Parser.GenerateHTMLReport: Copying summary file C:\AG\dev\d_4\_work\16\s\TestResults\f4f25d3c-b54d-4e08-85cd-16a24d5e9caa\coverage.cobertura.xml
2026-12-16T14:17:06.3597522Z ##_vso[task.debug]PERF : Parser.ReportGeneration : took 11,1602 ms.
2026-12-16T14:17:06.3604731Z ##_vso[task.debug]ReportGeneratorTool.GetCoverageSummary: Generating coverage summary for the coverage files.
2026-12-16T14:17:06.3606519Z ##_vso[task.debug]Publishing code coverage summary supported
2026-12-16T14:17:06.3634248Z Publishing coverage summary data.
2026-12-16T14:17:06.3635385Z line- 0 of 0 covered.
2026-12-16T14:17:06.6357328Z ##_vso[task.debug]PERF : AzurePipelinesPublisher.UploadSummary : took 167,6848 ms.
2026-12-16T14:17:06.6360052Z ##_vso[task.debug]PERF : CoverageProcesser.PublishCoverageSummary : took 275,1383 ms.
2026-12-16T14:17:06.6377270Z ##_vso[task.logissue type=warning]No coverage data generated to publish.
2026-12-16T14:17:06.6449080Z Publishing code coverage HTML report.
2026-12-16T14:17:06.6615366Z Uploading 4 files.
2026-12-16T14:17:06.6666475Z Processing batch 1: files 1-4 of 4
2026-12-16T14:17:07.3641295Z Artifact upload completed: 4 succeeded, 0 failed
2026-12-16T14:17:07.3643973Z File upload succeed.
2026-12-16T14:17:07.5457281Z Published 'C:\AG\dev\d_4\_work\_temp\07635e1a-350f-4005-8cd6-b66895b911d1' as artifact 'Code Coverage Report_161468'.
2026-12-16T14:17:07.5463500Z ##_vso[task.debug]PERF : CoverageProcesser.PublishHTMLReport : took 906,9487 ms.
2026-12-16T14:17:07.5645444Z 
2026-12-16T14:17:07.6270061Z ##[section]Finishing: Publicar cobertura
