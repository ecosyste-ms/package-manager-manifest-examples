# conda - Package Manager for Scientific Computing

## Overview

Conda is an open-source package management system and environment management system for installing multiple versions of software packages and their dependencies. While often associated with Python, Conda is language-agnostic and widely used in data science and scientific computing.

**PURL Type:** `conda`

**Registry:** https://anaconda.org/

## File Types

### Manifest Files

- **environment.yml** - Conda environment specification
  - YAML format
  - Environment name
  - Channel specifications
  - Package dependencies
  - pip dependencies (mixed)

- **meta.yaml** - Conda package recipe
  - Used for building conda packages
  - Package metadata and build instructions

### Lockfiles

- **conda-lock.yml** - Conda lock file (via conda-lock tool)
  - Cross-platform lock files
  - Exact versions with hashes

## Example Files

| Filename | Type | Source | Features Demonstrated |
|----------|------|--------|----------------------|
| `environment.yml` | Environment | Created | Basic environment with conda and pip packages |

## Package Manager

### Conda

- Cross-platform package manager (2012+)
- Language-agnostic (Python, R, C/C++, etc.)
- Environment management built-in
- Binary package distribution

**Manifest:** `environment.yml`
- YAML format
- Specifies environment configuration
- Channels and dependencies
- Can include pip packages

**Lockfile:** `conda-lock.yml` (via conda-lock)
- YAML format with full resolution
- Platform-specific locks

**Links:**
- Source Code: https://github.com/conda/conda
- Documentation: https://docs.conda.io/
- Anaconda Cloud: https://anaconda.org/
- environment.yml: https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html

## Key Features

### environment.yml Format

```yaml
name: myproject
channels:
  - conda-forge
  - defaults
  - bioconda

dependencies:
  - python=3.10
  - numpy>=1.20
  - pandas
  - scipy
  - matplotlib
  - jupyter
  - pip
  - pip:
    - requests>=2.28
    - flask
    - custom-package

variables:
  VAR_NAME: value
```

### Channels

Conda channels are package repositories:

```yaml
channels:
  - conda-forge  # Community-led collection
  - defaults     # Anaconda's default channel
  - bioconda     # Bioinformatics packages
  - pytorch      # PyTorch packages
```

### Version Specifiers

```yaml
dependencies:
  - python=3.10          # Exact version
  - numpy>=1.20          # Minimum version
  - pandas<2.0           # Maximum version
  - scipy>=1.5,<1.10     # Range
  - matplotlib=3.5.*     # Wildcard
```

### Mixed Dependencies

Conda can mix conda and pip packages:

```yaml
dependencies:
  - python=3.10
  - numpy  # from conda
  - pip:
    - tensorflow  # from pip
```

### Platform-Specific

```yaml
name: cross-platform
dependencies:
  - python=3.10
  - sel(linux): gxx_linux-64
  - sel(osx): clang_osx-64
  - sel(win): vs2017_win-64
```

### conda-lock Format

```yaml
# conda-lock.yml
version: 1
metadata:
  channels:
    - conda-forge
  platforms:
    - linux-64
    - osx-64
    - win-64

package:
  - name: numpy
    version: 1.23.5
    manager: conda
    platform: linux-64
    url: https://conda.anaconda.org/conda-forge/...
    hash:
      md5: abc123...
      sha256: def456...
```

## Common Commands

**Environment Management:**
- `conda env create -f environment.yml` - Create environment
- `conda env update -f environment.yml` - Update environment
- `conda env export > environment.yml` - Export environment
- `conda env list` - List environments
- `conda env remove -n myenv` - Remove environment

**Package Management:**
- `conda install package` - Install package
- `conda remove package` - Remove package
- `conda update package` - Update package
- `conda search package` - Search packages
- `conda list` - List installed packages

**Channel Management:**
- `conda config --add channels conda-forge` - Add channel
- `conda config --show channels` - Show channels

**Locking (with conda-lock):**
- `conda-lock -f environment.yml` - Generate lock file
- `conda-lock install conda-lock.yml` - Install from lock

## Conda vs Mamba

Mamba is a faster reimplementation of conda:

```bash
# Install with mamba (faster)
mamba install package

# Create environment with mamba
mamba env create -f environment.yml
```

Compatible with conda environments and packages.

## Additional Resources

- [Conda Documentation](https://docs.conda.io/)
- [Managing Environments](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html)
- [Conda Forge](https://conda-forge.org/)
- [conda-lock](https://github.com/conda/conda-lock)
- [Mamba](https://mamba.readthedocs.io/)
