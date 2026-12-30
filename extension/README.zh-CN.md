# 适用于 Visual Studio Code 的 akdLang

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

为 `.akdl` 文件提供语法高亮、代码片段、补全、签名帮助、悬停文档、跳转到定义、支持快速修复的实时诊断，以及带断点、单步执行和局部变量的调试功能。

安装与编译器版本匹配的 VSIX（alpha.2 使用扩展版本 0.9.102）。请参阅[官方安装文档](../docs/zh-CN/install.md)。

需要 Linux x86-64 上的 akdLang 编译器 `akdlangc`。请安装 `akdlang` 软件包，或在 `akdlang.compilerPath` 设置中指定其路径。

- **Run File** 和 **Debug File** 位于编辑器标题栏。
- 对于 `Scn`，请在程序运行时在 Debug Console 输入 `input 42`，或使用 **Send Input to Scn**。
- **Select Message Language** 提供 🇺🇸 English · 🇧🇷 Português (Brasil) · 🇪🇸 Español · 🇫🇷 Français · 🇩🇪 Deutsch · 🇯🇵 日本語 · 🇨🇳 简体中文。默认采用编译器的语言（`akdlang config get language`）。命令名称遵循 VS Code 本身的显示语言。

## 开始编写新的源文件

创建空的 `.akdl` 文件，按 **Ctrl+Space** 选择完整的 `main` 框架或 Hello World 程序。也可以输入 `main` 或 `hello`，按 Enter 或 Tab 接受代码片段。输入 `Int Fcc_M` 也会提供主函数框架。光标移至可编辑的函数体，Tab 可在占位符之间切换。未经选择不会插入内容。

初始代码片段还包括 `void`、`namespace`、`var` 和 `readint`。使用已有的 `if`、`for`、`while`、`class` 和 `ref` 片段构建程序的其余部分。`Void` 与 `Int`、`Float`、`Double` 和 `Str` 使用相同的类型高亮类别；实际颜色由所选 VS Code 主题决定。

## 诊断和快速修复

点击状态栏中的语言旗帜，或运行 **akdLang: Select Message Language**，即可更改诊断、悬停文档和修复标题的语言。选择 **Same as the compiler** 可遵循编译器保存的语言；当 VS Code 重新获得焦点时，扩展会刷新该设置。回退语言为英语。此设置不会翻译源代码关键字。

在带下划线的诊断处按 **Ctrl+.**，选择一项 akdLang 操作。例如，扩展可修复缺少的分号、错误的 Psh/Scn 运算符或缺少的库导入。若编译器确认参数因此有效，还可建议在调用中插入 REF。对于 AKD302（重复或保留函数），下划线标注函数名称而非左括号。显式重命名操作仅将该声明改为文件及其导入模块中未使用的名称；请自行检查调用位置。如果存在两个类似 MAIN 的函数但没有实际入口点，可能提供显式的入口点操作。这些语义操作不会自动应用。VS Code 或 Copilot 的 **Fix** 操作与 akdLang Quick Fix 相互独立。

编译器仅在受信任的工作区运行。在信任工作区之前，自动选择的语言为英语，运行、构建和调试操作都会被拒绝。

## 许可证

Copyright 2026 Thiago Alan. Apache License 2.0（含 LLVM 例外）。
