# AKTIME

[🇺🇸 English](../../en/libraries/AKTIME.md) · [🇧🇷 Português (Brasil)](../../libraries/AKTIME.md) · [🇪🇸 Español](../../es-ES/libraries/AKTIME.md) · [🇫🇷 Français](../../fr-FR/libraries/AKTIME.md) · [🇩🇪 Deutsch](AKTIME.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKTIME.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKTIME.md)

Datum, Uhrzeit und Dauer.

- Ein Zeitpunkt ist ein Int: Sekunden seit 1970-01-01 UTC ohne Schaltsekunden. Es gilt der gregorianische Kalender vom Jahr 1 bis 9999.
- `DATEUTC` ist vom Rechner unabhängig. `DATELOCAL` verwendet die Zeitzone des Systems (`TZ`).
- `TIMEFORMAT` akzeptiert `%Y %m %d %H %M %S %j %w %z`. `TIMEPARSE` akzeptiert dieselben Angaben außer `%j` und `%w` und verlangt Jahr, Monat und Tag.
- `ADDMONTHS` behält den Tag bei oder verwendet den letzten Monatstag: 31. Januar plus ein Monat ist der 28. oder 29. Februar.
- Verwenden Sie zur Messung einer Dauer `MONOTONIC` in Nanosekunden. Bei Anpassung der Systemuhr läuft dieser monotone Zeitgeber nicht rückwärts.

**Fehler.** Nicht vorhandenes Datum, einschließlich einer aufgrund der Sommerzeit übersprungenen Stunde bei `DATELOCAL`. `TIMEVALID` prüft den Text vorab.

[Ausführbares Beispiel](../../../examples/libraries/aktime.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_NOW()` | Int | Aktuelle Zeit in Unix-Sekunden |
| `Fcc_NOWMS()` | Int | Aktuelle Zeit in Unix-Millisekunden |
| `Fcc_MONOTONIC()` | Int | Monotone Uhr in Nanosekunden zum Messen von Zeitspannen |
| `Fcc_DATEUTC(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | Zeitpunkt eines UTC-Datums |
| `Fcc_DATELOCAL(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | Zeitpunkt eines Datums in der lokalen Zeitzone |
| `Fcc_TIMEPART(Int Instante, Str Parte, Bool Utc)` | Int | year, month, day, hour, minute, second, weekday (0 ist Sonntag) oder yearday |
| `Fcc_TIMEFORMAT(Int Instante, Str Formato, Bool Utc)` | Str | Text mit %Y %m %d %H %M %S %j %w %z |
| `Fcc_TIMEISO(Int Instante)` | Str | ISO-8601-Text in UTC |
| `Fcc_TIMEVALID(Str Texto, Str Formato)` | Bool | Gibt an, ob der Text im Format ein gültiges Datum ist |
| `Fcc_TIMEPARSE(Str Texto, Str Formato, Bool Utc)` | Int | Zeitpunkt aus einem Text mit %Y %m %d %H %M %S %z |
| `Fcc_TIMEDIFF(Int Fim, Int Inicio)` | Int | Differenz in Sekunden |
| `Fcc_DAYDIFF(Int Fim, Int Inicio)` | Int | Differenz in UTC-Kalendertagen |
| `Fcc_ADDDAYS(Int Instante, Int Dias)` | Int | Addiert Tage zu 24 Stunden |
| `Fcc_ADDMONTHS(Int Instante, Int Meses)` | Int | Addiert Monate in UTC und begrenzt den Tag auf das Monatsende |
| `Fcc_ISLEAP(Int Ano)` | Bool | Gibt an, ob das Jahr ein Schaltjahr ist |
| `Fcc_DAYSINMONTH(Int Ano, Int Mes)` | Int | Anzahl der Tage im Monat |
| `Fcc_UTCOFFSET(Int Instante)` | Int | Abweichung der lokalen Zeitzone von UTC in Sekunden |
| `Fcc_SLEEP(Int Milissegundos)` | Void | Hält das Programm an |
