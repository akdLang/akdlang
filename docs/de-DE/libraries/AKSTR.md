# AKSTR

[🇺🇸 English](../../en/libraries/AKSTR.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSTR.md) · [🇪🇸 Español](../../es-ES/libraries/AKSTR.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSTR.md) · [🇩🇪 Deutsch](AKSTR.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSTR.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSTR.md)

Text als Folge von Unicode-Zeichen in UTF-8 sowie Textlisten (`StrList`).

- Positionen beginnen bei 0 und zählen Zeichen, keine Bytes. `STRBYTES` gibt die Größe in Bytes an.
- `STRFIND` und `STRRFIND` geben -1 zurück, wenn nichts gefunden wird.
- `UPPER`, `LOWER` und `STRICMP` decken das lateinische, griechische und kyrillische Alphabet zeichenweise ab. `ß` wird nicht zu `SS`, und die Systemsprache spielt keine Rolle.
- Ein Zeichen entspricht einem Unicode-Codepunkt. Ein zusammengesetztes Emoji oder ein Buchstabe mit einem kombinierenden Akzent zählt als mehr als eines.
- Eine `StrList` wird gemeinsam genutzt: Die Zuweisung an eine andere Variable kopiert die Elemente nicht.

**Fehler.** Ungültiges UTF-8, Position außerhalb des Textes oder Index außerhalb der Liste beenden das Programm. `STRVALID` prüft den Text im Voraus.

[Ausführbares Beispiel](../../../examples/libraries/akstr.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_STRLEN(Str Texto)` | Int | Anzahl der Unicode-Zeichen |
| `Fcc_STRBYTES(Str Texto)` | Int | Anzahl der Bytes in UTF-8 |
| `Fcc_STRVALID(Str Texto)` | Bool | Gibt an, ob der Text gültiges UTF-8 ist |
| `Fcc_STRCAT(Str A, Str B)` | Str | Verkettet zwei Texte |
| `Fcc_SUBSTR(Str Texto, Int Inicio, Int Quantidade)` | Str | Teil des Textes, begrenzt auf das Ende |
| `Fcc_STRAT(Str Texto, Int Posicao)` | Char | Zeichen an der Position, ab 0 |
| `Fcc_STRFIND(Str Texto, Str Procurado, Int Inicio)` | Int | Position des ersten Vorkommens ab Inicio oder -1 |
| `Fcc_STRRFIND(Str Texto, Str Procurado)` | Int | Position des letzten Vorkommens oder -1 |
| `Fcc_STRCOUNT(Str Texto, Str Procurado)` | Int | Anzahl der Vorkommen ohne Überlappung |
| `Fcc_STRREPLACE(Str Texto, Str Antigo, Str Novo)` | Str | Ersetzt alle Vorkommen |
| `Fcc_UPPER(Str Texto)` | Str | Großbuchstaben, auch mit Akzenten |
| `Fcc_LOWER(Str Texto)` | Str | Kleinbuchstaben, auch mit Akzenten |
| `Fcc_TRIM(Str Texto)` | Str | Entfernt Leerzeichen an beiden Enden |
| `Fcc_LTRIM(Str Texto)` | Str | Entfernt Leerzeichen am Anfang |
| `Fcc_RTRIM(Str Texto)` | Str | Entfernt Leerzeichen am Ende |
| `Fcc_SPLIT(Str Texto, Str Separador)` | StrList | Teilt den Text. Ein leeres Trennzeichen teilt nach Zeichen |
| `Fcc_JOIN(StrList Lista, Str Separador)` | Str | Verbindet die Elemente der Liste |
| `Fcc_LISTNEW()` | StrList | Leere Textliste |
| `Fcc_LISTLEN(StrList Lista)` | Int | Anzahl der Elemente |
| `Fcc_LISTGET(StrList Lista, Int Indice)` | Str | Element der Liste, ab 0 |
| `Fcc_LISTSET(StrList Lista, Int Indice, Str Texto)` | Void | Ersetzt ein Element der Liste |
| `Fcc_LISTADD(StrList Lista, Str Texto)` | Void | Fügt am Ende ein Element an |
| `Fcc_STRCMP(Str A, Str B)` | Int | -1, 0 oder 1 nach der Reihenfolge der Unicode-Codes |
| `Fcc_STRICMP(Str A, Str B)` | Int | Vergleich ohne Beachtung der Groß-/Kleinschreibung |
| `Fcc_STARTSWITH(Str Texto, Str Prefixo)` | Bool | Gibt an, ob der Text mit Prefixo beginnt |
| `Fcc_ENDSWITH(Str Texto, Str Sufixo)` | Bool | Gibt an, ob der Text mit Sufixo endet |
| `Fcc_STRREPEAT(Str Texto, Int Vezes)` | Str | Wiederholt den Text |
| `Fcc_STRREVERSE(Str Texto)` | Str | Kehrt die Reihenfolge der Zeichen um |
