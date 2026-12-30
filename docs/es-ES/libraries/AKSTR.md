# AKSTR

[🇺🇸 English](../../en/libraries/AKSTR.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSTR.md) · [🇪🇸 Español](AKSTR.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSTR.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSTR.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSTR.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSTR.md)

Texto como secuencia de caracteres Unicode en UTF-8, y listas de textos (`StrList`).

- Las posiciones empiezan en 0 y cuentan caracteres, no bytes. `STRBYTES` da el tamaño en bytes.
- `STRFIND` y `STRRFIND` devuelven -1 cuando no encuentran.
- `UPPER`, `LOWER` y `STRICMP` abarcan los alfabetos latino, griego y cirílico, un carácter por un carácter. `ß` no se convierte en `SS`, y el idioma del sistema no influye.
- Un carácter es un código Unicode. Un emoji compuesto o una letra con acento combinable cuenta como más de uno.
- Una `StrList` se comparte: asignarla a otra variable no copia sus elementos.

**Errores.** UTF-8 no válido, posición fuera del texto e índice fuera de la lista terminan el programa. `STRVALID` comprueba el texto antes.

[Ejemplo ejecutable](../../../examples/libraries/akstr.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_STRLEN(Str Texto)` | Int | Cantidad de caracteres Unicode |
| `Fcc_STRBYTES(Str Texto)` | Int | Cantidad de bytes en UTF-8 |
| `Fcc_STRVALID(Str Texto)` | Bool | Indica si el texto es UTF-8 válido |
| `Fcc_STRCAT(Str A, Str B)` | Str | Concatena dos textos |
| `Fcc_SUBSTR(Str Texto, Int Inicio, Int Quantidade)` | Str | Parte del texto, limitada al final |
| `Fcc_STRAT(Str Texto, Int Posicao)` | Char | Carácter en la posición, desde 0 |
| `Fcc_STRFIND(Str Texto, Str Procurado, Int Inicio)` | Int | Posición de la primera aparición desde Inicio, o -1 |
| `Fcc_STRRFIND(Str Texto, Str Procurado)` | Int | Posición de la última aparición, o -1 |
| `Fcc_STRCOUNT(Str Texto, Str Procurado)` | Int | Cantidad de apariciones sin solapamiento |
| `Fcc_STRREPLACE(Str Texto, Str Antigo, Str Novo)` | Str | Sustituye todas las apariciones |
| `Fcc_UPPER(Str Texto)` | Str | Mayúsculas, también con acentos |
| `Fcc_LOWER(Str Texto)` | Str | Minúsculas, también con acentos |
| `Fcc_TRIM(Str Texto)` | Str | Quita espacios de ambos extremos |
| `Fcc_LTRIM(Str Texto)` | Str | Quita espacios del inicio |
| `Fcc_RTRIM(Str Texto)` | Str | Quita espacios del final |
| `Fcc_SPLIT(Str Texto, Str Separador)` | StrList | Divide el texto. Un separador vacío divide por carácter |
| `Fcc_JOIN(StrList Lista, Str Separador)` | Str | Une los elementos de la lista |
| `Fcc_LISTNEW()` | StrList | Lista de textos vacía |
| `Fcc_LISTLEN(StrList Lista)` | Int | Cantidad de elementos |
| `Fcc_LISTGET(StrList Lista, Int Indice)` | Str | Elemento de la lista, desde 0 |
| `Fcc_LISTSET(StrList Lista, Int Indice, Str Texto)` | Void | Cambia un elemento de la lista |
| `Fcc_LISTADD(StrList Lista, Str Texto)` | Void | Añade un elemento al final |
| `Fcc_STRCMP(Str A, Str B)` | Int | -1, 0 o 1 por el orden de los códigos Unicode |
| `Fcc_STRICMP(Str A, Str B)` | Int | Comparación sin distinguir mayúsculas |
| `Fcc_STARTSWITH(Str Texto, Str Prefixo)` | Bool | Indica si el texto empieza por Prefixo |
| `Fcc_ENDSWITH(Str Texto, Str Sufixo)` | Bool | Indica si el texto termina en Sufixo |
| `Fcc_STRREPEAT(Str Texto, Int Vezes)` | Str | Repite el texto |
| `Fcc_STRREVERSE(Str Texto)` | Str | Invierte el orden de los caracteres |
<!-- fim -->
