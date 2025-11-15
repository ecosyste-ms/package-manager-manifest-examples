# deb - Debian Package Format

## Overview

The Debian package format (.deb) is used by Debian, Ubuntu, and other Debian-based Linux distributions. It provides a standardized way to distribute software with metadata and dependency information.

**PURL Type:** `deb`

**Registry:** Distribution-specific (Debian repos, Ubuntu repos, PPAs)

## File Types

### Manifest/Metadata Files

- **control** - Package metadata file
  - Located in debian/control for source packages
  - RFC 822-like format (field: value)
  - Package name, version, dependencies
  - Maintainer information

- **debian/control** - Source package control
  - Source package metadata
  - Binary package definitions
  - Build dependencies

### Package Files

- **.deb** - Binary package archive
  - Contains control tarball and data tarball
  - Metadata + files to install

## Example Files

| Filename | Type | Source | Features Demonstrated |
|----------|------|--------|----------------------|
| `control` | Metadata | Created | Basic package metadata with dependencies |

## Package Manager

### APT (Advanced Package Tool)

- Primary package manager for Debian-based systems
- Handles dependencies automatically
- Repository-based distribution

**Manifest:** `control` file
- RFC 822 format
- Package metadata
- Dependencies and conflicts

**Lockfile:** None (system state managed by dpkg database)

**Links:**
- Debian Policy: https://www.debian.org/doc/debian-policy/
- APT Documentation: https://wiki.debian.org/Apt
- dpkg Manual: https://manpages.debian.org/dpkg
- Debian Control Format: https://www.debian.org/doc/debian-policy/ch-controlfields.html

## Key Features

### control File Format

```
Package: my-package
Version: 1.2.3-1
Section: utils
Priority: optional
Architecture: amd64
Depends: libc6 (>= 2.34), libssl3 (>= 3.0.0), python3
Recommends: my-package-plugins
Suggests: my-package-docs
Conflicts: old-package
Replaces: old-package
Provides: some-interface
Maintainer: Your Name <email@example.com>
Description: One-line description
 Extended description can span
 multiple lines. Each line must
 start with a space.
Homepage: https://example.com
```

### Version Format

Format: `[epoch:]upstream_version[-debian_revision]`

Examples:
- `1.2.3` - Simple version
- `1.2.3-1` - With Debian revision
- `2:1.2.3-1` - With epoch (for version resets)

### Dependency Relations

**Depends:** Required dependencies
```
Depends: libc6 (>= 2.34), libssl3 (>= 3.0.0)
```

**Recommends:** Strongly recommended but not required
```
Recommends: my-package-plugins, optional-tools
```

**Suggests:** Optional enhancements
```
Suggests: documentation, examples
```

**Conflicts:** Cannot coexist
```
Conflicts: old-version, incompatible-package
```

**Replaces:** Replaces files from other packages
```
Replaces: old-package (<< 2.0)
```

**Provides:** Provides virtual package
```
Provides: mail-transport-agent
```

**Breaks:** Incompatible with
```
Breaks: broken-package (<< 1.5)
```

### Version Operators

- `>>`  - Strictly later
- `<<`  - Strictly earlier
- `>=`  - Later or equal
- `<=`  - Earlier or equal
- `=`   - Exactly equal

### Architecture

```
Architecture: amd64
Architecture: all  # Architecture-independent
Architecture: any  # Any architecture
```

Common architectures:
- `amd64` - 64-bit x86
- `i386` - 32-bit x86
- `arm64` - 64-bit ARM
- `armhf` - 32-bit ARM

### Source Package Control

```
Source: my-package
Section: utils
Priority: optional
Maintainer: Your Name <email@example.com>
Build-Depends: debhelper (>= 13),
               python3-dev,
               libssl-dev
Standards-Version: 4.6.0
Homepage: https://example.com

Package: my-package
Architecture: any
Depends: ${shlibs:Depends}, ${misc:Depends}
Description: Short description
 Long description here.
```

### Priority Levels

- `required` - Essential for system
- `important` - Common utilities
- `standard` - Standard system
- `optional` - Most packages (default)
- `extra` - Conflicts or specialized

### Sections

Common sections:
- `admin` - System administration
- `devel` - Development
- `libs` - Libraries
- `net` - Networking
- `utils` - Utilities
- `web` - Web applications

## Common Commands

**Package Management (APT):**
- `apt install package` - Install package
- `apt remove package` - Remove package
- `apt update` - Update package lists
- `apt upgrade` - Upgrade packages
- `apt search query` - Search packages
- `apt show package` - Show package info

**Low-level (dpkg):**
- `dpkg -i package.deb` - Install .deb file
- `dpkg -r package` - Remove package
- `dpkg -l` - List installed packages
- `dpkg -L package` - List files in package
- `dpkg -S /path/file` - Find package owning file

**Building:**
- `dpkg-buildpackage` - Build package
- `debuild` - Build with lintian checks
- `apt source package` - Download source

## Repository Configuration

`/etc/apt/sources.list`:
```
deb http://deb.debian.org/debian bookworm main contrib non-free
deb http://security.debian.org/debian-security bookworm-security main
deb http://deb.debian.org/debian bookworm-updates main
```

## Additional Resources

- [Debian Policy Manual](https://www.debian.org/doc/debian-policy/)
- [Control Fields](https://www.debian.org/doc/debian-policy/ch-controlfields.html)
- [Package Relationships](https://www.debian.org/doc/debian-policy/ch-relationships.html)
- [Debian New Maintainers' Guide](https://www.debian.org/doc/manuals/maint-guide/)
- [APT Documentation](https://wiki.debian.org/Apt)
