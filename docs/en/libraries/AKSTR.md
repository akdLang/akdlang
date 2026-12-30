# AKSTR

[🇺🇸 English](AKSTR.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSTR.md) · [🇪🇸 Español](../../es-ES/libraries/AKSTR.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSTR.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSTR.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSTR.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSTR.md)

Text as a sequence of Unicode characters in UTF-8, and lists of text (`StrList`).

- Positions start at 0 and count characters, not bytes. `STRBYTES` gives the size in bytes.
- `STRFIND` and `STRRFIND` return -1 when no match is found.
- `UPPER`, `LOWER` and `STRICMP` cover the Latin, Greek and Cyrillic alphabets, one character to one character. `ß` does not become `SS`, and the system locale has no effect.
- A character is a Unicode code point. A combined emoji or a letter with a combining accent counts as more than one.
- A `StrList` is shared: assigning it to another variable does not copy its items.

**Errors.** Invalid UTF-8, position outside the text and index outside the list stop the program. `STRVALID` checks the text beforehand.

[Executable example](../../../examples/libraries/akstr.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_STRLEN(Str Texto)` | Int | Number of Unicode characters |
| `Fcc_STRBYTES(Str Texto)` | Int | Number of bytes in UTF-8 |
| `Fcc_STRVALID(Str Texto)` | Bool | Tells whether the text is valid UTF-8 |
| `Fcc_STRCAT(Str A, Str B)` | Str | Joins two texts |
| `Fcc_SUBSTR(Str Texto, Int Inicio, Int Quantidade)` | Str | Part of the text, limited to its end |
| `Fcc_STRAT(Str Texto, Int Posicao)` | Char | Character at the position, from 0 |
| `Fcc_STRFIND(Str Texto, Str Procurado, Int Inicio)` | Int | Position of the first match from Inicio on, or -1 |
| `Fcc_STRRFIND(Str Texto, Str Procurado)` | Int | Position of the last match, or -1 |
| `Fcc_STRCOUNT(Str Texto, Str Procurado)` | Int | Number of matches without overlap |
| `Fcc_STRREPLACE(Str Texto, Str Antigo, Str Novo)` | Str | Replaces all matches |
| `Fcc_UPPER(Str Texto)` | Str | Upper case, accents included |
| `Fcc_LOWER(Str Texto)` | Str | Lower case, accents included |
| `Fcc_TRIM(Str Texto)` | Str | Removes spaces from both ends |
| `Fcc_LTRIM(Str Texto)` | Str | Removes spaces from the start |
| `Fcc_RTRIM(Str Texto)` | Str | Removes spaces from the end |
| `Fcc_SPLIT(Str Texto, Str Separador)` | StrList | Splits the text. An empty separator splits by character |
| `Fcc_JOIN(StrList Lista, Str Separador)` | Str | Joins the items of the list |
| `Fcc_LISTNEW()` | StrList | Empty list of texts |
| `Fcc_LISTLEN(StrList Lista)` | Int | Number of items |
| `Fcc_LISTGET(StrList Lista, Int Indice)` | Str | Item of the list, from 0 |
| `Fcc_LISTSET(StrList Lista, Int Indice, Str Texto)` | Void | Replaces an item of the list |
| `Fcc_LISTADD(StrList Lista, Str Texto)` | Void | Adds an item at the end |
| `Fcc_STRCMP(Str A, Str B)` | Int | -1, 0 or 1 by the order of the Unicode codes |
| `Fcc_STRICMP(Str A, Str B)` | Int | Comparison that ignores case |
| `Fcc_STARTSWITH(Str Texto, Str Prefixo)` | Bool | Tells whether the text starts with Prefixo |
| `Fcc_ENDSWITH(Str Texto, Str Sufixo)` | Bool | Tells whether the text ends with Sufixo |
| `Fcc_STRREPEAT(Str Texto, Int Vezes)` | Str | Repeats the text |
| `Fcc_STRREVERSE(Str Texto)` | Str | Reverses the order of the characters |
