# akdLang

**Academic Knowledge Development Language** — Standard Version 1.0.0-alpha.1 · Linux x86-64

akdLang is a compiled language for science, engineering and teaching. Its compiler writes native executables by itself, and 30 libraries cover mathematics, matrices, statistics, signals, images, texts, files, databases and networks.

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

> This is an alpha version, not for production. **The project has not chosen a licence yet**, so the code may not be copied or distributed: see [licensing](docs/LICENCIAMENTO.md). The versions of the language are planned as `1.0.0-alpha.1`, `1.0.0-beta.1`, `1.0.0-rc.1` and `1.0.0`.
