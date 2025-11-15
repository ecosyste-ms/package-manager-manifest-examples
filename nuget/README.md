# nuget - .NET Package Manager

## Overview

NuGet is the package manager for .NET. It enables developers to share and consume reusable code packages. NuGet has evolved significantly with the introduction of SDK-style projects and PackageReference format.

**PURL Type:** `nuget`

**Registry:** https://www.nuget.org/

## File Types

### Manifest Files

- ***.csproj** - C# project file (SDK-style)
  - XML format
  - PackageReference for dependencies
  - Modern format introduced with .NET Core
  - Self-contained, doesn't require separate packages file

- **packages.config** - Legacy package manifest
  - XML format listing packages
  - Used in older .NET Framework projects
  - Replaced by PackageReference in modern projects

- **Directory.Packages.props** - Central Package Management (CPM)
  - MSBuild props file
  - Centralized version management for multi-project solutions
  - Introduced in NuGet 6.2+

- ***.nuspec** - NuGet package specification
  - XML format
  - Defines metadata for creating NuGet packages
  - Used when building/publishing packages

### Lockfiles

- **packages.lock.json** - Package lockfile
  - JSON format
  - Introduced in NuGet 4.9+
  - Optional but recommended for reproducible builds
  - Contains full dependency tree with hashes

## Example Files

| Filename | Type | Source | Features Demonstrated |
|----------|------|--------|----------------------|
| `project.csproj` | Manifest (SDK-style) | [bibliothecary fixtures](https://github.com/ecosyste-ms/bibliothecary/blob/main/spec/fixtures/example.csproj) | PackageReference format, target framework, runtime identifier |
| `packages.config` | Manifest (Legacy) | [bibliothecary fixtures](https://github.com/ecosyste-ms/bibliothecary/blob/main/spec/fixtures/packages.config) | Legacy XML package list format |
| `packages.lock.json` | Lockfile | [bibliothecary fixtures](https://github.com/ecosyste-ms/bibliothecary/blob/main/spec/fixtures/packages.lock.json) | Modern lockfile with dependency graph |
| `example.nuspec` | Package Spec | [bibliothecary fixtures](https://github.com/ecosyste-ms/bibliothecary/blob/main/spec/fixtures/example.nuspec) | Package metadata definition |
| `Directory.Packages.props` | Central Package Management | [dotnet/runtime](https://github.com/dotnet/runtime) | Centralized version management |
| `Directory.Packages-aspnet.props` | Central Package Management | [aspnet/AspNetCore](https://github.com/aspnet/AspNetCore) | ASP.NET Core CPM example |

## Package Manager

### NuGet

- Official package manager for .NET (2010+)
- Integrated with Visual Studio and .NET CLI
- Supports both .NET Framework and .NET Core/.NET 5+
- Multiple package sources supported

**Manifest:** `.csproj` (modern) or `packages.config` (legacy)
- SDK-style .csproj: Integrated MSBuild project file with PackageReference
- packages.config: Separate XML file with package list
- Directory.Packages.props: Central version management

**Lockfile:** `packages.lock.json` (optional)
- JSON format
- Full dependency graph with hashes
- Requires opt-in via RestorePackagesWithLockFile

**Links:**
- Source Code: https://github.com/NuGet/NuGet.Client
- Documentation: https://learn.microsoft.com/en-us/nuget/
- PackageReference: https://learn.microsoft.com/en-us/nuget/consume-packages/package-references-in-project-files
- Lock File: https://learn.microsoft.com/en-us/nuget/consume-packages/package-references-in-project-files#locking-dependencies
- Central Package Management: https://learn.microsoft.com/en-us/nuget/consume-packages/central-package-management

## Key Features

### PackageReference (Modern)

In *.csproj files:

```xml
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <TargetFramework>net8.0</TargetFramework>
  </PropertyGroup>

  <ItemGroup>
    <PackageReference Include="Newtonsoft.Json" Version="13.0.3" />
    <PackageReference Include="Serilog" Version="3.1.1" />
    <PackageReference Include="Microsoft.Extensions.DependencyInjection" Version="8.0.0" />
  </ItemGroup>
</Project>
```

### packages.config (Legacy)

```xml
<?xml version="1.0" encoding="utf-8"?>
<packages>
  <package id="Newtonsoft.Json" version="13.0.3" targetFramework="net472" />
  <package id="Serilog" version="3.1.1" targetFramework="net472" />
</packages>
```

### Version Constraints

PackageReference supports:

- **Exact:** `Version="13.0.3"`
- **Minimum:** `Version="13.0.3"` (default is minimum)
- **Range:** `Version="[13.0.0, 14.0.0)"`
- **Wildcard:** `Version="13.*"`
- **Float:** `Version="13.0.*"`

Version range syntax:
- `[1.0,2.0]` - Inclusive (1.0 ≤ x ≤ 2.0)
- `(1.0,2.0)` - Exclusive (1.0 < x < 2.0)
- `[1.0,2.0)` - Mixed (1.0 ≤ x < 2.0)
- `[1.0,)` - Minimum inclusive (x ≥ 1.0)

### Central Package Management

Directory.Packages.props:

```xml
<Project>
  <PropertyGroup>
    <ManagePackageVersionsCentrally>true</ManagePackageVersionsCentrally>
  </PropertyGroup>

  <ItemGroup>
    <PackageVersion Include="Newtonsoft.Json" Version="13.0.3" />
    <PackageVersion Include="Serilog" Version="3.1.1" />
  </ItemGroup>
</Project>
```

Project files only specify package names:

```xml
<ItemGroup>
  <PackageReference Include="Newtonsoft.Json" />
  <PackageReference Include="Serilog" />
</ItemGroup>
```

### Package Dependencies

**Development dependencies:**
```xml
<PackageReference Include="Microsoft.NET.Test.Sdk" Version="17.8.0">
  <PrivateAssets>all</PrivateAssets>
</PackageReference>
```

**Conditional dependencies:**
```xml
<ItemGroup Condition="'$(TargetFramework)' == 'net6.0'">
  <PackageReference Include="System.Text.Json" Version="8.0.0" />
</ItemGroup>
```

### Target Frameworks

Multiple targets:

```xml
<PropertyGroup>
  <TargetFrameworks>net6.0;net7.0;net8.0</TargetFrameworks>
</PropertyGroup>
```

### Package Sources

nuget.config:

```xml
<?xml version="1.0" encoding="utf-8"?>
<configuration>
  <packageSources>
    <add key="nuget.org" value="https://api.nuget.org/v3/index.json" />
    <add key="MyFeed" value="https://pkgs.dev.azure.com/myorg/_packaging/myfeed/nuget/v3/index.json" />
  </packageSources>
</configuration>
```

### Lock File Format

packages.lock.json:

```json
{
  "version": 1,
  "dependencies": {
    "net8.0": {
      "Newtonsoft.Json": {
        "type": "Direct",
        "requested": "[13.0.3, )",
        "resolved": "13.0.3",
        "contentHash": "HJi1...",
        "dependencies": {
          "Microsoft.CSharp": "4.7.0"
        }
      },
      "Microsoft.CSharp": {
        "type": "Transitive",
        "resolved": "4.7.0",
        "contentHash": "pT..."
      }
    }
  }
}
```

### NuSpec Format

For creating packages:

```xml
<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://schemas.microsoft.com/packaging/2010/07/nuspec.xsd">
  <metadata>
    <id>MyPackage</id>
    <version>1.0.0</version>
    <authors>John Doe</authors>
    <description>Package description</description>
    <license type="expression">MIT</license>
    <dependencies>
      <group targetFramework="net8.0">
        <dependency id="Newtonsoft.Json" version="13.0.3" />
      </group>
    </dependencies>
  </metadata>
</package>
```

### Asset Control

Control package asset usage:

```xml
<PackageReference Include="MyPackage" Version="1.0.0">
  <PrivateAssets>all</PrivateAssets>
  <IncludeAssets>runtime; build; native</IncludeAssets>
  <ExcludeAssets>contentfiles</ExcludeAssets>
</PackageReference>
```

## Common Commands

**.NET CLI:**
- `dotnet add package <PackageName>` - Add package reference
- `dotnet remove package <PackageName>` - Remove package
- `dotnet restore` - Restore packages
- `dotnet list package` - List package references
- `dotnet list package --outdated` - Show outdated packages
- `dotnet nuget push` - Publish package

**Package Manager Console (Visual Studio):**
- `Install-Package <PackageName>` - Install package
- `Update-Package <PackageName>` - Update package
- `Uninstall-Package <PackageName>` - Remove package
- `Get-Package` - List packages

## Evolution

1. **packages.config** (2010) - Original XML package list format
2. **project.json** (2015) - JSON-based project files (.NET Core 1.x)
3. **PackageReference** (2017) - Modern SDK-style csproj format
4. **packages.lock.json** (2018) - Lock file support
5. **Central Package Management** (2022) - Directory.Packages.props

## Additional Resources

- [NuGet Documentation](https://learn.microsoft.com/en-us/nuget/)
- [Package References](https://learn.microsoft.com/en-us/nuget/consume-packages/package-references-in-project-files)
- [NuSpec Reference](https://learn.microsoft.com/en-us/nuget/reference/nuspec)
- [Central Package Management](https://learn.microsoft.com/en-us/nuget/consume-packages/central-package-management)
