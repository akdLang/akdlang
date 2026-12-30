# 命令行

[🇺🇸 English](../en/cli.md) · [🇧🇷 Português (Brasil)](../pt-BR/cli.md) · [🇪🇸 Español](../es-ES/cli.md) · [🇫🇷 Français](../fr-FR/cli.md) · [🇩🇪 Deutsch](../de-DE/cli.md) · [🇯🇵 日本語](../ja-JP/cli.md) · [🇨🇳 简体中文](../zh-CN/cli.md)

通常使用 `akdlang`；`akdlangc` 仍是兼容的编译器入口。从源代码构建后可使用 `./akdlang`，而 Debian 软件包安装这两个命令。

| 命令 | 用途 |
|---|---|
| `akdlang prog.akdl -o prog` | 编译并写入可执行文件 `prog` |
| `akdlang prog.akdl` | 同上，使用源文件的名称 |
| `akdlang exec prog.akdl [arguments]` | 编译并运行，不留下文件 |
| `akdlang --check prog.akdl` | 查找第一个错误，不写入文件 |
| `akdlang --check-all prog.akdl` | 最多显示 20 个错误 |
| `akdlang --debug prog.akdl -o prog` | 编译供 VS Code 调试器使用 |
| `akdlang --libs` | 列出库 |
| `akdlang --version` | 显示版本类别及版本号 |
| `akdlang --help` | 显示帮助 |
| `akdlang config set language pt-BR` | 保存消息语言 |
| `akdlang config get language` | 显示当前使用的语言 |
| `akdlang config reset language` | 恢复安装时选择的语言 |
| `akdlang --lang pt-BR …` | 只在本次命令中使用指定语言 |

对于 alpha.2 候选软件包或从当前源代码全新构建的版本，`akdlang --version` 输出：

```text
akdLang SE 1.0.0-alpha.2
Standard Edition
Academic Knowledge Development Language
Target: x86_64-linux
```

较早的 alpha.1 版本显示 `SV` / Standard Version。在交互式终端中，名称和版本使用紫色，版本类别使用浅灰色。重定向输出及 `NO_COLOR` 模式保持纯文本。

## 退出码

| 代码 | 含义 |
|---|---|
| 0 | 成功 |
| 1 | 程序或文件错误 |
| 2 | 无效命令 |

使用 `exec` 时，退出码是程序自身的退出码。如果程序因信号结束，退出码为 128 加上信号编号。

## 供工具使用

编译错误也会输出以 `AKD_DIAG` 开头的一行，后接 JSON：`line`、`offset`、`length`、`token` 以及稳定的技术文本 `message`。七种语言共用同一消息标识符 `id`，而 `text` 是译文。运行时错误的格式为 `AKD_RUNTIME file:line: message`。
