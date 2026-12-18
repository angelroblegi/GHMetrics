2026-12-18T16:33:37.0477123Z ##[section]Starting: Publicar cobertura
2026-12-18T16:33:37.0486212Z ==============================================================================
2026-12-18T16:33:37.0486346Z Task         : Publish code coverage results v2
2026-12-18T16:33:37.0486416Z Description  : Publish any of the code coverage results from a build
2026-12-18T16:33:37.0486506Z Version      : 2.283.0
2026-12-18T16:33:37.0486570Z Author       : Microsoft Corporation
2026-12-18T16:33:37.0486643Z Help         : https://docs.microsoft.com/azure/devops/pipelines/tasks/test/publish-code-coverage-results
2026-12-18T16:33:37.0486878Z ==============================================================================
2026-12-18T16:33:37.5708347Z Found 1 result(s) matching pattern: C:\AG\dev\d_7\_work\32\a/coverage/coverage.cobertura.xml
2026-12-18T16:33:37.5716791Z C:\AG\dev\d_7\_work\32\a\coverage\coverage.cobertura.xml
2026-12-18T16:33:37.5935171Z [command]C:\AG\dev\d_7\_work\_tasks\PublishCodeCoverageResults_2a7ebc54-c13e-490e-81a5-d7561ab7cd97\2.283.0\node_modules\coveragepublisher\CoveragePublisher\CoveragePublisher.Console.exe C:\AG\dev\d_7\_work\32\a\coverage\coverage.cobertura.xml --reportDirectory C:\AG\dev\d_7\_work\_temp\d9696919-7ce9-46d4-9bf7-457d52290584 --trustedSourceDirectory C:\AG\dev\d_7\_work\32\s;C:\AG\dev\d_7\_work\32\s --enableTrustedSourcePathFiltering
2026-12-18T16:33:41.4797300Z ##_vso[task.debug]PERF : Parser.Parsing : took 0,2736 ms.
2026-12-18T16:33:41.4798115Z ##_vso[task.debug]Publishing file json coverage supported.
2026-12-18T16:33:41.4809429Z ##_vso[task.debug]Publishing native coverage files is supported.
2026-12-18T16:33:41.4809752Z Publishing file coverage data.
2026-12-18T16:33:41.4809955Z ##_vso[task.debug]PERF : AzurePipelinesPublisher.UploadNativeCoverageFiles : took 0,0553 ms.
2026-12-18T16:33:41.5252739Z ##_vso[task.debug]ReportGeneratorTool.ParseCoverageFiles: Parsing coverage files.
2026-12-18T16:33:41.5738107Z 2026-12-18T11:33:41: Loading report 'C:\AG\dev\d_7\_work\32\a\coverage\coverage.cobertura.xml' 1/1 in memory
2026-12-18T16:33:41.6005637Z 2026-12-18T11:33:41: Preprocessing report
2026-12-18T16:33:41.6026596Z 2026-12-18T11:33:41: Initiating parser for Cobertura
2026-12-18T16:33:41.6052437Z 2026-12-18T11:33:41: Finished parsing 'C:\AG\dev\d_7\_work\32\a\coverage\coverage.cobertura.xml' 1/1
2026-12-18T16:33:41.6052901Z 2026-12-18T11:33:41: Parsing of 1 files completed
2026-12-18T16:33:41.6053097Z 2026-12-18T11:33:41: Starting merging result 1
2026-12-18T16:33:41.6062476Z 2026-12-18T11:33:41: Finished merging result 1
2026-12-18T16:33:41.6091964Z ##_vso[task.debug]ReportGeneratorTool.CreateHTMLReportFromParserResult: Creating HTML report.
2026-12-18T16:33:41.6114020Z ##_vso[task.debug]ReportGeneratorTool.ParseCoverageFiles: Parsing coverage files.
2026-12-18T16:33:41.6119733Z 2026-12-18T11:33:41: Loading report 'C:\AG\dev\d_7\_work\32\a\coverage\coverage.cobertura.xml' 1/1 in memory
2026-12-18T16:33:41.6139195Z 2026-12-18T11:33:41: Preprocessing report
2026-12-18T16:33:41.6139413Z 2026-12-18T11:33:41: Initiating parser for Cobertura
2026-12-18T16:33:41.6145386Z 2026-12-18T11:33:41: Finished parsing 'C:\AG\dev\d_7\_work\32\a\coverage\coverage.cobertura.xml' 1/1
2026-12-18T16:33:41.6145801Z 2026-12-18T11:33:41: Starting merging result 1
2026-12-18T16:33:41.6146067Z 2026-12-18T11:33:41: Finished merging result 1
2026-12-18T16:33:41.6146335Z 2026-12-18T11:33:41: Parsing of 1 files completed
2026-12-18T16:33:41.6771603Z 2026-12-18T11:33:41: Initializing report builders for report types: HtmlInline_AzurePipelines
2026-12-18T16:33:41.7031288Z 2026-12-18T11:33:41: Analyzing 0 classes
2026-12-18T16:33:41.7031689Z 2026-12-18T11:33:41: Creating summary
2026-12-18T16:33:41.7179181Z 2026-12-18T11:33:41: Writing report file 'C:\AG\dev\d_7\_work\_temp\d9696919-7ce9-46d4-9bf7-457d52290584\index.html'
2026-12-18T16:33:41.8296299Z ##_vso[task.debug]Parser.GenerateHTMLReport: Creating summary file directory: C:\AG\dev\d_7\_work\_temp\d9696919-7ce9-46d4-9bf7-457d52290584\Summary_d86fe66b
2026-12-18T16:33:41.8303468Z ##_vso[task.debug]Parser.GenerateHTMLReport: Copying summary file C:\AG\dev\d_7\_work\32\a\coverage\coverage.cobertura.xml
2026-12-18T16:33:41.8334251Z ##_vso[task.debug]PERF : Parser.ReportGeneration : took 225,9217 ms.
2026-12-18T16:33:41.8348244Z ##_vso[task.debug]ReportGeneratorTool.GetFileCoverageInfos: Generating file coverage info from coverage files.
2026-12-18T16:33:41.8364472Z ##_vso[task.debug]ReportGeneratorTool.CreateHTMLReportFromParserResult: Creating HTML report.
2026-12-18T16:33:41.8366547Z ##_vso[task.debug]ReportGeneratorTool.ParseCoverageFiles: Parsing coverage files.
2026-12-18T16:33:41.8370551Z 2026-12-18T11:33:41: Loading report 'C:\AG\dev\d_7\_work\32\a\coverage\coverage.cobertura.xml' 1/1 in memory
2026-12-18T16:33:41.8378858Z 2026-12-18T11:33:41: Preprocessing report
2026-12-18T16:33:41.8379144Z 2026-12-18T11:33:41: Initiating parser for Cobertura
2026-12-18T16:33:41.8379473Z 2026-12-18T11:33:41: Finished parsing 'C:\AG\dev\d_7\_work\32\a\coverage\coverage.cobertura.xml' 1/1
2026-12-18T16:33:41.8379794Z 2026-12-18T11:33:41: Parsing of 1 files completed
2026-12-18T16:33:41.8380052Z 2026-12-18T11:33:41: Starting merging result 1
2026-12-18T16:33:41.8380316Z 2026-12-18T11:33:41: Finished merging result 1
2026-12-18T16:33:41.8396461Z 2026-12-18T11:33:41: Initializing report builders for report types: HtmlInline_AzurePipelines
2026-12-18T16:33:41.8435494Z 2026-12-18T11:33:41: Analyzing 0 classes
2026-12-18T16:33:41.8435758Z 2026-12-18T11:33:41: Creating summary
2026-12-18T16:33:41.8435963Z 2026-12-18T11:33:41: Writing report file 'C:\AG\dev\d_7\_work\_temp\d9696919-7ce9-46d4-9bf7-457d52290584\index.html'
2026-12-18T16:33:41.8453790Z ##_vso[task.debug]Parser.GenerateHTMLReport: Creating summary file directory: C:\AG\dev\d_7\_work\_temp\d9696919-7ce9-46d4-9bf7-457d52290584\Summary_f980d43b
2026-12-18T16:33:41.8454235Z ##_vso[task.debug]Parser.GenerateHTMLReport: Copying summary file C:\AG\dev\d_7\_work\32\a\coverage\coverage.cobertura.xml
2026-12-18T16:33:41.8469967Z ##_vso[task.debug]PERF : Parser.ReportGeneration : took 11,7193 ms.
2026-12-18T16:33:41.8473794Z ##_vso[task.debug]ReportGeneratorTool.GetCoverageSummary: Generating coverage summary for the coverage files.
2026-12-18T16:33:41.8478832Z ##_vso[task.debug]Publishing code coverage summary supported
2026-12-18T16:33:41.8499018Z Publishing coverage summary data.
2026-12-18T16:33:41.8499326Z line- 0 of 0 covered.
2026-12-18T16:33:42.1760817Z ##_vso[task.debug]PERF : AzurePipelinesPublisher.UploadSummary : took 215,3709 ms.
2026-12-18T16:33:42.1761268Z ##_vso[task.debug]PERF : CoverageProcesser.PublishCoverageSummary : took 325,7942 ms.
2026-12-18T16:33:42.1761921Z ##_vso[task.logissue type=warning]No coverage data generated to publish.
2026-12-18T16:33:42.1770179Z Publishing code coverage HTML report.
2026-12-18T16:33:42.2153273Z Uploading 4 files.
2026-12-18T16:33:42.2159624Z Processing batch 1: files 1-4 of 4
2026-12-18T16:33:42.9100497Z Artifact upload completed: 4 succeeded, 0 failed
2026-12-18T16:33:42.9110422Z File upload succeed.
2026-12-18T16:33:43.1007156Z Published 'C:\AG\dev\d_7\_work\_temp\d9696919-7ce9-46d4-9bf7-457d52290584' as artifact 'Code Coverage Report_161881'.
2026-12-18T16:33:43.1022203Z ##_vso[task.debug]PERF : CoverageProcesser.PublishHTMLReport : took 925,9681 ms.
2026-12-18T16:33:43.1189666Z 
2026-12-18T16:33:43.2525654Z ##[section]Finishing: Publicar cobertura
