# akdLang 标准版文档

[🇺🇸 English](../en/README.md) · [🇧🇷 Português (Brasil)](../pt-BR/README.md) · [🇪🇸 Español](../es-ES/README.md) · [🇫🇷 Français](../fr-FR/README.md) · [🇩🇪 Deutsch](../de-DE/README.md) · [🇯🇵 日本語](../ja-JP/README.md) · [🇨🇳 简体中文](../zh-CN/README.md)

英语版是基准文档。用户手册、API 参考、诊断参考及各库的详细技术规范均提供七种语言版本。译文已经过人工智能辅助审校，但尚未由母语人士审核确认。并非所有函数都已有独立的详细示例；历史开发记录另行维护。

**Academic Knowledge Development Language (SE)** 面向 Linux x86-64。当前源代码版本为 `1.0.0-beta.1`；功能范围已冻结，以开展 Beta 验收测试；仅计划进行修复、测试、文档和打包工作。此版本请使用 `akdlang` 命令和 `.akdl` 源文件。[技术记录](../README.md) 目前主要以葡萄牙语编写。

## 开始编程

[类与实例方法回调](objects.md)

- [安装](install.md)：经过测试的候选软件包、从源代码构建及全新机器验证
- [Beta.1 候选版本发布说明](../RELEASE-1.0.0-beta.1.zh-CN.md)
- [Alpha.2 候选版本发布说明](../RELEASE-1.0.0-alpha.2.zh-CN.md)
- [入门](first-steps.md)：第一个程序、函数、向量和矩阵
- [语言参考](language.md)：类型、运算符、控制流、模块、结构和内存
- [示例](../../examples/README.zh-CN.md) 和 [九个应用程序](../../applications/README.zh-CN.md)

## 参考与工具

- [命令行](cli.md)
- [标准库 API](libraries.md)：31 个库，700 个函数
- [库的详细技术规范](libraries/README.md)
- [AKMATH：对数（计算示例）](akmath-logarithms.md)
- [文档规范（英语）](../DOCUMENTATION-STANDARD.md) 和 [生态系统路线图](../ECOSYSTEM.zh-CN.md)
- [调试及 VS Code](debugging.md) · [VS Code 扩展指南](../../extension/README.zh-CN.md)
- [错误与消息](errors.md) 和 [消息语言](languages.md)
- [质量与测试（原文）](../../QA.md)，包括 [AKQUALY](libraries/AKQUALY.md)

## 分发与限制

- [已知限制](limitations.md)
- [许可证](licensing.md)
- [贡献指南（原文）](../../CONTRIBUTING.md)

`qa/test-docs.py` 编译并运行本手册中标记为 akdlang 的代码示例，也检查相对链接及自动生成的参考页面。
