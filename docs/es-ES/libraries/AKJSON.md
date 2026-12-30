# AKJSON

[🇺🇸 English](../../en/libraries/AKJSON.md) · [🇧🇷 Português (Brasil)](../../libraries/AKJSON.md) · [🇪🇸 Español](AKJSON.md) · [🇫🇷 Français](../../fr-FR/libraries/AKJSON.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKJSON.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKJSON.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKJSON.md)

JSON conforme a RFC 8259.

- `JSONPARSE` y `JSONREAD` devuelven `NULL` si hay un error, y `JSONERR` indica la línea y el motivo.
- Un `Json` es dueño de todo lo que contiene. Leer una parte o insertar un valor hace una copia, así que modificar la copia no modifica el documento.
- Un entero que cabe en Int sigue siendo exacto. Un entero mayor se convierte en Double.
- El orden de las propiedades se conserva. Un nombre repetido queda con el último valor.
- `JSONFIND` utiliza las rutas de RFC 6901, como `/itens/0/nome`.

**Límites.** 256 niveles de profundidad y 256 MiB sumados entre todos los objetos de biblioteca.

**Errores.** Leer un valor con la función de otro tipo. `JSONTYPE` informa antes del tipo.

[Ejemplo ejecutable](../../../examples/libraries/akjson.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_JSONPARSE(Str Texto)` | Json | Documento del texto, o NULL si no es válido |
| `Fcc_JSONVALID(Str Texto)` | Bool | Indica si el texto es JSON válido |
| `Fcc_JSONERR()` | Str | Línea, columna y motivo del último fallo |
| `Fcc_JSONSTR(Json Documento)` | Str | Texto JSON compacto |
| `Fcc_JSONPRETTY(Json Documento, Int Recuo)` | Str | Texto JSON con sangría |
| `Fcc_JSONOBJECT()` | Json | Objeto vacío |
| `Fcc_JSONARRAY()` | Json | Array vacío |
| `Fcc_JSONNULL()` | Json | Valor null |
| `Fcc_JSONFROMSTR(Str Texto)` | Json | Valor de texto |
| `Fcc_JSONFROMINT(Int Valor)` | Json | Valor entero |
| `Fcc_JSONFROMDOUBLE(Double Valor)` | Json | Valor real finito |
| `Fcc_JSONFROMBOOL(Bool Valor)` | Json | Valor booleano |
| `Fcc_JSONTYPE(Json Valor)` | Str | null, bool, int, double, string, array u object |
| `Fcc_JSONISNULL(Json Valor)` | Bool | Indica si es null o está ausente |
| `Fcc_JSONTEXT(Json Valor)` | Str | Contenido de un texto |
| `Fcc_JSONINT(Json Valor)` | Int | Contenido de un entero |
| `Fcc_JSONDOUBLE(Json Valor)` | Double | Contenido de un número |
| `Fcc_JSONBOOL(Json Valor)` | Bool | Contenido de un booleano |
| `Fcc_JSONLEN(Json Valor)` | Int | Cantidad de elementos o propiedades |
| `Fcc_JSONHAS(Json Objeto, Str Nome)` | Bool | Indica si la propiedad existe |
| `Fcc_JSONGET(Json Objeto, Str Nome)` | Json | Copia de la propiedad, o NULL si no existe |
| `Fcc_JSONAT(Json Array, Int Indice)` | Json | Copia del elemento |
| `Fcc_JSONKEY(Json Objeto, Int Indice)` | Str | Nombre de la propiedad en la posición |
| `Fcc_JSONFIND(Json Documento, Str Caminho)` | Json | Copia de la parte indicada por una ruta /nombre/0 (RFC 6901), o NULL |
| `Fcc_JSONSET(Json Objeto, Str Nome, Json Valor)` | Void | Crea o cambia una propiedad |
| `Fcc_JSONDELETE(Json Objeto, Str Nome)` | Bool | Elimina una propiedad |
| `Fcc_JSONPUSH(Json Array, Json Valor)` | Void | Añade un elemento al final |
| `Fcc_JSONPUT(Json Array, Int Indice, Json Valor)` | Void | Cambia un elemento |
| `Fcc_JSONREMOVE(Json Array, Int Indice)` | Void | Elimina un elemento |
| `Fcc_JSONEQUAL(Json A, Json B)` | Bool | Compara los valores. El orden de las propiedades no importa |
| `Fcc_JSONREAD(Str Caminho)` | Json | Lee un documento, o NULL si falla |
| `Fcc_JSONWRITE(Json Documento, Str Caminho)` | Bool | Guarda el documento con sangría |
<!-- fim -->
