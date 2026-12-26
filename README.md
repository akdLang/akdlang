# akdLang

<img src="docs/assets/akdlang-logo.png" alt=".akdLang logo" width="240">

**Academic Knowledge Development Language** — Standard Version 1.0.0-alpha.1 · Linux x86-64

akdLang is a compiled language for science, engineering and teaching. Its compiler writes native executables by itself, and 31 libraries cover mathematics, matrices, statistics, signals, images, texts, files, databases, networks and software quality.

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> "The root of 2 is " >> Fcc_SQRT(2) \L;
    ret 0;
::EFcc
```

```bash
akdlangc exec root.akdl
```

- [Documentation](docs/en/README.md): installation, first steps, language, libraries and errors
- [Nine complete applications](aplicacoes/README.md)
- [VS Code extension](extensao/README.md)
- [How to contribute](CONTRIBUTING.md) · [Test catalog](docs/testes/README.md) · [Technical history](docs/HISTORICO-ALPHA.md) (in Portuguese)

Errors and messages are available in 🇺🇸 English, 🇧🇷 Português, 🇪🇸 Español, 🇫🇷 Français, 🇩🇪 Deutsch, 🇯🇵 日本語 and 🇨🇳 简体中文. The language you program in is the same in all of them.

> This is an alpha version, not for production. The versions of the language are planned as `1.0.0-alpha.1`, `1.0.0-beta.1`, `1.0.0-rc.1` and `1.0.0`.

## Licence

Copyright 2026 Thiago Alan. [Apache 2.0 with the LLVM exception](LICENSE): the programs that you compile do not need to carry the notice of akdLang. The binaries also carry parts of glibc, GMP and the GCC runtime, under their own licences: see [licensing](docs/en/licensing.md) before you distribute a compiled program.
