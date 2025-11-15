# hex - Elixir Package Manager

## Overview

Hex is the package manager for the Elixir ecosystem. It's integrated with Mix, Elixir's build tool, and provides dependency management, package publishing, and version resolution. Hex.pm is the public registry hosting Elixir and Erlang packages.

**PURL Type:** `hex`

**Registry:** https://hex.pm/

## File Types

### Manifest Files

- **mix.exs** - Mix project file
  - Elixir code defining project configuration
  - Declares dependencies via `deps/0` function
  - Application configuration
  - Build settings and tasks

### Lockfiles

- **mix.lock** - Mix lockfile
  - Elixir data structure format
  - Contains exact versions and checksums
  - Includes git refs for git dependencies
  - Should be committed to version control

## Example Files

| Filename | Type | Source | Features Demonstrated |
|----------|------|--------|----------------------|
| `mix.exs` | Manifest | [bibliothecary fixtures](https://github.com/ecosyste-ms/bibliothecary/blob/main/spec/fixtures/mix.exs) | Basic dependencies, application config, version constraints |
| `mix.lock` | Lockfile | [bibliothecary fixtures](https://github.com/ecosyste-ms/bibliothecary/blob/main/spec/fixtures/mix.lock) | Resolved dependencies with checksums |
| `mix-elixir.exs` | Manifest | [elixir-lang/elixir](https://github.com/elixir-lang/elixir) | Elixir language itself |
| `mix-phoenix.exs` | Manifest | [phoenixframework/phoenix](https://github.com/phoenixframework/phoenix) | Phoenix web framework |

## Package Manager

### Mix (with Hex)

- Built-in build tool for Elixir (2012+)
- Hex integration for package management
- Elixir-based configuration
- Semantic versioning

**Manifest:** `mix.exs`
- Elixir code (not data format)
- Defines project/0 and deps/0 functions
- Application configuration
- Compile-time configuration

**Lockfile:** `mix.lock`
- Elixir term format
- Exact versions with checksums
- Git commit hashes
- Hex package metadata

**Links:**
- Source Code (Mix): https://github.com/elixir-lang/elixir
- Source Code (Hex): https://github.com/hexpm/hex
- Documentation: https://hexdocs.pm/mix/
- Hex.pm: https://hex.pm/
- Hex Documentation: https://hexdocs.pm/hex/

## Key Features

### Basic mix.exs

```elixir
defmodule MyApp.MixProject do
  use Mix.Project

  def project do
    [
      app: :my_app,
      version: "0.1.0",
      elixir: "~> 1.14",
      start_permanent: Mix.env() == :prod,
      deps: deps()
    ]
  end

  def application do
    [
      extra_applications: [:logger],
      mod: {MyApp.Application, []}
    ]
  end

  defp deps do
    [
      {:phoenix, "~> 1.7.0"},
      {:ecto_sql, "~> 3.10"},
      {:postgrex, ">= 0.0.0"}
    ]
  end
end
```

### Version Constraints

Similar to semantic versioning with special operators:

- **~>** (Tilde-greater): `~> 1.2.3` allows patch/minor (>= 1.2.3 and < 1.3.0)
- **~>** (Major.Minor): `~> 1.2` allows minor (>= 1.2.0 and < 2.0.0)
- **>=**: Greater than or equal
- **==**: Exact version
- **>**: Greater than
- **<**: Less than
- **or**: Combine requirements `>= 1.2.0 or < 1.0.0`
- **and**: Both requirements `>= 1.2.0 and < 2.0.0`

### Dependency Sources

**Hex packages:**
```elixir
defp deps do
  [
    {:phoenix, "~> 1.7"},
    {:ecto, ">= 2.0.0"}
  ]
end
```

**Git repositories:**
```elixir
defp deps do
  [
    {:phoenix, git: "https://github.com/phoenixframework/phoenix.git"},
    {:ecto, git: "https://github.com/elixir-ecto/ecto.git", tag: "v3.10.0"},
    {:plug, git: "https://github.com/elixir-plug/plug.git", branch: "main"},
    {:custom, git: "https://github.com/user/custom.git", ref: "abc123"}
  ]
end
```

**Local path:**
```elixir
defp deps do
  [
    {:my_lib, path: "../my_lib"}
  ]
end
```

**GitHub shorthand:**
```elixir
defp deps do
  [
    {:my_package, github: "user/my_package"}
  ]
end
```

### Dependency Options

**Runtime vs compile-time:**
```elixir
defp deps do
  [
    # Only needed at runtime
    {:runtime_dep, "~> 1.0", runtime: false},

    # Only needed at compile time
    {:compile_dep, "~> 1.0", only: :dev}
  ]
end
```

**Environment-specific:**
```elixir
defp deps do
  [
    {:phoenix_live_reload, "~> 1.2", only: :dev},
    {:ex_unit, "~> 1.0", only: :test},
    {:dialyxir, "~> 1.0", only: [:dev, :test], runtime: false}
  ]
end
```

**Override:**
```elixir
defp deps do
  [
    {:dependency, "~> 1.0", override: true}
  ]
end
```

**Optional:**
```elixir
defp deps do
  [
    {:optional_dep, "~> 1.0", optional: true}
  ]
end
```

### Application Configuration

```elixir
def application do
  [
    mod: {MyApp.Application, []},
    extra_applications: [:logger, :runtime_tools],
    registered: [MyApp.Registry],
    env: [key: :value]
  ]
end
```

### Project Configuration

```elixir
def project do
  [
    app: :my_app,
    version: "0.1.0",
    elixir: "~> 1.14",
    build_embedded: Mix.env() == :prod,
    start_permanent: Mix.env() == :prod,
    deps: deps(),

    # Compilation
    elixirc_paths: elixirc_paths(Mix.env()),
    compilers: [:phoenix] ++ Mix.compilers(),

    # Releases
    releases: [
      my_app: [
        include_executables_for: [:unix]
      ]
    ],

    # Documentation
    name: "MyApp",
    source_url: "https://github.com/user/my_app",
    docs: [main: "MyApp", extras: ["README.md"]]
  ]
end
```

### Umbrella Projects

For monorepos:

```elixir
# apps/my_app/mix.exs
def project do
  [
    app: :my_app,
    version: "0.1.0",
    build_path: "../../_build",
    config_path: "../../config/config.exs",
    deps_path: "../../deps",
    lockfile: "../../mix.lock",
    elixir: "~> 1.14",
    deps: deps()
  ]
end
```

### mix.lock Format

```elixir
%{
  "phoenix": {:hex, :phoenix, "1.7.10", "02189370a929bba5722b0a00b00b7d31a8e14a93d71d96fd0e815b032f1b5228", [:mix], [{:castore, ">= 0.0.0", [hex: :castore, repo: "hexpm", optional: false]}, {:jason, "~> 1.0", [hex: :jason, repo: "hexpm", optional: true]}], "hexpm", "cf784932e010fd736d656d7fead6a584a4498efefe5b8227e9f383bf15bb79d0"},
  "plug": {:hex, :plug, "1.15.2", "94cf1fa375526f30ff8770837cb804798e0045fd97185f0bb9e5fcd858c792a3", [:mix], [{:mime, "~> 1.0 or ~> 2.0", [hex: :mime, repo: "hexpm", optional: false]}, {:plug_crypto, "~> 1.1.1 or ~> 1.2 or ~> 2.0", [hex: :plug_crypto, repo: "hexpm", optional: false]}, {:telemetry, "~> 0.4.3 or ~> 1.0", [hex: :telemetry, repo: "hexpm", optional: false]}], "hexpm", "02731fa0c2dcb03d8d21a1d941bdbbe99c2946c0db098eee31008e04c6283615"},
  "custom_git": {:git, "https://github.com/user/custom.git", "abc123def456", []}
}
```

Format:
- Package name as atom
- Source type (`:hex` or `:git`)
- Package name
- Version
- Checksum
- Dependencies
- Hex registry
- Content hash

### Publishing Metadata

For publishing to Hex:

```elixir
def project do
  [
    # ... other config
    description: "A package for doing things",
    package: package(),
    docs: docs()
  ]
end

defp package do
  [
    name: :my_package,
    files: ~w(lib .formatter.exs mix.exs README* LICENSE*),
    licenses: ["Apache-2.0"],
    links: %{
      "GitHub" => "https://github.com/user/my_package",
      "Changelog" => "https://github.com/user/my_package/blob/main/CHANGELOG.md"
    },
    maintainers: ["Your Name"]
  ]
end

defp docs do
  [
    main: "MyPackage",
    extras: ["README.md", "CHANGELOG.md"]
  ]
end
```

### Aliases

Define custom mix tasks:

```elixir
def project do
  [
    # ... other config
    aliases: aliases()
  ]
end

defp aliases do
  [
    setup: ["deps.get", "ecto.setup"],
    "ecto.setup": ["ecto.create", "ecto.migrate", "run priv/repo/seeds.exs"],
    "ecto.reset": ["ecto.drop", "ecto.setup"],
    test: ["ecto.create --quiet", "ecto.migrate --quiet", "test"]
  ]
end
```

## Common Commands

**Dependencies:**
- `mix deps.get` - Install dependencies
- `mix deps.update --all` - Update all dependencies
- `mix deps.update <package>` - Update specific package
- `mix deps.clean --unused` - Remove unused dependencies
- `mix deps.tree` - Show dependency tree
- `mix deps.unlock --all` - Unlock all dependencies

**Hex:**
- `mix hex.info <package>` - Show package information
- `mix hex.search <query>` - Search for packages
- `mix hex.outdated` - List outdated dependencies
- `mix hex.publish` - Publish package
- `mix hex.build` - Build package tarball

**Project:**
- `mix compile` - Compile project
- `mix test` - Run tests
- `mix format` - Format code
- `mix release` - Build release

## Organization Packages

Private packages for organizations:

```elixir
defp deps do
  [
    {:private_pkg, "~> 1.0", organization: "my_org"}
  ]
end
```

Configure authentication:
```bash
mix hex.organization auth my_org
```

## Additional Resources

- [Mix Documentation](https://hexdocs.pm/mix/)
- [Hex Documentation](https://hexdocs.pm/hex/)
- [Hex Package Manager](https://hex.pm/)
- [Publishing Packages](https://hex.pm/docs/publish)
- [Mix Dependencies](https://hexdocs.pm/mix/Mix.Tasks.Deps.html)
- [Elixir School - Mix](https://elixirschool.com/en/lessons/basics/mix)
