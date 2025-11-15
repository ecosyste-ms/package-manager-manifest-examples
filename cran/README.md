# cran - R Package Repository

## Overview

CRAN (Comprehensive R Archive Network) is the primary repository for R packages. R packages use a DESCRIPTION file for metadata and dependencies. Package management is handled through R's built-in install.packages() function and modern tools like renv and pak.

**PURL Type:** `cran`

**Registry:** https://cran.r-project.org/

## File Types

### Manifest Files

- **DESCRIPTION** - R package metadata file
  - DCF (Debian Control File) format
  - Package name, version, authors
  - Dependencies (Depends, Imports, Suggests)
  - License and documentation
  - Collate order for source files

### Lockfiles

- **renv.lock** - renv lockfile (JSON)
  - Used by renv package manager
  - Records exact package versions
  - Repository sources

- **packrat.lock** - Packrat lockfile (DCF format, deprecated)
  - Predecessor to renv
  - Similar functionality

## Example Files

| Filename | Type | Source | Features Demonstrated |
|----------|------|--------|----------------------|
| `DESCRIPTION` | Manifest | [bibliothecary fixtures](https://github.com/ecosyste-ms/bibliothecary/blob/main/spec/fixtures/DESCRIPTION) | ggplot2 package with extensive dependencies and collate order |
| `DESCRIPTION-ggplot2` | Manifest | [tidyverse/ggplot2](https://github.com/tidyverse/ggplot2) | Popular visualization package |
| `DESCRIPTION-dplyr` | Manifest | [tidyverse/dplyr](https://github.com/tidyverse/dplyr) | Data manipulation package |

## Package Manager

### R Built-in + renv

- **install.packages()** - Built-in R function
- **renv** - Modern R environment manager (2019+)
- **pak** - Fast package installer
- **remotes** - Install from various sources

**Manifest:** `DESCRIPTION`
- DCF format (field: value)
- Package metadata
- Dependency declarations
- Build configuration

**Lockfile:** `renv.lock` (with renv)
- JSON format
- Exact versions and sources
- R version specification

**Links:**
- CRAN: https://cran.r-project.org/
- renv Source: https://github.com/rstudio/renv
- renv Documentation: https://rstudio.github.io/renv/
- Writing R Extensions: https://cran.r-project.org/doc/manuals/r-release/R-exts.html
- pak: https://pak.r-lib.org/

## Key Features

### DESCRIPTION Format

```
Package: mypackage
Type: Package
Title: What the Package Does (One Line, Title Case)
Version: 0.1.0
Authors@R: c(
    person("First", "Last", email = "first.last@example.com", role = c("aut", "cre")),
    person("Second", "Author", role = "aut"))
Description: More detailed description of what the package does.
    Can span multiple lines.
License: GPL-3
Encoding: UTF-8
LazyData: true
Depends:
    R (>= 3.5.0)
Imports:
    dplyr (>= 1.0.0),
    ggplot2,
    tidyr
Suggests:
    testthat (>= 3.0.0),
    knitr,
    rmarkdown
VignetteBuilder: knitr
RoxygenNote: 7.2.0
URL: https://github.com/user/mypackage
BugReports: https://github.com/user/mypackage/issues
```

### Dependency Types

- **Depends** - Attached when package loads (older style)
- **Imports** - Used but not attached (modern style)
- **Suggests** - Optional, for examples/tests
- **Enhances** - This package enhances those packages
- **LinkingTo** - C/C++ headers from other packages

### Version Constraints

```
Depends:
    R (>= 4.0.0)
Imports:
    dplyr (>= 1.0.0),
    ggplot2 (>= 3.3.0),
    tidyr (== 1.2.0)
```

### Author Roles

```
Authors@R: c(
    person("John", "Doe", role = c("aut", "cre"), email = "john@example.com"),
    person("Jane", "Smith", role = "aut"),
    person("Company", role = "cph"))
```

Roles:
- `aut` - Author
- `cre` - Creator/Maintainer
- `ctb` - Contributor
- `cph` - Copyright holder
- `fnd` - Funder

### renv.lock Format

```json
{
  "R": {
    "Version": "4.2.0",
    "Repositories": [
      {
        "Name": "CRAN",
        "URL": "https://cran.rstudio.com"
      }
    ]
  },
  "Packages": {
    "dplyr": {
      "Package": "dplyr",
      "Version": "1.0.10",
      "Source": "Repository",
      "Repository": "CRAN",
      "Hash": "539412282059f7f0c07481fd6f9b9ea"
    },
    "ggplot2": {
      "Package": "ggplot2",
      "Version": "3.4.0",
      "Source": "Repository",
      "Repository": "CRAN",
      "Hash": "fd2aaf7c28b9e3f07f1f67c95456e72"
    }
  }
}
```

## Common Commands

**Base R:**
- `install.packages("package")` - Install from CRAN
- `update.packages()` - Update packages
- `remove.packages("package")` - Remove package
- `library(package)` - Load package

**renv:**
- `renv::init()` - Initialize renv for project
- `renv::snapshot()` - Save current state
- `renv::restore()` - Restore from lockfile
- `renv::install("package")` - Install package
- `renv::update()` - Update packages
- `renv::status()` - Check project status

**remotes:**
- `remotes::install_github("user/repo")` - Install from GitHub
- `remotes::install_gitlab("user/repo")` - Install from GitLab
- `remotes::install_bitbucket("user/repo")` - Install from Bitbucket
- `remotes::install_url("https://...")` - Install from URL

## Additional Resources

- [CRAN](https://cran.r-project.org/)
- [Writing R Extensions](https://cran.r-project.org/doc/manuals/r-release/R-exts.html)
- [renv Documentation](https://rstudio.github.io/renv/)
- [R Packages Book](https://r-pkgs.org/)
- [pak Package](https://pak.r-lib.org/)
