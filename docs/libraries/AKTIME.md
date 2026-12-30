# AKTIME

[🇺🇸 English](../en/libraries/AKTIME.md) · [🇧🇷 Português (Brasil)](AKTIME.md) · [🇪🇸 Español](../es-ES/libraries/AKTIME.md) · [🇫🇷 Français](../fr-FR/libraries/AKTIME.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKTIME.md) · [🇯🇵 日本語](../ja-JP/libraries/AKTIME.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKTIME.md)

Datas, horas e durações.

- Um instante é um Int: segundos desde 1970-01-01 em UTC, sem segundos intercalares. O calendário é o gregoriano, do ano 1 ao 9999.
- `DATEUTC` não depende da máquina. `DATELOCAL` usa o fuso do sistema (`TZ`).
- `TIMEFORMAT` aceita `%Y %m %d %H %M %S %j %w %z`. `TIMEPARSE` aceita os mesmos, menos `%j` e `%w`, e exige ano, mês e dia.
- `ADDMONTHS` mantém o dia, ou usa o último do mês: 31 de janeiro mais um mês é 28 ou 29 de fevereiro.
- Para medir duração, use `MONOTONIC`, em nanossegundos. Ele não volta quando o relógio é ajustado.

**Erros.** Data inexistente, inclusive uma hora pulada pelo horário de verão em `DATELOCAL`. `TIMEVALID` confere o texto antes.

[Exemplo executável](../../examples/libraries/aktime.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_NOW()` | Int | Instante atual em segundos Unix |
| `Fcc_NOWMS()` | Int | Instante atual em milissegundos Unix |
| `Fcc_MONOTONIC()` | Int | Relógio monotônico em nanossegundos, para medir intervalos |
| `Fcc_DATEUTC(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | Instante de uma data UTC |
| `Fcc_DATELOCAL(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | Instante de uma data no fuso local |
| `Fcc_TIMEPART(Int Instante, Str Parte, Bool Utc)` | Int | year, month, day, hour, minute, second, weekday (0 é domingo) ou yearday |
| `Fcc_TIMEFORMAT(Int Instante, Str Formato, Bool Utc)` | Str | Texto com %Y %m %d %H %M %S %j %w %z |
| `Fcc_TIMEISO(Int Instante)` | Str | Texto ISO 8601 em UTC |
| `Fcc_TIMEVALID(Str Texto, Str Formato)` | Bool | Informa se o texto é uma data válida no formato |
| `Fcc_TIMEPARSE(Str Texto, Str Formato, Bool Utc)` | Int | Instante de um texto com %Y %m %d %H %M %S %z |
| `Fcc_TIMEDIFF(Int Fim, Int Inicio)` | Int | Diferença em segundos |
| `Fcc_DAYDIFF(Int Fim, Int Inicio)` | Int | Diferença em dias de calendário UTC |
| `Fcc_ADDDAYS(Int Instante, Int Dias)` | Int | Soma dias de 24 horas |
| `Fcc_ADDMONTHS(Int Instante, Int Meses)` | Int | Soma meses em UTC, limitando o dia ao fim do mês |
| `Fcc_ISLEAP(Int Ano)` | Bool | Informa se o ano é bissexto |
| `Fcc_DAYSINMONTH(Int Ano, Int Mes)` | Int | Quantidade de dias do mês |
| `Fcc_UTCOFFSET(Int Instante)` | Int | Diferença do fuso local para UTC, em segundos |
| `Fcc_SLEEP(Int Milissegundos)` | Void | Suspende o programa |
<!-- fim -->
