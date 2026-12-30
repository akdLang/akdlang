# AKTIME

[🇺🇸 English](AKTIME.md) · [🇧🇷 Português (Brasil)](../../libraries/AKTIME.md) · [🇪🇸 Español](../../es-ES/libraries/AKTIME.md) · [🇫🇷 Français](../../fr-FR/libraries/AKTIME.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKTIME.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKTIME.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKTIME.md)

Dates, times and durations.

- An instant is an Int: seconds since 1970-01-01 in UTC, without leap seconds. The calendar is Gregorian, from year 1 through 9999.
- `DATEUTC` is machine-independent. `DATELOCAL` uses the system time zone (`TZ`).
- `TIMEFORMAT` accepts `%Y %m %d %H %M %S %j %w %z`. `TIMEPARSE` accepts the same, except `%j` and `%w`, and requires year, month and day.
- `ADDMONTHS` keeps the day, or uses the last day of the month: January 31 plus one month is February 28 or 29.
- To measure duration, use `MONOTONIC`, in nanoseconds. It does not go backward when the clock is adjusted.

**Errors.** Nonexistent date, including an hour skipped by daylight saving time in `DATELOCAL`. `TIMEVALID` checks the text beforehand.

[Executable example](../../../examples/libraries/aktime.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_NOW()` | Int | Current time in Unix seconds |
| `Fcc_NOWMS()` | Int | Current time in Unix milliseconds |
| `Fcc_MONOTONIC()` | Int | Monotonic clock in nanoseconds, to measure intervals |
| `Fcc_DATEUTC(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | Time of a UTC date |
| `Fcc_DATELOCAL(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | Time of a date in the local zone |
| `Fcc_TIMEPART(Int Instante, Str Parte, Bool Utc)` | Int | year, month, day, hour, minute, second, weekday (0 is Sunday) or yearday |
| `Fcc_TIMEFORMAT(Int Instante, Str Formato, Bool Utc)` | Str | Text with %Y %m %d %H %M %S %j %w %z |
| `Fcc_TIMEISO(Int Instante)` | Str | ISO 8601 text in UTC |
| `Fcc_TIMEVALID(Str Texto, Str Formato)` | Bool | Tells whether the text is a valid date in the format |
| `Fcc_TIMEPARSE(Str Texto, Str Formato, Bool Utc)` | Int | Time of a text with %Y %m %d %H %M %S %z |
| `Fcc_TIMEDIFF(Int Fim, Int Inicio)` | Int | Difference in seconds |
| `Fcc_DAYDIFF(Int Fim, Int Inicio)` | Int | Difference in UTC calendar days |
| `Fcc_ADDDAYS(Int Instante, Int Dias)` | Int | Adds days of 24 hours |
| `Fcc_ADDMONTHS(Int Instante, Int Meses)` | Int | Adds months in UTC, limiting the day to the end of the month |
| `Fcc_ISLEAP(Int Ano)` | Bool | Tells whether the year is a leap year |
| `Fcc_DAYSINMONTH(Int Ano, Int Mes)` | Int | Number of days in the month |
| `Fcc_UTCOFFSET(Int Instante)` | Int | Difference from the local zone to UTC, in seconds |
| `Fcc_SLEEP(Int Milissegundos)` | Void | Suspends the program |
