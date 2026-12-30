# Debugging and the VS Code extension

[🇺🇸 English](../en/debugging.md) · [🇧🇷 Português (Brasil)](../pt-BR/debugging.md) · [🇪🇸 Español](../es-ES/debugging.md) · [🇫🇷 Français](../fr-FR/debugging.md) · [🇩🇪 Deutsch](../de-DE/debugging.md) · [🇯🇵 日本語](../ja-JP/debugging.md) · [🇨🇳 简体中文](../zh-CN/debugging.md)

Install the VSIX matching your compiler; for the alpha.2 candidate, obtain it alongside the Debian package from the [installation guide](install.md). It can also be built with `extension/empacotar.sh`:

```bash
code --install-extension akdlang-0.9.102.vsix
```

The alpha.1 extension (`0.9.101`) is older. Reinstall the matching VSIX after upgrading the compiler, then run **Developer: Reload Window** in VS Code.

The extension looks for the compatible compiler binary `akdlangc` in the `PATH`. To use the compiler you have just built in the repository root, set `akdlang.compilerPath` in the workspace's `.vscode/settings.json`:

```json
{
  "akdlang.compilerPath": "./akdlangc"
}
```

If the setting does not resolve in your workspace, use the absolute path to the freshly built compiler. Reload the VS Code window after changing it. Rebuild and reinstall the extension when its catalog changes.

## While you write

- Colours, snippets, completion and the parameters of each function.
- Errors are underlined while you type, with an explanation. **Ctrl+.** offers a correction for the common ones.
- Hold the mouse over a name to see what it is. **F12** goes to its definition, also in an imported file.

## Run and debug

**Run File** and **Debug File** are at the top right of the editor. To debug:

1. Click to the left of a line number, or press **F9**, to set a breakpoint.
2. Choose **akdLang: Debug File**. The program stops at the first statement.
3. **F5** continues, **F10** runs one line, **F11** goes into a function and **Shift+F11** leaves it.
4. The local variables are in **Variables**.

If the program reads with `Scn`, type `input 42` in the Debug Console while it runs, or use **akdLang: Send Input to Scn**.

## Language of the messages

Click the flag in the status bar, or use **akdLang: Select Message Language**. The names of the commands follow the language of VS Code itself.

## Limits

- Linux x86-64, in a trusted workspace.
- The stack shows only the current function, and variables cannot be changed while the program is stopped.
- To stop inside an imported file, the launch configuration needs `"modules": true`, which is the default.
