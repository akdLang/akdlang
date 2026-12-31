# akdLang Standard Edition documentation

[🇺🇸 English](../en/README.md) · [🇧🇷 Português (Brasil)](../pt-BR/README.md) · [🇪🇸 Español](../es-ES/README.md) · [🇫🇷 Français](../fr-FR/README.md) · [🇩🇪 Deutsch](../de-DE/README.md) · [🇯🇵 日本語](../ja-JP/README.md) · [🇨🇳 简体中文](../zh-CN/README.md)

English is the canonical reference. The user manual, API and diagnostic references, and detailed library contracts are available in all seven languages. The translations have been reviewed with AI assistance, not approved by native human reviewers. Individual worked examples are not yet available for every function; the historical development records are separate.

**Academic Knowledge Development Language (SE)** for Linux x86-64. The current source version is `1.0.0-beta.1`; the feature set is frozen for beta acceptance testing; only fixes, tests, documentation and packaging are planned. Use the `akdlang` command and `.akdl` source files for this revision. English is the reference language for the user manual. [Technical records](../README.md) are mostly in Portuguese.

## Start programming

[Classes and instance callbacks](objects.md)

- [Installation](install.md): tested candidate package, source build and clean-machine verification
- [Beta.1 candidate release notes](../RELEASE-1.0.0-beta.1.md)
- [Alpha.2 candidate release notes](../RELEASE-1.0.0-alpha.2.md)
- [First steps](first-steps.md): your first program, functions, vectors and matrices
- [Language reference](language.md): types, operators, flow control, modules, structures and memory
- [Examples](../../examples/README.md) and [nine applications](../../applications/README.md)

## Reference and tools

- [Command line](cli.md)
- [Standard library API](libraries.md): 31 libraries, 700 functions
- [Detailed library contracts](libraries/README.md)
- [AKMATH: logarithms (worked examples)](akmath-logarithms.md)
- [Documentation standard](../DOCUMENTATION-STANDARD.md) and [ecosystem roadmap](../ECOSYSTEM.md)
- [Debugging and VS Code](debugging.md) · [VS Code extension guide](../../extension/README.md)
- [Errors and messages](errors.md) and [message languages](languages.md)
- [Quality and testing](../../QA.md), including [AKQUALY](libraries/AKQUALY.md)

## Distribution and limitations

- [Known limitations](limitations.md)
- [Licensing](licensing.md)
- [Contributing](../../CONTRIBUTING.md)

The code examples in this manual are compiled and run by `qa/test-docs.py`; relative links and generated reference pages are also checked.
