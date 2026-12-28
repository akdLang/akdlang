# akdLang SE 1.0.0-alpha.2 — release candidate

**Status:** pre-release candidate, in acceptance testing. Last published version: alpha.1.  
**Target:** Linux x86-64 / Ubuntu 24.04 LTS (amd64).

## Changes since alpha.1

- **Standard Edition (SE)** replaces Standard Version (SV); `--version` includes the target.
- Official CLI: `akdlang`; `akdlangc` remains compatible. Only `.akdl` sources and modules are accepted.
- Multiple local scalar declarations with optional initializers evaluated left to right; see [grammar and examples](en/language.md#local-declarations).
- AKQUALY: native test suites, assertions and JSON/JUnit reports.
- Object-oriented programming: classes, access modifiers, single inheritance, polymorphism, interfaces, reference arrays, scientific fields, static members, safe casts, metadata and bound callbacks.
- Function namespaces (NS-01), including nested/reopened scopes and source imports.
- VS Code extension 0.9.102 recognizes the updated grammar and library catalog.
- Installer displays the SE version and an English language-selection prompt, including in an 80×24 terminal.
- Canonical repository: [thiagoalanjs/akdlang](https://github.com/thiagoalanjs/akdlang).

## Acceptance checklist

Run on a clean Ubuntu 24.04 amd64 installation with a normal user, using the assets of the successful CI run.

| Check | Expected |
|---|---|
| Verify `SHA256SUMS` | Both assets OK |
| Install using `apt install ./akdlang_1.0.0-alpha.2_amd64.deb` | No error; language prompt in English |
| `akdlang --version` | SE 1.0.0-alpha.2, Target: x86_64-linux |
| `dpkg-query -W akdlang` | 1.0.0~alpha.2 |
| Run and compile hello from [installation guide](en/install.md) | Both executions print 42 |
| Rename a copy of hello to .akd and attempt execution | Exit 2, source extension diagnostic |
| `akdlang config set language pt-BR` | Subsequent diagnostics are Portuguese |
| `akdlang exec /usr/share/doc/akdlang/examples/libraries/akdb.akdl` | SQLite works without a separate server |
| Install the matching VSIX in VS Code | .akdl recognized; AKQUALY and multiple declarations recognized |
| Remove, reinstall and purge | Package removed; purge removes system configuration, user configuration and projects are preserved |

Record the Ubuntu version, architecture, exact source revision and execution results. Include screenshots of the installer and VS Code and capture command output for failures.

## Publication

The owner approves the release only after the PR quality gate and clean-machine acceptance tests. Build from the final main revision and follow the [publication procedure](RELEASE-PROCEDURE.md). Do not reuse the alpha.1 binaries or relabel a prior package. No PPA or signed release is claimed.
