# maven - Maven and Gradle (JVM Build Tools)

## Overview

Maven is the traditional build automation and dependency management tool for Java projects. Gradle is a more modern, flexible alternative that supports both Groovy and Kotlin DSLs. Both are widely used in the JVM ecosystem (Java, Kotlin, Scala, Groovy).

**PURL Type:** `maven`

**Registry:** https://central.sonatype.com/ (Maven Central)

## File Types

### Maven Files

- **pom.xml** - Project Object Model (Maven manifest)
  - XML format
  - Declares project coordinates (groupId, artifactId, version)
  - Defines dependencies and plugins
  - Supports parent POMs and multi-module projects
  - Dependency management and version properties
  - Build lifecycle configuration

### Gradle Files

- **build.gradle** - Gradle build script (Groovy DSL)
  - Groovy-based build configuration
  - More flexible than XML
  - Supports custom tasks and logic
  - Product flavors and build variants (Android)

- **build.gradle.kts** - Gradle build script (Kotlin DSL)
  - Kotlin-based build configuration
  - Type-safe, IDE-friendly
  - Modern alternative to Groovy DSL

- **gradle.lockfile** - Gradle dependency lockfile
  - Lists resolved dependency versions
  - Ensures reproducible builds
  - Optional but recommended for production

- **settings.gradle** / **settings.gradle.kts** - Multi-project configuration
  - Defines project structure
  - Declares subprojects in multi-module builds

## Example Files

| Filename | Type | Source | Features Demonstrated |
|----------|------|--------|----------------------|
| `pom.xml` | Maven Manifest | [bibliothecary fixtures](https://github.com/ecosyste-ms/bibliothecary/blob/main/spec/fixtures/pom.xml) | Complex POM with parent, dependency management, properties, plugins, optional deps, test scope |
| `pom-trivy.xml` | Maven Manifest | [trivy testdata](https://github.com/aquasecurity/trivy/blob/main/pkg/fanal/analyzer/language/java/pom/testdata/happy/pom.xml) | Standard Maven project structure |
| `pom-spring-boot.xml` | Maven Manifest | [spring-projects/spring-boot](https://github.com/spring-projects/spring-boot) | Large framework parent POM, extensive plugin configuration |
| `pom-kafka.xml` | Maven Manifest | [apache/kafka](https://github.com/apache/kafka) | Enterprise-scale project with complex build setup |
| `build.gradle` | Gradle Manifest (Groovy) | [bibliothecary fixtures](https://github.com/ecosyste-ms/bibliothecary/blob/main/spec/fixtures/build.gradle) | Android project with flavors, signing configs, build variants |
| `build.gradle.kts` | Gradle Manifest (Kotlin) | [bibliothecary fixtures](https://github.com/ecosyste-ms/bibliothecary/blob/main/spec/fixtures/build.gradle.kts) | Kotlin DSL example |

## Key Features

### Maven Coordinates

Every Maven artifact is identified by:
- **groupId** - Organization/group (e.g., `org.springframework`)
- **artifactId** - Project/module name (e.g., `spring-core`)
- **version** - Version number (e.g., `5.3.10`)
- **classifier** (optional) - Variant like `javadoc` or `sources`
- **packaging** (optional) - Type like `jar`, `war`, `pom`

Example:
```xml
<dependency>
    <groupId>org.springframework</groupId>
    <artifactId>spring-core</artifactId>
    <version>5.3.10</version>
</dependency>
```

### Dependency Scopes (Maven)

- **compile** - Default, available in all classpaths
- **provided** - Needed for compilation but provided by runtime (e.g., servlet-api)
- **runtime** - Not needed for compilation, only for execution
- **test** - Only for testing
- **system** - Similar to provided, but must specify explicit path
- **import** - Used in `<dependencyManagement>` to import BOMs

### Version Ranges

Maven supports version ranges:
- `[1.0,2.0)` - 1.0 ≤ x < 2.0
- `[1.0,2.0]` - 1.0 ≤ x ≤ 2.0
- `[1.5,)` - x ≥ 1.5
- `(,1.0]` - x ≤ 1.0

### Gradle Configurations

Gradle uses configurations instead of scopes:
- **implementation** - Internal dependency (not exposed to consumers)
- **api** - Public dependency (exposed to consumers)
- **compileOnly** - Compile-time only (like Maven's provided)
- **runtimeOnly** - Runtime only
- **testImplementation** - Test dependencies
- **annotationProcessor** - Annotation processors

Example:
```groovy
dependencies {
    implementation 'com.google.guava:guava:31.0-jre'
    testImplementation 'junit:junit:4.13.2'
    compileOnly 'org.projectlombok:lombok:1.18.24'
}
```

### Properties and Variables

Maven uses properties for version management:
```xml
<properties>
    <spring.version>5.3.10</spring.version>
</properties>

<dependency>
    <groupId>org.springframework</groupId>
    <artifactId>spring-core</artifactId>
    <version>${spring.version}</version>
</dependency>
```

Gradle uses variables:
```groovy
def springVersion = '5.3.10'

dependencies {
    implementation "org.springframework:spring-core:${springVersion}"
}
```

### Multi-Module Projects

Maven uses parent POMs and modules:
```xml
<modules>
    <module>core</module>
    <module>api</module>
    <module>web</module>
</modules>
```

Gradle uses settings.gradle:
```groovy
include 'core', 'api', 'web'
```

### Dependency Management

Maven's `<dependencyManagement>` centralizes version control:
```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>com.google.guava</groupId>
            <artifactId>guava</artifactId>
            <version>31.0-jre</version>
        </dependency>
    </dependencies>
</dependencyManagement>
```

Child POMs can omit versions:
```xml
<dependency>
    <groupId>com.google.guava</groupId>
    <artifactId>guava</artifactId>
    <!-- version inherited from parent -->
</dependency>
```

### BOM (Bill of Materials)

Platform/BOM dependencies manage versions across related libraries:
```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-dependencies</artifactId>
            <version>2.7.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>
```

## Build Tools

The JVM ecosystem has several build tools with different philosophies:

### Maven
- Traditional build tool created by Apache (2004)
- Convention-over-configuration approach
- Strong dependency management
- Extensive plugin ecosystem

**Manifest:** `pom.xml`
- XML format (Project Object Model)
- Declares coordinates (groupId, artifactId, version)
- Dependency management, plugins, build configuration

**Lockfile:** None natively
- Maven uses dependency resolution algorithm but doesn't create lockfiles
- Can use maven-dependency-plugin to generate dependency trees
- Some enterprises use custom plugins for reproducible builds

**Links:**
- Source Code: https://github.com/apache/maven
- Documentation: https://maven.apache.org/guides/
- POM Reference: https://maven.apache.org/pom.html
- Dependency Mechanism: https://maven.apache.org/guides/introduction/introduction-to-dependency-mechanism.html

### Gradle
- Modern build tool (2012+)
- Incremental builds for speed
- Flexible, imperative build scripts
- Multi-language support (Java, Kotlin, Groovy, Scala, Android)

**Manifest:** `build.gradle` or `build.gradle.kts`
- build.gradle: Groovy DSL
- build.gradle.kts: Kotlin DSL (type-safe)
- settings.gradle: Multi-project configuration

**Lockfile:** `gradle.lockfile` (optional)
- Introduced in Gradle 6.8
- Ensures reproducible builds
- Locks dependency versions

**Links:**
- Source Code: https://github.com/gradle/gradle
- Documentation: https://docs.gradle.org/
- Build Script Basics: https://docs.gradle.org/current/userguide/tutorial_using_tasks.html
- Dependency Management: https://docs.gradle.org/current/userguide/dependency_management.html
- Kotlin DSL: https://docs.gradle.org/current/userguide/kotlin_dsl.html
- Dependency Locking: https://docs.gradle.org/current/userguide/dependency_locking.html

### sbt (Scala Build Tool)
- Primary build tool for Scala projects
- Can also build Java projects
- Scala-based DSL
- Interactive shell

**Manifest:** `build.sbt`
- Scala-based DSL
- build.properties: sbt version specification

**Lockfile:** None natively

**Links:**
- Source Code: https://github.com/sbt/sbt
- Documentation: https://www.scala-sbt.org/

### Bazel
- Google's build system, open-sourced
- Polyglot support (Java, C++, Python, Go, etc.)
- Extremely fast with advanced caching
- Used for monorepos at scale

**Manifest:** `BUILD` and `WORKSPACE` files
- BUILD: Package-level build rules
- WORKSPACE: Workspace-level external dependencies

**Lockfile:** Various (MODULE.bazel.lock, etc.)
- Bazel has multiple lockfile mechanisms depending on the ruleset

**Links:**
- Source Code: https://github.com/bazelbuild/bazel
- Documentation: https://bazel.build/

### Other Tools
- **Apache Ant + Ivy** - Older XML-based build tool, less common now ([Source](https://github.com/apache/ant-ivy))
- **Mill** - Modern build tool for Scala/Java with simpler syntax ([Source](https://github.com/com-lihaoyi/mill))
- **Maven Polyglot** - Allows Maven configuration in YAML, Groovy, etc.

## Repositories

- **Maven Central** - Primary public repository
- **JCenter** - Deprecated (sunset in 2021)
- **Google Maven** - Android and Google libraries
- **JitPack** - Builds from Git repositories
- **Private/Corporate** - Nexus, Artifactory, Cloudsmith

## Additional Resources

- [Maven Lifecycle](https://maven.apache.org/guides/introduction/introduction-to-the-lifecycle.html)
- [Maven Plugins](https://maven.apache.org/plugins/)
- [Gradle Plugins](https://plugins.gradle.org/)
- [Maven Central Search](https://central.sonatype.org/)
