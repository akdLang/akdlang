# akdLang for Visual Studio Code

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

Syntax highlighting, snippets, completion, signature help, hover documentation, go to definition, live diagnostics with quick fixes, and debugging with breakpoints, stepping and local variables, for `.akdl` files.

Install the VSIX matching the compiler release (alpha.2 uses extension 0.9.102). See the [official repository and installation documentation](https://github.com/akdLang/akdlang/blob/main/docs/en/install.md).

It needs the akdLang compiler, `akdlangc`, on Linux x86-64. Install the package `akdlang`, or give its path in the setting `akdlang.compilerPath`.

- **Run File** and **Debug File** are in the title of the editor.
- For `Scn`, type `input 42` in the Debug Console while the program runs, or use **Send Input to Scn**.
- **Select Message Language** offers 🇺🇸 English, 🇧🇷 Português (Brasil), 🇪🇸 Español, 🇫🇷 Français, 🇩🇪 Deutsch, 🇯🇵 日本語 and 🇨🇳 简体中文. The default is the language of the compiler (`akdlang config get language`). The names of the commands follow the language of VS Code itself.

## Start a new source file

Create an empty `.akdl` file and press **Ctrl+Space** to choose a complete
`main` or Hello World program. Alternatively, type `main` or `hello`
and accept the snippet with Enter or Tab. Typing `Int Fcc_M` also offers
the main function structure. The cursor moves to the editable body; Tab
navigates snippet placeholders. Nothing is inserted without your selection.

Starter snippets also include `void`, `namespace`, `var` and `readint`.
Use the existing `if`, `for`, `while`, `class` and `ref` snippets to
build the rest of the program. `Void` uses the same type highlighting
scope as `Int`, `Float`, `Double` and `Str`; the selected VS Code theme
controls the actual color.

## Diagnostics and Quick Fix

Click the language flag in the status bar (or run **akdLang: Select Message
Language**) to change diagnostics, hover documentation and correction titles.
Choose **Same as the compiler** to follow the stored compiler language; the
extension refreshes it when VS Code regains focus. English is the fallback.
This setting does not translate source keywords.

On an underlined diagnostic, press **Ctrl+.** and select an akdLang action.
For example, the extension can correct a missing semicolon, Psh/Scn operator,
or missing library import. It can also suggest inserting REF into a call,
when the compiler confirms that the argument is then valid.
For AKD302 (duplicate or reserved function), the underline covers the function
name, not the opening parenthesis. The explicit rename action changes only
that declaration, to a name free in the file and in the modules it imports;
review call sites yourself. If two MAIN-like functions
exist but no actual entry point is present, an explicit entry-point action
may be offered. These semantic actions are not applied automatically.
The VS Code or Copilot **Fix** action is separate from akdLang Quick Fix.

The compiler only runs in a trusted workspace. Until you trust it, the
automatic language is English, and run, build and debug are refused.

## Licence

Copyright 2026 Thiago Alan. Apache License 2.0 with the LLVM exception.

