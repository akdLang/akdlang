# 许可证

[🇺🇸 English](../en/licensing.md) · [🇧🇷 Português (Brasil)](../pt-BR/licensing.md) · [🇪🇸 Español](../es-ES/licensing.md) · [🇫🇷 Français](../fr-FR/licensing.md) · [🇩🇪 Deutsch](../de-DE/licensing.md) · [🇯🇵 日本語](../ja-JP/licensing.md) · [🇨🇳 简体中文](../zh-CN/licensing.md)

Copyright 2026 Thiago Alan。akdLang 使用 [Apache License 2.0 with the LLVM exception](../../LICENSE)（附带 LLVM 例外条款的 Apache 2.0 许可证），包括文档及示例。允许使用、修改和分发，也允许用于商业产品。本页是概述，不构成法律建议。

## 您的程序

您编写的代码归您所有，可以选择自己的许可证。可执行文件还包含其他组成部分；**将程序交付给他人时**，须满足这些组成部分的条款：

| 可执行文件中的部分 | 许可证 | 应采取的措施 |
|---|---|---|
| akdLang 运行时 | Apache 2.0 with the LLVM exception | 无需额外操作。例外条款涵盖编译器加入程序的部分 |
| GNU C 库 | LGPL 2.1 或更新版本 | 附上声明和许可证；根据 LGPL 提供相应的源代码以及使用修改后的库重新链接的方法 |
| GNU MP 库 | LGPL 3 或更新版本，或者 GPL 2 或更新版本 | 根据所选 LGPL 条款，同样适用上述要求 |
| GCC 运行时 | GPL 3 with the runtime exception | 无需额外操作 |

仅供自己使用的程序没有上述分发义务。许可证原文位于 [licenses](../../licenses)。

用于数据库、HTTP、图像、密码学及正则表达式的库不包含在可执行文件中；程序从系统加载这些库。

关于静态链接，请参阅[依赖项源代码和重新链接指南](../../licenses/GMP-BUILD.txt)。LLVM 例外条款适用于嵌入的 akdLang 代码，不适用于第三方库。分发编译后的应用程序时，必须评估适用于自身分发行为的许可证条件。
