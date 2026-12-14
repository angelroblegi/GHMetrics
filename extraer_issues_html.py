stages:
- stage: __default
  variables:
    BuildConfiguration: 'Release'
    BuildPlatform: 'Any CPU'
  jobs:
  - job: Phase_1
    displayName: Agent job 1
    pool:
      name: DEV
    steps:
    - task: 6d15af64-176c-496d-b583-fd2ae21d4df4@1
      inputs:
        repository: self
        clean: true
    
    - task: NuGetAuthenticate@1
      inputs:
        nuGetServiceConnections: 'Feed_Transversales_Auditoria'
    - task: NuGetCommand@2
      inputs:
        command: 'restore'
        restoreSolution: '$(build.sourcesdirectory)/ReExportadorCesantias/ReExportadorCesantias.sln'
        feedsToUse: 'config'
        nugetConfigPath: '$(build.sourcesdirectory)/Nuget/Nuget.config'
    - task: CmdLine@1
      displayName: Update Nuget release
      inputs:
        filename: C:\Program Files (x86)\NuGet\Nuget.exe
        arguments: update $(build.sourcesdirectory)/ReExportadorCesantias/ReExportadorCesantias.sln -NonInteractive -ConfigFile $(build.sourcesDirectory)\Nuget\Nuget.config
    - task: CmdLine@1
      displayName: Actualizar nugets prerelease
      inputs:
        filename: '"C:\Program Files (x86)\NuGet\Nuget.exe"'
        arguments: update $(build.sourcesdirectory)/ReExportadorCesantias/ReExportadorCesantias.sln -NonInteractive -ConfigFile Nuget/NuGet.Config -source https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/Cesantias/nuget/v3/index.json;https://pkgs.dev.azure.com/AEL-Fanaia/_packaging/MAIN/nuget/v3/index.json -prerelease update ReExportadorCesantias.sln -NonInteractive -ConfigFile Nuget/NuGet.Config

    - task: SonarQubePrepare@5
      displayName: Prepare analysis on SonarQube
      inputs:
        SonarQube: 7e292f19-453d-4c71-9e25-4874b38f6c0f
        projectKey: Cesantias.ReExportador:Qaulity
        projectName: Cesantias.ReExportador:Qaulity
        projectVersion: $(Build.BuildNumber)_$(Build.SourceBranchName)
          
    - task: VSBuild@1
      name: VSBuild_4
      displayName: Build solution ReExportadorCesantias.sln
      inputs:
        solution: $(build.sourcesdirectory)/ReExportadorCesantias/ReExportadorCesantias.sln
        vsVersion: 15.0
        platform: $(BuildPlatform)
        configuration: $(BuildConfiguration)
    - task: SonarQubeAnalyze@5
      displayName: Run Code Analysis
    - task: SonarQubePublish@5
      displayName: Publish Quality Gate Result
      inputs:
        pollingTimeoutSec: 500
    - task: sonar-buildbreaker@8
      displayName: Break build on quality gate failure
      inputs:
        SonarQube: 7e292f19-453d-4c71-9e25-4874b38f6c0f
    - task: PostBuildCleanup@3
      displayName: Clean Agent Directories

csproj path TestReExportadorCesantias/TestReExportadorCesantias.csproj

csproj

<?xml version="1.0" encoding="utf-8"?>
<Project ToolsVersion="15.0" DefaultTargets="Build" xmlns="http://schemas.microsoft.com/developer/msbuild/2003">
  <Import Project="..\ReExportadorCesantias\packages\MSTest.TestAdapter.2.2.10\build\net46\MSTest.TestAdapter.props" Condition="Exists('..\ReExportadorCesantias\packages\MSTest.TestAdapter.2.2.10\build\net46\MSTest.TestAdapter.props')" />
  <Import Project="$(MSBuildExtensionsPath)\$(MSBuildToolsVersion)\Microsoft.Common.props" Condition="Exists('$(MSBuildExtensionsPath)\$(MSBuildToolsVersion)\Microsoft.Common.props')" />
  <PropertyGroup>
    <Configuration Condition=" '$(Configuration)' == '' ">Debug</Configuration>
    <Platform Condition=" '$(Platform)' == '' ">AnyCPU</Platform>
    <ProjectGuid>{1799623A-76FA-410B-9DFC-B3BEA293719D}</ProjectGuid>
    <OutputType>Library</OutputType>
    <AppDesignerFolder>Properties</AppDesignerFolder>
    <RootNamespace>TestReExportadorCesantias</RootNamespace>
    <AssemblyName>TestReExportadorCesantias</AssemblyName>
    <TargetFrameworkVersion>v4.8</TargetFrameworkVersion>
    <FileAlignment>512</FileAlignment>
    <ProjectTypeGuids>{3AC096D0-A1C2-E12C-1390-A8335801FDAB};{FAE04EC0-301F-11D3-BF4B-00C04F79EFBC}</ProjectTypeGuids>
    <VisualStudioVersion Condition="'$(VisualStudioVersion)' == ''">15.0</VisualStudioVersion>
    <VSToolsPath Condition="'$(VSToolsPath)' == ''">$(MSBuildExtensionsPath32)\Microsoft\VisualStudio\v$(VisualStudioVersion)</VSToolsPath>
    <ReferencePath>$(ProgramFiles)\Common Files\microsoft shared\VSTT\$(VisualStudioVersion)\UITestExtensionPackages</ReferencePath>
    <IsCodedUITest>False</IsCodedUITest>
    <TestProjectType>UnitTest</TestProjectType>
    <NuGetPackageImportStamp>
    </NuGetPackageImportStamp>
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
    <Reference Include="Castle.Core, Version=5.0.0.0, Culture=neutral, PublicKeyToken=407dd0808d44fbdc, processorArchitecture=MSIL">
      <HintPath>..\ReExportadorCesantias\packages\Castle.Core.5.1.1\lib\net462\Castle.Core.dll</HintPath>
    </Reference>
    <Reference Include="Microsoft.VisualStudio.TestPlatform.TestFramework, Version=14.0.0.0, Culture=neutral, PublicKeyToken=b03f5f7f11d50a3a, processorArchitecture=MSIL">
      <HintPath>..\ReExportadorCesantias\packages\MSTest.TestFramework.2.2.10\lib\net45\Microsoft.VisualStudio.TestPlatform.TestFramework.dll</HintPath>
    </Reference>
    <Reference Include="Microsoft.VisualStudio.TestPlatform.TestFramework.Extensions, Version=14.0.0.0, Culture=neutral, PublicKeyToken=b03f5f7f11d50a3a, processorArchitecture=MSIL">
      <HintPath>..\ReExportadorCesantias\packages\MSTest.TestFramework.2.2.10\lib\net45\Microsoft.VisualStudio.TestPlatform.TestFramework.Extensions.dll</HintPath>
    </Reference>
    <Reference Include="Moq, Version=4.20.72.0, Culture=neutral, PublicKeyToken=69f491c39445e920, processorArchitecture=MSIL">
      <HintPath>..\ReExportadorCesantias\packages\Moq.4.20.72\lib\net462\Moq.dll</HintPath>
    </Reference>
    <Reference Include="System" />
    <Reference Include="System.Configuration" />
    <Reference Include="System.Core" />
    <Reference Include="System.Runtime.CompilerServices.Unsafe, Version=4.0.4.1, Culture=neutral, PublicKeyToken=b03f5f7f11d50a3a, processorArchitecture=MSIL">
      <HintPath>..\ReExportadorCesantias\packages\System.Runtime.CompilerServices.Unsafe.4.5.3\lib\net461\System.Runtime.CompilerServices.Unsafe.dll</HintPath>
    </Reference>
    <Reference Include="System.Threading.Tasks.Extensions, Version=4.2.0.1, Culture=neutral, PublicKeyToken=cc7b13ffcd2ddd51, processorArchitecture=MSIL">
      <HintPath>..\ReExportadorCesantias\packages\System.Threading.Tasks.Extensions.4.5.4\lib\net461\System.Threading.Tasks.Extensions.dll</HintPath>
    </Reference>
  </ItemGroup>
  <ItemGroup>
    <Compile Include="ReexportadorCesantiasTests.cs" />
    <Compile Include="Properties\AssemblyInfo.cs" />
  </ItemGroup>
  <ItemGroup>
    <None Include="app.config" />
    <None Include="packages.config" />
  </ItemGroup>
  <ItemGroup>
    <ProjectReference Include="..\ReExportadorCesantias\ReExportadorCesantias.csproj">
      <Project>{17D0B514-8339-487E-A980-704CAC134386}</Project>
      <Name>ReExportadorCesantias</Name>
    </ProjectReference>
  </ItemGroup>
  <Import Project="$(VSToolsPath)\TeamTest\Microsoft.TestTools.targets" Condition="Exists('$(VSToolsPath)\TeamTest\Microsoft.TestTools.targets')" />
  <Import Project="$(MSBuildToolsPath)\Microsoft.CSharp.targets" />
  <Target Name="EnsureNuGetPackageBuildImports" BeforeTargets="PrepareForBuild">
    <PropertyGroup>
      <ErrorText>Este proyecto hace referencia a los paquetes NuGet que faltan en este equipo. Use la restauración de paquetes NuGet para descargarlos. Para obtener más información, consulte http://go.microsoft.com/fwlink/?LinkID=322105. El archivo que falta es {0}.</ErrorText>
    </PropertyGroup>
    <Error Condition="!Exists('..\ReExportadorCesantias\packages\MSTest.TestAdapter.2.2.10\build\net46\MSTest.TestAdapter.props')" Text="$([System.String]::Format('$(ErrorText)', '..\ReExportadorCesantias\packages\MSTest.TestAdapter.2.2.10\build\net46\MSTest.TestAdapter.props'))" />
    <Error Condition="!Exists('..\ReExportadorCesantias\packages\MSTest.TestAdapter.2.2.10\build\net46\MSTest.TestAdapter.targets')" Text="$([System.String]::Format('$(ErrorText)', '..\ReExportadorCesantias\packages\MSTest.TestAdapter.2.2.10\build\net46\MSTest.TestAdapter.targets'))" />
  </Target>
  <Import Project="..\ReExportadorCesantias\packages\MSTest.TestAdapter.2.2.10\build\net46\MSTest.TestAdapter.targets" Condition="Exists('..\ReExportadorCesantias\packages\MSTest.TestAdapter.2.2.10\build\net46\MSTest.TestAdapter.targets')" />
</Project>
