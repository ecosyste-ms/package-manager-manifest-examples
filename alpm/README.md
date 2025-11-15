# alpm - Arch Linux Package Manager

## Overview

ALPM (Arch Linux Package Manager) is the package management library used by pacman, the package manager for Arch Linux and derivatives (Manjaro, EndeavourOS, etc.). Packages are built using PKGBUILD scripts.

**PURL Type:** `alpm`

**Registry:** https://archlinux.org/packages/

## File Types

### Manifest/Build Files

- **PKGBUILD** - Package build script
  - Bash script format
  - Package metadata as variables
  - Build functions
  - Dependencies and checksums

### Package Info

- **.PKGINFO** - Package metadata (in built .pkg.tar.zst)
  - Key-value format
  - Extracted from PKGBUILD

## Example Files

| Filename | Type | Source | Features Demonstrated |
|----------|------|--------|----------------------|
| `PKGBUILD` | Build Script | Created | Complete package definition with all functions |

## Package Manager

### pacman (with libalpm)

- Package manager for Arch Linux (2002+)
- Simple, fast, powerful
- No dependency resolution complications (explicit)
- Rolling release model

**Manifest:** `PKGBUILD`
- Bash script
- Metadata variables
- Build functions

**Lockfile:** None (system state in pacman database)

**Links:**
- Source Code: https://gitlab.archlinux.org/pacman/pacman
- Documentation: https://wiki.archlinux.org/title/Pacman
- PKGBUILD: https://wiki.archlinux.org/title/PKGBUILD
- AUR: https://aur.archlinux.org/

## Key Features

### PKGBUILD Format

```bash
# Maintainer: Your Name <email@example.com>
# Contributor: Another Person <person@example.com>

pkgname=my-package
pkgver=1.2.3
pkgrel=1
epoch=0
pkgdesc="A brief description of the package"
arch=('x86_64' 'aarch64')
url="https://example.com"
license=('MIT')
groups=('group-name')

depends=('glibc' 'gcc-libs' 'openssl>=3.0')
makedepends=('cmake' 'git' 'rust')
checkdepends=('python-pytest')
optdepends=(
    'python: for Python bindings'
    'ruby: for additional scripts'
)

provides=('my-package-git')
conflicts=('my-package-git' 'old-package')
replaces=('old-package')

backup=('etc/my-package/config.conf')
options=('!strip' '!docs')
install=my-package.install

source=(
    "https://example.com/releases/$pkgname-$pkgver.tar.gz"
    "my-package.service"
    "fix-build.patch"
)

sha256sums=(
    'abc123...'
    'def456...'
    'ghi789...'
)

prepare() {
    cd "$pkgname-$pkgver"
    patch -p1 < "$srcdir/fix-build.patch"
}

build() {
    cd "$pkgname-$pkgver"
    cmake -B build \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build build
}

check() {
    cd "$pkgname-$pkgver"
    cmake --build build --target test
}

package() {
    cd "$pkgname-$pkgver"
    DESTDIR="$pkgdir" cmake --install build
    install -Dm644 "$srcdir/my-package.service" \
        "$pkgdir/usr/lib/systemd/system/my-package.service"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
```

### Version Format

- **pkgver** - Upstream version (1.2.3)
- **pkgrel** - Package release (1, 2, 3...)
- **epoch** - Version epoch for ordering (optional)

Full version: `[epoch:]pkgver-pkgrel`

### Architecture

```bash
arch=('x86_64')           # 64-bit x86
arch=('any')              # Architecture-independent
arch=('x86_64' 'aarch64') # Multiple architectures
arch=('i686')             # 32-bit x86
```

### Dependencies

```bash
# Runtime dependencies
depends=(
    'glibc'
    'python>=3.10'
    'qt6-base'
)

# Build-time dependencies
makedepends=(
    'cmake'
    'rust'
    'go'
)

# Test dependencies
checkdepends=(
    'python-pytest'
)

# Optional dependencies
optdepends=(
    'cuda: for GPU acceleration'
    'ffmpeg: for video support'
)
```

### Version Constraints

```bash
depends=(
    'package'           # Any version
    'package>=1.0'      # Minimum version
    'package<=2.0'      # Maximum version
    'package=1.5'       # Exact version
    'package>1.0'       # Greater than
    'package<2.0'       # Less than
)
```

### Package Relations

```bash
# Provides virtual package
provides=('java-runtime' 'jre')

# Conflicts with other packages
conflicts=('java-runtime-common' 'jdk8-openjdk')

# Replaces old packages
replaces=('old-package-name')
```

### Source Types

```bash
source=(
    # Tarball
    "https://example.com/$pkgname-$pkgver.tar.gz"

    # Git repository
    "git+https://github.com/user/repo.git#tag=$pkgver"

    # Local file
    "config.conf"
    "systemd.service"

    # Git with commit
    "git+https://github.com/user/repo.git#commit=abc123"
)
```

### Checksums

```bash
# SHA-256 (recommended)
sha256sums=('abc123...')

# SHA-512
sha512sums=('def456...')

# MD5 (deprecated)
md5sums=('ghi789...')

# Skip verification (discouraged)
sha256sums=('SKIP')
```

### Options

```bash
options=(
    '!strip'      # Don't strip binaries
    '!docs'       # Don't compress docs
    '!libtool'    # Remove libtool files
    '!staticlibs' # Remove static libraries
    '!emptydirs'  # Remove empty directories
    'ccache'      # Use ccache
    'debug'       # Keep debug symbols
)
```

### Install Scripts

**my-package.install:**
```bash
post_install() {
    echo "Package installed, run 'my-package --help'"
    systemctl daemon-reload
}

post_upgrade() {
    echo "Package upgraded to version $1"
}

pre_remove() {
    systemctl stop my-package.service
}

post_remove() {
    echo "Package removed"
}
```

### Split Packages

Create multiple packages from one PKGBUILD:

```bash
pkgbase=mypackage
pkgname=('mypackage' 'mypackage-cli')

package_mypackage() {
    pkgdesc="Main package"
    depends=('glibc')

    cd "$pkgbase-$pkgver"
    make DESTDIR="$pkgdir" install-lib
}

package_mypackage-cli() {
    pkgdesc="Command-line tools"
    depends=('mypackage')

    cd "$pkgbase-$pkgver"
    make DESTDIR="$pkgdir" install-bin
}
```

### VCS Packages (AUR)

Git packages with dynamic versions:

```bash
pkgname=package-git
pkgver=r123.abc1234
pkgrel=1

pkgver() {
    cd "$srcdir/$pkgname"
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}
```

## Common Commands

**Package Management:**
- `pacman -S package` - Install package
- `pacman -R package` - Remove package
- `pacman -Rs package` - Remove with dependencies
- `pacman -Syu` - Full system upgrade
- `pacman -Ss query` - Search packages
- `pacman -Si package` - Show package info
- `pacman -Q` - List installed packages
- `pacman -Ql package` - List files in package

**AUR Helpers:**
- `yay -S package` - Install from AUR
- `paru -S package` - Install from AUR

**Building:**
- `makepkg` - Build package
- `makepkg -si` - Build and install
- `makepkg -g` - Generate checksums
- `updpkgsums` - Update checksums

## AUR (Arch User Repository)

Community-maintained package repository:
- User-submitted PKGBUILDs
- Not officially supported
- Build from source
- Access via AUR helpers (yay, paru)

## Additional Resources

- [Arch Wiki - PKGBUILD](https://wiki.archlinux.org/title/PKGBUILD)
- [Arch Wiki - Creating Packages](https://wiki.archlinux.org/title/Creating_packages)
- [Arch Wiki - makepkg](https://wiki.archlinux.org/title/Makepkg)
- [AUR](https://aur.archlinux.org/)
- [Arch Package Search](https://archlinux.org/packages/)
