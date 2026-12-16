<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <IsPackable>false</IsPackable>
  </PropertyGroup>
  <ItemGroup>
    <!-- TODO(AI): Replace every "0.0.0" below with the current stable version of that package. -->
    <PackageReference Include="Microsoft.NET.Test.Sdk" Version="0.0.0" />
    <PackageReference Include="xunit" Version="0.0.0" />
    <PackageReference Include="xunit.runner.visualstudio" Version="0.0.0" />
  </ItemGroup>
  <ItemGroup>
    <ProjectReference Include="../../src/@@camel@@/@@camel@@.csproj" />
  </ItemGroup>
</Project>
