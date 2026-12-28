# AKSTR

UTF-8 text and shared StrList references. Zero-based positions count Unicode code points, not bytes (STRBYTES counts bytes). STRFIND/STRRFIND return -1 if absent. UPPER/LOWER/STRICMP cover Latin, Greek and Cyrillic one-to-one; ß does not become SS. Combining marks and multi-code-point emoji count separately. Assigning a StrList shares items.

Invalid UTF-8 and out-of-bounds indexes are fatal; STRVALID checks text first.

[Runnable example](../../examples/libraries/akstr.akdl) · [All libraries](README.md)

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
| `Fcc_LISTSET(StrList Lista, Int Indice, Str Texto)` | VOID | Replaces an item of the list |
| `Fcc_LISTADD(StrList Lista, Str Texto)` | VOID | Adds an item at the end |
| `Fcc_STRCMP(Str A, Str B)` | Int | -1, 0 or 1 by the order of the Unicode codes |
| `Fcc_STRICMP(Str A, Str B)` | Int | Comparison that ignores case |
| `Fcc_STARTSWITH(Str Texto, Str Prefixo)` | Bool | Tells whether the text starts with Prefixo |
| `Fcc_ENDSWITH(Str Texto, Str Sufixo)` | Bool | Tells whether the text ends with Sufixo |
| `Fcc_STRREPEAT(Str Texto, Int Vezes)` | Str | Repeats the text |
| `Fcc_STRREVERSE(Str Texto)` | Str | Reverses the order of the characters |
<!-- fim -->
