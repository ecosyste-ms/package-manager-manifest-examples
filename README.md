# Package Manager Manifest Examples

A collection of manifest and lockfile examples from package managers across different programming language ecosystems. This repository serves as documentation and reference for understanding the structure and features of various package management formats.

## Who is this for?

- **Tool developers** building parsers, SBOM generators, or dependency analyzers
- **Security researchers** analyzing software supply chains
- **Package manager maintainers** understanding other ecosystems' approaches
- **Developers** learning about manifest formats and best practices

## Purpose

You might want to use this repository for:

- **Real-world examples** of package manifest and lockfile formats
- **Documentation** of package manager features and specifications
- **Reference material** for tool developers working with package metadata
- **Comparative analysis** across different ecosystem approaches

## Ecosystems

- [alpm](alpm/) - Arch Linux (PKGBUILD)
- [apk](apk/) - Alpine Linux (APKBUILD)
- [cargo](cargo/) - Rust package manager (Cargo.toml, Cargo.lock)
- [clojars](clojars/) - Clojure packages (project.clj, deps.edn)
- [cocoapods](cocoapods/) - iOS/macOS (Podfile, Podfile.lock, .podspec)
- [composer](composer/) - PHP packages (composer.json, composer.lock)
- [conan](conan/) - C++ packages (conanfile.txt, conanfile.py, conan.lock)
- [conda](conda/) - Conda packages (environment.yml, conda-lock.yml)
- [cpan](cpan/) - Perl modules (META.json, META.yml, cpanfile)
- [cran](cran/) - R packages (DESCRIPTION, renv.lock)
- [deb](deb/) - Debian packages (control file)
- [docker](docker/) - Container images (Dockerfile, docker-compose.yml)
- [dub](dub/) - D language (dub.json, dub.sdl, dub.selections.json)
- [gem](gem/) - Ruby gems (Gemfile, Gemfile.lock, .gemspec)
- [golang](golang/) - Go modules (go.mod, go.sum)
- [hackage](hackage/) - Haskell (*.cabal, stack.yaml, cabal.project)
- [hex](hex/) - Elixir (mix.exs, mix.lock)
- [homebrew](homebrew/) - macOS package manager (Brewfile, Brewfile.lock.json)
- [julia](julia/) - Julia packages (Project.toml, Manifest.toml)
- [luarocks](luarocks/) - Lua packages (*.rockspec)
- [maven](maven/) - Java/JVM build tools (pom.xml, build.gradle, build.gradle.kts)
- [npm](npm/) - Node.js package manager (package.json, lockfiles for npm/yarn/pnpm/bun)
- [nuget](nuget/) - .NET packages (.csproj, packages.config, packages.lock.json)
- [pub](pub/) - Dart/Flutter (pubspec.yaml, pubspec.lock)
- [pypi](pypi/) - Python Package Index (requirements.txt, pyproject.toml, Pipfile, poetry.lock)
- [rpm](rpm/) - Red Hat packages (.spec file)
- [swift](swift/) - Swift Package Manager (Package.swift, Package.resolved)

## Structure

The repository is organized by [PURL (Package URL) type](https://github.com/package-url/purl-spec), with each ecosystem in its own directory:

```
npm/           - Node.js packages
pypi/          - Python packages
maven/         - Java/JVM packages
cargo/         - Rust packages
gem/           - Ruby gems
composer/      - PHP packages
nuget/         - .NET packages
golang/        - Go modules
... and more
```

Each directory contains:
- **README.md** - Overview of the ecosystem, package manager details, and a table documenting all example files
- **Example files** - Various manifest and lockfile formats with different features and edge cases

## Example File Documentation

For each example file, we document:
- **Filename** - Original filename as it appears in projects
- **Type** - Whether it's a manifest, lockfile, or other metadata file
- **Source** - Where the example came from (specific project/repository)
- **Features** - Notable aspects demonstrated (workspaces, peer dependencies, etc.)

## Contributing

We welcome contributions of additional examples, especially those demonstrating:
- Edge cases and complex dependency scenarios
- Different versions of manifest formats
- Platform-specific or environment-specific configurations
- Monorepo/workspace setups
- Examples from well-known projects

Please ensure examples are properly attributed to their source projects.

## Sources

Examples are sourced from:

- [Bibliothecary](https://github.com/ecosyste-ms/bibliothecary/tree/main/spec/fixtures) - Libraries.io parser with comprehensive test cases
- [Trivy](https://github.com/aquasecurity/trivy) - Aqua Security's vulnerability scanner
- [Syft](https://github.com/anchore/syft) - Anchore's SBOM generation tool
- [OSV-Scanner](https://github.com/google/osv-scanner) - Google's vulnerability scanner
- [Grype](https://github.com/anchore/grype) - Anchore's vulnerability scanner

## License

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/)

Individual example files retain their original licenses from their source projects.
