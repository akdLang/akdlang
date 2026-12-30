# AKSYS

[🇺🇸 English](../en/libraries/AKSYS.md) · [🇧🇷 Português (Brasil)](AKSYS.md) · [🇪🇸 Español](../es-ES/libraries/AKSYS.md) · [🇫🇷 Français](../fr-FR/libraries/AKSYS.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKSYS.md) · [🇯🇵 日本語](../ja-JP/libraries/AKSYS.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKSYS.md)

Informações do sistema e do processo.

- Nenhuma função executa outro programa. `SETENV` e `CHDIR` alteram só o processo.
- `ARG(0)` é o primeiro argumento. O nome do programa não conta: use `PROGRAMPATH`.
- `ENV` de uma variável ausente devolve texto vazio. `HASENV` distingue ausente de vazia.
- Memória e disco são em bytes, `UPTIME` em segundos e `CPUTIME` em segundos de processador.
- Em um container, os valores são os do sistema, não os limites do container.

**Erros.** Argumento fora dos limites e nome de variável inválido. As demais falhas ficam em `SYSERR`.

[Exemplo executável](../../examples/libraries/aksys.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_OSNAME()` | Str | Nome do sistema operacional |
| `Fcc_OSVERSION()` | Str | Versão do núcleo |
| `Fcc_OSARCH()` | Str | Arquitetura da máquina |
| `Fcc_HOSTNAME()` | Str | Nome da máquina |
| `Fcc_CPUCOUNT()` | Int | Processadores ativos |
| `Fcc_PAGESIZE()` | Int | Bytes de uma página de memória |
| `Fcc_MEMTOTAL()` | Int | Bytes de memória da máquina |
| `Fcc_MEMFREE()` | Int | Bytes de memória disponíveis |
| `Fcc_MEMUSED()` | Int | Bytes de memória do programa |
| `Fcc_DISKFREE(Str Caminho)` | Int | Bytes livres no disco do caminho, ou -1 |
| `Fcc_UPTIME()` | Int | Segundos desde o início da máquina |
| `Fcc_CPUTIME()` | Double | Segundos de processador usados pelo programa |
| `Fcc_PID()` | Int | Número do processo |
| `Fcc_PARENTPID()` | Int | Número do processo pai |
| `Fcc_USERID()` | Int | Número do usuário |
| `Fcc_PROGRAMPATH()` | Str | Caminho do programa |
| `Fcc_ARGCOUNT()` | Int | Quantidade de argumentos, sem o nome do programa |
| `Fcc_ARG(Int Indice)` | Str | Argumento na posição, a partir de 0 |
| `Fcc_HASENV(Str Nome)` | Bool | Informa se a variável de ambiente existe |
| `Fcc_ENV(Str Nome)` | Str | Variável de ambiente, ou texto vazio |
| `Fcc_SETENV(Str Nome, Str Valor)` | Bool | Altera a variável só neste programa |
| `Fcc_CWD()` | Str | Pasta atual |
| `Fcc_CHDIR(Str Caminho)` | Bool | Muda a pasta atual |
| `Fcc_SYSERR()` | Str | Motivo da última falha |
<!-- fim -->
