# akdLang SE 1.0.0-beta.1 — beta acceptance candidate

[🇺🇸 English](RELEASE-1.0.0-beta.1.md) · [🇧🇷 Português (Brasil)](RELEASE-1.0.0-beta.1.pt-BR.md) · [🇪🇸 Español](RELEASE-1.0.0-beta.1.es-ES.md) · [🇫🇷 Français](RELEASE-1.0.0-beta.1.fr-FR.md) · [🇩🇪 Deutsch](RELEASE-1.0.0-beta.1.de-DE.md) · [🇯🇵 日本語](RELEASE-1.0.0-beta.1.ja-JP.md) · [🇨🇳 简体中文](RELEASE-1.0.0-beta.1.zh-CN.md)

**Status:** Unpublished beta candidate for testing. Latest published release: alpha.1. The supported package target remains Ubuntu 24.04 LTS on Linux x86-64; other distributions are experimental until verified.

## Feature freeze

The language feature set is frozen at the existing development baseline: classes and interfaces, namespaces, exceptions, List and Map, and the 31 standard libraries. Only bug fixes, security fixes, documentation, tests and distribution work are in scope before the stable release. No new language features or library APIs are planned.

## Acceptance criteria

The complete Quality Gate must pass without regression, including memory and GC stress, sanitizers, editor, documentation, applications and clean package installation. The package and editor extension must come from the exact tested source revision. Independently verify installation, upgrade, removal, language selection, and representative practical applications. Record any unsupported distribution and known limitation. The beta is not production-ready.

## Artifacts and publication

The expected candidates are `akdlang_1.0.0-beta.1_amd64.deb`, `akdlang-0.9.201.vsix`, `SHA256SUMS` and `SOURCE_COMMIT`. Check the manifest, version and source revision. The owner must approve the final main revision before tagging or publishing; no PPA, signature or public release is claimed.

[Installation guide](en/install.md) · [Known limitations](en/limitations.md)
