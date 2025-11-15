# composer - PHP Package Manager

## Overview

Composer is the de facto dependency manager for PHP. It handles package installation, autoloading, and dependency resolution for PHP projects and libraries.

**PURL Type:** `composer`

**Registry:** https://packagist.org/

## File Types

### Manifest Files

- **composer.json** - Composer manifest file
  - JSON format
  - Declares package metadata and dependencies
  - Autoloading configuration (PSR-4, PSR-0, classmap, files)
  - Scripts for automation
  - Platform requirements (PHP version, extensions)
  - Custom repositories

### Lockfiles

- **composer.lock** - Composer lockfile
  - Generated automatically by `composer install` or `composer update`
  - JSON format with complete dependency tree
  - Contains exact versions and hashes
  - Platform-specific packages
  - Should be committed to version control

## Example Files

| Filename | Type | Source | Features Demonstrated |
|----------|------|--------|----------------------|
| `composer.json` | Manifest | [bibliothecary fixtures](https://github.com/ecosyste-ms/bibliothecary/blob/main/spec/fixtures/composer.json) | Laravel project, custom repositories, autoloading (PSR-4, classmap), scripts |
| `composer.lock` | Lockfile | [bibliothecary fixtures](https://github.com/ecosyste-ms/bibliothecary/blob/main/spec/fixtures/composer.lock) | Complete dependency resolution with hashes |
| `composer-laravel.json` | Manifest | [laravel/framework](https://github.com/laravel/framework) | Framework dependencies and configuration |
| `composer-symfony.json` | Manifest | [symfony/symfony](https://github.com/symfony/symfony) | Monorepo with replace packages |
| `composer-wordpress.json` | Manifest | [WordPress/WordPress](https://github.com/WordPress/WordPress) | CMS dependencies |

## Package Manager

### Composer

- Standard dependency manager for PHP (2011+)
- Created by Nils Adermann and Jordi Boggiano
- Per-project dependency management
- Advanced dependency resolution

**Manifest:** `composer.json`
- JSON format
- Package name, version, dependencies
- Autoloading configuration
- Scripts and hooks
- Platform requirements

**Lockfile:** `composer.lock`
- JSON format with complete dependency graph
- Exact versions with SHA hashes
- Content-hash for verification
- Platform packages (PHP, extensions)

**Links:**
- Source Code: https://github.com/composer/composer
- Documentation: https://getcomposer.org/doc/
- Manifest Schema: https://getcomposer.org/doc/04-schema.md
- Packagist (Registry): https://packagist.org/

## Key Features

### Package Name

Format: `vendor/package`

```json
{
    "name": "monolog/monolog",
    "description": "Logging library"
}
```

### Dependencies

**require** - Production dependencies:
```json
{
    "require": {
        "php": "^8.1",
        "monolog/monolog": "^3.0",
        "symfony/console": "~6.0"
    }
}
```

**require-dev** - Development dependencies:
```json
{
    "require-dev": {
        "phpunit/phpunit": "^10.0",
        "phpstan/phpstan": "^1.0"
    }
}
```

### Version Constraints

- **Exact:** `"1.0.0"`
- **Caret (^):** `"^1.2.3"` - Compatible (>= 1.2.3, < 2.0.0)
- **Tilde (~):** `"~1.2.3"` - Approximate (>= 1.2.3, < 1.3.0)
- **Range:** `">= 1.0, < 2.0"`
- **Wildcard:** `"1.0.*"`
- **Latest:** `"*"` or `"@dev"`
- **Hyphen:** `"1.0 - 2.0"` (inclusive)

### Autoloading

**PSR-4:**
```json
{
    "autoload": {
        "psr-4": {
            "App\\": "src/",
            "Acme\\Foo\\": "lib/"
        }
    }
}
```

**PSR-0 (deprecated):**
```json
{
    "autoload": {
        "psr-0": {
            "Monolog": "src/"
        }
    }
}
```

**Classmap:**
```json
{
    "autoload": {
        "classmap": [
            "database/",
            "lib/"
        ]
    }
}
```

**Files:**
```json
{
    "autoload": {
        "files": [
            "src/helpers.php"
        ]
    }
}
```

### Scripts

Automation hooks:

```json
{
    "scripts": {
        "post-install-cmd": [
            "php artisan optimize",
            "@php vendor/bin/phpunit"
        ],
        "post-update-cmd": [
            "MyVendor\\MyClass::warmCache"
        ],
        "test": "phpunit",
        "custom-script": [
            "echo 'Running custom script'"
        ]
    }
}
```

Common events:
- `pre-install-cmd`
- `post-install-cmd`
- `pre-update-cmd`
- `post-update-cmd`
- `post-create-project-cmd`
- `pre-autoload-dump`
- `post-autoload-dump`

### Platform Requirements

Specify PHP and extension requirements:

```json
{
    "require": {
        "php": "^8.1",
        "ext-mbstring": "*",
        "ext-pdo": "*",
        "ext-json": "*"
    }
}
```

### Custom Repositories

Add additional package sources:

```json
{
    "repositories": [
        {
            "type": "vcs",
            "url": "https://github.com/username/repo"
        },
        {
            "type": "composer",
            "url": "https://packages.example.com"
        },
        {
            "type": "path",
            "url": "../my-package"
        }
    ]
}
```

### Replace/Provide

Monorepo and compatibility declarations:

```json
{
    "replace": {
        "symfony/console": "self.version",
        "symfony/http-kernel": "self.version"
    },
    "provide": {
        "psr/log-implementation": "1.0"
    }
}
```

### Configuration

Project-specific settings:

```json
{
    "config": {
        "preferred-install": "dist",
        "optimize-autoloader": true,
        "sort-packages": true,
        "platform": {
            "php": "8.1.0"
        }
    }
}
```

### Stability

Control minimum stability:

```json
{
    "minimum-stability": "stable",
    "prefer-stable": true
}
```

Options: `dev`, `alpha`, `beta`, `RC`, `stable`

### composer.lock Format

```json
{
    "_readme": [...],
    "content-hash": "abc123...",
    "packages": [
        {
            "name": "monolog/monolog",
            "version": "3.5.0",
            "source": {
                "type": "git",
                "url": "https://github.com/Seldaek/monolog.git",
                "reference": "c915e2634718dbc8a4a15c61b0e62e7a44e14448"
            },
            "dist": {
                "type": "zip",
                "url": "...",
                "reference": "...",
                "shasum": ""
            },
            "require": {
                "php": ">=8.1"
            }
        }
    ],
    "packages-dev": [...],
    "platform": {
        "php": "^8.1"
    }
}
```

## Common Commands

- `composer install` - Install dependencies from lock file
- `composer update` - Update dependencies to latest versions
- `composer require vendor/package` - Add new dependency
- `composer remove vendor/package` - Remove dependency
- `composer dump-autoload` - Regenerate autoloader
- `composer validate` - Validate composer.json
- `composer show` - List installed packages
- `composer outdated` - Show outdated packages
- `composer create-project` - Create new project from package

## Additional Resources

- [Composer Documentation](https://getcomposer.org/doc/)
- [Schema Reference](https://getcomposer.org/doc/04-schema.md)
- [Versions and Constraints](https://getcomposer.org/doc/articles/versions.md)
- [PSR-4 Autoloading](https://www.php-fig.org/psr/psr-4/)
- [Packagist](https://packagist.org/) - Main package repository
- [Composer Semver](https://github.com/composer/semver)
