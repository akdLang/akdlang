# akdLang 标准库

[🇺🇸 English](../../en/libraries/README.md) · [🇧🇷 Português (Brasil)](../../libraries/README.md) · [🇪🇸 Español](../../es-ES/libraries/README.md) · [🇫🇷 Français](../../fr-FR/libraries/README.md) · [🇩🇪 Deutsch](../../de-DE/libraries/README.md) · [🇯🇵 日本語](../../ja-JP/libraries/README.md) · [🇨🇳 简体中文](README.md)

标准库由 31 个库组成。在文件开头使用 `CALL_LIB NAME;` 导入相应的库。标有 ● 的库及 AKFILE 的扩展均来自 Sprint 09。

| 领域 | 库 |
|---|---|
| 文本与数据 | [AKSTR](AKSTR.md) ● · [AKCONVERT](AKCONVERT.md) ● · [AKFORMAT](AKFORMAT.md) ● · [AKJSON](AKJSON.md) ● · [AKCSV](AKCSV.md) ● · [AKREGEX](AKREGEX.md) ● |
| 系统与通信 | [AKFILE](AKFILE.md) · [AKTIME](AKTIME.md) ● · [AKSYS](AKSYS.md) ● · [AKDB](AKDB.md) ● · [AKNET](AKNET.md) ● · [AKCRYPTO](AKCRYPTO.md) ● |
| 质量 | [AKQUALY](AKQUALY.md) |
| 数学 | [AKMATH](AKMATH.md) · [AKTRIX](AKTRIX.md) · [AKSOLVER](AKSOLVER.md) · [AKFLUX](AKFLUX.md) · [AKMAG](AKMAG.md) · [AKCOMPLEX](AKCOMPLEX.md) · [AKSTAT](AKSTAT.md) · [AKPROB](AKPROB.md) · [AKRAND](AKRAND.md) · [AKOPT](AKOPT.md) ● · [AKODE](AKODE.md) ● |
| 科学 | [AKGEOMATH](AKGEOMATH.md) ● · [AKUNIT](AKUNIT.md) ● · [AKPHYS](AKPHYS.md) ● · [AKASTRO](AKASTRO.md) ● |
| 信号与图像 | [AKFFT](AKFFT.md) ● · [AKSIGNAL](AKSIGNAL.md) ● · [AKPIXEL](AKPIXEL.md) ● |

## 新版库的约定

- **编程错误**（索引越界、参数无效）会终止程序并输出错误消息及行号，这与语言的其他功能一致。
- **依赖环境或数据的故障**（文件不存在、JSON 无效、数据库不可用）会返回 `NULL`、`FALSE`、-1 或空字符串。以 `ERR` 结尾的函数会提供故障原因。
- 角度以弧度为单位。
- `Csv`, `Database`, `DbResult`, `HttpResponse`, `Image`, `Json`, `Socket` 和 `StrList` 均为库类型。类型名称仅在导入相应库的文件中可用。
- 这些对象由垃圾回收器释放，共享 256 MiB 的内存上限。请使用 `DBCLOSE` 和 `NETCLOSE` 关闭连接，而不要依赖垃圾回收。
- 回调可以是程序中的函数名称或 FBACK 参数。参见[类和实例回调](../objects.md)。
- Matrix 和 Vector 最多包含 8,192 个元素。这一既有上限同样适用于 AKFFT、AKSIGNAL、AKODE、`CSVVECTOR` 和 `IMGMATRIX`。

## 运行时依赖项

不使用下表中库的程序仍可保持静态、独立。其他程序会链接系统 glibc，并在首次使用组件时加载它。如果组件缺失，程序会提示缺失的文件及用于安装它的软件包。

| 库 | 组件 | Ubuntu 24.04 软件包 | 许可证 |
|---|---|---|---|
| AKREGEX | PCRE2 10 | `libpcre2-8-0` | BSD 三条款 |
| AKCRYPTO | OpenSSL 3 | `libssl3t64` | Apache 2.0 |
| AKNET, 仅 HTTP 和 `URLENCODE` | libcurl 7.85 及以上版本 | `libcurl4t64` | curl, 类似 MIT |
| AKDB, SQLite | SQLite 3 | `libsqlite3-0` | 公有领域 |
| AKDB, PostgreSQL | libpq | `libpq5` | PostgreSQL |
| AKDB, MySQL 和 MariaDB | MariaDB Connector/C 3 | `libmariadb3` | LGPL 2.1 |
| AKDB, MongoDB | libmongoc 和 libbson 1 | `libmongoc-1.0-0t64` | Apache 2.0 |
| AKDB, Redis | hiredis 1 | `libhiredis1.1.0` | BSD 三条款 |
| AKPIXEL, PNG | libpng 1.6 | `libpng16-16t64` | libpng |
| AKPIXEL, JPEG | libjpeg-turbo | `libturbojpeg` | BSD 三条款 和 IJG |

这些组件均不随 akdLang 一同分发，也不嵌入用户程序。测试所用版本及评估结果见 [Sprint 09（葡萄牙语）](../../SPRINT-09.md#dependências)。

保留[葡萄牙语技术规范原文](../../libraries/README.md)供参考。[API 目录](../libraries.md)列出了所有导出的函数签名。
