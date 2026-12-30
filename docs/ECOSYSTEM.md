# akdLang GitHub ecosystem

[🇺🇸 English](ECOSYSTEM.md) · [🇧🇷 Português (Brasil)](ECOSYSTEM.pt-BR.md) · [🇪🇸 Español](ECOSYSTEM.es-ES.md) · [🇫🇷 Français](ECOSYSTEM.fr-FR.md) · [🇩🇪 Deutsch](ECOSYSTEM.de-DE.md) · [🇯🇵 日本語](ECOSYSTEM.ja-JP.md) · [🇨🇳 简体中文](ECOSYSTEM.zh-CN.md)

## Repository responsibilities

This is a phased organization plan, not a claim that the proposed repositories already exist. As of this inventory, the private organization repository is [akdLang/akdlang](https://github.com/akdLang/akdlang). The two established demonstration repositories are currently maintained under the owner's personal account.

| Repository | Responsibility | Status |
|---|---|---|
| `akdlang` | Compiler, runtime, standard library implementations, ABI, language specification, regression tests and release packaging | Existing; retain the canonical repository and its history |
| `.github` | Organization profile and project navigation | Proposed; publish only approved information |
| `documentation` | Versioned user manual and seven-language function reference | Proposed; first stabilize the documentation inside the core repository |
| `guldin` | Guldin Framework, native application architecture and reusable components | Planned; do not present unimplemented features as available |
| `vscode-akdlang` | Editor integration, grammar, completion, diagnostics and debugger | Proposed extraction after compiler/editor compatibility is tested |
| `examples` | Small tutorials and applied, standalone demonstrations | Proposed; core regression fixtures remain in the compiler repository |
| [akdCRM](https://github.com/thiagoalanjs/akdCRM) | CRM demonstration | Existing personal repository; transfer only after validating remotes, secrets and workflows |
| [SuperMarketAKD](https://github.com/thiagoalanjs/SuperMarketAKD) | Retail and stock demonstration | Existing personal repository; same transfer safeguards |

## Libraries

Keep the bundled standard libraries (including AKMATH, AKMAG, AKTRIX and AKQUALY) in `akdlang` while they share compiler registration, runtime code, distribution and the mandatory quality gate. Repository separation is not a reason to introduce an unstable ABI or duplicate source. Independently distributed optional libraries may have their own repositories once their API, dependency, packaging and compatibility contracts are proven. Use versioned release artifacts to couple projects, not a moving branch.

## Migration gates

1. Prepare the organization overview and repository map. Keep the current repository private; no new public disclosures without the maintainer's approval.
2. Introduce the [documentation standard](DOCUMENTATION-STANDARD.md) and pilot the seven languages. Inventory all public API symbols from the versioned compiler/library registry.
3. Prepare new repositories privately when appropriate, with ownership, licensing, CI, contribution instructions, version compatibility, and verified links. Preserve history and issue/PR references. Confirm before moving established repositories or changing visibility.
4. Extract documentation, editor or examples only after reproducing clean installation, the complete existing quality gate, and cross-repository compatibility. Preserve existing entry points and links during the transition; no core files or branches are removed by this proposal.
5. Release by reviewed PRs; no merge without maintainer authorization. Do not promote a repository solely because its README exists.

The migration must not block the ongoing compiler or library development. Each change is isolated and independently reviewable.
