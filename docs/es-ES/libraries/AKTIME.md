# AKTIME

[🇺🇸 English](../../en/libraries/AKTIME.md) · [🇧🇷 Português (Brasil)](../../libraries/AKTIME.md) · [🇪🇸 Español](AKTIME.md) · [🇫🇷 Français](../../fr-FR/libraries/AKTIME.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKTIME.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKTIME.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKTIME.md)

Fechas, horas y duraciones.

- Un instante es un Int: segundos desde 1970-01-01 en UTC, sin segundos intercalares. El calendario es el gregoriano, del año 1 al 9999.
- `DATEUTC` no depende de la máquina. `DATELOCAL` utiliza el huso horario del sistema (`TZ`).
- `TIMEFORMAT` admite `%Y %m %d %H %M %S %j %w %z`. `TIMEPARSE` admite los mismos, salvo `%j` y `%w`, y exige año, mes y día.
- `ADDMONTHS` mantiene el día o utiliza el último del mes: 31 de enero más un mes es 28 o 29 de febrero.
- Para medir la duración, utilice `MONOTONIC`, en nanosegundos. No retrocede cuando se ajusta el reloj.

**Errores.** Fecha inexistente, incluida una hora omitida por el horario de verano en `DATELOCAL`. `TIMEVALID` comprueba el texto antes.

[Ejemplo ejecutable](../../../examples/libraries/aktime.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_NOW()` | Int | Instante actual en segundos Unix |
| `Fcc_NOWMS()` | Int | Instante actual en milisegundos Unix |
| `Fcc_MONOTONIC()` | Int | Reloj monótono en nanosegundos, para medir intervalos |
| `Fcc_DATEUTC(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | Instante de una fecha UTC |
| `Fcc_DATELOCAL(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | Instante de una fecha en la zona local |
| `Fcc_TIMEPART(Int Instante, Str Parte, Bool Utc)` | Int | year, month, day, hour, minute, second, weekday (0 es domingo) o yearday |
| `Fcc_TIMEFORMAT(Int Instante, Str Formato, Bool Utc)` | Str | Texto con %Y %m %d %H %M %S %j %w %z |
| `Fcc_TIMEISO(Int Instante)` | Str | Texto ISO 8601 en UTC |
| `Fcc_TIMEVALID(Str Texto, Str Formato)` | Bool | Indica si el texto es una fecha válida en el formato |
| `Fcc_TIMEPARSE(Str Texto, Str Formato, Bool Utc)` | Int | Instante de un texto con %Y %m %d %H %M %S %z |
| `Fcc_TIMEDIFF(Int Fim, Int Inicio)` | Int | Diferencia en segundos |
| `Fcc_DAYDIFF(Int Fim, Int Inicio)` | Int | Diferencia en días de calendario UTC |
| `Fcc_ADDDAYS(Int Instante, Int Dias)` | Int | Suma días de 24 horas |
| `Fcc_ADDMONTHS(Int Instante, Int Meses)` | Int | Suma meses en UTC, limitando el día al fin de mes |
| `Fcc_ISLEAP(Int Ano)` | Bool | Indica si el año es bisiesto |
| `Fcc_DAYSINMONTH(Int Ano, Int Mes)` | Int | Cantidad de días del mes |
| `Fcc_UTCOFFSET(Int Instante)` | Int | Diferencia de la zona local con UTC, en segundos |
| `Fcc_SLEEP(Int Milissegundos)` | Void | Suspende el programa |
<!-- fim -->
