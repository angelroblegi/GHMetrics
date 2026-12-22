using mafa.BLL;
using MafaS12.STL;
using MafaS46;
using Mareigua.Fanaia.Utilidades.Comunicaciones;
using Newtonsoft.Json;
using Newtonsoft.Json.Linq;
using System;
using System.Collections;
using System.Collections.Generic;
using System.Configuration;
using System.Data;
using System.Data.SqlClient;
using System.Diagnostics;
using System.IO;
using System.Linq;
using System.Net;
using System.Net.Http;
using System.Runtime.Remoting.Messaging;
using System.ServiceModel;
using System.ServiceModel.Activation;
using System.ServiceModel.Channels;
using System.Text;
using System.Threading.Tasks;
using System.Web;
using System.Xml;
using Constantes = MafaS46.Constantes;

2026-12-22T13:35:07.6769528Z ##[section]Starting: Update nuget prerelease
2026-12-22T13:35:07.6795973Z ==============================================================================
2026-12-22T13:35:07.6796167Z Task         : Command Line
2026-12-22T13:35:07.6796260Z Description  : Run a command line with arguments
2026-12-22T13:35:07.6796388Z Version      : 1.1.3
2026-12-22T13:35:07.6796474Z Author       : Microsoft Corporation
2026-12-22T13:35:07.6796583Z Help         : [More Information](https://go.microsoft.com/fwlink/?LinkID=613735)
2026-12-22T13:35:07.6796708Z ==============================================================================
2026-12-22T13:35:07.7315043Z ##[command]/c ""C:\Program Files (x86)\NuGet\Nuget.exe" update -DependencyVersion Ignore mafawcf01.sln -NonInteractive -ConfigFile C:\AG\dev\d_9\_work\96\s\Nuget\nuget.config -source http://hiroshima01s:8080/tfs/FanaiaCollection/_packaging/RELEASE-MAIN_PROD/nuget/v3/index.json;;http://hiroshima01s:8080/tfs/FanaiaCollection/_packaging/MAIN/nuget/v3/index.json -prerelease"
2026-12-22T13:35:08.8814469Z MSBuild auto-detection: using ms*** version '16.11.6.22506' from 'C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\MSBuild\Current\Bin'.
2026-12-22T13:35:08.8991523Z Scanning for projects...
2026-12-22T13:35:10.5568135Z WARNING: Unable to locate project file for 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\.nuget\packages.config'.
2026-12-22T13:35:10.5568754Z Found 1 project with a packages.config file. (MafaWCF01)
2026-12-22T13:35:10.7995764Z Feeds used:
2026-12-22T13:35:10.7996932Z   http://hiroshima01s:8080/tfs/FanaiaCollection/_packaging/RELEASE-MAIN_PROD/nuget/v3/index.json
2026-12-22T13:35:10.7997932Z   http://hiroshima01s:8080/tfs/FanaiaCollection/_packaging/MAIN/nuget/v3/index.json
2026-12-22T13:35:10.7998303Z 
2026-12-22T13:35:10.8605287Z 
2026-12-22T13:35:10.8607114Z 
2026-12-22T13:35:10.8608451Z Attempting to gather dependency information for multiple packages with respect to project 'C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\MafaWCF01.csproj', targeting '.NETFramework,Version=v4.8'
2026-12-22T13:35:10.8624495Z You are running the 'update' operation with an 'HTTP' source: http://hiroshima01s:8080/tfs/FanaiaCollection/_packaging/RELEASE-MAIN_PROD/nuget/v3/index.json. NuGet requires HTTPS sources. To use an HTTP source, you must explicitly set 'allowInsecureConnections' to true in your NuGet.Config file. Refer to https://aka.ms/nuget-https-everywhere for more information.
2026-12-22T13:35:10.8626632Z You are running the 'update' operation with an 'HTTP' source: http://hiroshima01s:8080/tfs/FanaiaCollection/_packaging/MAIN/nuget/v3/index.json. NuGet requires HTTPS sources. To use an HTTP source, you must explicitly set 'allowInsecureConnections' to true in your NuGet.Config file. Refer to https://aka.ms/nuget-https-everywhere for more information.
2026-12-22T13:35:12.6277538Z WARNING: Unable to load the service index for source http://hiroshima01s:8080/tfs/FanaiaCollection/_packaging/RELEASE-MAIN_PROD/nuget/v3/index.json.
2026-12-22T13:35:12.6280606Z   An error occurred while sending the request.
2026-12-22T13:35:12.6280991Z   The remote name could not be resolved: 'hiroshima01s'
2026-12-22T13:35:12.6725433Z ##[section]Finishing: Update nuget prerelease

C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\Utilidades.cs(21,7): warning CS0105: The using directive for 'System.Net.Mail' appeared previously in this namespace [C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\MafaWCF01.csproj]
##[error]Applications\WCF\MafaWCF01\ServicioAddin.svc.cs(243,40): Error CS1061: 'Addin' does not contain a definition for 'ConstruirJsonDesdeDataset' and no accessible extension method 'ConstruirJsonDesdeDataset' accepting a first argument of type 'Addin' could be found (are you missing a using directive or an assembly reference?)
C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\ServicioAddin.svc.cs(243,40): error CS1061: 'Addin' does not contain a definition for 'ConstruirJsonDesdeDataset' and no accessible extension method 'ConstruirJsonDesdeDataset' accepting a first argument of type 'Addin' could be found (are you missing a using directive or an assembly reference?) [C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\MafaWCF01.csproj]
##[error]Applications\WCF\MafaWCF01\ServicioAddin.svc.cs(319,40): Error CS1061: 'Addin' does not contain a definition for 'ConstruirJsonDesdeDataset' and no accessible extension method 'ConstruirJsonDesdeDataset' accepting a first argument of type 'Addin' could be found (are you missing a using directive or an assembly reference?)
C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\ServicioAddin.svc.cs(319,40): error CS1061: 'Addin' does not contain a definition for 'ConstruirJsonDesdeDataset' and no accessible extension method 'ConstruirJsonDesdeDataset' accepting a first argument of type 'Addin' could be found (are you missing a using directive or an assembly reference?) [C:\AG\dev\d_9\_work\96\s\Applications\WCF\MafaWCF01\MafaWCF01.csproj]
