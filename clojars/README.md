# clojars - Clojure Package Repository

## Overview

Clojars is the community repository for open source Clojure libraries. Clojure projects use Leiningen or tools.deps for dependency management, with project.clj or deps.edn as manifest files.

**PURL Type:** `clojars`

**Registry:** https://clojars.org/

## File Types

### Manifest Files

- **project.clj** - Leiningen project file
  - Clojure data structure (defproject)
  - Dependencies as vectors
  - Plugins and profiles
  - Build configuration

- **deps.edn** - tools.deps manifest
  - EDN (Extensible Data Notation) format
  - Dependencies as maps
  - Aliases for different configurations
  - Modern Clojure approach

## Example Files

| Filename | Type | Source | Features Demonstrated |
|----------|------|--------|----------------------|
| `project.clj` | Manifest | [bibliothecary fixtures](https://github.com/ecosyste-ms/bibliothecary/blob/main/spec/fixtures/project.clj) | Leiningen project with dependencies and plugins |
| `project-clojure.clj` | Manifest | [clojure/clojure](https://github.com/clojure/clojure) | Clojure language itself |
| `project-ring.clj` | Manifest | [ring-clojure/ring](https://github.com/ring-clojure/ring) | Popular web library |
| `deps-core-async.edn` | Manifest | [clojure/core.async](https://github.com/clojure/core.async) | Async library using deps.edn |

## Package Managers

### Leiningen

- Traditional Clojure build tool (2010+)
- Most widely used
- Project automation and dependency management

**Manifest:** `project.clj`
- Clojure code defining project
- Dependencies, plugins, profiles

**Lockfile:** None natively

**Links:**
- Source Code: https://github.com/technomancy/leiningen
- Documentation: https://leiningen.org/
- Sample project.clj: https://github.com/technomancy/leiningen/blob/master/sample.project.clj

### tools.deps (Clojure CLI)

- Official Clojure dependency tool
- Simpler, more focused than Leiningen
- Part of Clojure CLI tools

**Manifest:** `deps.edn`
- EDN format
- Dependencies and aliases
- Path and git dependencies

**Lockfile:** None

**Links:**
- Documentation: https://clojure.org/guides/deps_and_cli
- deps.edn Reference: https://clojure.org/reference/deps_and_cli

## Key Features

### project.clj Format

```clojure
(defproject my-project "0.1.0-SNAPSHOT"
  :description "A Clojure project"
  :url "https://example.com"
  :license {:name "Eclipse Public License"
            :url "http://www.eclipse.org/legal/epl-v10.html"}

  :dependencies [[org.clojure/clojure "1.11.1"]
                 [ring/ring-core "1.10.0"]
                 [compojure "1.7.0"]
                 [cheshire "5.11.0"]]

  :plugins [[lein-ring "0.12.6"]]

  :profiles {:dev {:dependencies [[javax.servlet/servlet-api "2.5"]]}
             :uberjar {:aot :all}}

  :main my-project.core
  :target-path "target/%s"
  :uberjar-name "my-project-standalone.jar")
```

### deps.edn Format

```clojure
{:deps {org.clojure/clojure {:mvn/version "1.11.1"}
        ring/ring-core {:mvn/version "1.10.0"}
        compojure/compojure {:mvn/version "1.7.0"}}

 :paths ["src" "resources"]

 :aliases
 {:dev {:extra-deps {cider/cider-nrepl {:mvn/version "0.30.0"}}}
  :test {:extra-paths ["test"]
         :extra-deps {lambdaisland/kaocha {:mvn/version "1.77.1236"}}}
  :uberjar {:replace-deps {com.github.seancorfield/depstar {:mvn/version "2.1.303"}}
            :exec-fn hf.depstar/uberjar
            :exec-args {:aot true
                        :jar "my-project.jar"}}}}
```

### Dependency Coordinates

**Maven coordinates:**
```clojure
[org.clojure/clojure "1.11.1"]
; or in deps.edn
{org.clojure/clojure {:mvn/version "1.11.1"}}
```

**Git dependencies:**
```clojure
; deps.edn
{com.github.user/lib {:git/url "https://github.com/user/lib"
                      :git/sha "abc123"
                      :git/tag "v1.0.0"}}
```

**Local dependencies:**
```clojure
; deps.edn
{my/lib {:local/root "../my-lib"}}
```

### Version Constraints

Leiningen supports version ranges:

```clojure
:dependencies [[lib "1.0.0"]           ; Exact
               [lib "[1.0,2.0)"]       ; Range
               [lib "[1.0,)"]          ; Minimum
               [lib "(,2.0)"]          ; Maximum
               [lib "RELEASE"]         ; Latest release
               [lib "LATEST"]]         ; Latest (including snapshots)
```

### Profiles

```clojure
:profiles {:dev {:dependencies [[ring/ring-mock "0.4.0"]]}
           :test {:resource-paths ["test/resources"]}
           :uberjar {:aot :all}
           :production {:jvm-opts ["-Xmx2g"]}}
```

### Plugins

```clojure
:plugins [[lein-ring "0.12.6"]
          [lein-cljsbuild "1.1.8"]
          [lein-figwheel "0.5.20"]]
```

## Common Commands

**Leiningen:**
- `lein new app my-app` - Create new project
- `lein deps` - Download dependencies
- `lein run` - Run project
- `lein test` - Run tests
- `lein uberjar` - Build standalone JAR
- `lein repl` - Start REPL
- `lein install` - Install to local Maven repo
- `lein deploy clojars` - Deploy to Clojars

**Clojure CLI:**
- `clj` - Start REPL
- `clj -X:uberjar` - Run alias
- `clj -Stree` - Show dependency tree
- `clj -Spom` - Generate pom.xml

## Additional Resources

- [Leiningen](https://leiningen.org/)
- [Clojure CLI Tools](https://clojure.org/guides/deps_and_cli)
- [Clojars](https://clojars.org/)
- [deps.edn Guide](https://clojure.org/reference/deps_edn)
