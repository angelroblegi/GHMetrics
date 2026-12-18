2026-12-18T16:49:47.7855987Z ##[section]Starting: Publicar cobertura
2026-12-18T16:49:47.7866574Z ==============================================================================
2026-12-18T16:49:47.7866741Z Task         : Publish code coverage results v2
2026-12-18T16:49:47.7866833Z Description  : Publish any of the code coverage results from a build
2026-12-18T16:49:47.7866939Z Version      : 2.283.0
2026-12-18T16:49:47.7867012Z Author       : Microsoft Corporation
2026-12-18T16:49:47.7867097Z Help         : https://docs.microsoft.com/azure/devops/pipelines/tasks/test/publish-code-coverage-results
2026-12-18T16:49:47.7867222Z ==============================================================================
2026-12-18T16:49:48.2008921Z Found 1 result(s) matching pattern: C:\AG\dev\d_9\_work\50\a/coverage/coverage.cobertura.xml
2026-12-18T16:49:48.2018622Z C:\AG\dev\d_9\_work\50\a\coverage\coverage.cobertura.xml
2026-12-18T16:49:48.2142022Z [command]C:\AG\dev\d_9\_work\_tasks\PublishCodeCoverageResults_2a7ebc54-c13e-490e-81a5-d7561ab7cd97\2.283.0\node_modules\coveragepublisher\CoveragePublisher\CoveragePublisher.Console.exe C:\AG\dev\d_9\_work\50\a\coverage\coverage.cobertura.xml --reportDirectory C:\AG\dev\d_9\_work\_temp\a9ad3e5e-d9d3-4727-9055-4042a7dd8129 --trustedSourceDirectory C:\AG\dev\d_9\_work\50\s;C:\AG\dev\d_9\_work\50\s --enableTrustedSourcePathFiltering
2026-12-18T16:49:51.7290172Z ##_vso[task.debug]PERF : Parser.Parsing : took 0,2543 ms.
2026-12-18T16:49:51.7315032Z ##_vso[task.debug]Publishing file json coverage supported.
2026-12-18T16:49:51.7315993Z ##_vso[task.debug]Publishing native coverage files is supported.
2026-12-18T16:49:51.7363507Z Publishing file coverage data.
2026-12-18T16:49:51.7363805Z ##_vso[task.debug]PERF : AzurePipelinesPublisher.UploadNativeCoverageFiles : took 0,0686 ms.
2026-12-18T16:49:51.8191324Z ##_vso[task.debug]ReportGeneratorTool.ParseCoverageFiles: Parsing coverage files.
2026-12-18T16:49:51.8995618Z 2026-12-18T11:49:51: Loading report 'C:\AG\dev\d_9\_work\50\a\coverage\coverage.cobertura.xml' 1/1 in memory
2026-12-18T16:49:51.9346327Z 2026-12-18T11:49:51: Preprocessing report
2026-12-18T16:49:51.9370080Z 2026-12-18T11:49:51: Initiating parser for Cobertura
2026-12-18T16:49:51.9408067Z 2026-12-18T11:49:51: Finished parsing 'C:\AG\dev\d_9\_work\50\a\coverage\coverage.cobertura.xml' 1/1
2026-12-18T16:49:51.9408765Z 2026-12-18T11:49:51: Parsing of 1 files completed
2026-12-18T16:49:51.9409296Z 2026-12-18T11:49:51: Starting merging result 1
2026-12-18T16:49:51.9432062Z 2026-12-18T11:49:51: Finished merging result 1
2026-12-18T16:49:51.9456135Z ##_vso[task.debug]ReportGeneratorTool.CreateHTMLReportFromParserResult: Creating HTML report.
2026-12-18T16:49:51.9488744Z ##_vso[task.debug]ReportGeneratorTool.ParseCoverageFiles: Parsing coverage files.
2026-12-18T16:49:51.9497891Z 2026-12-18T11:49:51: Loading report 'C:\AG\dev\d_9\_work\50\a\coverage\coverage.cobertura.xml' 1/1 in memory
2026-12-18T16:49:51.9508259Z 2026-12-18T11:49:51: Preprocessing report
2026-12-18T16:49:51.9508598Z 2026-12-18T11:49:51: Initiating parser for Cobertura
2026-12-18T16:49:51.9509810Z 2026-12-18T11:49:51: Finished parsing 'C:\AG\dev\d_9\_work\50\a\coverage\coverage.cobertura.xml' 1/1
2026-12-18T16:49:51.9510618Z 2026-12-18T11:49:51: Parsing of 1 files completed
2026-12-18T16:49:51.9511198Z 2026-12-18T11:49:51: Starting merging result 1
2026-12-18T16:49:51.9513892Z 2026-12-18T11:49:51: Finished merging result 1
2026-12-18T16:49:52.0271705Z 2026-12-18T11:49:52: Initializing report builders for report types: HtmlInline_AzurePipelines
2026-12-18T16:49:52.0370767Z 2026-12-18T11:49:52: Analyzing 0 classes
2026-12-18T16:49:52.0371058Z 2026-12-18T11:49:52: Creating summary
2026-12-18T16:49:52.0442972Z 2026-12-18T11:49:52: Writing report file 'C:\AG\dev\d_9\_work\_temp\a9ad3e5e-d9d3-4727-9055-4042a7dd8129\index.html'
2026-12-18T16:49:52.1368017Z ##_vso[task.debug]Parser.GenerateHTMLReport: Creating summary file directory: C:\AG\dev\d_9\_work\_temp\a9ad3e5e-d9d3-4727-9055-4042a7dd8129\Summary_9d212193
2026-12-18T16:49:52.1414974Z ##_vso[task.debug]Parser.GenerateHTMLReport: Copying summary file C:\AG\dev\d_9\_work\50\a\coverage\coverage.cobertura.xml
2026-12-18T16:49:52.1434725Z ##_vso[task.debug]PERF : Parser.ReportGeneration : took 200,4424 ms.
2026-12-18T16:49:52.1474685Z ##_vso[task.debug]ReportGeneratorTool.GetFileCoverageInfos: Generating file coverage info from coverage files.
2026-12-18T16:49:52.1477396Z ##_vso[task.debug]ReportGeneratorTool.CreateHTMLReportFromParserResult: Creating HTML report.
2026-12-18T16:49:52.1478572Z ##_vso[task.debug]ReportGeneratorTool.ParseCoverageFiles: Parsing coverage files.
2026-12-18T16:49:52.1487112Z 2026-12-18T11:49:52: Loading report 'C:\AG\dev\d_9\_work\50\a\coverage\coverage.cobertura.xml' 1/1 in memory
2026-12-18T16:49:52.1493661Z 2026-12-18T11:49:52: Preprocessing report
2026-12-18T16:49:52.1497233Z 2026-12-18T11:49:52: Initiating parser for Cobertura
2026-12-18T16:49:52.1499850Z 2026-12-18T11:49:52: Finished parsing 'C:\AG\dev\d_9\_work\50\a\coverage\coverage.cobertura.xml' 1/1
2026-12-18T16:49:52.1501534Z 2026-12-18T11:49:52: Parsing of 1 files completed
2026-12-18T16:49:52.1502192Z 2026-12-18T11:49:52: Starting merging result 1
2026-12-18T16:49:52.1502828Z 2026-12-18T11:49:52: Finished merging result 1
2026-12-18T16:49:52.1532888Z 2026-12-18T11:49:52: Initializing report builders for report types: HtmlInline_AzurePipelines
2026-12-18T16:49:52.1559692Z 2026-12-18T11:49:52: Analyzing 0 classes
2026-12-18T16:49:52.1591940Z 2026-12-18T11:49:52: Creating summary
2026-12-18T16:49:52.1593056Z 2026-12-18T11:49:52: Writing report file 'C:\AG\dev\d_9\_work\_temp\a9ad3e5e-d9d3-4727-9055-4042a7dd8129\index.html'
2026-12-18T16:49:52.1633862Z ##_vso[task.debug]Parser.GenerateHTMLReport: Creating summary file directory: C:\AG\dev\d_9\_work\_temp\a9ad3e5e-d9d3-4727-9055-4042a7dd8129\Summary_9dfe7b4f
2026-12-18T16:49:52.1635009Z ##_vso[task.debug]Parser.GenerateHTMLReport: Copying summary file C:\AG\dev\d_9\_work\50\a\coverage\coverage.cobertura.xml
2026-12-18T16:49:52.1648180Z ##_vso[task.debug]PERF : Parser.ReportGeneration : took 16,6906 ms.
2026-12-18T16:49:52.1657504Z ##_vso[task.debug]ReportGeneratorTool.GetCoverageSummary: Generating coverage summary for the coverage files.
2026-12-18T16:49:52.1664917Z ##_vso[task.debug]Publishing code coverage summary supported
2026-12-18T16:49:52.1692013Z Publishing coverage summary data.
2026-12-18T16:49:52.1693150Z line- 0 of 0 covered.
2026-12-18T16:49:52.5282788Z ##_vso[task.debug]PERF : AzurePipelinesPublisher.UploadSummary : took 255,2328 ms.
2026-12-18T16:49:52.5288258Z ##_vso[task.debug]PERF : CoverageProcesser.PublishCoverageSummary : took 362,119 ms.
2026-12-18T16:49:52.5325899Z ##_vso[task.logissue type=warning]No coverage data generated to publish.
2026-12-18T16:49:52.5350945Z Publishing code coverage HTML report.
2026-12-18T16:49:52.5772349Z Uploading 4 files.
2026-12-18T16:49:52.5857674Z Processing batch 1: files 1-4 of 4
2026-12-18T16:49:53.3433233Z Artifact upload completed: 4 succeeded, 0 failed
2026-12-18T16:49:53.3435179Z File upload succeed.
2026-12-18T16:49:53.5495670Z Published 'C:\AG\dev\d_9\_work\_temp\a9ad3e5e-d9d3-4727-9055-4042a7dd8129' as artifact 'Code Coverage Report_161885'.
2026-12-18T16:49:53.5496765Z ##_vso[task.debug]PERF : CoverageProcesser.PublishHTMLReport : took 1017,3085 ms.
2026-12-18T16:49:53.5614879Z 
2026-12-18T16:49:53.5940384Z ##[section]Finishing: Publicar cobertura
