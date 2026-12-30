# akdLang SE 1.0.0-alpha.2 — 候选发布版

[🇺🇸 English](RELEASE-1.0.0-alpha.2.md) · [🇧🇷 Português (Brasil)](RELEASE-1.0.0-alpha.2.pt-BR.md) · [🇪🇸 Español](RELEASE-1.0.0-alpha.2.es-ES.md) · [🇫🇷 Français](RELEASE-1.0.0-alpha.2.fr-FR.md) · [🇩🇪 Deutsch](RELEASE-1.0.0-alpha.2.de-DE.md) · [🇯🇵 日本語](RELEASE-1.0.0-alpha.2.ja-JP.md) · [🇨🇳 简体中文](RELEASE-1.0.0-alpha.2.zh-CN.md)

**状态：** 预发布候选版，正在进行验收测试。最近公开发布的版本：alpha.1。  
**目标平台：** Linux x86-64 / Ubuntu 24.04 LTS (amd64).

## 自 alpha.1 以来的变更

- **Standard Edition (SE)** 取代 Standard Version (SV)；`--version` 包含目标平台信息。
- 官方命令行接口：`akdlang`；`akdlangc` 仍保持兼容。仅接受 `.akdl` 源文件和模块。
- 支持声明多个局部标量变量，可选的初始化表达式从左到右求值；参见[语法和示例（葡萄牙语原文）](DECLARACOES-MULTIPLAS.md)。
- AKQUALY：原生测试套件、断言和 JSON/JUnit 报告。
- VS Code 扩展 0.9.102 可识别更新后的语法和库目录。
- 安装程序会显示 SE 版本以及英文的语言选择提示，即使终端尺寸为 80×24 也如此。
- 权威代码仓库： [akdLang/akdlang](https://github.com/akdLang/akdlang).

## 验收检查清单

请使用成功的 CI 运行所产生的制品，在全新安装的 Ubuntu 24.04 amd64 环境中以普通用户身份执行检查。

| 检查项 | 预期结果 |
|---|---|
| 验证 `SHA256SUMS` | 两个制品均验证通过 |
| 使用 `apt install ./akdlang_1.0.0-alpha.2_amd64.deb` 安装 | 无错误；语言选择提示为英文 |
| `akdlang --version` | SE 1.0.0-alpha.2, Target: x86_64-linux |
| `dpkg-query -W akdlang` | 1.0.0~alpha.2 |
| 运行并编译[安装指南](zh-CN/install.md)中的 hello 示例 | 两次执行均输出 42 |
| 将 hello 的副本扩展名改为 .akd 后尝试运行 | 退出码 2，提示源文件扩展名问题 |
| `akdlang config set language pt-BR` | 后续诊断信息为葡萄牙语 |
| `akdlang exec /usr/share/doc/akdlang/examples/libraries/akdb.akdl` | SQLite 无需独立服务器即可运行 |
| 在 VS Code 中安装对应的 VSIX | 可以识别 .akdl、AKQUALY 和多重声明 |
| 卸载、重新安装并彻底清除（purge） | 软件包已卸载；purge 删除系统配置，保留用户配置和项目 |

记录 Ubuntu 版本、架构、确切的源代码修订版本和执行结果。附上安装程序与 VS Code 的截图，并在失败时记录命令输出。

## 发布

仅在 PR 通过 Quality Gate 且全新环境验收测试通过后，负责人方可批准发布。请从 main 分支的最终修订版本构建，并遵循[发布流程（葡萄牙语原文）](PUBLICACAO.md)。不得复用 alpha.1 二进制文件，也不得通过修改旧软件包标签来冒充新版本。不宣称已有 PPA 或签名发布版。
