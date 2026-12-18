name: $(date:yyyyMMdd)
resources:
  repositories:
  - repository: self
    type: git
    ref: refs/heads/develop
jobs:
- job: Phase_1
  displayName: Trabajo de agente 1
  timeoutInMinutes: 0
  pool:
    name: DEV
  steps:
  - checkout: self
    clean: true
  - task: NuGetAuthenticate@1
    inputs:
      nuGetServiceConnections: 'Feed_Transversales_Auditoria, Feed_Transversales_ControlAcceso, Feed_Transversales_Notificaciones, Feed_Transversales_Personas'
  - task: NuGetCommand@2
    inputs:
      command: 'restore'
      restoreSolution: 'Contratos\Mareigua.Fanaia.Contratos.sln'
      feedsToUse: 'config'
      nugetConfigPath: '$(build.sourcesdirectory)/Nuget/nuget.config'
  - task: CmdLine@1
    displayName: 'Run C:\Program Files (x86)\NuGet\Nuget.exe'
    inputs:
      filename: 'C:\Program Files (x86)\NuGet\Nuget.exe'
      arguments: 'update Mareigua.Fanaia.Contratos.sln -NonInteractive -ConfigFile "$(build.sourcesDirectory)\Nuget\nuget.config"'
      workingFolder: Contratos/
  - task: SonarQubePrepare@4
    displayName: Prepare analysis on SonarQube
    inputs:
      SonarQube: c920b15f-1de4-45cf-8de8-00186bd2439a
      projectKey: Mareigua.Fanaia.Contratos.Aplicacion:Quality
      projectName: Mareigua.Fanaia.Contratos.Aplicacion:Quality
      projectVersion: $(Build.BuildNumber)_$(Build.SourceBranchName)

  - task: MSBuild@1
    name: MSBuild_4
    displayName: Build solution Contratos\Mareigua.Fanaia.Contratos.Aplicacion\Mareigua.Fanaia.Contratos.Aplicacion.csproj
    inputs:
      solution: Contratos\Mareigua.Fanaia.Contratos.Aplicacion\Mareigua.Fanaia.Contratos.Aplicacion.csproj
      msbuildArchitecture: x64
      msbuildArguments: /p:DeployOnBuild=True /p:DeployDefaultTarget=WebPublish /p:WebPublishMethod=FileSystem /p:DeleteExistingFiles=True /p:publishUrl=$(build.artifactstagingdirectory)\Contratos\Mareigua.Fanaia.Contratos.Aplicacion /p:ExcludeFoldersFromDeployment="App_Code" /p:DeleteExistingFiles=True /p:EnableUpdateable=True /p:PrecompileBeforePublish=true /p:DebugSymbols=true /p:WDPMergeOption=DonotMerge
      clean: true
  - task: SonarQubeAnalyze@5
    displayName: Run Code Analysis
  - task: SonarQubePublish@5
    displayName: Publish Quality Gate Result
    inputs:
      pollingTimeoutSec: 500
  - task: sonar-buildbreaker@8
    displayName: Break build on quality gate failure
    inputs:
      SonarQube: c920b15f-1de4-45cf-8de8-00186bd2439a
  - task: PostBuildCleanup@3
    displayName: Clean Agent Directories


Necesito añadir los test 

Contratos/Mareigua.Fanaia.Contratos.Tests/Mareigua.Fanaia.Contratos.Tests.csproj 
<?xml version="1.0" encoding="utf-8"?>
<Project ToolsVersion="14.0" DefaultTargets="Build" xmlns="http://schemas.microsoft.com/developer/msbuild/2003">
  <PropertyGroup>
    <Configuration Condition=" '$(Configuration)' == '' ">Debug</Configuration>
    <Platform Condition=" '$(Platform)' == '' ">AnyCPU</Platform>
    <ProjectGuid>{F5128F75-4815-4BD0-977E-E6642B13344A}</ProjectGuid>
    <OutputType>Library</OutputType>
    <AppDesignerFolder>Properties</AppDesignerFolder>
    <RootNamespace>Mareigua.Fanaia.Contratos.Tests</RootNamespace>
    <AssemblyName>Mareigua.Fanaia.Contratos.Tests</AssemblyName>
    <TargetFrameworkVersion>v4.5.2</TargetFrameworkVersion>
    <FileAlignment>512</FileAlignment>
    <ProjectTypeGuids>{3AC096D0-A1C2-E12C-1390-A8335801FDAB};{FAE04EC0-301F-11D3-BF4B-00C04F79EFBC}</ProjectTypeGuids>
    <VisualStudioVersion Condition="'$(VisualStudioVersion)' == ''">10.0</VisualStudioVersion>
    <VSToolsPath Condition="'$(VSToolsPath)' == ''">$(MSBuildExtensionsPath32)\Microsoft\VisualStudio\v$(VisualStudioVersion)</VSToolsPath>
    <ReferencePath>$(ProgramFiles)\Common Files\microsoft shared\VSTT\$(VisualStudioVersion)\UITestExtensionPackages</ReferencePath>
    <IsCodedUITest>False</IsCodedUITest>
    <TestProjectType>UnitTest</TestProjectType>
    <SccProjectName>SAK</SccProjectName>
    <SccLocalPath>SAK</SccLocalPath>
    <SccAuxPath>SAK</SccAuxPath>
    <SccProvider>SAK</SccProvider>
  </PropertyGroup>
  <PropertyGroup Condition=" '$(Configuration)|$(Platform)' == 'Debug|AnyCPU' ">
    <DebugSymbols>true</DebugSymbols>
    <DebugType>full</DebugType>
    <Optimize>false</Optimize>
    <OutputPath>bin\Debug\</OutputPath>
    <DefineConstants>DEBUG;TRACE</DefineConstants>
    <ErrorReport>prompt</ErrorReport>
    <WarningLevel>4</WarningLevel>
  </PropertyGroup>
  <PropertyGroup Condition=" '$(Configuration)|$(Platform)' == 'Release|AnyCPU' ">
    <DebugType>pdbonly</DebugType>
    <Optimize>true</Optimize>
    <OutputPath>bin\Release\</OutputPath>
    <DefineConstants>TRACE</DefineConstants>
    <ErrorReport>prompt</ErrorReport>
    <WarningLevel>4</WarningLevel>
  </PropertyGroup>
  <ItemGroup>
    <Reference Include="System" />
    <Reference Include="System.Core" />
    <Reference Include="Mareigua.Fanaia.Aportes.Entidades">
      <HintPath>..\packages\Mareigua.Fanaia.Aportes.Entidades.2019.708.142828\lib\net452\Mareigua.Fanaia.Aportes.Entidades.dll</HintPath>
    </Reference>
    <Reference Include="Mareigua.Fanaia.ControlAcceso.Entidades">
      <HintPath>..\packages\Mareigua.Fanaia.ControlAcceso.Entidades.2020.413.173014\lib\net40\Mareigua.Fanaia.ControlAcceso.Entidades.dll</HintPath>
    </Reference>
    <Reference Include="Mareigua.Fanaia.Novedades.Entidades">
      <HintPath>..\packages\Mareigua.Fanaia.Novedades.Entidades.2018.215.93659\lib\net45\Mareigua.Fanaia.Novedades.Entidades.dll</HintPath>
    </Reference>
    <Reference Include="Mareigua.Fanaia.Personas.Entidades">
      <HintPath>..\packages\Mareigua.Fanaia.Personas.Entidades.2018.530.151600\lib\net45\Mareigua.Fanaia.Personas.Entidades.dll</HintPath>
    </Reference>
    <Reference Include="Mareigua.Fanaia.Utilidades.Aplicacion">
      <HintPath>..\packages\Mareigua.Fanaia.Utilidades.Aplicacion.2019.917.90952\lib\net45\Mareigua.Fanaia.Utilidades.Aplicacion.dll</HintPath>
    </Reference>
  </ItemGroup>
  <ItemGroup>
    <ProjectReference Include="..\Mareigua.Fanaia.Contratos.Aplicacion\Mareigua.Fanaia.Contratos.Aplicacion.csproj">
      <Project>{884C81D3-CBE2-4959-A10F-BAE1A98E4CAB}</Project>
      <Name>Mareigua.Fanaia.Contratos.Aplicacion</Name>
    </ProjectReference>
    <ProjectReference Include="..\Mareigua.Fanaia.Contratos.Entidades\Mareigua.Fanaia.Contratos.Entidades.csproj">
      <Project>{3f01ded4-a063-4bae-8345-dfa748fd4526}</Project>
      <Name>Mareigua.Fanaia.Contratos.Entidades</Name>
    </ProjectReference>
    <None Include="packages.config" />
  </ItemGroup>
  <Choose>
    <When Condition="('$(VisualStudioVersion)' == '10.0' or '$(VisualStudioVersion)' == '') and '$(TargetFrameworkVersion)' == 'v3.5'">
      <ItemGroup>
        <Reference Include="Microsoft.VisualStudio.QualityTools.UnitTestFramework, Version=10.1.0.0, Culture=neutral, PublicKeyToken=b03f5f7f11d50a3a, processorArchitecture=MSIL" />
      </ItemGroup>
    </When>
    <Otherwise>
      <ItemGroup>
        <Reference Include="Microsoft.VisualStudio.QualityTools.UnitTestFramework" />
      </ItemGroup>
    </Otherwise>
  </Choose>
  <ItemGroup>
    <Compile Include="ContratosBLLTest.cs" />
    <Compile Include="Properties\AssemblyInfo.cs" />
  </ItemGroup>
  <Choose>
    <When Condition="'$(VisualStudioVersion)' == '10.0' And '$(IsCodedUITest)' == 'True'">
      <ItemGroup>
        <Reference Include="Microsoft.VisualStudio.QualityTools.CodedUITestFramework, Version=10.0.0.0, Culture=neutral, PublicKeyToken=b03f5f7f11d50a3a, processorArchitecture=MSIL">
          <Private>False</Private>
        </Reference>
        <Reference Include="Microsoft.VisualStudio.TestTools.UITest.Common, Version=10.0.0.0, Culture=neutral, PublicKeyToken=b03f5f7f11d50a3a, processorArchitecture=MSIL">
          <Private>False</Private>
        </Reference>
        <Reference Include="Microsoft.VisualStudio.TestTools.UITest.Extension, Version=10.0.0.0, Culture=neutral, PublicKeyToken=b03f5f7f11d50a3a, processorArchitecture=MSIL">
          <Private>False</Private>
        </Reference>
        <Reference Include="Microsoft.VisualStudio.TestTools.UITesting, Version=10.0.0.0, Culture=neutral, PublicKeyToken=b03f5f7f11d50a3a, processorArchitecture=MSIL">
          <Private>False</Private>
        </Reference>
      </ItemGroup>
    </When>
  </Choose>
  <Import Project="$(VSToolsPath)\TeamTest\Microsoft.TestTools.targets" Condition="Exists('$(VSToolsPath)\TeamTest\Microsoft.TestTools.targets')" />
  <Import Project="$(MSBuildToolsPath)\Microsoft.CSharp.targets" />
  <!-- To modify your build process, add your task inside one of the targets below and uncomment it. 
       Other similar extension points exist, see Microsoft.Common.targets.
  <Target Name="BeforeBuild">
  </Target>
  <Target Name="AfterBuild">
  </Target>
  -->
</Project>
