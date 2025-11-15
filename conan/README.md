# conan - C/C++ Package Manager

## Overview

Conan is a decentralized, open-source package manager for C and C++. It works with any build system and is particularly popular for managing C++ dependencies in cross-platform projects.

**PURL Type:** `conan`

**Registry:** https://conan.io/center/

## File Types

### Manifest Files

- **conanfile.txt** - Simple dependency declaration
  - INI-like format
  - Lists requirements and options
  - Generators for build systems
  - Import rules

- **conanfile.py** - Python-based manifest
  - Full-featured Python class
  - Advanced dependency logic
  - Custom build steps
  - Package creation

### Lockfiles

- **conan.lock** - Conan lockfile
  - JSON format
  - Exact package revisions
  - Full dependency graph
  - Build requirements

## Example Files

| Filename | Type | Source | Features Demonstrated |
|----------|------|--------|----------------------|
| `conanfile.txt` | Manifest | Created | Basic requirements with options and generators |
| `conanfile-boost.py` | Manifest | [conan-center-index](https://github.com/conan-io/conan-center-index) | Boost package recipe |

## Package Manager

### Conan

- Modern C/C++ package manager (2016+)
- Decentralized with multiple remotes
- Binary package management
- Cross-platform support

**Manifest:** `conanfile.txt` or `conanfile.py`
- conanfile.txt: Simple INI format
- conanfile.py: Python class with full control

**Lockfile:** `conan.lock`
- JSON format
- Package revisions and checksums
- Full graph resolution

**Links:**
- Source Code: https://github.com/conan-io/conan
- Documentation: https://docs.conan.io/
- Conan Center: https://conan.io/center/
- Package Reference: https://docs.conan.io/2/reference/conanfile.html

## Key Features

### conanfile.txt Format

```ini
[requires]
fmt/9.1.0
spdlog/1.11.0
boost/1.80.0

[tool_requires]
cmake/3.25.0

[generators]
CMakeDeps
CMakeToolchain

[options]
boost:shared=True
fmt:header_only=False

[imports]
bin, *.dll -> ./bin
lib, *.dylib* -> ./bin
```

### conanfile.py Format

```python
from conan import ConanFile
from conan.tools.cmake import CMake, cmake_layout

class MyProjectConan(ConanFile):
    name = "myproject"
    version = "1.0"

    settings = "os", "compiler", "build_type", "arch"
    options = {"shared": [True, False]}
    default_options = {"shared": False}

    generators = "CMakeDeps", "CMakeToolchain"

    def requirements(self):
        self.requires("boost/1.80.0")
        self.requires("openssl/3.0.0")

    def build_requirements(self):
        self.tool_requires("cmake/3.25.0")

    def layout(self):
        cmake_layout(self)

    def build(self):
        cmake = CMake(self)
        cmake.configure()
        cmake.build()

    def package(self):
        cmake = CMake(self)
        cmake.install()
```

### Version Ranges

```python
def requirements(self):
    # Exact version
    self.requires("fmt/9.1.0")

    # Version ranges
    self.requires("boost/[>=1.75 <1.81]")

    # Loose requirements
    self.requires("zlib/[~1.2]")  # >=1.2 <1.3
```

### Package Options

```ini
[options]
boost:shared=True
boost:without_test=True
openssl:shared=False
```

### Generators

Common generators for build systems:
- `CMakeDeps` - CMake dependencies
- `CMakeToolchain` - CMake toolchain
- `MSBuildDeps` - Visual Studio
- `AutotoolsDeps` - Autotools
- `BazelDeps` - Bazel
- `MesonToolchain` - Meson

### Settings

Platform and compiler settings:

```python
settings = "os", "arch", "compiler", "build_type"

# Profiles define settings
# ~/.conan2/profiles/default
[settings]
os=Linux
arch=x86_64
compiler=gcc
compiler.version=11
compiler.libcxx=libstdc++11
build_type=Release
```

### conan.lock Format

```json
{
 "version": "0.5",
 "requires": [
  "boost/1.80.0#revision",
  "zlib/1.2.13#revision"
 ],
 "build_requires": [],
 "python_requires": []
}
```

## Common Commands

**Installing:**
- `conan install .` - Install dependencies
- `conan install . --build=missing` - Build missing binaries
- `conan install . -pr=profile` - Use specific profile

**Creating:**
- `conan create .` - Create package
- `conan export .` - Export recipe

**Building:**
- `conan build .` - Build package locally

**Searching:**
- `conan search <package>` - Search packages
- `conan search <package> -r=conancenter` - Search remote

**Configuration:**
- `conan profile detect` - Auto-detect profile
- `conan profile show` - Show current profile
- `conan remote list` - List remotes

## Additional Resources

- [Conan Documentation](https://docs.conan.io/)
- [Conan Center Index](https://github.com/conan-io/conan-center-index)
- [Creating Packages](https://docs.conan.io/2/tutorial/creating_packages.html)
- [Conan Center](https://conan.io/center/)
