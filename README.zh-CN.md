<p align="center"><img src="docs/assets/akdlang-logo.png" alt=".akdLang logo" width="240"></p>

<h1 align="center">akdLang Standard Edition</h1>
<p align="center"><strong>Academic Knowledge Development Language</strong><br>SE · 原生编译器 · Linux x86-64</p>

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

[文档](docs/zh-CN/README.md) · [快速入门](#快速入门) · [库](docs/zh-CN/libraries.md) · [应用程序](applications/README.zh-CN.md) · [质量（原文）](QA.md)

[生态系统路线图](docs/ECOSYSTEM.zh-CN.md) · [安全政策](SECURITY.zh-CN.md)

## 关于

akdLang 是一种静态类型编程语言，支持过程式编程和面向对象编程，面向科学计算、工程和教育。其编译器直接生成原生 x86-64 可执行文件，无需将用户程序经由 C、汇编器或链接器处理。编译器使用 C++ 编写，运行时和原生库的实现使用 C 编写。

- **31 个标准库，700 个函数：** 数值方法、精确算术、矩阵、统计、物理、信号、图像、文件、数据库、网络和软件测试。
- **语言特性：** 函数、模块、回调、`REF`、`STRUCT`、`LIVE STRUCT` 和自动内存管理。
- **开发工具：** [VS Code 扩展与调试器](extension/README.zh-CN.md)、命令行诊断，以及用于原生测试和 JSON/JUnit 报告的 [AKQUALY](docs/zh-CN/libraries/AKQUALY.md)。
- **七种语言的诊断消息：** English、Português、Español、Français、Deutsch、日本語和简体中文。七种语言使用相同的编程语法。

## 发布状态

| 项目 | 状态 |
|---|---|
| 版本类型 | Standard Edition (SE) |
| 当前源代码版本 | `1.0.0-beta.1` |
| 开发阶段 | Beta：功能范围已冻结，仅进行修复、测试、文档和打包工作。 |
| 最新已发布的预发行版 | [v1.0.0-beta.1](https://github.com/akdLang/akdlang/releases/tag/v1.0.0-beta.1) |
| Beta 验收测试 | 已发布供测试；参阅[安装指南](docs/zh-CN/install.md) |
| 目标平台 | Linux x86-64；Ubuntu 24.04 软件包 |

发布顺序仍为 `1.0.0-alpha.1` → `1.0.0-alpha.2` → `1.0.0-beta.1` → `1.0.0-rc.1` → `1.0.0`。**尚不适合生产环境。** 请参阅[已知限制](docs/zh-CN/limitations.md)。

## 快速入门

官方命令为 `akdlang`。编译器二进制文件 `akdlangc` 仍可用于现有构建集成。仅支持 `.akdl` 源文件。

在全新机器上，请按照[安装指南](docs/zh-CN/install.md)安装经过测试的 Debian 软件包、验证校验和并选择消息语言。请从 [beta.1 预发行版](https://github.com/akdLang/akdlang/releases/tag/v1.0.0-beta.1)下载软件包。

若要改为从源代码构建编译器（需要仓库访问权限），请执行：

```bash
sudo apt update
sudo apt install git build-essential binutils python3 libgmp-dev
git clone https://github.com/akdLang/akdlang.git
cd akdlang
./build.sh
./akdlang --version
```

保存为 `root.akdl`：

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SQRT(2), 6) \L;
    ret 0;
::EFcc
```

```bash
./akdlang exec root.akdl
./akdlang root.akdl -o root
./root
```

预期输出：`1.414214`。若使用 Debian 软件包安装，请参阅[安装指南](docs/zh-CN/install.md)。

## 探索项目

| 领域 | 入门入口 |
|---|---|
| 入门 | [第一步](docs/zh-CN/first-steps.md) · [语言参考](docs/zh-CN/language.md) |
| 标准库 | [API 参考](docs/zh-CN/libraries.md) · [库的详细技术规范](docs/zh-CN/libraries/README.md) |
| 实践项目 | [示例](examples/README.zh-CN.md) · [九个完整应用程序](applications/README.zh-CN.md) |
| 开发工具 | [命令行](docs/zh-CN/cli.md) · [调试](docs/zh-CN/debugging.md) · [诊断](docs/zh-CN/errors.md) |
| 质量 | [测试指南与历史报告（原文）](QA.md) · [贡献指南（原文）](CONTRIBUTING.md) |
| 项目内部结构 | [仓库结构与技术记录（原文）](docs/README.md) |

## 许可证

Copyright 2026 Thiago Alan。 [Apache 2.0 许可证（含 LLVM 例外）](LICENSE)。编译后的程序还包含适用各自许可证的组件；分发前请参阅[许可说明](docs/zh-CN/licensing.md)。
