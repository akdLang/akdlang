# akdLang SE 1.0.0-beta.1 — Beta 验收测试版本

[🇺🇸 English](RELEASE-1.0.0-beta.1.md) · [🇧🇷 Português (Brasil)](RELEASE-1.0.0-beta.1.pt-BR.md) · [🇪🇸 Español](RELEASE-1.0.0-beta.1.es-ES.md) · [🇫🇷 Français](RELEASE-1.0.0-beta.1.fr-FR.md) · [🇩🇪 Deutsch](RELEASE-1.0.0-beta.1.de-DE.md) · [🇯🇵 日本語](RELEASE-1.0.0-beta.1.ja-JP.md) · [🇨🇳 简体中文](RELEASE-1.0.0-beta.1.zh-CN.md)

**状态：** 已于 2026 年 12 月 31 日发布为用于 Beta 验收测试的[预发行版](https://github.com/akdLang/akdlang/releases/tag/v1.0.0-beta.1)。受支持的软件包目标平台仍为 Linux x86-64 上的 Ubuntu 24.04 LTS；其他发行版仍处于实验阶段。

## 功能冻结

语言功能范围冻结在现有开发基线上：类和接口、命名空间、异常、List 和 Map，以及31个标准库。在稳定版发布前，仅开展缺陷修复、安全修复、文档、测试和分发工作。不计划新增语言功能或库 API。

## 验收标准

完整 Quality Gate 必须无回归地通过，包括内存和 GC 压力测试、Sanitizer、编辑器、文档、应用程序及干净环境中的软件包安装。软件包和编辑器扩展必须来自与测试完全一致的源代码修订版本。独立验证安装、升级、卸载、语言选择以及具有代表性的实际应用。记录不受支持的发行版和已知限制。Beta 版本尚不适合生产环境。

## 构建产物与发布

发布版本包含 `akdlang_1.0.0-beta.1_amd64.deb`、`akdlang-0.9.201.vsix`、`SHA256SUMS`、`SOURCE_COMMIT` 和 `RELEASE_PROVENANCE.md`。核对清单、版本和源代码修订版本。这不是稳定版本，也不代表已有 PPA 或数字签名。

[安装指南](zh-CN/install.md) · [已知限制](zh-CN/limitations.md)
