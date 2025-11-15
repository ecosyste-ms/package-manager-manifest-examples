# luarocks - Lua Package Manager

## Overview

LuaRocks is the package manager for Lua modules. It provides a standard way to install Lua libraries and manage dependencies. Packages are called "rocks" and are described using rockspec files.

**PURL Type:** `luarocks`

**Registry:** https://luarocks.org/

## File Types

### Manifest Files

- **.rockspec** - LuaRocks package specification
  - Lua table syntax
  - Package metadata
  - Dependencies
  - Build instructions
  - Source location

### Lockfiles

LuaRocks doesn't have a traditional lockfile but uses:
- **luarocks.lock** - Lock file (in newer versions)
- Local tree manifests for installed packages

## Example Files

| Filename | Type | Source | Features Demonstrated |
|----------|------|--------|----------------------|
| `example-simple.rockspec` | Rockspec | Created | Basic package structure |
| `example.rockspec` | Rockspec | [luarocks/luarocks](https://github.com/luarocks/luarocks) | Official example format |

## Package Manager

### LuaRocks

- Standard package manager for Lua (2007+)
- Rock-based packaging system
- Multiple repository support
- Source and binary rocks

**Manifest:** `*.rockspec`
- Lua table format
- Package metadata and dependencies
- Build configuration
- Platform-specific settings

**Lockfile:** `luarocks.lock` (optional, newer versions)

**Links:**
- Source Code: https://github.com/luarocks/luarocks
- Documentation: https://github.com/luarocks/luarocks/wiki
- LuaRocks.org: https://luarocks.org/
- Rockspec Format: https://github.com/luarocks/luarocks/wiki/Rockspec-format

## Key Features

### Rockspec Format

```lua
package = "my_module"
version = "1.0-1"

source = {
   url = "git://github.com/user/my_module.git",
   tag = "v1.0"
}

description = {
   summary = "A brief description",
   detailed = [[
      A longer description of the module.
      Can span multiple lines.
   ]],
   homepage = "https://github.com/user/my_module",
   license = "MIT"
}

dependencies = {
   "lua >= 5.1, < 5.5",
   "luasocket >= 2.0",
   "penlight ~> 1.0"
}

build = {
   type = "builtin",
   modules = {
      my_module = "src/my_module.lua",
      ["my_module.utils"] = "src/utils.lua"
   }
}
```

### Version Constraints

```lua
dependencies = {
   "lua >= 5.1",           -- Greater or equal
   "luasocket == 2.0.2",   -- Exact version
   "penlight ~> 1.3",      -- Compatible (~> 1.3 means >= 1.3, < 2.0)
   "lpeg >= 0.10, < 1.0"   -- Range
}
```

### Build Types

```lua
-- Builtin (Lua modules)
build = {
   type = "builtin",
   modules = {
      module = "src/module.lua"
   }
}

-- Make
build = {
   type = "make",
   build_variables = {
      CFLAGS = "$(CFLAGS)",
      LIBFLAG = "$(LIBFLAG)"
   }
}

-- CMake
build = {
   type = "cmake"
}

-- Custom command
build = {
   type = "command",
   build_command = "make",
   install_command = "make install"
}
```

### Source Types

```lua
-- Git
source = {
   url = "git://github.com/user/repo.git",
   tag = "v1.0"
}

-- Archive
source = {
   url = "https://example.com/package-1.0.tar.gz",
   md5 = "abc123..."
}

-- Local directory
source = {
   url = "file:///path/to/source"
}
```

### Platform-Specific

```lua
build = {
   type = "builtin",
   platforms = {
      unix = {
         modules = {
            ["my_module.unix"] = "src/unix.c"
         }
      },
      windows = {
         modules = {
            ["my_module.win"] = "src/win.c"
         }
      }
   }
}
```

## Common Commands

- `luarocks install <rock>` - Install package
- `luarocks remove <rock>` - Remove package
- `luarocks search <query>` - Search packages
- `luarocks list` - List installed packages
- `luarocks show <rock>` - Show package info
- `luarocks make` - Build from rockspec
- `luarocks pack <rockspec>` - Create rock file
- `luarocks upload <rock>` - Upload to repository

## Additional Resources

- [LuaRocks Wiki](https://github.com/luarocks/luarocks/wiki)
- [Rockspec Format](https://github.com/luarocks/luarocks/wiki/Rockspec-format)
- [Creating Rockspecs](https://github.com/luarocks/luarocks/wiki/Creating-a-rock)
- [LuaRocks.org](https://luarocks.org/)
