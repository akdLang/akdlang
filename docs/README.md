# Documentation and repository map

English is the canonical language of the project structure and current documentation. The seven supported message languages apply to compiler/runtime diagnostics and localizable editor resources, not programming syntax or directory names. Historical contracts, test cards, expected output, IDs and recorded evidence retain their original language and identity.

## Documentation

- [User manual](en/README.md), including installation, syntax, CLI, debugging, [objects](en/objects.md), [namespaces](en/language.md#namespaces) and limitations.
- [Standard library API](en/libraries.md) and [detailed contracts](libraries/README.md).
- [Examples](../examples/README.md) and [applied demonstrations](../applications/README.md).
- [Contribution policy](../CONTRIBUTING.md), [QA guide](../QA.md) and [historical test catalog](testing/README.md).
- [Namespace contract](NAMESPACE-01.md).
- [Historical technical archive](archive/technical/README.md) · [Original technical records at the pre-migration revision](https://github.com/thiagoalanjs/akdlang/tree/01937681643f8cd412b281c0820162e25902d906/docs), including POO-01–18, core and sprint decisions.
- [Historical QA archive](archive/qa/README.md).

## Repository layout

```text
akdlang/
├── akdlangc.cpp        # native compiler
├── runtime.c          # runtime
├── runtime_native.c   # dynamic library integration
├── libraries/         # native library implementation and API declarations
├── localization/      # seven diagnostic catalogs and generators
├── vscode/            # VS Code extension and tests
├── applications/      # complete demonstration applications
├── examples/          # runnable examples
│   ├── libraries/
│   ├── modules/
│   ├── namespaces/
│   ├── native/
│   ├── oop/
│   └── quality/
├── qa/                # automated quality gates
├── tests/             # regression fixtures
├── docs/
│   ├── en/            # canonical English user manual
│   ├── libraries/     # English library contracts
│   ├── testing/       # historical scenario and evidence catalog
│   ├── archive/       # previous reports
│   └── assets/        # official identity
├── debian/            # packaging
└── .github/           # continuous integration
```

Run `./build.sh`, `./test-regression.sh`, `./test-all.sh`, `./test-tools.sh`, `./test-memory.sh` and `./test-sanitizers.sh` from the root. Build the Debian package with `./package.sh`.

This migration changes repository paths, not language semantics, CLI spellings or diagnostic translations. Older evidence references the paths and labels used at its original revision.
