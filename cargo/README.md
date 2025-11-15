# cargo - Rust Package Manager

## Overview

Cargo is Rust's official package manager and build tool. It handles downloading dependencies (called "crates"), compiling packages, running tests, and publishing to crates.io. Cargo has been integral to Rust's ecosystem since the language's early days.

**PURL Type:** `cargo`

**Registry:** https://crates.io

**Official Documentation:** https://doc.rust-lang.org/cargo/

**Package Manager Source Code:** https://github.com/rust-lang/cargo

**Manifest Format Documentation:**
- [Cargo.toml Manifest Format](https://doc.rust-lang.org/cargo/reference/manifest.html)
- [Cargo.lock Format](https://doc.rust-lang.org/cargo/guide/cargo-toml-vs-cargo-lock.html)
- [Dependency Specification](https://doc.rust-lang.org/cargo/reference/specifying-dependencies.html)
- [Workspaces](https://doc.rust-lang.org/cargo/reference/workspaces.html)
- [Features](https://doc.rust-lang.org/cargo/reference/features.html)

## File Types

### Manifest Files

- **Cargo.toml** - Package manifest
  - TOML format (Tom's Obvious, Minimal Language)
  - Declares package metadata (name, version, edition)
  - Lists dependencies with version requirements
  - Defines build scripts, features, and targets
  - Workspace configuration for multi-crate projects

### Lockfiles

- **Cargo.lock** - Dependency lockfile
  - Generated automatically by Cargo
  - Records exact versions of all dependencies
  - Should be committed for binaries/applications
  - Typically not committed for libraries
  - TOML format with complete dependency graph

## Example Files

| Filename | Type | Source | Features Demonstrated |
|----------|------|--------|----------------------|
| `Cargo.toml` | Manifest | [bibliothecary fixtures](https://github.com/ecosyste-ms/bibliothecary/blob/main/spec/fixtures/Cargo.toml) | Basic dependencies, dev-dependencies, local path dependencies, wildcard versions |
| `Cargo.lock` | Lockfile | [bibliothecary fixtures](https://github.com/ecosyste-ms/bibliothecary/blob/main/spec/fixtures/Cargo.lock) | Complete dependency resolution with checksums |
| `Cargo-trivy.toml` | Manifest | [trivy testdata](https://github.com/aquasecurity/trivy/tree/main/pkg/fanal/analyzer/language/rust/cargo/testdata/happy) | Standard project structure |
| `Cargo-trivy.lock` | Lockfile | [trivy testdata](https://github.com/aquasecurity/trivy/tree/main/pkg/fanal/analyzer/language/rust/cargo/testdata/happy) | Resolved dependencies |
| `Cargo-tokio.toml` | Manifest | [tokio-rs/tokio](https://github.com/tokio-rs/tokio) | Popular async runtime, complex features configuration |
| `Cargo-serde.toml` | Manifest | [serde-rs/serde](https://github.com/serde-rs/serde) | Serialization framework, workspace setup |
| `Cargo-cargo.toml` | Manifest | [rust-lang/cargo](https://github.com/rust-lang/cargo) | Cargo itself - meta example of workspace with many crates |

## Key Features

### Package Metadata

Every Cargo package defines:
```toml
[package]
name = "my-project"
version = "0.1.0"
edition = "2021"  # Rust edition (2015, 2018, 2021)
authors = ["Your Name <you@example.com>"]
license = "MIT OR Apache-2.0"
description = "A short description"
repository = "https://github.com/user/repo"
```

### Dependency Types

Cargo has three dependency types:

**dependencies** - Required for normal use:
```toml
[dependencies]
serde = "1.0"
tokio = { version = "1.0", features = ["full"] }
```

**dev-dependencies** - Only for tests/examples/benchmarks:
```toml
[dev-dependencies]
criterion = "0.5"
```

**build-dependencies** - Used by build scripts (build.rs):
```toml
[build-dependencies]
cc = "1.0"
```

### Version Requirements

Cargo uses semantic versioning with flexible specifiers:

- **Caret (default):** `^1.2.3` or `1.2.3` - Compatible updates (≥1.2.3, <2.0.0)
- **Tilde:** `~1.2.3` - Patch-level updates (≥1.2.3, <1.3.0)
- **Wildcard:** `1.*` or `*` - Any compatible version
- **Exact:** `=1.2.3` - Exact version only
- **Range:** `>=1.2, <1.5` - Version range
- **Multiple:** `>=1.2, <1.5, !=1.3.0` - Multiple requirements

### Dependency Sources

Dependencies can come from multiple sources:

**crates.io (default):**
```toml
serde = "1.0"
```

**Git repository:**
```toml
regex = { git = "https://github.com/rust-lang/regex", branch = "next" }
# Can also specify tag, rev (commit hash)
```

**Local path:**
```toml
my-lib = { path = "../my-lib" }
```

**Alternative registry:**
```toml
my-crate = { version = "1.0", registry = "my-registry" }
```

### Features

Cargo features enable conditional compilation:

```toml
[features]
default = ["std"]
std = []
serde = ["dep:serde"]  # Optional dependency
full = ["std", "serde"]  # Feature combination

[dependencies]
serde = { version = "1.0", optional = true }
```

Use features:
```toml
[dependencies]
tokio = { version = "1.0", features = ["rt-multi-thread", "macros"] }
```

### Workspaces

Multi-crate projects use workspaces:

```toml
[workspace]
members = [
    "crate-a",
    "crate-b",
    "tools/*"
]

[workspace.dependencies]
serde = "1.0"  # Shared dependency version
```

Member crates can inherit workspace dependencies:
```toml
[dependencies]
serde = { workspace = true }
```

### Target-Specific Dependencies

Dependencies for specific platforms:

```toml
[target.'cfg(windows)'.dependencies]
winapi = "0.3"

[target.'cfg(unix)'.dependencies]
libc = "0.2"
```

### Build Scripts

Custom build logic via build.rs:

```toml
[package]
build = "build.rs"

[build-dependencies]
cc = "1.0"
```

### Profile Configuration

Different optimization levels:

```toml
[profile.release]
opt-level = 3
lto = true
codegen-units = 1

[profile.dev]
opt-level = 0
```

## Lockfile Format

Cargo.lock contains:
- Complete dependency tree with exact versions
- Checksums for verification
- Source information (registry, git, path)

Example:
```toml
[[package]]
name = "serde"
version = "1.0.193"
source = "registry+https://github.com/rust-lang/crates.io-index"
checksum = "..."
dependencies = [
    "serde_derive",
]
```

## Rust Editions

Cargo.toml specifies the Rust edition:
- **2015** - Original Rust (default if not specified)
- **2018** - Module system improvements, async/await
- **2021** - Latest stable, Cargo resolver v2, IntoIterator changes

## Cargo Commands

Common commands:
- `cargo build` - Compile the project
- `cargo run` - Build and run
- `cargo test` - Run tests
- `cargo check` - Check for errors without building
- `cargo update` - Update dependencies in Cargo.lock
- `cargo publish` - Publish to crates.io

## Additional Resources

- [The Cargo Book](https://doc.rust-lang.org/cargo/)
- [Dependency Resolution Algorithm](https://doc.rust-lang.org/cargo/reference/resolver.html)
- [Publishing to crates.io](https://doc.rust-lang.org/cargo/reference/publishing.html)
- [Cargo Configuration](https://doc.rust-lang.org/cargo/reference/config.html)
- [crates.io Policies](https://crates.io/policies)
