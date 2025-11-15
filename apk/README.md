# apk - Alpine Package Manager

## Overview

APK (Alpine Package Keeper) is the package manager for Alpine Linux, a security-oriented, lightweight Linux distribution. Alpine is popular for Docker containers due to its small size.

**PURL Type:** `apk`

**Registry:** https://pkgs.alpinelinux.org/

## File Types

### Manifest/Build Files

- **APKBUILD** - Package build script
  - Shell script format
  - Package metadata variables
  - Build and package functions
  - Dependencies and checksums

## Example Files

| Filename | Type | Source | Features Demonstrated |
|----------|------|--------|----------------------|
| `APKBUILD` | Build Script | Created | Complete package definition with build steps |

## Package Manager

### apk (Alpine Package Keeper)

- Lightweight package manager for Alpine Linux
- Fast dependency resolution
- Small package sizes
- Security-focused

**Manifest:** `APKBUILD`
- Shell script format
- Metadata as variables
- Build/package functions

**Lockfile:** None (system state in APK database)

**Links:**
- Source Code: https://gitlab.alpinelinux.org/alpine/apk-tools
- Documentation: https://wiki.alpinelinux.org/wiki/Alpine_Package_Keeper
- APKBUILD Reference: https://wiki.alpinelinux.org/wiki/APKBUILD_Reference
- Package Search: https://pkgs.alpinelinux.org/

## Key Features

### APKBUILD Format

```sh
# Contributor: Your Name <email@example.com>
# Maintainer: Your Name <email@example.com>
pkgname=my-package
pkgver=1.2.3
pkgrel=0
pkgdesc="Brief description of the package"
url="https://example.com"
arch="all"
license="MIT"
depends="musl"
makedepends="gcc make cmake"
checkdepends="py3-pytest"
install="$pkgname.pre-install $pkgname.post-install"
subpackages="$pkgname-dev $pkgname-doc"
source="https://example.com/releases/$pkgname-$pkgver.tar.gz
        fix-build.patch
        "
builddir="$srcdir/$pkgname-$pkgver"
options="!check"  # Disable tests

prepare() {
    default_prepare
    # Custom preparation steps
}

build() {
    cd "$builddir"
    ./configure \
        --prefix=/usr \
        --sysconfdir=/etc
    make
}

check() {
    cd "$builddir"
    make test
}

package() {
    cd "$builddir"
    make DESTDIR="$pkgdir" install
}

dev() {
    default_dev
    # Additional dev package files
}

sha512sums="
abc123...  my-package-1.2.3.tar.gz
def456...  fix-build.patch
"
```

### Architecture

```sh
arch="all"              # Architecture-independent
arch="x86_64"           # Specific architecture
arch="x86_64 aarch64"   # Multiple architectures
arch="noarch"           # No arch (shell scripts, etc.)
```

### Dependencies

```sh
# Runtime dependencies
depends="
    musl
    libssl3
    python3
    so:libc.musl-x86_64.so.1
    "

# Build dependencies
makedepends="
    gcc
    make
    cmake
    openssl-dev
    "

# Test dependencies
checkdepends="
    py3-pytest
    bash
    "
```

### Dependency Types

- **Library (so:):** `so:libc.musl-x86_64.so.1`
- **Package:** `python3`
- **Command (cmd:):** `cmd:git`
- **Package Config (pc:):** `pc:openssl`
- **Version:** `python3>=3.10`

### Subpackages

```sh
subpackages="
    $pkgname-dev
    $pkgname-doc
    $pkgname-libs
    $pkgname-openrc
    "

# Custom subpackage
subpackages="$subpackages $pkgname-extra:_extra"

_extra() {
    pkgdesc="Extra components"
    depends="$pkgname=$pkgver-r$pkgrel"

    mkdir -p "$subpkgdir"/usr/share/$pkgname
    mv "$pkgdir"/usr/share/$pkgname/extra \
        "$subpkgdir"/usr/share/$pkgname/
}
```

### Install Scripts

Scriptlets in separate files:

**pkgname.pre-install:**
```sh
#!/bin/sh
adduser -D -H -s /sbin/nologin myuser 2>/dev/null
exit 0
```

**pkgname.post-install:**
```sh
#!/bin/sh
rc-update add myservice default
exit 0
```

### Options

```sh
# Disable tests
options="!check"

# Don't strip binaries
options="!strip"

# Don't generate docs
options="!docs"

# Multiple options
options="!check !strip"
```

### Checksums

```sh
# SHA-512 (recommended)
sha512sums="
abc123...  source.tar.gz
def456...  patch.patch
"

# SHA-256
sha256sums="..."

# No verification (discouraged)
sha512sums="SKIP"
```

### Functions

Required functions:
- **prepare()** - Prepare source (apply patches)
- **build()** - Compile software
- **check()** - Run tests
- **package()** - Install into $pkgdir

Helper functions:
- **default_prepare** - Default patch application
- **default_build** - Default build (./configure && make)
- **default_check** - Default test (make check)

### Source Handling

```sh
source="
    https://example.com/$pkgname-$pkgver.tar.gz
    $pkgname.initd
    $pkgname.confd
    fix-musl.patch
    "
```

## Common Commands

**Package Management:**
- `apk add package` - Install package
- `apk del package` - Remove package
- `apk update` - Update repository indexes
- `apk upgrade` - Upgrade packages
- `apk search query` - Search packages
- `apk info package` - Show package info
- `apk list -I` - List installed packages

**Repository Management:**
- `apk update` - Update indexes
- `apk cache clean` - Clean cache

**Building:**
- `abuild -r` - Build package
- `abuild checksum` - Generate checksums
- `abuild -F fetch` - Fetch sources
- `newapkbuild package` - Create new APKBUILD

## Repository Configuration

`/etc/apk/repositories`:
```
https://dl-cdn.alpinelinux.org/alpine/v3.18/main
https://dl-cdn.alpinelinux.org/alpine/v3.18/community
@edge https://dl-cdn.alpinelinux.org/alpine/edge/main
```

## Additional Resources

- [Alpine Linux Wiki](https://wiki.alpinelinux.org/)
- [APKBUILD Reference](https://wiki.alpinelinux.org/wiki/APKBUILD_Reference)
- [Creating Packages](https://wiki.alpinelinux.org/wiki/Creating_an_Alpine_package)
- [APK Specification](https://wiki.alpinelinux.org/wiki/Apk_spec)
