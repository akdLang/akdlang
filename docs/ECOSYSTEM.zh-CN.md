# GitHub 上的 akdLang 生态系统

[🇺🇸 English](ECOSYSTEM.md) · [🇧🇷 Português (Brasil)](ECOSYSTEM.pt-BR.md) · [🇪🇸 Español](ECOSYSTEM.es-ES.md) · [🇫🇷 Français](ECOSYSTEM.fr-FR.md) · [🇩🇪 Deutsch](ECOSYSTEM.de-DE.md) · [🇯🇵 日本語](ECOSYSTEM.ja-JP.md) · [🇨🇳 简体中文](ECOSYSTEM.zh-CN.md)

## 各仓库的职责

这是一项分阶段的组织规划，并不表示所提议的仓库已经存在。在本次盘点时，组织的私有仓库为 [akdLang/akdlang](https://github.com/akdLang/akdlang)。两个已有的演示仓库目前由负责人在个人账号下维护。

| 仓库 | 职责 | 状态 |
|---|---|---|
| `akdlang` | 编译器、运行时、标准库实现、ABI、语言规范、回归测试和发布打包 | 已存在；保留权威仓库及其历史记录 |
| `.github` | 组织资料和项目导航 | 提议；仅发布已获批准的信息 |
| `documentation` | 带版本的用户手册及七种语言的函数参考 | 提议；先在核心仓库中稳定文档 |
| `guldin` | Guldin Framework、原生应用架构和可复用组件 | 规划中；不得将未实现的功能描述为已经可用 |
| `vscode-akdlang` | 编辑器集成、语法、自动补全、诊断和调试器 | 建议在验证编译器与编辑器兼容性后拆分 |
| `examples` | 小型教程和独立的应用演示 | 提议；核心回归测试文件保留在编译器仓库中 |
| [akdCRM](https://github.com/thiagoalanjs/akdCRM) | CRM 演示 | 已有个人仓库；在验证远程仓库、机密信息和工作流之后方可迁移 |
| [SuperMarketAKD](https://github.com/thiagoalanjs/SuperMarketAKD) | 零售和库存管理演示 | 已有个人仓库；适用相同的迁移保护措施 |

## 库

只要随语言分发的标准库（包括 AKMATH、AKMAG、AKTRIX 和 AKQUALY）仍共享编译器注册信息、运行时代码、分发方式和强制 Quality Gate，就应将它们保留在 `akdlang` 中。拆分仓库不能成为引入不稳定 ABI 或重复源代码的理由。独立分发的可选库在其 API、依赖项、打包和兼容性契约得到验证后，可使用自己的仓库。使用带版本的发布制品连接各项目，而不是依赖不断变化的分支。

## 迁移准入条件

1. 准备组织概览和仓库结构图。保持当前仓库为私有状态；未经维护者批准，不得公开披露新的信息。
2. 引入[文档规范（英语）](DOCUMENTATION-STANDARD.md)，并开展七种语言的试点。基于带版本的编译器及库注册表盘点所有公共 API 符号。
3. 在适当情况下以私有方式准备新仓库，明确所有权、许可、CI、贡献说明和版本兼容性，并验证链接。保留历史记录以及对 issue 和 PR 的引用。在迁移已有仓库或更改其可见性之前先获得确认。
4. 仅在能够重现全新安装、完整的现有 Quality Gate 以及跨仓库兼容性之后，才拆分文档、编辑器或示例。迁移过程中保留已有入口和链接；本提案不删除核心文件或分支。
5. 通过经过审查的 PR 发布；未经维护者授权不得合并。不得仅因为某个仓库拥有 README 就将其提升为正式项目。

迁移不得阻碍正在进行的编译器或库开发工作。每项变更均独立进行，并可单独审查。
