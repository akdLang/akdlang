# AKJSON

[🇺🇸 English](../en/libraries/AKJSON.md) · [🇧🇷 Português (Brasil)](AKJSON.md) · [🇪🇸 Español](../es-ES/libraries/AKJSON.md) · [🇫🇷 Français](../fr-FR/libraries/AKJSON.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKJSON.md) · [🇯🇵 日本語](../ja-JP/libraries/AKJSON.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKJSON.md)

JSON conforme a RFC 8259.

- `JSONPARSE` e `JSONREAD` devolvem `NULL` em caso de erro, e `JSONERR` diz a linha e o motivo.
- Um `Json` é dono de tudo o que contém. Ler uma parte ou inserir um valor faz uma cópia, então alterar a cópia não altera o documento.
- Um inteiro que cabe em Int continua exato. Um inteiro maior vira Double.
- A ordem das propriedades é preservada. Um nome repetido fica com o último valor.
- `JSONFIND` usa os caminhos da RFC 6901, como `/itens/0/nome`.

**Limites.** 256 níveis de profundidade e 256 MiB somados em todos os objetos de biblioteca.

**Erros.** Ler um valor com a função de outro tipo. `JSONTYPE` informa o tipo antes.

[Exemplo executável](../../examples/libraries/akjson.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_JSONPARSE(Str Texto)` | Json | Documento do texto, ou NULL se for inválido |
| `Fcc_JSONVALID(Str Texto)` | Bool | Informa se o texto é JSON válido |
| `Fcc_JSONERR()` | Str | Linha, coluna e motivo da última falha |
| `Fcc_JSONSTR(Json Documento)` | Str | Texto JSON compacto |
| `Fcc_JSONPRETTY(Json Documento, Int Recuo)` | Str | Texto JSON com recuo |
| `Fcc_JSONOBJECT()` | Json | Objeto vazio |
| `Fcc_JSONARRAY()` | Json | Array vazio |
| `Fcc_JSONNULL()` | Json | Valor null |
| `Fcc_JSONFROMSTR(Str Texto)` | Json | Valor de texto |
| `Fcc_JSONFROMINT(Int Valor)` | Json | Valor inteiro |
| `Fcc_JSONFROMDOUBLE(Double Valor)` | Json | Valor real finito |
| `Fcc_JSONFROMBOOL(Bool Valor)` | Json | Valor booleano |
| `Fcc_JSONTYPE(Json Valor)` | Str | null, bool, int, double, string, array ou object |
| `Fcc_JSONISNULL(Json Valor)` | Bool | Informa se é null ou ausente |
| `Fcc_JSONTEXT(Json Valor)` | Str | Conteúdo de um texto |
| `Fcc_JSONINT(Json Valor)` | Int | Conteúdo de um inteiro |
| `Fcc_JSONDOUBLE(Json Valor)` | Double | Conteúdo de um número |
| `Fcc_JSONBOOL(Json Valor)` | Bool | Conteúdo de um booleano |
| `Fcc_JSONLEN(Json Valor)` | Int | Quantidade de itens ou propriedades |
| `Fcc_JSONHAS(Json Objeto, Str Nome)` | Bool | Informa se a propriedade existe |
| `Fcc_JSONGET(Json Objeto, Str Nome)` | Json | Cópia da propriedade, ou NULL se não existir |
| `Fcc_JSONAT(Json Array, Int Indice)` | Json | Cópia do item |
| `Fcc_JSONKEY(Json Objeto, Int Indice)` | Str | Nome da propriedade na posição |
| `Fcc_JSONFIND(Json Documento, Str Caminho)` | Json | Cópia da parte indicada por um caminho /nome/0 (RFC 6901), ou NULL |
| `Fcc_JSONSET(Json Objeto, Str Nome, Json Valor)` | Void | Cria ou altera uma propriedade |
| `Fcc_JSONDELETE(Json Objeto, Str Nome)` | Bool | Remove uma propriedade |
| `Fcc_JSONPUSH(Json Array, Json Valor)` | Void | Acrescenta um item ao fim |
| `Fcc_JSONPUT(Json Array, Int Indice, Json Valor)` | Void | Troca um item |
| `Fcc_JSONREMOVE(Json Array, Int Indice)` | Void | Remove um item |
| `Fcc_JSONEQUAL(Json A, Json B)` | Bool | Compara os valores. A ordem das propriedades não importa |
| `Fcc_JSONREAD(Str Caminho)` | Json | Lê um documento, ou NULL em caso de falha |
| `Fcc_JSONWRITE(Json Documento, Str Caminho)` | Bool | Grava o documento com recuo |
<!-- fim -->
