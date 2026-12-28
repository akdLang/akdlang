# AKSYS

Process and system information. No function launches another process. SETENV/CHDIR affect only the process. ARG(0) is the first user argument; PROGRAMPATH gives executable path. ENV returns empty for absent values; HASENV distinguishes absence. Memory/disk use bytes, UPTIME seconds and CPUTIME CPU seconds. Containers report system rather than container limits. Invalid argument index/name is fatal; other failures use SYSERR.

[Runnable example](../../examples/libraries/aksys.akdl) · [All libraries](README.md)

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
<!-- fim -->
