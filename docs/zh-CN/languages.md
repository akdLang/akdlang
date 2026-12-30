# 消息语言

[🇺🇸 English](../en/languages.md) · [🇧🇷 Português (Brasil)](../pt-BR/languages.md) · [🇪🇸 Español](../es-ES/languages.md) · [🇫🇷 Français](../fr-FR/languages.md) · [🇩🇪 Deutsch](../de-DE/languages.md) · [🇯🇵 日本語](../ja-JP/languages.md) · [🇨🇳 简体中文](../zh-CN/languages.md)

编译器、编译后的程序及扩展的错误和消息支持七种语言：`en-US`、`pt-BR`、`es-ES`、`fr-FR`、`de-DE`、`ja-JP` 和 `zh-CN`。

**编程语言本身不变。** 关键字、类型、函数、库及源代码中自定义的文本在各语言环境下都保持一致。同一源代码在所有语言环境中生成相同的可执行文件及相同的结果。

## 采用哪种语言

按以下优先级选择第一个已配置的语言：

1. `--lang`，仅作用于单次命令。扩展也使用此优先级。
2. 用户的选择：`akdlang config set language de-DE`。
3. 安装时选择的语言。
4. 英语。

不会使用系统的语言设置。`pt_BR` 被识别为 `pt-BR`。

编译后的程序包含所有七种语言，并遵循运行机器上的同样优先顺序，从而以运行程序的用户所选的语言显示消息。

## 在程序中

`Fcc_DBERR()` 等函数返回所选语言的文本。将这些文本显示给用户，但不要在代码中比较消息文本：请判断函数返回值，例如 `NULL`、`-1` 或 `FALSE`。

操作系统、数据库或其他库返回的文本会原样显示，不进行翻译。

## 翻译状态

这些译文借助人工智能编写并进行自动检查：所有的消息都包含七种语言，并保留相同的参数。**尚未由母语使用者审校**，该审校计划在 beta 阶段进行。欢迎在 `locales/` 中提交修改：每种语言有一个对应文件，可通过 `python3 locales/gerar.py --check` 进行检查。
