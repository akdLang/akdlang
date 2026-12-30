# AKJSON

[🇺🇸 English](AKJSON.md) · [🇧🇷 Português (Brasil)](../../libraries/AKJSON.md) · [🇪🇸 Español](../../es-ES/libraries/AKJSON.md) · [🇫🇷 Français](../../fr-FR/libraries/AKJSON.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKJSON.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKJSON.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKJSON.md)

JSON according to RFC 8259.

- `JSONPARSE` and `JSONREAD` return `NULL` on error, and `JSONERR` reports the line and reason.
- A `Json` owns all nested values that it contains. Reading a part or inserting a value makes a copy, so modifying the copy does not modify the document.
- An integer that fits in Int stays exact. A larger integer becomes Double.
- Property order is preserved. When a name appears more than once, the last value is retained.
- `JSONFIND` uses paths from RFC 6901, such as `/itens/0/nome`.

**Limits.** 256 levels of nesting and 256 MiB combined across all library objects.

**Errors.** Reading a value with the function of another type. `JSONTYPE` reports the type beforehand.

[Executable example](../../../examples/libraries/akjson.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_JSONPARSE(Str Texto)` | Json | Document of the text, or NULL if it is invalid |
| `Fcc_JSONVALID(Str Texto)` | Bool | Tells whether the text is valid JSON |
| `Fcc_JSONERR()` | Str | Line, column and reason of the last failure |
| `Fcc_JSONSTR(Json Documento)` | Str | Compact JSON text |
| `Fcc_JSONPRETTY(Json Documento, Int Recuo)` | Str | Indented JSON text |
| `Fcc_JSONOBJECT()` | Json | Empty object |
| `Fcc_JSONARRAY()` | Json | Empty array |
| `Fcc_JSONNULL()` | Json | Value null |
| `Fcc_JSONFROMSTR(Str Texto)` | Json | Text value |
| `Fcc_JSONFROMINT(Int Valor)` | Json | Integer value |
| `Fcc_JSONFROMDOUBLE(Double Valor)` | Json | Finite real value |
| `Fcc_JSONFROMBOOL(Bool Valor)` | Json | Boolean value |
| `Fcc_JSONTYPE(Json Valor)` | Str | null, bool, int, double, string, array or object |
| `Fcc_JSONISNULL(Json Valor)` | Bool | Tells whether it is null or absent |
| `Fcc_JSONTEXT(Json Valor)` | Str | Content of a text |
| `Fcc_JSONINT(Json Valor)` | Int | Content of an integer |
| `Fcc_JSONDOUBLE(Json Valor)` | Double | Content of a number |
| `Fcc_JSONBOOL(Json Valor)` | Bool | Content of a boolean |
| `Fcc_JSONLEN(Json Valor)` | Int | Number of items or properties |
| `Fcc_JSONHAS(Json Objeto, Str Nome)` | Bool | Tells whether the property exists |
| `Fcc_JSONGET(Json Objeto, Str Nome)` | Json | Copy of the property, or NULL if it does not exist |
| `Fcc_JSONAT(Json Array, Int Indice)` | Json | Copy of the item |
| `Fcc_JSONKEY(Json Objeto, Int Indice)` | Str | Name of the property at the position |
| `Fcc_JSONFIND(Json Documento, Str Caminho)` | Json | Copy of the part given by a path /name/0 (RFC 6901), or NULL |
| `Fcc_JSONSET(Json Objeto, Str Nome, Json Valor)` | Void | Creates or changes a property |
| `Fcc_JSONDELETE(Json Objeto, Str Nome)` | Bool | Removes a property |
| `Fcc_JSONPUSH(Json Array, Json Valor)` | Void | Adds an item at the end |
| `Fcc_JSONPUT(Json Array, Int Indice, Json Valor)` | Void | Replaces an item |
| `Fcc_JSONREMOVE(Json Array, Int Indice)` | Void | Removes an item |
| `Fcc_JSONEQUAL(Json A, Json B)` | Bool | Compares the values. The order of the properties does not matter |
| `Fcc_JSONREAD(Str Caminho)` | Json | Reads a document, or NULL on failure |
| `Fcc_JSONWRITE(Json Documento, Str Caminho)` | Bool | Writes the document with indentation |
