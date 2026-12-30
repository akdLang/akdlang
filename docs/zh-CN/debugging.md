# 调试及 VS Code 扩展

[🇺🇸 English](../en/debugging.md) · [🇧🇷 Português (Brasil)](../pt-BR/debugging.md) · [🇪🇸 Español](../es-ES/debugging.md) · [🇫🇷 Français](../fr-FR/debugging.md) · [🇩🇪 Deutsch](../de-DE/debugging.md) · [🇯🇵 日本語](../ja-JP/debugging.md) · [🇨🇳 简体中文](../zh-CN/debugging.md)

安装与编译器匹配的 VSIX；对于 alpha.2 候选版本，请根据[安装指南](install.md)将扩展和 Debian 软件包一并获取。也可以使用 `extension/empacotar.sh` 构建扩展：

```bash
code --install-extension akdlang-0.9.102.vsix
```

alpha.1 的扩展（`0.9.101`）较旧。编译器升级后，请重新安装与其匹配的 VSIX，然后在 VS Code 中执行 **Developer: Reload Window**（开发人员：重新加载窗口）。

扩展在 `PATH` 中查找兼容的编译器二进制文件 `akdlangc`。如果要使用刚刚在仓库根目录构建的编译器，请在工作区的 `.vscode/settings.json` 中设置 `akdlang.compilerPath`：

```json
{
  "akdlang.compilerPath": "./akdlangc"
}
```

如果该设置无法在工作区中解析，请使用新构建编译器的绝对路径。修改后重新加载 VS Code 窗口。目录数据发生变化后，请重新构建及安装扩展。

## 编写时

- 语法着色、代码片段、自动补全及每个函数的参数。
- 输入时在错误处显示下划线和说明。**Ctrl+.** 为常见错误提供修复建议。
- 将鼠标悬停在名称上即可了解其含义。**F12** 跳转到定义，也支持导入的文件。

## 运行和调试

编辑器右上角有 **Run File**（运行文件）及 **Debug File**（调试文件）按钮。调试步骤如下：

1. 单击行号左侧或按 **F9** 设置断点。
2. 选择 **akdLang: Debug File**。程序在第一条语句处暂停。
3. **F5** 继续运行，**F10** 单步跳过，**F11** 单步进入函数，**Shift+F11** 单步跳出函数。
4. 在 **Variables**（变量）中查看局部变量。

如果程序通过 `Scn` 读取输入，请在运行过程中在调试控制台输入 `input 42`，或者使用 **akdLang: Send Input to Scn**。

## 消息语言

单击状态栏中的国旗，或者使用 **akdLang: Select Message Language**。命令名称遵循 VS Code 自身的界面语言。

## 限制

- 仅支持 Linux x86-64，且须在受信任的工作区中运行。
- 调用栈只显示当前函数；程序暂停期间不能修改变量。
- 要在导入的文件中暂停，启动配置需设置 `"modules": true`，这是默认设置。
