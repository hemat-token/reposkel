<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <PackageId>@@slug@@</PackageId>
    <Version>0.1.0</Version>
    <Description>@@description_xml@@</Description>
    <Authors>@@author_xml@@</Authors>
    <PackageLicenseExpression>@@license@@</PackageLicenseExpression>
    <PackageReadmeFile>README.md</PackageReadmeFile>
    <!-- TODO(AI): Add RepositoryUrl and PackageProjectUrl once the repository URL is known. -->
  </PropertyGroup>
  <ItemGroup>
    <None Include="../../README.md" Pack="true" PackagePath="/" />
  </ItemGroup>
</Project>
