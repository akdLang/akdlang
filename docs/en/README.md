# akdLang Standard Edition documentation

**Academic Knowledge Development Language (SE)** for Linux x86-64. The current source version is `1.0.0-alpha.2`; the project is under beta testing after the feature freeze, and no beta package has been released. Use the `akdlang` command and `.akdl` source files for this revision. English is the reference language of current documentation and project layout. Original historical QA records are preserved in their recorded language.

## Start programming

[Object-oriented programming](objects.md) · [Namespaces](language.md#namespaces)

- [Installation](install.md): tested candidate package, source build and clean-machine verification
- [Alpha.2 candidate release notes](../RELEASE-1.0.0-alpha.2.md)
- [First steps](first-steps.md): your first program, functions, vectors and matrices
- [Language reference](language.md): types, operators, flow control, modules, structures, classes, namespaces and memory
- [Examples](../../examples/README.md) and [nine applications](../../applications/README.md)

## Reference and tools

- [Command line](cli.md)
- [Standard library API](libraries.md): 31 libraries, 638 functions
- [Debugging and VS Code](debugging.md)
- [Errors and messages](errors.md) and [message languages](languages.md)
- [Quality and testing](../../QA.md), including [AKQUALY](../libraries/AKQUALY.md)

## Distribution and limitations

- [Known limitations](limitations.md)
- [Licensing](licensing.md)
- [Contributing](../../CONTRIBUTING.md)

The code examples in this manual are compiled and run by `qa/test-docs.py`; relative links and generated reference pages are also checked.
