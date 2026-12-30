# AKTIME

[🇺🇸 English](../../en/libraries/AKTIME.md) · [🇧🇷 Português (Brasil)](../../libraries/AKTIME.md) · [🇪🇸 Español](../../es-ES/libraries/AKTIME.md) · [🇫🇷 Français](AKTIME.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKTIME.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKTIME.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKTIME.md)

Dates, heures et durées.

- Un instant est un Int : nombre de secondes depuis le 1er janvier 1970 en UTC, sans secondes intercalaires. Le calendrier est grégorien, de l’an 1 à 9999.
- `DATEUTC` est indépendant de la machine. `DATELOCAL` utilise le fuseau horaire du système (`TZ`).
- `TIMEFORMAT` accepte `%Y %m %d %H %M %S %j %w %z`. `TIMEPARSE` accepte les mêmes sauf `%j` et `%w`, et exige l’année, le mois et le jour.
- `ADDMONTHS` conserve le jour ou utilise le dernier du mois : le 31 janvier plus un mois donne le 28 ou le 29 février.
- Pour mesurer une durée, utilisez `MONOTONIC`, en nanosecondes selon le catalogue de cette révision. L’horloge monotone ne recule pas lorsque l’horloge système est réglée.

**Erreurs.** Date inexistante, y compris une heure sautée lors du passage à l’heure d’été dans `DATELOCAL`. `TIMEVALID` vérifie le texte au préalable.

[Exemple exécutable](../../../examples/libraries/aktime.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_NOW()` | Int | Instant actuel en secondes Unix |
| `Fcc_NOWMS()` | Int | Instant actuel en millisecondes Unix |
| `Fcc_MONOTONIC()` | Int | Horloge monotone en nanosecondes, pour mesurer des intervalles |
| `Fcc_DATEUTC(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | Instant d'une date UTC |
| `Fcc_DATELOCAL(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | Instant d'une date dans le fuseau local |
| `Fcc_TIMEPART(Int Instante, Str Parte, Bool Utc)` | Int | year, month, day, hour, minute, second, weekday (0 est dimanche) ou yearday |
| `Fcc_TIMEFORMAT(Int Instante, Str Formato, Bool Utc)` | Str | Texte avec %Y %m %d %H %M %S %j %w %z |
| `Fcc_TIMEISO(Int Instante)` | Str | Texte ISO 8601 en UTC |
| `Fcc_TIMEVALID(Str Texto, Str Formato)` | Bool | Indique si le texte est une date valide dans le format |
| `Fcc_TIMEPARSE(Str Texto, Str Formato, Bool Utc)` | Int | Instant d'un texte avec %Y %m %d %H %M %S %z |
| `Fcc_TIMEDIFF(Int Fim, Int Inicio)` | Int | Différence en secondes |
| `Fcc_DAYDIFF(Int Fim, Int Inicio)` | Int | Différence en jours calendaires UTC |
| `Fcc_ADDDAYS(Int Instante, Int Dias)` | Int | Ajoute des jours de 24 heures |
| `Fcc_ADDMONTHS(Int Instante, Int Meses)` | Int | Ajoute des mois en UTC, le jour étant limité à la fin du mois |
| `Fcc_ISLEAP(Int Ano)` | Bool | Indique si l'année est bissextile |
| `Fcc_DAYSINMONTH(Int Ano, Int Mes)` | Int | Nombre de jours du mois |
| `Fcc_UTCOFFSET(Int Instante)` | Int | Décalage du fuseau local par rapport à UTC, en secondes |
| `Fcc_SLEEP(Int Milissegundos)` | Void | Suspend le programme |
<!-- fim -->
