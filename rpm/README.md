# rpm - Red Hat Package Manager

## Overview

RPM (Red Hat Package Manager) is the package management system used by Red Hat Enterprise Linux, Fedora, CentOS, openSUSE, and other Linux distributions. RPM packages contain software and metadata for installation.

**PURL Type:** `rpm`

**Registry:** Distribution-specific (Red Hat repos, Fedora repos, etc.)

## File Types

### Manifest/Spec Files

- **.spec** - RPM specification file
  - Defines how to build an RPM package
  - Package metadata
  - Dependencies
  - Build instructions
  - File lists
  - Changelog

### Package Files

- **.rpm** - Binary package archive
  - Contains metadata and files
  - CPIO archive with metadata header

## Example Files

| Filename | Type | Source | Features Demonstrated |
|----------|------|--------|----------------------|
| `example.spec` | Spec File | Created | Complete spec with metadata, dependencies, build steps |

## Package Manager

### DNF/YUM (with RPM)

- **DNF** - Modern package manager (Fedora 22+)
- **YUM** - Legacy package manager
- **RPM** - Low-level package tool

**Manifest:** `.spec` file
- Custom format
- Package metadata and build instructions
- Dependency declarations
- Scriptlets for install/uninstall

**Lockfile:** None (system state in RPM database)

**Links:**
- RPM Documentation: https://rpm.org/
- Fedora Packaging Guide: https://docs.fedoraproject.org/en-US/packaging-guidelines/
- Spec File Format: https://rpm-software-management.github.io/rpm/manual/spec.html
- DNF Documentation: https://dnf.readthedocs.io/

## Key Features

### Spec File Format

```spec
Name:           my-package
Version:        1.2.3
Release:        1%{?dist}
Summary:        A brief package summary

License:        MIT
URL:            https://example.com
Source0:        https://example.com/%{name}-%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  pkgconfig(openssl)

Requires:       glibc >= 2.34
Requires:       bash
Requires(post): systemd
Requires(preun): systemd

%description
This is a longer description of the package.
It can span multiple lines and should describe
what the package does.

%prep
%autosetup

%build
%configure
%make_build

%install
%make_install

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%files
%license LICENSE
%doc README.md CHANGELOG.md
%{_bindir}/%{name}
%{_mandir}/man1/%{name}.1*
%config(noreplace) %{_sysconfdir}/%{name}.conf

%changelog
* Sat Nov 15 2025 Your Name <email@example.com> - 1.2.3-1
- Update to 1.2.3
- Fixed bug XYZ

* Mon Oct 01 2025 Your Name <email@example.com> - 1.2.2-1
- Initial package
```

### Version Format

**Version:** `Version-Release`
- Version: Upstream version (1.2.3)
- Release: Package revision (1, 2, etc.)
- Dist tag: Distribution (%{?dist} expands to .el9, .fc39, etc.)

Example: `1.2.3-1.el9`

### Dependency Types

**Requires:** Runtime dependencies
```spec
Requires: bash
Requires: glibc >= 2.34
Requires: /usr/bin/python3
```

**BuildRequires:** Build-time dependencies
```spec
BuildRequires: gcc
BuildRequires: make
BuildRequires: cmake >= 3.0
```

**Provides:** Virtual packages provided
```spec
Provides: web-server
Provides: bundled(jquery) = 3.6.0
```

**Conflicts:** Incompatible packages
```spec
Conflicts: old-package
Conflicts: incompatible-tool < 2.0
```

**Obsoletes:** Replaces old packages
```spec
Obsoletes: old-name < 2.0
```

**Recommends/Suggests:** Optional dependencies (weak dependencies)
```spec
Recommends: recommended-tool
Suggests: optional-plugin
```

### Version Operators

- `>=` - Greater than or equal
- `<=` - Less than or equal
- `=`  - Equal to
- `<`  - Less than
- `>`  - Greater than

### Macros

RPM uses macros extensively:

```spec
%{name}           # Package name
%{version}        # Version
%{_bindir}        # /usr/bin
%{_libdir}        # /usr/lib64 or /usr/lib
%{_sysconfdir}    # /etc
%{_datadir}       # /usr/share
%{_mandir}        # /usr/share/man
%{?dist}          # Distribution tag
```

### Scriptlets

Run commands during package lifecycle:

```spec
%pre
# Before installation
echo "Installing %{name}..."

%post
# After installation
systemctl daemon-reload

%preun
# Before uninstallation
systemctl stop %{name}.service

%postun
# After uninstallation
systemctl daemon-reload
```

### File Sections

```spec
%files
# Documentation
%doc README.md
%license LICENSE

# Config files
%config(noreplace) %{_sysconfdir}/%{name}.conf

# Executables
%{_bindir}/%{name}

# Libraries
%{_libdir}/lib%{name}.so.*

# Directories
%dir %{_datadir}/%{name}

# Attributes
%attr(0755, root, root) %{_bindir}/%{name}
```

### Subpackages

```spec
%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}

%description devel
Development headers and libraries for %{name}.

%files devel
%{_includedir}/%{name}/
%{_libdir}/lib%{name}.so
%{_libdir}/pkgconfig/%{name}.pc
```

### Conditionals

```spec
# Distribution conditionals
%if 0%{?fedora} >= 39
BuildRequires: new-package
%else
BuildRequires: old-package
%endif

# Architecture conditionals
%ifarch x86_64
Requires: specific-x86-64-lib
%endif
```

## Common Commands

**DNF/YUM:**
- `dnf install package` - Install package
- `dnf remove package` - Remove package
- `dnf update` - Update packages
- `dnf search query` - Search packages
- `dnf info package` - Show package info
- `dnf list installed` - List installed

**RPM:**
- `rpm -i package.rpm` - Install package
- `rpm -U package.rpm` - Upgrade package
- `rpm -e package` - Erase/remove package
- `rpm -q package` - Query if installed
- `rpm -qa` - List all installed
- `rpm -ql package` - List files in package
- `rpm -qf /path/file` - Find package owning file

**Building:**
- `rpmbuild -ba spec.spec` - Build binary and source RPMs
- `rpmbuild -bb spec.spec` - Build binary RPM only
- `rpmdev-newspec package` - Create new spec template
- `spectool -g spec.spec` - Download sources

## Repository Configuration

`/etc/yum.repos.d/example.repo`:
```ini
[example-repo]
name=Example Repository
baseurl=https://example.com/rpm/el$releasever/$basearch/
enabled=1
gpgcheck=1
gpgkey=https://example.com/RPM-GPG-KEY
```

## Additional Resources

- [RPM Packaging Guide](https://rpm-packaging-guide.github.io/)
- [Fedora Packaging Guidelines](https://docs.fedoraproject.org/en-US/packaging-guidelines/)
- [Maximum RPM](http://ftp.rpm.org/max-rpm/)
- [RPM Spec File Reference](https://rpm-software-management.github.io/rpm/manual/spec.html)
