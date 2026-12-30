# AKSYS

[🇺🇸 English](../../en/libraries/AKSYS.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSYS.md) · [🇪🇸 Español](../../es-ES/libraries/AKSYS.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSYS.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSYS.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSYS.md) · [🇨🇳 简体中文](AKSYS.md)

系统及进程信息。

- 所有函数都不会执行其他程序。`SETENV` 和 `CHDIR` 仅修改当前进程。
- `ARG(0)` 为第一个参数。不将程序名称计入参数：请使用 `PROGRAMPATH` 获取程序路径。
- `ENV` 在环境变量不存在时返回空文本。`HASENV` 区分不存在的变量与值为空的变量。
- 内存和磁盘以字节为单位，`UPTIME` 以秒为单位，`CPUTIME` 以 CPU 秒为单位。
- 在容器内部，返回系统的值，而不是容器自身的限制。

**错误。** 参数越界及无效的变量名称。其他失败原因由 `SYSERR` 提供。

[可执行示例](../../../examples/libraries/aksys.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_OSNAME()` | Str | 操作系统名称 |
| `Fcc_OSVERSION()` | Str | 内核版本 |
| `Fcc_OSARCH()` | Str | 机器架构 |
| `Fcc_HOSTNAME()` | Str | 机器名 |
| `Fcc_CPUCOUNT()` | Int | 活动处理器数 |
| `Fcc_PAGESIZE()` | Int | 内存页字节数 |
| `Fcc_MEMTOTAL()` | Int | 机器内存字节数 |
| `Fcc_MEMFREE()` | Int | 可用内存字节数 |
| `Fcc_MEMUSED()` | Int | 程序占用内存字节数 |
| `Fcc_DISKFREE(Str Caminho)` | Int | 路径所在磁盘的可用字节数,或 -1 |
| `Fcc_UPTIME()` | Int | 机器启动以来的秒数 |
| `Fcc_CPUTIME()` | Double | 程序使用的处理器秒数 |
| `Fcc_PID()` | Int | 进程号 |
| `Fcc_PARENTPID()` | Int | 父进程号 |
| `Fcc_USERID()` | Int | 用户编号 |
| `Fcc_PROGRAMPATH()` | Str | 程序路径 |
| `Fcc_ARGCOUNT()` | Int | 参数数量,不含程序名 |
| `Fcc_ARG(Int Indice)` | Str | 指定位置的参数,从 0 开始 |
| `Fcc_HASENV(Str Nome)` | Bool | 判断环境变量是否存在 |
| `Fcc_ENV(Str Nome)` | Str | 环境变量,或空文本 |
| `Fcc_SETENV(Str Nome, Str Valor)` | Bool | 仅在本程序中修改变量 |
| `Fcc_CWD()` | Str | 当前文件夹 |
| `Fcc_CHDIR(Str Caminho)` | Bool | 切换当前文件夹 |
| `Fcc_SYSERR()` | Str | 最近一次失败的原因 |
<!-- fim -->
