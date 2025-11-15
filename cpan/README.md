# cpan - Perl Package Repository

## Overview

CPAN (Comprehensive Perl Archive Network) is the primary repository for Perl modules and distributions. It has been the backbone of the Perl ecosystem since 1995, containing over 200,000 modules.

**PURL Type:** `cpan`

**Registry:** https://metacpan.org/

## File Types

### Manifest Files

- **META.json** - Module metadata (JSON format)
  - CPAN Meta Spec v2
  - Package metadata
  - Prerequisites (dependencies)
  - Modern format (preferred)

- **META.yml** - Module metadata (YAML format)
  - CPAN Meta Spec v1.4 or v2
  - Legacy format still in use
  - Same information as META.json

- **Makefile.PL** - Build script (ExtUtils::MakeMaker)
  - Perl script generating Makefile
  - Traditional build system

- **Build.PL** - Build script (Module::Build)
  - Pure-Perl build system
  - Alternative to ExtUtils::MakeMaker

### Lockfiles

- **cpanfile.snapshot** - Carton snapshot
  - Exact versions with Carton
  - CPAN::Meta format

## Example Files

| Filename | Type | Source | Features Demonstrated |
|----------|------|--------|----------------------|
| `META.yml` | Metadata | Created | YAML metadata format with dependencies |
| `META.json` | Metadata | Created | Modern JSON metadata format |

## Package Managers

### cpanm (cpanminus)

- Lightweight CPAN client
- Fast, simple installation
- Minimal configuration

**Manifest:** `META.json` or `META.yml`
- Generated from Makefile.PL or Build.PL
- CPAN Meta Spec format

**Lockfile:** `cpanfile.snapshot` (with Carton)

**Links:**
- Source Code: https://github.com/miyagawa/cpanminus
- Documentation: https://metacpan.org/pod/App::cpanminus

### cpan

- Traditional CPAN client
- Interactive shell
- Bundled with Perl

**Links:**
- Documentation: https://perldoc.perl.org/cpan
- CPAN: https://www.cpan.org/

### Carton

- Dependency manager for Perl (like Bundler for Ruby)
- Uses cpanfile and cpanfile.snapshot

**Manifest:** `cpanfile`
- DSL for dependencies

**Lockfile:** `cpanfile.snapshot`

**Links:**
- Source Code: https://github.com/perl-carton/carton
- Documentation: https://metacpan.org/pod/Carton

### cpm

- Fast CPAN module installer
- Parallel downloads
- cpanfile support

**Links:**
- Source Code: https://github.com/skaji/cpm
- Documentation: https://metacpan.org/pod/App::cpm

## Key Features

### META.json Format

```json
{
   "name" : "My-Module",
   "version" : "1.23",
   "abstract" : "A brief description",
   "author" : [ "Your Name <email@example.com>" ],
   "license" : [ "perl_5" ],
   "dynamic_config" : 0,

   "prereqs" : {
      "runtime" : {
         "requires" : {
            "perl" : "5.008",
            "Moose" : "2.00",
            "DBI" : "1.643",
            "DBD::Pg" : "0"
         },
         "recommends" : {
            "JSON::XS" : "0"
         }
      },
      "build" : {
         "requires" : {
            "Module::Build" : "0.42"
         }
      },
      "test" : {
         "requires" : {
            "Test::More" : "0.88"
         }
      }
   },

   "resources" : {
      "homepage" : "https://example.com",
      "repository" : {
         "type" : "git",
         "url" : "https://github.com/user/My-Module.git",
         "web" : "https://github.com/user/My-Module"
      },
      "bugtracker" : {
         "web" : "https://github.com/user/My-Module/issues"
      }
   },

   "meta-spec" : {
      "version" : "2",
      "url" : "https://metacpan.org/pod/CPAN::Meta::Spec"
   }
}
```

### Prerequisites (Dependencies)

Phase types:
- **runtime** - Normal dependencies
- **build** - Build-time only
- **test** - Test-time only
- **configure** - Configure-time
- **develop** - Development only

Relationship types:
- **requires** - Required
- **recommends** - Recommended
- **suggests** - Suggested
- **conflicts** - Conflicts

### cpanfile Format

```perl
requires 'perl', '5.008001';

requires 'Moose', '2.00';
requires 'DBI';
requires 'JSON', '>= 4.00';

on 'test' => sub {
    requires 'Test::More', '0.88';
    requires 'Test::Exception';
};

on 'develop' => sub {
    requires 'Perl::Critic';
    requires 'Perl::Tidy';
};

recommends 'JSON::XS';
conflicts 'Bad::Module';
```

### Version Specifications

```perl
requires 'Module';                # Any version
requires 'Module', '1.00';        # Minimum version
requires 'Module', '>= 1.00';     # Minimum
requires 'Module', '== 1.00';     # Exact
requires 'Module', '!= 1.00';     # Not equal
requires 'Module', '>= 1.00, < 2.00';  # Range
```

### Makefile.PL

```perl
use ExtUtils::MakeMaker;

WriteMakefile(
    NAME             => 'My::Module',
    VERSION_FROM     => 'lib/My/Module.pm',
    ABSTRACT_FROM    => 'lib/My/Module.pm',
    AUTHOR           => 'Your Name <email@example.com>',
    LICENSE          => 'perl',
    MIN_PERL_VERSION => '5.008',

    PREREQ_PM        => {
        'Moose'      => '2.00',
        'DBI'        => '1.643',
    },

    BUILD_REQUIRES   => {
        'Test::More' => '0.88',
    },

    META_MERGE       => {
        resources => {
            repository => 'https://github.com/user/My-Module',
        },
    },
);
```

### cpanfile.snapshot

```
# carton snapshot format: version 1.0
DISTRIBUTIONS
  DBI-1.643
    pathname: T/TI/TIMB/DBI-1.643.tar.gz
    provides:
      DBI 1.643
      DBI::Const::GetInfoType 2.008697
    requirements:
      ExtUtils::MakeMaker 6.48
      Test::Simple 0.90

  Moose-2.2014
    pathname: E/ET/ETHER/Moose-2.2014.tar.gz
    provides:
      Moose 2.2014
      Moose::Meta::Class 2.2014
    requirements:
      Dist::CheckConflicts 0.02
```

## Common Commands

**cpanm:**
- `cpanm Module::Name` - Install module
- `cpanm --installdeps .` - Install dependencies
- `cpanm -L local Module::Name` - Local install
- `cpanm --mirror-only --mirror file:///path` - Offline

**cpan:**
- `cpan Module::Name` - Install module
- `cpan -u` - Upgrade installed modules

**Carton:**
- `carton install` - Install from cpanfile
- `carton exec perl script.pl` - Run with bundled modules
- `carton update` - Update dependencies

**cpm:**
- `cpm install` - Install from cpanfile

## Module Distribution

1. Create module structure
2. Write Makefile.PL or Build.PL
3. Generate META files
4. Build: `perl Makefile.PL && make dist`
5. Upload to PAUSE (Perl Authors Upload Server)

## Additional Resources

- [CPAN](https://www.cpan.org/)
- [MetaCPAN](https://metacpan.org/)
- [CPAN Meta Spec](https://metacpan.org/pod/CPAN::Meta::Spec)
- [cpanfile](https://metacpan.org/pod/cpanfile)
- [ExtUtils::MakeMaker](https://metacpan.org/pod/ExtUtils::MakeMaker)
- [Module::Build](https://metacpan.org/pod/Module::Build)
