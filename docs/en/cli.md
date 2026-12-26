# Command line

| Command | What it does |
|---|---|
| `akdlangc prog.akdl -o prog` | Compiles and writes the executable `prog` |
| `akdlangc prog.akdl` | The same, with the name of the source |
| `akdlangc exec prog.akdl [arguments]` | Compiles and runs, leaving no files |
| `akdlangc --check prog.akdl` | Looks for the first error, writes nothing |
| `akdlangc --check-all prog.akdl` | Shows up to 20 errors |
| `akdlangc --debug prog.akdl -o prog` | Compiles for the debugger of VS Code |
| `akdlangc --libs` | Lists the libraries |
| `akdlangc --version` | Shows the edition, version and target |
| `akdlangc --help` | Shows the help |
| `akdlangc config set language pt-BR` | Stores the language of the messages |
| `akdlangc config get language` | Shows the language in use |
| `akdlangc config reset language` | Goes back to the language of the installation |
| `akdlangc --lang pt-BR …` | Uses a language in this command only |

For a fresh build from the current source, `akdlangc --version` reports:

```text
akdLang SE 1.0.0-alpha.1
Standard Edition
Academic Knowledge Development Language
Target: x86_64-linux
```

The earlier published alpha binary may still say `SV` / Standard Version.

## Exit codes

| Code | Meaning |
|---|---|
| 0 | Success |
| 1 | Error in the program or in a file |
| 2 | Invalid command |

With `exec`, the exit code is the one of your program. If a signal ended it, the code is 128 plus the number of the signal.

## For tools

Compilation errors also come as a line that starts with `AKD_DIAG`, followed by JSON: `line`, `offset`, `length`, `token` and `message`, which is a stable technical text. In the seven languages, `id` is the identifier of the message and `text` is the translation. Runtime errors come as `AKD_RUNTIME file:line: message`.
