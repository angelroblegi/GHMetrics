<Project Sdk="Microsoft.NET.Sdk">

  <PropertyGroup>
    <TargetFramework>net10.0</TargetFramework>
    <ImplicitUsings>enable</ImplicitUsings>
    <Nullable>enable</Nullable>

    <IsPackable>false</IsPackable>
    <IsTestProject>true</IsTestProject>
    <PreserveCompilationContext>true</PreserveCompilationContext>
  </PropertyGroup>

  <ItemGroup>
    <PackageReference Include="coverlet.collector" Version="10.0.1" />
    <PackageReference Include="AEL.Auditoria.Extensions" Version="150549.0.0-PBI336365" />
    <PackageReference Include="AEL.Auditoria.Libreria" Version="150549.0.0-PBI336365" />
    <PackageReference Include="FluentAssertions" Version="8.9.0" />
    <PackageReference Include="Microsoft.Extensions.Logging" Version="10.0.9" />
    <PackageReference Include="Microsoft.Extensions.Logging.Abstractions" Version="10.0.9" />
    <PackageReference Include="Microsoft.NET.Test.Sdk" Version="18.4.0" />
    <PackageReference Include="Moq" Version="4.20.72" />
    <PackageReference Include="xunit" Version="2.5.3" />
    <PackageReference Include="xunit.runner.visualstudio" Version="2.5.3" />
  </ItemGroup>

  <ItemGroup>
    <ProjectReference Include="..\AEL.Auditoria.ExportacionEventos.DurableFunction\AEL.Auditoria.ExportacionEventos.DurableFunction.csproj" AdditionalProperties="_FunctionsBuildEnabled=false" />
    <Compile Include="../../Diagnosticos/Pruebas/DiagnosticosArranqueCoberturaTests.cs" Link="Architecture/DiagnosticosArranqueCoberturaTests.cs" />
  </ItemGroup>

  <ItemGroup>
    <Using Include="Xunit" />
  </ItemGroup>

</Project>
CSPROJ PROYECTO

<Project Sdk="Microsoft.NET.Sdk">

	<PropertyGroup>
		<TargetFramework>net10.0</TargetFramework>
		<AzureFunctionsVersion>v4</AzureFunctionsVersion>
		<OutputType>Exe</OutputType>
		<ImplicitUsings>enable</ImplicitUsings>
		<Nullable>enable</Nullable>
	</PropertyGroup>

	<ItemGroup>
		<FrameworkReference Include="Microsoft.AspNetCore.App" />
		<PackageReference Include="Microsoft.ApplicationInsights" Version="3.1.2" />
		<PackageReference Include="AEL.Auditoria.Extensions" Version="150549.0.0-PBI336365" />
		<PackageReference Include="AEL.Auditoria.Libreria" Version="150549.0.0-PBI336365" />
		<PackageReference Include="Azure.Search.Documents" Version="11.6.1" />
		<PackageReference Include="Azure.Data.Tables" Version="12.11.0" />
		<PackageReference Include="Azure.Storage.Blobs" Version="12.29.1" />
		<PackageReference Include="Azure.Storage.Files.Shares" Version="12.27.1" />
		<PackageReference Include="Azure.Storage.Queues" Version="12.27.1" />
		<PackageReference Include="DocumentFormat.OpenXml" Version="3.1.1" />
		<PackageReference Include="Microsoft.Azure.AppConfiguration.Functions.Worker" Version="8.6.0" />
		<PackageReference Include="Microsoft.Azure.Functions.Worker" Version="2.52.0" />
		<PackageReference Include="Microsoft.Azure.Functions.Worker.Extensions.DurableTask" Version="1.18.0" />
		<PackageReference Include="Microsoft.Azure.Functions.Worker.Extensions.Http.AspNetCore" Version="2.1.0" />
		<PackageReference Include="Microsoft.Azure.Functions.Worker.Extensions.Storage.Queues" Version="5.5.4" />
		<PackageReference Include="Microsoft.Azure.Functions.Worker.OpenTelemetry" Version="1.2.0" />
		<PackageReference Include="Microsoft.Azure.Functions.Worker.Sdk" OutputItemType="Analyzer" PrivateAssets="all" Version="2.0.7" />
		<PackageReference Include="Microsoft.DurableTask.Client.Grpc" Version="1.25.0" />
		<PackageReference Include="Microsoft.DurableTask.Worker.Grpc" Version="1.25.0" />
		<PackageReference Include="Microsoft.Extensions.Azure" Version="1.14.0" />
		<PackageReference Include="Microsoft.Extensions.Configuration.AzureAppConfiguration" Version="8.6.0" />
		<PackageReference Include="Microsoft.Extensions.Options.ConfigurationExtensions" Version="9.0.0" />
		<PackageReference Include="OpenTelemetry.Extensions.Hosting" Version="1.15.3" />
		<PackageReference Include="Azure.Monitor.OpenTelemetry.Exporter" Version="1.8.0" />
		<PackageReference Include="System.Security.Cryptography.ProtectedData" Version="9.0.13" />
	</ItemGroup>

	<ItemGroup>
		<InternalsVisibleTo Include="AEL.Auditoria.ExportacionEventos.DurableFunction.UnitTest" />
	</ItemGroup>

	<ItemGroup>
		<Compile Include="../../Diagnosticos/ErroresConfiguracion.cs" Link="Diagnosticos/ErroresConfiguracion.cs" />
		<Compile Include="../../Diagnosticos/DiagnosticosArranque.cs" Link="Diagnosticos/DiagnosticosArranque.cs" />
	</ItemGroup>
	<ItemGroup>
		<Compile Include="../../ConfiguracionCompartida/OrigenConfiguracionAuditoria.cs" Link="Configuracion/OrigenConfiguracionAuditoria.cs" />
		<None Remove="auditoria.config.json" />
		<Content Remove="auditoria.config.json" />
		<Content Include="auditoria.config.json" Condition="Exists('auditoria.config.json')">
			<CopyToOutputDirectory>PreserveNewest</CopyToOutputDirectory>
			<CopyToPublishDirectory>PreserveNewest</CopyToPublishDirectory>
		</Content>
		<None Remove="auditoriaQA.config.json" />
		<Content Remove="auditoriaQA.config.json" />
		<Content Include="auditoriaQA.config.json" Condition="Exists('auditoriaQA.config.json')">
			<CopyToOutputDirectory>PreserveNewest</CopyToOutputDirectory>
			<CopyToPublishDirectory>PreserveNewest</CopyToPublishDirectory>
		</Content>
	</ItemGroup>
</Project>
