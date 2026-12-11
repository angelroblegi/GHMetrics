2026-12-04T19:50:57.9249863Z ##[section]Starting: Run Code Analysis
2026-12-04T19:50:57.9258439Z ==============================================================================
2026-12-04T19:50:57.9258560Z Task         : Run Code Analysis
2026-12-04T19:50:57.9258626Z Description  : Run scanner and upload the results to the SonarQube Server.
2026-12-04T19:50:57.9258713Z Version      : 7.4.2
2026-12-04T19:50:57.9258770Z Author       : sonarsource
2026-12-04T19:50:57.9258838Z Help         : This task is not needed for Maven and Gradle projects since the scanner should be run as part of the build.

[More Information](https://docs.sonarsource.com/sonarqube/latest/analyzing-source-code/scanners/sonarqube-extension-for-azure-devops/)
2026-12-04T19:50:57.9259060Z ==============================================================================
2026-12-04T19:51:00.2152234Z [command]C:\AG\dev\d_8\_work\_tasks\SonarQubePrepare_15b84ca1-b62f-4a2a-a403-89b77a063157\7.4.2\classic-sonar-scanner-ms***\SonarScanner.MSBuild.exe end
2026-12-04T19:51:00.4084331Z SonarScanner for MSBuild 10.3
2026-12-04T19:51:00.4090958Z Using the .NET Framework version of the Scanner for MSBuild
2026-12-04T19:51:00.4903114Z Post-processing started.
2026-12-04T19:51:10.7911667Z Calling the TFS Processor executable...
2026-12-04T19:51:11.3009441Z Fetching code coverage report information from TFS...
2026-12-04T19:51:11.3041074Z Attempting to locate a test results (.trx) file...
2026-12-04T19:51:11.9039452Z Looking for TRX files in: C:\AG\dev\d_8\_work\48\TestResults
2026-12-04T19:51:11.9048031Z No test results files found
2026-12-04T19:51:12.5769634Z Did not find any binary coverage files in the expected location.
2026-12-04T19:51:12.5783132Z Falling back on locating coverage files in the agent temp directory.
2026-12-04T19:51:12.5790870Z Searching for coverage files in C:\AG\dev\d_8\_work\_temp
2026-12-04T19:51:12.5802984Z No coverage files found in the agent temp directory.
2026-12-04T19:51:12.5807091Z Coverage report conversion completed successfully.
2026-12-04T19:51:12.5956275Z The TFS Processor has finished
2026-12-04T19:51:12.6172617Z Calling the SonarScanner CLI...
2026-12-04T19:51:14.0403319Z INFO: Scanner configuration file: C:\AG\dev\d_8\_work\_tasks\SonarQubePrepare_15b84ca1-b62f-4a2a-a403-89b77a063157\7.4.2\classic-sonar-scanner-ms***\sonar-scanner-5.0.2.4997\bin\..\conf\sonar-scanner.properties
2026-12-04T19:51:14.0486527Z INFO: Project root configuration file: C:\AG\dev\d_8\_work\48\.sonarqube\out\sonar-project.properties
2026-12-04T19:51:14.4037934Z INFO: SonarScanner 5.0.2.4997
2026-12-04T19:51:14.4056029Z INFO: Java 17.0.13 Eclipse Adoptium (64-bit)
2026-12-04T19:51:14.4057881Z INFO: Windows Server 2019 10.0 amd64
2026-12-04T19:51:14.4294512Z INFO: SONAR_SCANNER_OPTS=-D<sensitive data removed>
2026-12-04T19:51:15.6523144Z INFO: User cache: C:\Users\admin***tfs\.sonar\cache
2026-12-04T19:51:18.0507543Z INFO: Analyzing on SonarQube server 2025.1.0.102418
2026-12-04T19:51:18.0508739Z INFO: Default locale: "en_US", source code encoding: "windows-1252" (analysis is platform dependent)
2026-12-04T19:51:22.0947376Z INFO: Load global settings
2026-12-04T19:51:22.3122680Z INFO: Load global settings (done) | time=229ms
2026-12-04T19:51:22.3803052Z INFO: Server id: 51804F84-AXMw3LWJgR6t2bsB09JY
2026-12-04T19:51:22.4237142Z INFO: Loading required plugins
2026-12-04T19:51:22.4237639Z INFO: Load plugins index
2026-12-04T19:51:22.4578797Z INFO: Load plugins index (done) | time=31ms
2026-12-04T19:51:22.4579468Z INFO: Load/download plugins
2026-12-04T19:51:22.7333714Z INFO: Load/download plugins (done) | time=281ms
2026-12-04T19:51:23.0856801Z INFO: Loaded core extensions: developer-scanner
2026-12-04T19:51:24.4468219Z INFO: Process project properties
2026-12-04T19:51:24.8508099Z INFO: Process project properties (done) | time=407ms
2026-12-04T19:51:25.2842906Z INFO: Project key: Mafas24:Quality
2026-12-04T19:51:25.2843665Z INFO: Base dir: C:\AG\dev\d_8\_work\48\s
2026-12-04T19:51:25.2844014Z INFO: Working dir: C:\AG\dev\d_8\_work\48\.sonarqube\out\.sonar
2026-12-04T19:51:25.3160172Z INFO: Load project settings for component key: 'Mafas24:Quality'
2026-12-04T19:51:25.4630409Z INFO: Load project settings for component key: 'Mafas24:Quality' (done) | time=141ms
2026-12-04T19:51:25.5337115Z INFO: Load project branches
2026-12-04T19:51:25.5949534Z INFO: Load project branches (done) | time=62ms
2026-12-04T19:51:25.5982033Z INFO: Load branch configuration
2026-12-04T19:51:25.6156756Z INFO: Load branch configuration (done) | time=16ms
2026-12-04T19:51:26.2997090Z INFO: Load quality profiles
2026-12-04T19:51:26.4078153Z INFO: Load quality profiles (done) | time=109ms
2026-12-04T19:51:26.4190378Z INFO: Auto-configuring with CI 'Azure DevOps'
2026-12-04T19:51:26.5256542Z INFO: Load active rules
2026-12-04T19:51:27.1703465Z INFO: Load active rules (done) | time=641ms
2026-12-04T19:51:27.1867914Z INFO: Load analysis cache
2026-12-04T19:51:27.2107069Z INFO: Load analysis cache (404) | time=33ms
2026-12-04T19:51:31.4005419Z INFO: Preprocessing files...
2026-12-04T19:51:36.1353767Z INFO: 2 languages detected in 171 preprocessed files
2026-12-04T19:51:36.1378363Z INFO: 2803 files ignored because of inclusion/exclusion patterns
2026-12-04T19:51:36.1379425Z INFO: 0 files ignored because of scm ignore settings
2026-12-04T19:51:36.1443415Z INFO: Loading plugins for detected languages
2026-12-04T19:51:36.1444075Z INFO: Load/download plugins
2026-12-04T19:51:36.2043721Z INFO: Load/download plugins (done) | time=62ms
2026-12-04T19:51:36.6618732Z INFO: Executing phase 2 project ***ers
2026-12-04T19:51:37.1776944Z INFO: Executing phase 2 project ***ers (done) | time=516ms
2026-12-04T19:51:37.2027096Z INFO: Load project repositories
2026-12-04T19:51:38.6325920Z INFO: Load project repositories (done) | time=1438ms
2026-12-04T19:51:38.6683505Z INFO: Indexing files...
2026-12-04T19:51:38.6687141Z INFO: Project configuration:
2026-12-04T19:51:38.6698955Z INFO:   Included sources: libraries/mafas24/**
2026-12-04T19:51:38.6699378Z INFO:   Excluded sources: **/Migrations/**, **/Migracion/**, **/Migraciones/**, **/program.cs
2026-12-04T19:51:38.6709587Z INFO:   Excluded sources for coverage: js, *.js
2026-12-04T19:51:38.6785558Z INFO: Indexing files of module 'MafaS24'
2026-12-04T19:51:38.6786399Z INFO:   Base dir: C:\AG\dev\d_8\_work\48\s\libraries\mafas24\mafas24
2026-12-04T19:51:38.6931273Z INFO:   Source paths: AccionEmpleador.cs, AlertaPoblacionUGPP.cs, Interfaces/IEmple...
2026-12-04T19:51:38.6937575Z INFO:   Included sources: libraries/mafas24/**
2026-12-04T19:51:38.6938352Z INFO:   Excluded sources: **/Migrations/**, **/Migracion/**, **/Migraciones/**, **/program.cs
2026-12-04T19:51:38.6938814Z INFO:   Excluded sources for coverage: js, *.js
2026-12-04T19:51:38.9650834Z WARN: Invalid character encountered in file C:/AG/dev/d_8/_work/48/s/libraries/mafas24/mafas24/Empleados.cs at line 447 for encoding UTF-8. Please fix file content or configure the encoding to be used using property 'sonar.sourceEncoding'.
2026-12-04T19:51:39.1197179Z WARN: Encoding detected by Roslyn and encoding used by SonarQube do not match for file file:///C:/AG/dev/d_8/_work/48/s/libraries/mafas24/mafas24/Empleados.cs. SonarQube encoding is 'UTF-8', Roslyn encoding is 'windows-1252'. File will be skipped.
2026-12-04T19:51:39.5343540Z WARN: Invalid character encountered in file C:/AG/dev/d_8/_work/48/s/libraries/mafas24/mafas24/LiquidacionPensionadoDestalles.cs at line 321 for encoding UTF-8. Please fix file content or configure the encoding to be used using property 'sonar.sourceEncoding'.
2026-12-04T19:51:39.5598657Z WARN: Encoding detected by Roslyn and encoding used by SonarQube do not match for file file:///C:/AG/dev/d_8/_work/48/s/libraries/mafas24/mafas24/LiquidacionPensionadoDestalles.cs. SonarQube encoding is 'UTF-8', Roslyn encoding is 'windows-1252'. File will be skipped.
2026-12-04T19:51:39.7895708Z WARN: Invalid character encountered in file C:/AG/dev/d_8/_work/48/s/libraries/mafas24/mafas24/Utilidades.cs at line 143 for encoding UTF-8. Please fix file content or configure the encoding to be used using property 'sonar.sourceEncoding'.
2026-12-04T19:51:39.7991362Z WARN: Encoding detected by Roslyn and encoding used by SonarQube do not match for file file:///C:/AG/dev/d_8/_work/48/s/libraries/mafas24/mafas24/Utilidades.cs. SonarQube encoding is 'UTF-8', Roslyn encoding is 'windows-1252'. File will be skipped.
2026-12-04T19:51:39.8100612Z INFO: Indexing files of module 'Mafas24:Quality'
2026-12-04T19:51:39.8101168Z INFO:   Base dir: C:\AG\dev\d_8\_work\48\s
2026-12-04T19:51:39.8185433Z INFO:   Source paths: Applications/Fortify-EscaneoPreventivo-Applications.yml, libr...
2026-12-04T19:51:39.8186042Z INFO:   Included sources: libraries/mafas24/**
2026-12-04T19:51:39.8186389Z INFO:   Excluded sources: **/Migrations/**, **/Migracion/**, **/Migraciones/**, **/program.cs
2026-12-04T19:51:39.8186777Z INFO:   Excluded sources for coverage: js, *.js
2026-12-04T19:51:39.8216941Z INFO: 168 files indexed
2026-12-04T19:51:39.8235256Z INFO: Quality profile for cs: C# AEL - ALL RULES
2026-12-04T19:51:39.8238581Z INFO: Quality profile for xml: XML AEL - ALL RULES
2026-12-04T19:51:39.8239998Z INFO: ------------- Run sensors on module MafaS24
2026-12-04T19:51:40.0021128Z INFO: Load metrics repository
2026-12-04T19:51:40.0438626Z INFO: Load metrics repository (done) | time=47ms
2026-12-04T19:51:42.5601912Z INFO: Sensor C# Project Type Information [csharpenterprise]
2026-12-04T19:51:42.5648199Z INFO: Sensor C# Project Type Information [csharpenterprise] (done) | time=0ms
2026-12-04T19:51:42.5648684Z INFO: Sensor C# Analysis Log [csharpenterprise]
2026-12-04T19:51:42.5790739Z INFO: Roslyn version: 4.14.0.0
2026-12-04T19:51:42.5791496Z INFO: Language version: CSharp7_3
2026-12-04T19:51:42.5791748Z INFO: Concurrent execution: enabled
2026-12-04T19:51:42.5792002Z INFO: Sensor C# Analysis Log [csharpenterprise] (done) | time=16ms
2026-12-04T19:51:42.5793792Z INFO: Sensor C# Method Declarations [csharpenterprise]
2026-12-04T19:51:42.5814875Z INFO: Sensor C# Method Declarations [csharpenterprise] (done) | time=0ms
2026-12-04T19:51:42.5815859Z INFO: Sensor C# Telemetry [csharpenterprise]
2026-12-04T19:51:42.5915111Z INFO: Sensor C# Telemetry [csharpenterprise] (done) | time=16ms
2026-12-04T19:51:42.5916236Z INFO: Sensor C# Properties [csharpenterprise]
2026-12-04T19:51:42.5943434Z INFO: Sensor C# Properties [csharpenterprise] (done) | time=0ms
2026-12-04T19:51:42.5945099Z INFO: Sensor XML Sensor [xml]
2026-12-04T19:51:42.6037983Z INFO: 1 source file to be analyzed
2026-12-04T19:51:43.0435567Z INFO: 1/1 source file has been analyzed
2026-12-04T19:51:43.0436498Z INFO: Sensor XML Sensor [xml] (done) | time=453ms
2026-12-04T19:51:43.0436944Z INFO: Sensor JaCoCo XML Report Importer [jacoco]
2026-12-04T19:51:43.0452358Z INFO: 'sonar.coverage.jacoco.xmlReportPaths' is not defined. Using default locations: target/site/jacoco/jacoco.xml,target/site/jacoco-it/jacoco.xml,***/reports/jacoco/test/jacocoTestReport.xml
2026-12-04T19:51:43.0476792Z INFO: No report imported, no coverage information will be imported by JaCoCo XML Report Importer
2026-12-04T19:51:43.0477316Z INFO: Sensor JaCoCo XML Report Importer [jacoco] (done) | time=0ms
2026-12-04T19:51:43.0477555Z INFO: Sensor Java Config Sensor [iac]
2026-12-04T19:51:43.0967257Z INFO: 0 source files to be analyzed
2026-12-04T19:51:43.0968033Z INFO: 0/0 source files have been analyzed
2026-12-04T19:51:43.0975000Z INFO: Sensor Java Config Sensor [iac] (done) | time=47ms
2026-12-04T19:51:43.0976342Z INFO: Sensor IaC Docker Sensor [iac]
2026-12-04T19:51:43.2746623Z INFO: 0 source files to be analyzed
2026-12-04T19:51:43.2755198Z INFO: 0/0 source files have been analyzed
2026-12-04T19:51:43.2756081Z INFO: Sensor IaC Docker Sensor [iac] (done) | time=187ms
2026-12-04T19:51:43.2756323Z INFO: Sensor Serverless configuration file sensor [security]
2026-12-04T19:51:43.2761986Z INFO: 0 Serverless function entries were found in the project
2026-12-04T19:51:43.2879832Z INFO: 0 Serverless function handlers were kept as entrypoints
2026-12-04T19:51:43.2883027Z INFO: Sensor Serverless configuration file sensor [security] (done) | time=16ms
2026-12-04T19:51:43.2883428Z INFO: Sensor AWS SAM template file sensor [security]
2026-12-04T19:51:43.2901680Z INFO: Sensor AWS SAM template file sensor [security] (done) | time=0ms
2026-12-04T19:51:43.2903438Z INFO: Sensor AWS SAM Inline template file sensor [security]
2026-12-04T19:51:43.2954493Z INFO: Sensor AWS SAM Inline template file sensor [security] (done) | time=0ms
2026-12-04T19:51:43.3038471Z INFO: ------------- Run sensors on module Mafas24:Quality
2026-12-04T19:51:43.3749311Z INFO: Sensor C# Project Type Information [csharpenterprise]
2026-12-04T19:51:43.3750022Z INFO: Sensor C# Project Type Information [csharpenterprise] (done) | time=0ms
2026-12-04T19:51:43.3750285Z INFO: Sensor C# Analysis Log [csharpenterprise]
2026-12-04T19:51:43.3768634Z INFO: Sensor C# Analysis Log [csharpenterprise] (done) | time=0ms
2026-12-04T19:51:43.3769195Z INFO: Sensor C# Method Declarations [csharpenterprise]
2026-12-04T19:51:43.3769696Z INFO: Sensor C# Method Declarations [csharpenterprise] (done) | time=0ms
2026-12-04T19:51:43.3770309Z INFO: Sensor C# Properties [csharpenterprise]
2026-12-04T19:51:43.3773425Z INFO: Sensor C# Properties [csharpenterprise] (done) | time=0ms
2026-12-04T19:51:43.3774259Z INFO: Sensor XML Sensor [xml]
2026-12-04T19:51:43.3790088Z INFO: 1 source file to be analyzed
2026-12-04T19:51:43.4016397Z INFO: 1/1 source file has been analyzed
2026-12-04T19:51:43.4017313Z INFO: Sensor XML Sensor [xml] (done) | time=28ms
2026-12-04T19:51:43.4017617Z INFO: Sensor JaCoCo XML Report Importer [jacoco]
2026-12-04T19:51:43.4018204Z INFO: 'sonar.coverage.jacoco.xmlReportPaths' is not defined. Using default locations: target/site/jacoco/jacoco.xml,target/site/jacoco-it/jacoco.xml,***/reports/jacoco/test/jacocoTestReport.xml
2026-12-04T19:51:43.4027475Z INFO: No report imported, no coverage information will be imported by JaCoCo XML Report Importer
2026-12-04T19:51:43.4030771Z INFO: Sensor JaCoCo XML Report Importer [jacoco] (done) | time=0ms
2026-12-04T19:51:43.4031192Z INFO: Sensor Java Config Sensor [iac]
2026-12-04T19:51:43.4046166Z INFO: 0 source files to be analyzed
2026-12-04T19:51:43.4049419Z INFO: 0/0 source files have been analyzed
2026-12-04T19:51:43.4049879Z INFO: Sensor Java Config Sensor [iac] (done) | time=0ms
2026-12-04T19:51:43.4050180Z INFO: Sensor IaC Docker Sensor [iac]
2026-12-04T19:51:43.4244380Z INFO: 0 source files to be analyzed
2026-12-04T19:51:43.4245125Z INFO: 0/0 source files have been analyzed
2026-12-04T19:51:43.4245780Z INFO: Sensor IaC Docker Sensor [iac] (done) | time=16ms
2026-12-04T19:51:43.4246708Z INFO: Sensor Serverless configuration file sensor [security]
2026-12-04T19:51:43.4247112Z INFO: 0 Serverless function entries were found in the project
2026-12-04T19:51:43.4248014Z INFO: 0 Serverless function handlers were kept as entrypoints
2026-12-04T19:51:43.4249365Z INFO: Sensor Serverless configuration file sensor [security] (done) | time=0ms
2026-12-04T19:51:43.4250299Z INFO: Sensor AWS SAM template file sensor [security]
2026-12-04T19:51:43.4252227Z INFO: Sensor AWS SAM template file sensor [security] (done) | time=0ms
2026-12-04T19:51:43.4252926Z INFO: Sensor AWS SAM Inline template file sensor [security]
2026-12-04T19:51:43.4253474Z INFO: Sensor AWS SAM Inline template file sensor [security] (done) | time=0ms
2026-12-04T19:51:43.4253851Z INFO: Sensor DeveloperTextAndSecretsSensor [textdeveloper]
2026-12-04T19:51:43.4264980Z INFO: Available processors: 18
2026-12-04T19:51:43.4267857Z INFO: Using 18 threads for analysis.
2026-12-04T19:51:45.2303276Z INFO: The property "sonar.tests" is not set. To improve the analysis accuracy, we categorize a file as a test file if any of the following is true:
2026-12-04T19:51:45.2304483Z   * The filename starts with "test"
2026-12-04T19:51:45.2305569Z   * The filename contains "test." or "tests."
2026-12-04T19:51:45.2306782Z   * Any directory in the file path is named: "doc", "docs", "test" or "tests"
2026-12-04T19:51:45.2310916Z   * Any directory in the file path has a name ending in "test" or "tests"
2026-12-04T19:51:45.2311115Z 
2026-12-04T19:51:46.8245451Z INFO: Using git CLI to retrieve untracked files
2026-12-04T19:51:47.0339249Z WARN: Analyzing only language associated files, make sure to run the analysis inside a git repository to make use of inclusions specified via "sonar.text.inclusions"
2026-12-04T19:51:47.2726128Z INFO: 167 source files to be analyzed
2026-12-04T19:51:49.5714378Z INFO: 167/167 source files have been analyzed
2026-12-04T19:51:49.5787957Z INFO: Sensor DeveloperTextAndSecretsSensor [textdeveloper] (done) | time=6162ms
2026-12-04T19:51:49.5792546Z INFO: Sensor JavaSecuritySensor [security]
2026-12-04T19:51:49.7397365Z INFO: Enabled taint analysis rules: S2076, S2078, S2083, S2091, S2631, S3649, S5131, S5135, S5144, S5145, S5146, S5147, S5334, S5496, S5883, S6096, S6173, S6287, S6350, S6384, S6390, S6398, S6399, S6547, S6549, S7044
2026-12-04T19:51:49.7591372Z INFO: Load type hierarchy and UCFGs: Starting
2026-12-04T19:51:49.7592179Z INFO: Load type hierarchy: Starting
2026-12-04T19:51:49.7592772Z INFO: Reading type hierarchy from: C:\AG\dev\d_8\_work\48\.sonarqube\out\.sonar\ucfg2\java
2026-12-04T19:51:49.7593317Z INFO: Read 0 type definitions
2026-12-04T19:51:49.7887543Z INFO: Load type hierarchy: Time spent was 00:00:00.031
2026-12-04T19:51:49.7888641Z INFO: Load UCFGs: Starting
2026-12-04T19:51:49.7889079Z INFO: Load UCFGs: Time spent was 00:00:00.000
2026-12-04T19:51:49.7892116Z INFO: Load type hierarchy and UCFGs: Time spent was 00:00:00.031
2026-12-04T19:51:49.7895930Z INFO: No UCFGs have been included for analysis.
2026-12-04T19:51:49.9688984Z INFO: java security sensor: Time spent was 00:00:00.328
2026-12-04T19:51:49.9862070Z INFO: java security sensor: Begin: 2026-12-04T19:51:49.636900900Z, End: 2026-12-04T19:51:49.965041100Z, Duration: 00:00:00.328
2026-12-04T19:51:49.9862674Z   Load type hierarchy and UCFGs: Begin: 2026-12-04T19:51:49.746312800Z, End: 2026-12-04T19:51:49.777554800Z, Duration: 00:00:00.031
2026-12-04T19:51:49.9867323Z     Load type hierarchy: Begin: 2026-12-04T19:51:49.746312800Z, End: 2026-12-04T19:51:49.777554800Z, Duration: 00:00:00.031
2026-12-04T19:51:49.9870666Z     Load UCFGs: Begin: 2026-12-04T19:51:49.777554800Z, End: 2026-12-04T19:51:49.777554800Z, Duration: 00:00:00.000
2026-12-04T19:51:49.9877762Z INFO: java security sensor peak memory: 246 MB
2026-12-04T19:51:49.9888568Z INFO: Sensor JavaSecuritySensor [security] (done) | time=402ms
2026-12-04T19:51:49.9944919Z INFO: Sensor CSharpSecuritySensor [security]
2026-12-04T19:51:49.9949685Z INFO: Enabled taint analysis rules: S2076, S2078, S2083, S2091, S2631, S3649, S5131, S5135, S5144, S5145, S5146, S5147, S5334, S5883, S6096, S6173, S6287, S6350, S6399, S6547, S6549, S6639, S6641, S6680, S6776, S7044
2026-12-04T19:51:49.9950716Z INFO: Load type hierarchy and UCFGs: Starting
2026-12-04T19:51:49.9951290Z INFO: Load type hierarchy: Starting
2026-12-04T19:51:49.9951918Z INFO: Reading type hierarchy from: C:\AG\dev\d_8\_work\48\.sonarqube\out\ucfg2\cs
2026-12-04T19:51:50.8602072Z INFO: Read 210 type definitions
2026-12-04T19:51:50.8944246Z INFO: Load type hierarchy: Time spent was 00:00:00.906
2026-12-04T19:51:50.8949245Z INFO: Load UCFGs: Starting
2026-12-04T19:51:50.8950585Z INFO: Reading UCFGs from: C:\AG\dev\d_8\_work\48\.sonarqube\out\ucfg2\cs
2026-12-04T19:51:53.8460187Z INFO: Load UCFGs: Time spent was 00:00:02.957
2026-12-04T19:51:53.8461534Z INFO: Load type hierarchy and UCFGs: Time spent was 00:00:03.863
2026-12-04T19:51:53.8462129Z INFO: Analyzing 1913 UCFGs to detect vulnerabilities.
2026-12-04T19:51:53.8463369Z INFO: Check cache: Starting
2026-12-04T19:51:53.8463973Z INFO: Load cache: Starting
2026-12-04T19:51:53.8464905Z INFO: Load cache: Time spent was 00:00:00.000
2026-12-04T19:51:53.8566878Z INFO: Check cache: Time spent was 00:00:00.000
2026-12-04T19:51:53.8567399Z INFO: Create runtime call graph: Starting
2026-12-04T19:51:53.8753379Z INFO: Variable Type Analysis #1: Starting
2026-12-04T19:51:53.8891144Z INFO: Create runtime type propagation graph: Starting
2026-12-04T19:51:54.2721551Z INFO: Create runtime type propagation graph: Time spent was 00:00:00.369
2026-12-04T19:51:54.2736741Z INFO: Run SCC (Tarjan) on 31271 nodes: Starting
2026-12-04T19:51:54.3420521Z INFO: Run SCC (Tarjan) on 31271 nodes: Time spent was 00:00:00.062
2026-12-04T19:51:54.3421281Z INFO: Tarjan found 31265 strongly connected components
2026-12-04T19:51:54.3422251Z INFO: Propagate runtime types to strongly connected components: Starting
2026-12-04T19:51:54.4938496Z INFO: Propagate runtime types to strongly connected components: Time spent was 00:00:00.156
2026-12-04T19:51:54.4940717Z INFO: Variable Type Analysis #1: Time spent was 00:00:00.619
2026-12-04T19:51:54.4995954Z INFO: Variable Type Analysis #2: Starting
2026-12-04T19:51:54.4997087Z INFO: Create runtime type propagation graph: Starting
2026-12-04T19:51:54.7009791Z INFO: Create runtime type propagation graph: Time spent was 00:00:00.204
2026-12-04T19:51:54.7010319Z INFO: Run SCC (Tarjan) on 31271 nodes: Starting
2026-12-04T19:51:54.7430026Z INFO: Run SCC (Tarjan) on 31271 nodes: Time spent was 00:00:00.031
2026-12-04T19:51:54.7430445Z INFO: Tarjan found 31265 strongly connected components
2026-12-04T19:51:54.7430702Z INFO: Propagate runtime types to strongly connected components: Starting
2026-12-04T19:51:54.8255107Z INFO: Propagate runtime types to strongly connected components: Time spent was 00:00:00.093
2026-12-04T19:51:54.8260488Z INFO: Variable Type Analysis #2: Time spent was 00:00:00.329
2026-12-04T19:51:54.8405538Z INFO: Create runtime call graph: Time spent was 00:00:00.979
2026-12-04T19:51:54.8406013Z INFO: Load config: Starting
2026-12-04T19:51:55.8072666Z INFO: Load config: Time spent was 00:00:00.966
2026-12-04T19:51:55.8073775Z INFO: Compute entry points: Starting
2026-12-04T19:51:56.2950889Z INFO: Compute entry points: Time spent was 00:00:00.484
2026-12-04T19:51:56.2951567Z INFO: No entry points found.
2026-12-04T19:51:56.2966214Z INFO: csharp security sensor: Time spent was 00:00:06.310
2026-12-04T19:51:56.2981615Z INFO: csharp security sensor: Begin: 2026-12-04T19:51:49.976438400Z, End: 2026-12-04T19:51:56.286789600Z, Duration: 00:00:06.310
2026-12-04T19:51:56.2982145Z   Load type hierarchy and UCFGs: Begin: 2026-12-04T19:51:49.976438400Z, End: 2026-12-04T19:51:53.840253Z, Duration: 00:00:03.863
2026-12-04T19:51:56.2982514Z     Load type hierarchy: Begin: 2026-12-04T19:51:49.976438400Z, End: 2026-12-04T19:51:50.882747200Z, Duration: 00:00:00.906
2026-12-04T19:51:56.2982856Z     Load UCFGs: Begin: 2026-12-04T19:51:50.882747200Z, End: 2026-12-04T19:51:53.840253Z, Duration: 00:00:02.957
2026-12-04T19:51:56.2984807Z   Check cache: Begin: 2026-12-04T19:51:53.840253Z, End: 2026-12-04T19:51:53.840253Z, Duration: 00:00:00.000
2026-12-04T19:51:56.2985618Z     Load cache: Begin: 2026-12-04T19:51:53.840253Z, End: 2026-12-04T19:51:53.840253Z, Duration: 00:00:00.000
2026-12-04T19:51:56.2986313Z   Create runtime call graph: Begin: 2026-12-04T19:51:53.855873100Z, End: 2026-12-04T19:51:54.835770200Z, Duration: 00:00:00.979
2026-12-04T19:51:56.2986829Z     Variable Type Analysis #1: Begin: 2026-12-04T19:51:53.871507800Z, End: 2026-12-04T19:51:54.490975800Z, Duration: 00:00:00.619
2026-12-04T19:51:56.2987945Z       Create runtime type propagation graph: Begin: 2026-12-04T19:51:53.887132900Z, End: 2026-12-04T19:51:54.256598100Z, Duration: 00:00:00.369
2026-12-04T19:51:56.2989322Z       Run SCC (Tarjan) on 31271 nodes: Begin: 2026-12-04T19:51:54.272225400Z, End: 2026-12-04T19:51:54.334722500Z, Duration: 00:00:00.062
2026-12-04T19:51:56.2990827Z       Propagate runtime types to strongly connected components: Begin: 2026-12-04T19:51:54.334722500Z, End: 2026-12-04T19:51:54.490975800Z, Duration: 00:00:00.156
2026-12-04T19:51:56.2993034Z     Variable Type Analysis #2: Begin: 2026-12-04T19:51:54.490975800Z, End: 2026-12-04T19:51:54.820098300Z, Duration: 00:00:00.329
2026-12-04T19:51:56.3002009Z       Create runtime type propagation graph: Begin: 2026-12-04T19:51:54.490975800Z, End: 2026-12-04T19:51:54.695156400Z, Duration: 00:00:00.204
2026-12-04T19:51:56.3003161Z       Run SCC (Tarjan) on 31271 nodes: Begin: 2026-12-04T19:51:54.695156400Z, End: 2026-12-04T19:51:54.726338900Z, Duration: 00:00:00.031
2026-12-04T19:51:56.3003827Z       Propagate runtime types to strongly connected components: Begin: 2026-12-04T19:51:54.726338900Z, End: 2026-12-04T19:51:54.820098300Z, Duration: 00:00:00.093
2026-12-04T19:51:56.3004349Z   Load config: Begin: 2026-12-04T19:51:54.835770200Z, End: 2026-12-04T19:51:55.801843700Z, Duration: 00:00:00.966
2026-12-04T19:51:56.3004721Z   Compute entry points: Begin: 2026-12-04T19:51:55.801843700Z, End: 2026-12-04T19:51:56.286789600Z, Duration: 00:00:00.484
2026-12-04T19:51:56.3005013Z INFO: csharp security sensor peak memory: 318 MB
2026-12-04T19:51:56.3005264Z INFO: Sensor CSharpSecuritySensor [security] (done) | time=6310ms
2026-12-04T19:51:56.3005499Z INFO: Sensor PhpSecuritySensor [security]
2026-12-04T19:51:56.3053226Z INFO: Enabled taint analysis rules: S2076, S2078, S2083, S2091, S2631, S3649, S5131, S5135, S5144, S5145, S5146, S5334, S5335, S5883, S6173, S6287, S6350, S7044
2026-12-04T19:51:56.3053786Z INFO: Load type hierarchy and UCFGs: Starting
2026-12-04T19:51:56.3054284Z INFO: Load type hierarchy: Starting
2026-12-04T19:51:56.3056534Z INFO: Reading type hierarchy from: C:\AG\dev\d_8\_work\48\.sonarqube\out\.sonar\ucfg2\php
2026-12-04T19:51:56.3057103Z INFO: Read 0 type definitions
2026-12-04T19:51:56.3062181Z INFO: Load type hierarchy: Time spent was 00:00:00.000
2026-12-04T19:51:56.3062960Z INFO: Load UCFGs: Starting
2026-12-04T19:51:56.3063356Z INFO: Load UCFGs: Time spent was 00:00:00.000
2026-12-04T19:51:56.3063707Z INFO: Load type hierarchy and UCFGs: Time spent was 00:00:00.000
2026-12-04T19:51:56.3064108Z INFO: No UCFGs have been included for analysis.
2026-12-04T19:51:56.3065263Z INFO: php security sensor: Time spent was 00:00:00.015
2026-12-04T19:51:56.3069815Z INFO: php security sensor: Begin: 2026-12-04T19:51:56.286789600Z, End: 2026-12-04T19:51:56.302416900Z, Duration: 00:00:00.015
2026-12-04T19:51:56.3070586Z   Load type hierarchy and UCFGs: Begin: 2026-12-04T19:51:56.302416900Z, End: 2026-12-04T19:51:56.302416900Z, Duration: 00:00:00.000
2026-12-04T19:51:56.3071503Z     Load type hierarchy: Begin: 2026-12-04T19:51:56.302416900Z, End: 2026-12-04T19:51:56.302416900Z, Duration: 00:00:00.000
2026-12-04T19:51:56.3073931Z     Load UCFGs: Begin: 2026-12-04T19:51:56.302416900Z, End: 2026-12-04T19:51:56.302416900Z, Duration: 00:00:00.000
2026-12-04T19:51:56.3080585Z INFO: php security sensor peak memory: 318 MB
2026-12-04T19:51:56.3081984Z INFO: Sensor PhpSecuritySensor [security] (done) | time=16ms
2026-12-04T19:51:56.3082367Z INFO: Sensor PythonSecuritySensor [security]
2026-12-04T19:51:56.3082793Z INFO: Enabled taint analysis rules: S2076, S2078, S2083, S2091, S2631, S3649, S5131, S5135, S5144, S5145, S5146, S5147, S5334, S5496, S6287, S6350, S6639, S6680, S6776, S6839, S7044
2026-12-04T19:51:56.3083184Z INFO: Load type hierarchy and UCFGs: Starting
2026-12-04T19:51:56.3083488Z INFO: Load type hierarchy: Starting
2026-12-04T19:51:56.3083944Z INFO: Reading type hierarchy from: C:\AG\dev\d_8\_work\48\.sonarqube\out\.sonar\ucfg2\python
2026-12-04T19:51:56.3084272Z INFO: Read 0 type definitions
2026-12-04T19:51:56.3084681Z INFO: Load type hierarchy: Time spent was 00:00:00.000
2026-12-04T19:51:56.3085002Z INFO: Load UCFGs: Starting
2026-12-04T19:51:56.3085291Z INFO: Load UCFGs: Time spent was 00:00:00.000
2026-12-04T19:51:56.3086280Z INFO: Load type hierarchy and UCFGs: Time spent was 00:00:00.000
2026-12-04T19:51:56.3087077Z INFO: No UCFGs have been included for analysis.
2026-12-04T19:51:56.3087800Z INFO: python security sensor: Time spent was 00:00:00.000
2026-12-04T19:51:56.3090722Z INFO: python security sensor: Begin: 2026-12-04T19:51:56.302416900Z, End: 2026-12-04T19:51:56.302416900Z, Duration: 00:00:00.000
2026-12-04T19:51:56.3091682Z   Load type hierarchy and UCFGs: Begin: 2026-12-04T19:51:56.302416900Z, End: 2026-12-04T19:51:56.302416900Z, Duration: 00:00:00.000
2026-12-04T19:51:56.3092628Z     Load type hierarchy: Begin: 2026-12-04T19:51:56.302416900Z, End: 2026-12-04T19:51:56.302416900Z, Duration: 00:00:00.000
2026-12-04T19:51:56.3093179Z     Load UCFGs: Begin: 2026-12-04T19:51:56.302416900Z, End: 2026-12-04T19:51:56.302416900Z, Duration: 00:00:00.000
2026-12-04T19:51:56.3093615Z INFO: python security sensor peak memory: 318 MB
2026-12-04T19:51:56.3093978Z INFO: Sensor PythonSecuritySensor [security] (done) | time=0ms
2026-12-04T19:51:56.3094922Z INFO: Sensor JsSecuritySensor [security]
2026-12-04T19:51:56.3137540Z INFO: Enabled taint analysis rules: S2076, S2083, S2631, S3649, S5131, S5144, S5146, S5147, S5334, S5696, S5883, S6096, S6105, S6287, S6350
2026-12-04T19:51:56.3138078Z INFO: Load type hierarchy and UCFGs: Starting
2026-12-04T19:51:56.3139134Z INFO: Load type hierarchy: Starting
2026-12-04T19:51:56.3139825Z INFO: Reading type hierarchy from: C:\AG\dev\d_8\_work\48\.sonarqube\out\.sonar\ucfg2\js
2026-12-04T19:51:56.3140500Z INFO: Read 0 type definitions
2026-12-04T19:51:56.3142148Z INFO: Load type hierarchy: Time spent was 00:00:00.000
2026-12-04T19:51:56.3142677Z INFO: Load UCFGs: Starting
2026-12-04T19:51:56.3142996Z INFO: Load UCFGs: Time spent was 00:00:00.000
2026-12-04T19:51:56.3144345Z INFO: Load type hierarchy and UCFGs: Time spent was 00:00:00.000
2026-12-04T19:51:56.3146209Z INFO: No UCFGs have been included for analysis.
2026-12-04T19:51:56.3150438Z INFO: js security sensor: Time spent was 00:00:00.000
2026-12-04T19:51:56.3150861Z INFO: js security sensor: Begin: 2026-12-04T19:51:56.302416900Z, End: 2026-12-04T19:51:56.302416900Z, Duration: 00:00:00.000
2026-12-04T19:51:56.3151350Z   Load type hierarchy and UCFGs: Begin: 2026-12-04T19:51:56.302416900Z, End: 2026-12-04T19:51:56.302416900Z, Duration: 00:00:00.000
2026-12-04T19:51:56.3154835Z     Load type hierarchy: Begin: 2026-12-04T19:51:56.302416900Z, End: 2026-12-04T19:51:56.302416900Z, Duration: 00:00:00.000
2026-12-04T19:51:56.3155231Z     Load UCFGs: Begin: 2026-12-04T19:51:56.302416900Z, End: 2026-12-04T19:51:56.302416900Z, Duration: 00:00:00.000
2026-12-04T19:51:56.3155557Z INFO: js security sensor peak memory: 318 MB
2026-12-04T19:51:56.3155792Z INFO: Sensor JsSecuritySensor [security] (done) | time=0ms
2026-12-04T19:51:56.3156032Z INFO: ------------- Run sensors on project
2026-12-04T19:52:00.3998567Z INFO: Sensor C# Telemetry processor [csharpenterprise]
2026-12-04T19:52:00.4571782Z INFO: Sensor C# Telemetry processor [csharpenterprise] (done) | time=62ms
2026-12-04T19:52:00.4574902Z INFO: Sensor C# [csharpenterprise]
2026-12-04T19:52:00.6151903Z INFO: Importing results from 8 proto files in 'C:\AG\dev\d_8\_work\48\.sonarqube\out\0\output-cs'
2026-12-04T19:52:00.7483186Z WARN: File 'C:\AG\dev\d_8\_work\48\s\libraries\mafas24\mafas24\obj\Release\.NETFramework,Version=v4.5.AssemblyAttributes.cs' referenced by the protobuf 'MetricsInfo' does not exist in the analysis context
2026-12-04T19:52:00.7694322Z WARN: File 'C:\AG\dev\d_8\_work\48\s\libraries\mafas24\mafas24\Utilidades.cs' referenced by the protobuf 'MetricsInfo' does not exist in the analysis context
2026-12-04T19:52:01.2103226Z WARN: File 'C:\AG\dev\d_8\_work\48\s\libraries\mafas24\mafas24\LiquidacionPensionadoDestalles.cs' referenced by the protobuf 'MetricsInfo' does not exist in the analysis context
2026-12-04T19:52:01.3821979Z WARN: File 'C:\AG\dev\d_8\_work\48\s\libraries\mafas24\mafas24\Empleados.cs' referenced by the protobuf 'MetricsInfo' does not exist in the analysis context
2026-12-04T19:52:04.5221989Z WARN: File 'C:\AG\dev\d_8\_work\48\s\libraries\mafas24\mafas24\obj\Release\.NETFramework,Version=v4.5.AssemblyAttributes.cs' referenced by the protobuf 'TokenTypeInfo' does not exist in the analysis context
2026-12-04T19:52:04.5348083Z WARN: File 'C:\AG\dev\d_8\_work\48\s\libraries\mafas24\mafas24\Utilidades.cs' referenced by the protobuf 'TokenTypeInfo' does not exist in the analysis context
2026-12-04T19:52:04.5996043Z WARN: File 'C:\AG\dev\d_8\_work\48\s\libraries\mafas24\mafas24\LiquidacionPensionadoDestalles.cs' referenced by the protobuf 'TokenTypeInfo' does not exist in the analysis context
2026-12-04T19:52:04.6262070Z WARN: File 'C:\AG\dev\d_8\_work\48\s\libraries\mafas24\mafas24\Empleados.cs' referenced by the protobuf 'TokenTypeInfo' does not exist in the analysis context
2026-12-04T19:52:04.8072825Z WARN: File 'C:\AG\dev\d_8\_work\48\s\libraries\mafas24\mafas24\obj\Release\.NETFramework,Version=v4.5.AssemblyAttributes.cs' referenced by the protobuf 'SymbolReferenceInfo' does not exist in the analysis context
2026-12-04T19:52:04.8114107Z WARN: File 'C:\AG\dev\d_8\_work\48\s\libraries\mafas24\mafas24\Utilidades.cs' referenced by the protobuf 'SymbolReferenceInfo' does not exist in the analysis context
2026-12-04T19:52:04.8313914Z WARN: File 'C:\AG\dev\d_8\_work\48\s\libraries\mafas24\mafas24\LiquidacionPensionadoDestalles.cs' referenced by the protobuf 'SymbolReferenceInfo' does not exist in the analysis context
2026-12-04T19:52:04.8831163Z WARN: File 'C:\AG\dev\d_8\_work\48\s\libraries\mafas24\mafas24\obj\Release\.NETFramework,Version=v4.5.AssemblyAttributes.cs' referenced by the protobuf 'CopyPasteTokenInfo' does not exist in the analysis context
2026-12-04T19:52:05.0237581Z WARN: File 'C:\AG\dev\d_8\_work\48\s\libraries\mafas24\mafas24\Utilidades.cs' referenced by the protobuf 'CopyPasteTokenInfo' does not exist in the analysis context
2026-12-04T19:52:05.7044046Z WARN: File 'C:\AG\dev\d_8\_work\48\s\libraries\mafas24\mafas24\LiquidacionPensionadoDestalles.cs' referenced by the protobuf 'CopyPasteTokenInfo' does not exist in the analysis context
2026-12-04T19:52:05.9996058Z WARN: File 'C:\AG\dev\d_8\_work\48\s\libraries\mafas24\mafas24\Empleados.cs' referenced by the protobuf 'CopyPasteTokenInfo' does not exist in the analysis context
2026-12-04T19:52:06.7737642Z INFO: Importing 1 Roslyn report
2026-12-04T19:52:09.1994856Z INFO: Found 1 MSBuild C# project: 1 MAIN project.
2026-12-04T19:52:09.1995777Z INFO: Sensor C# [csharpenterprise] (done) | time=8740ms
2026-12-04T19:52:09.1996112Z INFO: Sensor Analysis Warnings import [csharpenterprise]
2026-12-04T19:52:09.2153280Z INFO: Sensor Analysis Warnings import [csharpenterprise] (done) | time=16ms
2026-12-04T19:52:09.2154027Z INFO: Sensor C# File Caching Sensor [csharpenterprise]
2026-12-04T19:52:09.3711964Z INFO: Sensor C# File Caching Sensor [csharpenterprise] (done) | time=125ms
2026-12-04T19:52:09.3715948Z INFO: Sensor Zero Coverage Sensor
2026-12-04T19:52:09.9753696Z INFO: Sensor Zero Coverage Sensor (done) | time=502ms
2026-12-04T19:52:10.4019811Z INFO: SCM Publisher SCM provider for this project is: git
2026-12-04T19:52:10.5429983Z INFO: SCM Publisher 4 source files to be analyzed
2026-12-04T19:52:13.8756237Z INFO: SCM Publisher 3/4 source files have been analyzed (done) | time=3693ms
2026-12-04T19:52:13.8764172Z WARN: Missing blame information for the following files:
2026-12-04T19:52:13.8795273Z WARN:   * libraries/mafas24/mafas24/packages.config
2026-12-04T19:52:13.8796259Z WARN: This may lead to missing/broken features in SonarQube
2026-12-04T19:52:13.9859369Z INFO: CPD Executor 4 files had no CPD blocks
2026-12-04T19:52:13.9860683Z INFO: CPD Executor Calculating CPD for 161 files
2026-12-04T19:52:14.7730442Z INFO: CPD Executor CPD calculation finished (done) | time=777ms
2026-12-04T19:52:14.7936740Z INFO: SCM revision ID 'ba40a65a500887937e79466ab9f192bd7e90a9f8'
2026-12-04T19:52:15.3795852Z INFO: Load New Code definition
2026-12-04T19:52:15.3963780Z INFO: Load New Code definition (done) | time=20ms
2026-12-04T19:52:15.5984934Z INFO: Analysis report generated in 621ms, dir size=9.3 MB
2026-12-04T19:52:16.9676336Z INFO: Analysis report compressed in 1358ms, zip size=2.7 MB
2026-12-04T19:52:17.1708717Z INFO: Analysis report uploaded in 203ms
2026-12-04T19:52:17.1796669Z INFO: ANALYSIS SUCCESSFUL, you can find the results at: http://hiroshima04s:9000/dashboard?id=Mafas24%3AQuality
2026-12-04T19:52:17.1797935Z INFO: Note that you will be able to access the updated dashboard once the server has processed the submitted analysis report
2026-12-04T19:52:17.1798287Z INFO: More about the report processing at http://hiroshima04s:9000/api/ce/task?id=d27768a9-bb08-4209-b052-a6a4cca65c48
2026-12-04T19:52:17.4479268Z INFO: Analysis total time: 54.365 s
2026-12-04T19:52:17.4503844Z INFO: ------------------------------------------------------------------------
2026-12-04T19:52:17.4504225Z INFO: EXECUTION SUCCESS
2026-12-04T19:52:17.4504808Z INFO: ------------------------------------------------------------------------
2026-12-04T19:52:17.4505068Z INFO: Total time: 1:03.475s
2026-12-04T19:52:17.4953586Z INFO: Final Memory: 30M/188M
2026-12-04T19:52:17.4954927Z INFO: ------------------------------------------------------------------------
2026-12-04T19:52:17.6893870Z The SonarScanner CLI has finished
2026-12-04T19:52:17.6897678Z 14:52:17.674  Post-processing succeeded.
2026-12-04T19:52:17.6949291Z 
2026-12-04T19:52:17.7211002Z ##[section]Finishing: Run Code Analysis
