# julia - Julia Package Manager

## Overview

Julia has a built-in package manager called Pkg. It uses Project.toml and Manifest.toml files for dependency management. Julia packages are registered in the General registry and use UUIDs for identification.

**PURL Type:** `julia`

**Registry:** https://juliahub.com/ (search), https://github.com/JuliaRegistries/General (registry)

## File Types

### Manifest Files

- **Project.toml** - Project/package manifest
  - TOML format
  - Package metadata
  - Direct dependencies with UUIDs
  - Compatibility constraints

### Lockfiles

- **Manifest.toml** - Complete dependency manifest
  - TOML format
  - All dependencies (direct and transitive)
  - Exact versions and git commits
  - Dependency graph
  - Should be committed for applications

## Example Files

| Filename | Type | Source | Features Demonstrated |
|----------|------|--------|----------------------|
| `Project.toml` | Manifest | Created | Dependencies with UUIDs and compat |
| `Manifest.toml` | Lockfile | Created | Resolved dependencies with versions |

## Package Manager

### Pkg (Julia's built-in)

- Integrated package manager (Julia 0.7+/1.0+)
- UUID-based package identification
- Semantic versioning
- Reproducible environments

**Manifest:** `Project.toml`
- TOML format
- Package name and UUID
- Direct dependencies only
- Compatibility constraints

**Lockfile:** `Manifest.toml`
- TOML format
- Complete dependency tree
- Exact versions and commits
- Checksums

**Links:**
- Source Code: https://github.com/JuliaLang/Pkg.jl
- Documentation: https://pkgdocs.julialang.org/
- General Registry: https://github.com/JuliaRegistries/General
- JuliaHub: https://juliahub.com/

## Key Features

### Project.toml Format

```toml
name = "MyPackage"
uuid = "12345678-1234-1234-1234-123456789abc"
authors = ["Your Name <email@example.com>"]
version = "0.1.0"

[deps]
DataFrames = "a93c6f00-e57d-5684-b7b6-d8193f3e46c0"
CSV = "336ed68f-0bac-5ca0-87d4-7b16caf5d00b"
Statistics = "10745b16-79ce-11e8-11f9-7d13ad32a3b2"
Plots = "91a5bcdd-55d7-5caf-9e0b-520d859cae80"

[compat]
DataFrames = "1.5"
CSV = "0.10"
Plots = "1"
julia = "1.8"

[extras]
Test = "8dfed614-e22c-5e08-85e1-65c5234f0b40"

[targets]
test = ["Test"]
```

### Manifest.toml Format

```toml
julia_version = "1.9.0"
manifest_format = "2.0"

[[deps.CSV]]
deps = ["CodecZlib", "Dates", "FilePathsBase", "InlineStrings"]
git-tree-sha1 = "abc123def456..."
uuid = "336ed68f-0bac-5ca0-87d4-7b16caf5d00b"
version = "0.10.11"

[[deps.DataFrames]]
deps = ["Compat", "DataAPI", "Future", "InlineStrings", "Missings"]
git-tree-sha1 = "def456789abc..."
uuid = "a93c6f00-e57d-5684-b7b6-d8193f3e46c0"
version = "1.5.0"

[[deps.Statistics]]
deps = ["LinearAlgebra", "SparseArrays"]
uuid = "10745b16-79ce-11e8-11f9-7d13ad32a3b2"
```

### UUIDs

Every Julia package has a unique UUID:

```toml
[deps]
DataFrames = "a93c6f00-e57d-5684-b7b6-d8193f3e46c0"
```

This ensures packages with the same name don't conflict.

### Compatibility Constraints

```toml
[compat]
# Specific version
PackageA = "1.2.3"

# Caret (compatible versions)
PackageB = "1.5"        # 1.5.0 <= v < 2.0.0

# Range
PackageC = "1.2 - 1.5"  # 1.2.0 <= v <= 1.5.x

# Multiple
PackageD = "0.5, 0.6"   # 0.5.x or 0.6.x

# Inequality
PackageE = ">= 1.2"

# Julia version
julia = "1.8"           # Minimum Julia version
```

### Package Modes

**Using packages (no Project.toml):**
```julia
using Pkg
Pkg.add("DataFrames")
using DataFrames
```

**Project with dependencies:**
```julia
# Create Project.toml
Pkg.activate(".")

# Add dependencies
Pkg.add("DataFrames")
Pkg.add(name="CSV", version="0.10")

# Install from Project.toml
Pkg.instantiate()
```

### Development Mode

```julia
# Develop local package
Pkg.develop(path="/path/to/package")

# Develop from URL
Pkg.develop(url="https://github.com/user/Package.jl")

# Return to using registry version
Pkg.free("PackageName")
```

### Package Sources

**Registry (default):**
```julia
Pkg.add("DataFrames")
```

**URL:**
```julia
Pkg.add(url="https://github.com/user/Package.jl")
Pkg.add(url="https://github.com/user/Package.jl", rev="main")
```

**Local path:**
```julia
Pkg.develop(path="../MyPackage")
```

### Environments

```julia
# Activate environment
Pkg.activate("/path/to/project")
Pkg.activate(".")  # Current directory

# Temporary environment
Pkg.activate(temp=true)

# Global environment
Pkg.activate()
```

## Common Commands

**REPL Mode (]  to enter):**
```julia
add DataFrames        # Add package
rm DataFrames         # Remove package
update                # Update all packages
update DataFrames     # Update specific package
status                # List installed packages
instantiate           # Install from Project.toml
resolve               # Resolve dependencies
gc                    # Garbage collect old packages

# Environment
activate .            # Activate current directory
activate /path        # Activate specific path

# Development
develop /path         # Add local package
free PackageName      # Stop developing

# Registry
registry add URL      # Add registry
registry update       # Update registries
```

**Programmatic (from Julia):**
```julia
using Pkg

Pkg.add("PackageName")
Pkg.rm("PackageName")
Pkg.update()
Pkg.status()
Pkg.instantiate()
Pkg.activate(".")
```

## Package Registration

Julia packages are registered in registries:

1. **General** - Main registry
2. **Custom registries** - Organization-specific

Register via:
```julia
using LocalRegistry
register("MyPackage")
```

Or via GitHub bot commenting on PR to General registry.

## Additional Resources

- [Pkg.jl Documentation](https://pkgdocs.julialang.org/)
- [Creating Packages](https://pkgdocs.julialang.org/v1/creating-packages/)
- [General Registry](https://github.com/JuliaRegistries/General)
- [JuliaHub](https://juliahub.com/)
