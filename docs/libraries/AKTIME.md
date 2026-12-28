# AKTIME

Dates, times and durations. Instants are integer UTC seconds since 1970-01-01, without leap seconds; Gregorian years 1–9999. DATEUTC is independent of host; DATELOCAL uses TZ. TIMEFORMAT supports %Y %m %d %H %M %S %j %w %z; TIMEPARSE excludes %j/%w and requires year/month/day. ADDMONTHS clamps the day to month end. MONOTONIC measures elapsed milliseconds without wall-clock jumps. Invalid dates and nonexistent daylight-saving local times are errors; TIMEVALID checks text first.

[Runnable example](../../examples/libraries/aktime.akdl) · [All libraries](README.md)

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
| `Fcc_SLEEP(Int Milissegundos)` | VOID | Suspends the program |
<!-- fim -->
