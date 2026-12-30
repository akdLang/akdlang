# AKSYS

[🇺🇸 English](AKSYS.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSYS.md) · [🇪🇸 Español](../../es-ES/libraries/AKSYS.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSYS.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSYS.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSYS.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSYS.md)

System and process information.

- No function starts another program. `SETENV` and `CHDIR` affect only the current process.
- `ARG(0)` is the first argument. The program name does not count: use `PROGRAMPATH`.
- `ENV` for an absent variable returns empty text. `HASENV` distinguishes an absent variable from an empty one.
- Memory and disk values are in bytes, `UPTIME` in seconds and `CPUTIME` in processor seconds.
- In a container, values are those of the system, not the container's limits.

**Errors.** Argument out of bounds and invalid variable name. Other failures are reported in `SYSERR`.

[Executable example](../../../examples/libraries/aksys.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_OSNAME()` | Str | Name of the operating system |
| `Fcc_OSVERSION()` | Str | Version of the kernel |
| `Fcc_OSARCH()` | Str | Architecture of the machine |
| `Fcc_HOSTNAME()` | Str | Name of the machine |
| `Fcc_CPUCOUNT()` | Int | Active processors |
| `Fcc_PAGESIZE()` | Int | Bytes of a memory page |
| `Fcc_MEMTOTAL()` | Int | Bytes of memory of the machine |
| `Fcc_MEMFREE()` | Int | Bytes of memory available |
| `Fcc_MEMUSED()` | Int | Bytes of memory of the program |
| `Fcc_DISKFREE(Str Caminho)` | Int | Free bytes on the disk of the path, or -1 |
| `Fcc_UPTIME()` | Int | Seconds since the machine started |
| `Fcc_CPUTIME()` | Double | Processor seconds used by the program |
| `Fcc_PID()` | Int | Number of the process |
| `Fcc_PARENTPID()` | Int | Number of the parent process |
| `Fcc_USERID()` | Int | Number of the user |
| `Fcc_PROGRAMPATH()` | Str | Path of the program |
| `Fcc_ARGCOUNT()` | Int | Number of arguments, without the program name |
| `Fcc_ARG(Int Indice)` | Str | Argument at the position, from 0 |
| `Fcc_HASENV(Str Nome)` | Bool | Tells whether the environment variable exists |
| `Fcc_ENV(Str Nome)` | Str | Environment variable, or empty text |
| `Fcc_SETENV(Str Nome, Str Valor)` | Bool | Changes the variable only in this program |
| `Fcc_CWD()` | Str | Current folder |
| `Fcc_CHDIR(Str Caminho)` | Bool | Changes the current folder |
| `Fcc_SYSERR()` | Str | Reason of the last failure |
