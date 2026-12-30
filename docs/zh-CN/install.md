# 安装

[🇺🇸 English](../en/install.md) · [🇧🇷 Português (Brasil)](../pt-BR/install.md) · [🇪🇸 Español](../es-ES/install.md) · [🇫🇷 Français](../fr-FR/install.md) · [🇩🇪 Deutsch](../de-DE/install.md) · [🇯🇵 日本語](../ja-JP/install.md) · [🇨🇳 简体中文](../zh-CN/install.md)

akdLang 标准版是面向 Linux x86-64 的本机编译器。Debian 软件包已在 Ubuntu 24.04 LTS (amd64) 上测试。使用此软件包不需要 C/C++ 编译器，也不需要检出开发源代码。

## 选择版本

- **SE 1.0.0-alpha.2 候选版本：** 从对应 PR 的成功 [GitHub Actions](https://github.com/akdLang/akdlang/actions) 运行记录中获取 release-candidate 构建产物，或者按照下方步骤从源代码构建软件包。这是预发布候选版本，并非正式发布版本。
- **较早的已发布版本：** [v1.0.0-alpha.1](https://github.com/akdLang/akdlang/releases/tag/v1.0.0-alpha.1)（SV）。它的软件包和扩展使用不同的版本号。不要混用两个版本。

仓库是私有的：您需要有访问权限才能下载文件。尚未发布 PPA。

## 安装 alpha.2 候选版本

解压 release-candidate 压缩包，或者将对应的发布文件放在同一个文件夹内：

- `akdlang_1.0.0-alpha.2_amd64.deb`
- `akdlang-0.9.102.vsix`（可选的 VS Code 扩展）
- `SHA256SUMS`（两个文件的校验和）

检查清单时，请将两个文件都保留在该文件夹内。在该文件夹打开终端：

```bash
uname -m
sha256sum -c SHA256SUMS
sudo apt update
sudo apt install ./akdlang_1.0.0-alpha.2_amd64.deb
```

架构必须是 `x86_64`，并且安装前两个校验和的检查结果都必须是 OK。如果软件包是在本机上构建的，请使用 `dist/` 中的文件名（使用 `~alpha.2` 而不是 `-alpha.2`），并检查生成的清单。

安装程序以英语询问诊断消息语言；默认选择英语。无人值守安装同样采用英语：

```bash
sudo DEBIAN_FRONTEND=noninteractive apt install -y ./akdlang_1.0.0-alpha.2_amd64.deb
```

七种选项各自显示其语言的原生名称。所选语言控制 akdLang 的诊断消息，而不是操作系统的语言。软件包管理器的外围界面遵循系统的区域设置。

## 验证安装

```bash
command -v akdlang
command -v akdlangc
akdlang --version
akdlang config get language
dpkg-query -W akdlang
```

两个命令都应解析到 `/usr/bin/`。alpha.2 的版本输出为：

```text
akdLang SE 1.0.0-alpha.2
Standard Edition
Academic Knowledge Development Language
Target: x86_64-linux
```

保存为 `hello.akdl`：

```akdlang
Int Fcc_MAIN() ::
    Int $VR_A = 20, $VR_B = 22, $VR_TOTAL = $VR_A + $VR_B;
    Psh >> $VR_TOTAL \L;
    ret 0;
::EFcc
```
```output
42
```

```bash
akdlang exec hello.akdl
akdlang hello.akdl -o hello
./hello
```

两次运行均应输出 `42`。仅支持 `.akdl` 源文件。通过以下步骤验证旧后缀被拒绝：

```bash
cp hello.akdl legado.akd
akdlang --lang pt-BR exec legado.akd
echo $?
```

预期的葡萄牙语诊断为 `o arquivo fonte deve usar a extensão .akdl`，退出码为 `2`。如需在不启动数据库服务器的情况下验证 SQLite，请运行：

```bash
akdlang exec /usr/share/doc/akdlang/examples/libraries/akdb.akdl
```

预期输出：两条商品记录（`café` 和 `d'água`）。以后可以更改消息语言：

```bash
akdlang config set language pt-BR
akdlang config get language
```

如果已经安装 VS Code，请使用匹配的扩展：

```bash
code --install-extension akdlang-0.9.102.vsix
```

参阅[调试及编辑器设置](debugging.md)。

## 依赖

SQLite 随软件包一同安装。HTTP、图像、密码学和正则表达式库所需的软件包属于推荐项，`apt` 默认安装它们。其他数据库的客户端只属于建议项：请安装您实际使用的客户端。**不会安装任何数据库服务器。**

| 库 | 依赖 |
|---|---|
| 使用 SQLite 的 AKDB | `libsqlite3-0`，始终安装 |
| 使用其他数据库的 AKDB | `libpq5`、`libmariadb3`、`libmongoc-1.0-0t64` 或 `libhiredis1.1.0` |
| AKNET（HTTP） | `libcurl4t64` |
| AKREGEX | `libpcre2-8-0` |
| AKCRYPTO | `libssl3t64` |
| AKPIXEL（PNG 和 JPEG） | `libpng16-16t64`、`libturbojpeg` |

## 从源代码构建

在 Ubuntu 24.04 上，如有需要，请对 GitHub 进行身份验证，以访问私有仓库。

```bash
sudo apt update
sudo apt install git build-essential binutils python3 libgmp-dev
git clone https://github.com/akdLang/akdlang.git
cd akdlang
./build.sh
./akdlang --version
```

此操作在同一文件夹内写入 `akdlangc`。通过 `./akdlang exec program.akdl` 运行程序。拉取更新后请重新构建；PATH 中已有的编译器或工作副本中的编译器可能比源代码旧。

如需构建并安装实际的 Debian 软件包，请执行：

```bash
sudo apt install debhelper po-debconf fakeroot
./empacotar.sh
(cd dist && sha256sum -c SHA256SUMS)
sudo apt install ./dist/akdlang_1.0.0~alpha.2_amd64.deb
```

如果已经安装 Docker，可运行 `sh qa/test-pacote.sh dist/akdlang_1.0.0~alpha.2_amd64.deb`，进行自动化全新 Ubuntu 环境测试。参阅[发布流程（葡萄牙语）](../PUBLICACAO.md)。

## 更新与卸载

使用 `sudo apt install ./akdlang_1.0.0-alpha.2_amd64.deb` 安装较新的本地软件包，以便从旧 alpha 版本升级。更新保留所选语言。

```bash
sudo apt remove akdlang
```

此命令删除编译器及已安装的软件包文件，但保留系统配置。若要同时删除系统配置，请执行：

```bash
sudo apt purge akdlang
```

Purge 操作会删除 `/etc/akdlang`，但不会删除项目、编译后的程序、VS Code 扩展，也不会修改 `~/.config/akdlang` 中的用户配置。若重新安装时需要完全重置语言偏好，请使用新的用户账号（或者另行备份旧用户配置）。
