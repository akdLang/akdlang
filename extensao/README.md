# akdLang for Visual Studio Code

Syntax highlighting, snippets, completion, signature help, hover documentation, go to definition, live diagnostics with quick fixes, and debugging with breakpoints, stepping and local variables, for `.akdl` files.

Install the VSIX matching the compiler release (alpha.2 uses extension 0.9.102). See the [official repository and installation documentation](https://github.com/thiagoalanjs/akdlang/blob/main/docs/en/install.md).

It needs the akdLang compiler, `akdlangc`, on Linux x86-64. Install the package `akdlang`, or give its path in the setting `akdlang.compilerPath`.

- **Run File** and **Debug File** are in the title of the editor.
- For `Scn`, type `input 42` in the Debug Console while the program runs, or use **Send Input to Scn**.
- **Select Message Language** offers 🇺🇸 English, 🇧🇷 Português (Brasil), 🇪🇸 Español, 🇫🇷 Français, 🇩🇪 Deutsch, 🇯🇵 日本語 and 🇨🇳 简体中文. The default is the language of the compiler (`akdlang config get language`). The names of the commands follow the language of VS Code itself.

The compiler only runs in a trusted workspace.

## Licence

Copyright 2026 Thiago Alan. Apache License 2.0 with the LLVM exception.
