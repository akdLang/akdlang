<p align="center"><img src="docs/assets/akdlang-logo.png" alt=".akdLang logo" width="240"></p>

<h1 align="center">akdLang Standard Edition</h1>
<p align="center"><strong>Academic Knowledge Development Language</strong><br>SE · Native compiler · Linux x86-64</p>

[🇺🇸 English](docs/en/README.md) · [🇧🇷 Português (Brasil)](docs/pt-BR/README.md) · [🇪🇸 Español](docs/es-ES/README.md) · [🇫🇷 Français](docs/fr-FR/README.md) · [🇩🇪 Deutsch](docs/de-DE/README.md) · [🇯🇵 日本語](docs/ja-JP/README.md) · [🇨🇳 简体中文](docs/zh-CN/README.md)

[Documentation (English)](docs/en/README.md) · [Quick start](#quick-start) · [Libraries](docs/en/libraries.md) · [Applications](applications/README.md) · [Quality](QA.md)

[Ecosystem roadmap](docs/ECOSYSTEM.md)

## About

akdLang is a statically typed language supporting procedural and object-oriented programming designed for scientific computing, engineering and education. Its compiler generates native x86-64 executables directly, without passing the user's program through C, an assembler or a linker. The compiler itself is written in C++, and the runtime and native library implementations are written in C.

- **31 standard libraries, 700 functions:** numerical methods, exact arithmetic, matrices, statistics, physics, signals, images, files, databases, networks and software testing.
- **Language features:** functions, modules, callbacks, `REF`, `STRUCT`, `LIVE STRUCT` and automatic memory management.
- **Developer tools:** [VS Code extension and debugger](extension/README.md), command-line diagnostics and [AKQUALY](docs/en/libraries/AKQUALY.md) for native tests and JSON/JUnit reports.
- **Diagnostics in seven languages:** English, Português, Español, Français, Deutsch, 日本語 and 简体中文. The programming syntax is the same in all seven.

## Release status

| Item | Status |
|---|---|
| Edition | Standard Edition (SE) |
| Current source version | `1.0.0-alpha.2` |
| Development phase | Beta testing after the feature freeze on 2026-12-24 |
| Latest published package | [v1.0.0-alpha.1](https://github.com/akdLang/akdlang/releases/tag/v1.0.0-alpha.1) (pre-release) |
| Release candidate | `1.0.0-alpha.2` (not yet published; see [installation](docs/en/install.md)) |
| Target | Linux x86-64; Ubuntu 24.04 package |

The beta testing phase is not a published beta package. The release sequence remains `1.0.0-alpha.1` → `1.0.0-alpha.2` → `1.0.0-beta.1` → `1.0.0-rc.1` → `1.0.0`. **Not production-ready.** See [known limitations](docs/en/limitations.md).

## Quick start

The official command is `akdlang`. The `akdlangc` compiler binary remains available for existing build integrations. Only `.akdl` source files are supported.

For a clean machine, use the [installation guide](docs/en/install.md) to install the tested Debian package, verify its checksum and select your message language. After a successful candidate CI run, download the package from its artifact; alpha.2 is not a published release yet.

To build the compiler from source instead (repository access required):

```bash
sudo apt update
sudo apt install git build-essential binutils python3 libgmp-dev
git clone https://github.com/akdLang/akdlang.git
cd akdlang
./build.sh
./akdlang --version
```

Save as `root.akdl`:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SQRT(2), 6) \L;
    ret 0;
::EFcc
```

```bash
./akdlang exec root.akdl
./akdlang root.akdl -o root
./root
```

Expected output: `1.414214`. For installation with a Debian package, see the [installation guide](docs/en/install.md).

## Explore the project

| Area | Start here |
|---|---|
| Getting started | [First steps](docs/en/first-steps.md) · [Language reference](docs/en/language.md) |
| Standard libraries | [API reference](docs/en/libraries.md) · [Detailed library contracts](docs/en/libraries/README.md) |
| Practical projects | [Examples](examples/README.md) · [Nine complete applications](applications/README.md) |
| Development tools | [CLI](docs/en/cli.md) · [Debugging](docs/en/debugging.md) · [Diagnostics](docs/en/errors.md) |
| Quality | [Test guide and historical reports](QA.md) · [Contributing](CONTRIBUTING.md) |
| Project internals | [Repository map and technical records](docs/README.md) |

## Licence

Copyright 2026 Thiago Alan. [Apache 2.0 with the LLVM exception](LICENSE). Compiled programs also contain components under their own licences; see [licensing](docs/en/licensing.md) before distributing them.
