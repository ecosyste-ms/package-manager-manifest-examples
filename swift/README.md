# swift - Swift Package Manager

## Overview

Swift Package Manager (SwiftPM) is Apple's official tool for managing the distribution of Swift code. It's integrated into the Swift build system and Xcode, providing dependency management, building, and testing for Swift projects.

**PURL Type:** `swift`

**Registry:** Decentralized (Git repositories)

## File Types

### Manifest Files

- **Package.swift** - Swift package manifest
  - Swift code defining package structure
  - Dependencies and their versions
  - Products (libraries, executables)
  - Targets and their dependencies
  - Platform requirements

### Lockfiles

- **Package.resolved** - Swift package lockfile
  - JSON format (Swift 5.6+) or text format (older)
  - Contains exact commit hashes for all dependencies
  - Generated automatically
  - Should be committed for applications, optional for libraries

## Example Files

| Filename | Type | Source | Features Demonstrated |
|----------|------|--------|----------------------|
| `Package.swift` | Manifest | [bibliothecary fixtures](https://github.com/ecosyste-ms/bibliothecary/blob/main/spec/fixtures/Package.swift) | Basic package structure with dependencies |
| `Package.resolved` | Lockfile | [bibliothecary fixtures](https://github.com/ecosyste-ms/bibliothecary/blob/main/spec/fixtures/Package.resolved) | Resolved dependencies with commit hashes |
| `Package-argument-parser.swift` | Manifest | [apple/swift-argument-parser](https://github.com/apple/swift-argument-parser) | Apple's argument parser library |
| `Package-vapor.swift` | Manifest | [vapor/vapor](https://github.com/vapor/vapor) | Vapor web framework |

## Package Manager

### Swift Package Manager (SwiftPM)

- Official package manager for Swift (2015+)
- Integrated with Swift toolchain and Xcode
- Git-based dependency resolution
- Cross-platform (macOS, Linux, Windows)

**Manifest:** `Package.swift`
- Swift code (not data format)
- Defines package metadata
- Declares dependencies
- Configures targets and products

**Lockfile:** `Package.resolved`
- JSON format (modern)
- Git commit hashes
- Exact dependency versions
- Pin file for reproducibility

**Links:**
- Source Code: https://github.com/apple/swift-package-manager
- Documentation: https://swift.org/package-manager/
- Package Manifest API: https://developer.apple.com/documentation/packagedescription
- Swift.org Guide: https://www.swift.org/getting-started/

## Key Features

### Basic Package.swift (Modern)

```swift
// swift-tools-version: 5.9
import PackageDescription

let package = Package(
    name: "MyLibrary",
    platforms: [
        .macOS(.v13),
        .iOS(.v16),
        .tvOS(.v16),
        .watchOS(.v9)
    ],
    products: [
        .library(
            name: "MyLibrary",
            targets: ["MyLibrary"]
        ),
    ],
    dependencies: [
        .package(url: "https://github.com/apple/swift-algorithms", from: "1.0.0"),
        .package(url: "https://github.com/apple/swift-nio.git", .upToNextMajor(from: "2.0.0")),
    ],
    targets: [
        .target(
            name: "MyLibrary",
            dependencies: [
                .product(name: "Algorithms", package: "swift-algorithms"),
                .product(name: "NIO", package: "swift-nio"),
            ]
        ),
        .testTarget(
            name: "MyLibraryTests",
            dependencies: ["MyLibrary"]
        ),
    ]
)
```

### Products

Define what the package produces:

```swift
products: [
    // Library product
    .library(
        name: "MyLibrary",
        targets: ["MyLibrary"]
    ),

    // Executable product
    .executable(
        name: "my-tool",
        targets: ["MyTool"]
    ),

    // Plugin product
    .plugin(
        name: "MyPlugin",
        targets: ["MyPlugin"]
    ),
]
```

### Dependencies

**Version-based:**
```swift
dependencies: [
    // Exact version
    .package(url: "https://github.com/user/package.git", exact: "1.2.3"),

    // From version (>= 1.0.0, < 2.0.0)
    .package(url: "https://github.com/user/package.git", from: "1.0.0"),

    // Up to next major (>= 1.0.0, < 2.0.0)
    .package(url: "https://github.com/user/package.git", .upToNextMajor(from: "1.0.0")),

    // Up to next minor (>= 1.2.0, < 1.3.0)
    .package(url: "https://github.com/user/package.git", .upToNextMinor(from: "1.2.0")),

    // Version range
    .package(url: "https://github.com/user/package.git", "1.0.0"..<"2.0.0"),

    // Branch
    .package(url: "https://github.com/user/package.git", branch: "develop"),

    // Revision/commit
    .package(url: "https://github.com/user/package.git", revision: "abc123"),
]
```

**Local dependencies:**
```swift
dependencies: [
    .package(path: "../MyLocalPackage"),
]
```

**Named dependencies (Swift 5.2+):**
```swift
dependencies: [
    .package(name: "Vapor", url: "https://github.com/vapor/vapor.git", from: "4.0.0"),
]
```

### Targets

Define build targets:

```swift
targets: [
    // Regular target
    .target(
        name: "MyLibrary",
        dependencies: [
            "HelperLibrary",
            .product(name: "NIO", package: "swift-nio"),
        ],
        path: "Sources/MyLibrary",
        exclude: ["README.md"],
        sources: ["Core", "Utilities"],
        resources: [
            .process("Resources"),
            .copy("config.json"),
        ],
        publicHeadersPath: "include",
        cSettings: [
            .define("DEBUG", .when(configuration: .debug)),
        ],
        swiftSettings: [
            .define("ENABLE_LOGGING"),
        ],
        linkerSettings: [
            .linkedFramework("CoreData"),
        ]
    ),

    // Test target
    .testTarget(
        name: "MyLibraryTests",
        dependencies: ["MyLibrary"]
    ),

    // Executable target
    .executableTarget(
        name: "MyTool",
        dependencies: ["MyLibrary"]
    ),

    // Plugin target
    .plugin(
        name: "MyPlugin",
        capability: .buildTool()
    ),
]
```

### Target Dependencies

```swift
targets: [
    .target(
        name: "MyTarget",
        dependencies: [
            // By name (same package)
            "OtherTarget",

            // Product from dependency
            .product(name: "NIO", package: "swift-nio"),

            // Target from dependency
            .target(name: "Logging", package: "swift-log"),

            // Conditional dependency
            .product(
                name: "LinuxHelpers",
                package: "linux-helpers",
                condition: .when(platforms: [.linux])
            ),
        ]
    ),
]
```

### Platform Requirements

```swift
platforms: [
    .macOS(.v10_15),
    .iOS(.v13),
    .tvOS(.v13),
    .watchOS(.v6),
    .visionOS(.v1),
]
```

Available versions:
- macOS: `.v10_10` through `.v14`
- iOS: `.v8` through `.v17`
- tvOS: `.v9` through `.v17`
- watchOS: `.v2` through `.v10`
- visionOS: `.v1`

### Swift Language Versions

```swift
// At top of file
// swift-tools-version: 5.9

// Or in package
swiftLanguageVersions: [.v5, .version("5.9")]
```

### C/C++ Settings

```swift
targets: [
    .target(
        name: "MyCLib",
        cSettings: [
            .define("DEBUG", to: "1"),
            .define("FEATURE_X", .when(platforms: [.linux])),
            .headerSearchPath("include"),
            .unsafeFlags(["-O3"]),
        ],
        cxxSettings: [
            .define("CPP_VERSION", to: "17"),
        ]
    ),
]
```

### Linker Settings

```swift
targets: [
    .target(
        name: "MyTarget",
        linkerSettings: [
            .linkedLibrary("sqlite3"),
            .linkedFramework("CoreData"),
            .linkedFramework("Security", .when(platforms: [.macOS, .iOS])),
            .unsafeFlags(["-Xlinker", "-rpath"]),
        ]
    ),
]
```

### Resources

```swift
targets: [
    .target(
        name: "MyTarget",
        resources: [
            // Process resources (optimize, localize)
            .process("Resources"),

            // Copy resources as-is
            .copy("config.json"),
            .copy("Fixtures/"),
        ]
    ),
]
```

### Plugins

**Build tool plugin:**
```swift
.plugin(
    name: "MyBuildPlugin",
    capability: .buildTool()
)
```

**Command plugin:**
```swift
.plugin(
    name: "MyCommandPlugin",
    capability: .command(
        intent: .custom(verb: "my-command", description: "Run my command"),
        permissions: [
            .writeToPackageDirectory(reason: "Generate files")
        ]
    )
)
```

### Package.resolved Format (JSON)

```json
{
  "pins": [
    {
      "identity": "swift-nio",
      "kind": "remoteSourceControl",
      "location": "https://github.com/apple/swift-nio.git",
      "state": {
        "revision": "abc123def456...",
        "version": "2.50.0"
      }
    },
    {
      "identity": "swift-algorithms",
      "kind": "remoteSourceControl",
      "location": "https://github.com/apple/swift-algorithms",
      "state": {
        "branch": "main",
        "revision": "xyz789..."
      }
    }
  ],
  "version": 2
}
```

### Package Collections

Subscribe to curated package lists:

```bash
swift package-collection add https://swiftpackageindex.com/api/packages?collection=apple
```

### Binary Targets

Distribute pre-compiled binaries:

```swift
targets: [
    .binaryTarget(
        name: "MyFramework",
        url: "https://example.com/MyFramework-1.0.0.zip",
        checksum: "abc123..."
    ),

    // Or local path
    .binaryTarget(
        name: "MyFramework",
        path: "Binaries/MyFramework.xcframework"
    ),
]
```

## Common Commands

**Dependencies:**
- `swift package resolve` - Resolve dependencies
- `swift package update` - Update dependencies
- `swift package reset` - Reset package state
- `swift package show-dependencies` - Show dependency tree

**Building:**
- `swift build` - Build package
- `swift build -c release` - Build for release
- `swift test` - Run tests
- `swift run` - Run executable

**Package Management:**
- `swift package init` - Initialize new package
- `swift package generate-xcodeproj` - Generate Xcode project (deprecated)
- `swift package dump-package` - Output package manifest as JSON
- `swift package describe` - Describe package structure

**Editing:**
- `swift package edit <package>` - Edit package locally
- `swift package unedit <package>` - Stop editing package

## Evolution

1. **Swift 3.0** (2016) - Initial SwiftPM release
2. **Swift 4.0** (2017) - Package.swift v4 tools
3. **Swift 5.0** (2019) - Package.swift v5, platform requirements
4. **Swift 5.2** (2020) - Named dependencies
5. **Swift 5.3** (2020) - Resources, localization
6. **Swift 5.5** (2021) - Plugins
7. **Swift 5.6** (2022) - JSON Package.resolved
8. **Swift 5.9** (2023) - Package registry support

## Additional Resources

- [Swift Package Manager Documentation](https://swift.org/package-manager/)
- [Package Description API](https://developer.apple.com/documentation/packagedescription)
- [Swift Package Index](https://swiftpackageindex.com/)
- [Evolution Proposals](https://github.com/apple/swift-evolution)
- [SwiftPM GitHub](https://github.com/apple/swift-package-manager)
