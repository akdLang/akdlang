# Command line

[🇺🇸 English](../en/cli.md) · [🇧🇷 Português (Brasil)](../pt-BR/cli.md) · [🇪🇸 Español](../es-ES/cli.md) · [🇫🇷 Français](../fr-FR/cli.md) · [🇩🇪 Deutsch](../de-DE/cli.md) · [🇯🇵 日本語](../ja-JP/cli.md) · [🇨🇳 简体中文](../zh-CN/cli.md)

Use `akdlang` for normal operation; `akdlangc` remains the compatible compiler entry point. The source checkout provides `./akdlang` after building, and the Debian package installs both commands.

| Command | What it does |
|---|---|
| `akdlang prog.akdl -o prog` | Compiles and writes the executable `prog` |
| `akdlang prog.akdl` | The same, with the name of the source |
| `akdlang exec prog.akdl [arguments]` | Compiles and runs, leaving no files |
| `akdlang --check prog.akdl` | Looks for the first error, writes nothing |
| `akdlang --check-all prog.akdl` | Shows up to 20 errors |
| `akdlang --debug prog.akdl -o prog` | Compiles for the debugger of VS Code |
| `akdlang --libs` | Lists the libraries |
| `akdlang --version` | Shows the edition and version |
| `akdlang --help` | Shows the help |
| `akdlang config set language pt-BR` | Stores the language of the messages |
| `akdlang config get language` | Shows the language in use |
| `akdlang config reset language` | Goes back to the language of the installation |
| `akdlang --lang pt-BR …` | Uses a language in this command only |

For the alpha.2 candidate package or a fresh build from the current source, `akdlang --version` reports:

```text
akdLang SE 1.0.0-alpha.2
Standard Edition
Academic Knowledge Development Language
Target: x86_64-linux
```

The older alpha.1 release says `SV` / Standard Version. In an interactive terminal, the name and version use purple and the edition uses light grey. Redirected output and `NO_COLOR` remain plain text.

## Exit codes

| Code | Meaning |
|---|---|
| 0 | Success |
| 1 | Error in the program or in a file |
| 2 | Invalid command |

With `exec`, the exit code is the one of your program. If a signal ended it, the code is 128 plus the number of the signal.

## For tools

Compilation errors also come as a line that starts with `AKD_DIAG`, followed by JSON: `line`, `offset`, `length`, `token` and `message`, which is a stable technical text. In the seven languages, `id` is the identifier of the message and `text` is the translation. Runtime errors come as `AKD_RUNTIME file:line: message`.
