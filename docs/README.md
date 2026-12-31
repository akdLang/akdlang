# Documentation and repository map

The language is **akdLang Standard Edition (SE)**. The [English user manual](en/README.md) is the reference for programming; technical and historical documents in Portuguese are retained.

[Ecosystem roadmap](ECOSYSTEM.md) · [Documentation standard](DOCUMENTATION-STANDARD.md)

## User documentation

| Path | Purpose |
|---|---|
| [en/](en/README.md) | Installation, syntax, CLI, API, errors, debugger and licensing |
| [libraries/](libraries/README.md) | Detailed native library contracts, limits and assumptions |
| [examples/](../examples/README.md) | Small executable programs |
| [applications/](../applications/README.md) | Complete applications |
| [extension/](../extension/README.md) | VS Code extension |

## Contributor documentation

| Path | Purpose |
|---|---|
| [CONTRIBUTING.md](../CONTRIBUTING.md) | Required quality gate and review policy |
| [QA.md](../QA.md) | Testing, evidence and historical reports |
| [tests/](tests/README.md) | Scenarios, traceability, coverage and evidence |
| [backlog-tecnico.md](backlog-tecnico.md) | Technical backlog |
| [DECLARACOES-MULTIPLAS.md](DECLARACOES-MULTIPLAS.md) | Local scalar declaration grammar and acceptance tests |
| [POO-01.md](POO-01.md) | Object orientation, part 1: `CLASS` with public attributes |
| [POO-02.md](POO-02.md) | Object orientation, part 2: `NEW`, references and the life cycle of objects |
| [POO-03.md](POO-03.md) | Object orientation, part 3: methods, `this` and constructors |
| [POO-05.md](POO-05.md) | Object orientation, part 5: inheritance with `EXTENDS` and `SUPER` |
| [POO-06.md](POO-06.md) | Object orientation, part 6: polymorphism with `VIRT`, `OVRD`, `ABSTRACT` and `FINAL` |
| [REVIEW-BETA.md](REVIEW-BETA.md) | Proposed syntax and organization review before the official release |
| [PUBLICACAO.md](PUBLICACAO.md) | Release process |
| [RELEASE-1.0.0-beta.1.md](RELEASE-1.0.0-beta.1.md) | Beta candidate, feature freeze and acceptance checklist |
| [RELEASE-1.0.0-alpha.2.md](RELEASE-1.0.0-alpha.2.md) | Historical candidate release notes and acceptance checklist |
| [LICENCIAMENTO.md](LICENCIAMENTO.md) | Licensing decisions |
| [RENOMEACAO.md](RENOMEACAO.md) | Previous Akade → akdLang migration |
| [SPRINT-10.md](SPRINT-10.md) | Alpha completion and links to delivery records |
| [HISTORICO-ALPHA.md](HISTORICO-ALPHA.md) · [archive/qa/](archive/qa/README.md) | Preserved historical documentation and older QA logs |

## Source layout

```text
akdlang/
├── akdlangc.cpp       # compiler and command line
├── runtime.c         # native runtime
├── runtime_native.c  # dynamic-library support
├── libraries/      # native library source and API declarations
├── locales/          # message catalogs and generators
├── extension/         # VS Code extension generator and tests
├── examples/         # runnable akdLang samples
├── applications/       # complete example applications
├── qa/               # automated checks and editor tooling
├── tests/            # regression fixtures
├── docs/             # current documentation and technical history
│   ├── en/           # English user manual
│   ├── libraries/  # detailed library documentation
│   ├── tests/       # traceable test catalog
│   ├── archive/qa/   # older alpha reports and logs
│   └── assets/       # official logo
├── debian/           # package metadata
└── .github/          # CI workflow and validation
```

The build and test entry points remain at the root. Historical data is not current proof of the quality of a new commit; refer to the checks and artifacts of the relevant PR.
