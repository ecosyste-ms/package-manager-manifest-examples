Name:           example-package
Version:        1.0
Release:        1%{?dist}
Summary:        An example RPM package

License:        MIT
URL:            https://example.com
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  make
Requires:       glibc >= 2.34
Requires:       openssl >= 3.0

%description
This is an example RPM package that demonstrates
the spec file format for Red Hat-based distributions.

%prep
%setup -q

%build
make %{?_smp_mflags}

%install
rm -rf $RPM_BUILD_ROOT
make install DESTDIR=$RPM_BUILD_ROOT

%files
%license LICENSE
%doc README.md
/usr/bin/example
/usr/share/man/man1/example.1.gz

%changelog
* Sat Nov 15 2025 Your Name <email@example.com> - 1.0-1
- Initial package

