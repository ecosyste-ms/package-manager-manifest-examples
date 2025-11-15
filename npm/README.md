# npm - Node Package Manager

## Overview

npm is the default package manager for Node.js and the world's largest software registry. It manages JavaScript packages and their dependencies for Node.js applications and libraries.

**PURL Type:** `npm`

**Registry:** https://www.npmjs.com/

## File Types

### Manifest Files

- **package.json** - Primary manifest file declaring project metadata, dependencies, scripts, and configuration
  - Required for all npm projects
  - JSON format with specific schema
  - Supports dependency types: dependencies, devDependencies, peerDependencies, optionalDependencies, bundledDependencies
  - Can specify package manager version via `packageManager` field
  - Shared across all package managers in the ecosystem

## Example Files

| Filename | Type | Source | Features Demonstrated |
|----------|------|--------|----------------------|
| `package.json` | Manifest | [bibliothecary fixtures](https://github.com/ecosyste-ms/bibliothecary/blob/main/spec/fixtures/package.json) | Comments in dependencies, alias packages (npm:), packageManager field |
| `package-local-file.json` | Manifest | [bibliothecary fixtures](https://github.com/ecosyste-ms/bibliothecary/blob/main/spec/fixtures/npm-local-file/package.json) | Local file dependencies (file:) |
| `package-react.json` | Manifest | [facebook/react](https://github.com/facebook/react) | Real-world monorepo, workspaces, complex scripts |
| `package-nextjs.json` | Manifest | [vercel/next.js](https://github.com/vercel/next.js) | Production framework, extensive dependencies |
| `package-lock.json` | Lockfile (npm v1) | [bibliothecary fixtures](https://github.com/ecosyste-ms/bibliothecary/blob/main/spec/fixtures/package-lock.json) | npm lockfile version 1 format |
| `package-lock-v2.json` | Lockfile (npm v2) | [bibliothecary fixtures](https://github.com/ecosyste-ms/bibliothecary/blob/main/spec/fixtures/npm-lockfile-version-2/package-lock.json) | npm lockfile version 2 with backwards compatibility |
| `package-lock-v3.json` | Lockfile (npm v3) | [bibliothecary fixtures](https://github.com/ecosyste-ms/bibliothecary/blob/main/spec/fixtures/npm-lockfile-version-3/package-lock.json) | npm lockfile version 3 (modern format) |
| `yarn.lock` | Lockfile (Yarn v1) | [bibliothecary fixtures](https://github.com/ecosyste-ms/bibliothecary/blob/main/spec/fixtures/yarn.lock) | Classic Yarn lockfile format |
| `yarn-v4.lock` | Lockfile (Yarn v4) | [bibliothecary fixtures](https://github.com/ecosyste-ms/bibliothecary/blob/main/spec/fixtures/yarn-v4-lockfile/yarn.lock) | Modern Yarn/Berry lockfile format |
| `pnpm-lock.yaml` | Lockfile (pnpm) | [bibliothecary fixtures](https://github.com/ecosyste-ms/bibliothecary/blob/main/spec/fixtures/pnpm-lock.yaml) | pnpm lockfile with YAML format |

## Key Features

### Dependency Types

- **dependencies** - Required for production
- **devDependencies** - Only needed for development
- **peerDependencies** - Required to be installed by the parent package
- **optionalDependencies** - Optional, won't fail install if unavailable
- **bundledDependencies** - Bundled with the package when published

### Version Specifiers

- Exact: `1.2.3`
- Caret: `^1.2.3` (compatible with version)
- Tilde: `~1.2.3` (approximately equivalent)
- Range: `>=1.2.3 <2.0.0`
- Latest: `*` or `latest`
- URL: `https://github.com/user/repo.git#commit`
- Git: `user/repo#branch`
- Local: `file:../path/to/package`
- Alias: `npm:package-name@version`

### Workspaces

Monorepo support allowing multiple packages in a single repository:

```json
{
  "workspaces": [
    "packages/*",
    "apps/*"
  ]
}
```

### Scripts

Custom commands that can be run via `npm run`:

```json
{
  "scripts": {
    "start": "node index.js",
    "test": "jest",
    "build": "webpack"
  }
}
```

## Package Managers

The npm ecosystem supports multiple package manager implementations, all compatible with package.json:

### npm
- Default package manager bundled with Node.js
- Created by Isaac Z. Schlueter in 2010
- Traditional approach with nested/flattened node_modules

**Lockfile:** `package-lock.json`
- JSON format
- Three versions: v1 (npm 5.x-6.x), v2 (npm 7.x with backwards compatibility), v3 (npm 7+, default)
- Contains complete dependency tree with exact versions and integrity hashes

**Links:**
- Source Code: https://github.com/npm/cli
- Documentation: https://docs.npmjs.com/
- Manifest Spec: https://docs.npmjs.com/cli/v10/configuring-npm/package.json
- Lockfile Spec: https://docs.npmjs.com/cli/v10/configuring-npm/package-lock-json

### Yarn
- Created by Facebook in 2016 as faster npm alternative
- Two major versions: Classic (v1) and Modern/Berry (v2+)
- Deterministic installs, workspaces, Plug'n'Play mode

**Lockfile:** `yarn.lock`
- Version 1: Custom text-based format
- Version 4+: YAML-like format for Berry/Modern
- Contains resolved versions and checksums

**Links:**
- Source Code (Classic): https://github.com/yarnpkg/yarn
- Source Code (Berry/Modern): https://github.com/yarnpkg/berry
- Documentation: https://yarnpkg.com/
- Lockfile Format: https://yarnpkg.com/configuration/yarnrc

### pnpm
- Created by Zoltan Kochan in 2017
- Uses content-addressable storage (single copy of each version on disk)
- Symlink-based node_modules structure
- Strict dependency isolation

**Lockfile:** `pnpm-lock.yaml`
- YAML format
- Multiple versions (5, 6, 9+)
- Optimized for pnpm's unique node_modules structure
- Includes dependency graph and package metadata

**Links:**
- Source Code: https://github.com/pnpm/pnpm
- Documentation: https://pnpm.io/
- Lockfile Format: https://pnpm.io/git#lockfiles

### Bun
- All-in-one JavaScript runtime and toolkit (2022+)
- Includes extremely fast package manager
- Written in Zig
- Focus on speed and developer experience

**Lockfile:** `bun.lockb`
- Binary format for speed and efficiency
- Optimized for fast parsing
- Contains dependency tree and checksums

**Links:**
- Source Code: https://github.com/oven-sh/bun
- Documentation: https://bun.sh/docs/cli/install
- Lockfile Format: https://bun.sh/docs/install/lockfile

## Additional Resources

- [npm CLI Commands](https://docs.npmjs.com/cli/v10/commands)
- [Yarn Workspaces](https://yarnpkg.com/features/workspaces)
- [pnpm Workspace](https://pnpm.io/workspaces)
