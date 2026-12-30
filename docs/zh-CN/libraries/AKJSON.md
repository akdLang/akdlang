# AKJSON

[🇺🇸 English](../../en/libraries/AKJSON.md) · [🇧🇷 Português (Brasil)](../../libraries/AKJSON.md) · [🇪🇸 Español](../../es-ES/libraries/AKJSON.md) · [🇫🇷 Français](../../fr-FR/libraries/AKJSON.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKJSON.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKJSON.md) · [🇨🇳 简体中文](AKJSON.md)

符合 RFC 8259 的 JSON。

- `JSONPARSE` 和 `JSONREAD` 在出错时返回 `NULL`，`JSONERR` 给出行号和原因。
- `Json` 拥有其中的全部内容。读取局部内容或插入值时会创建副本，因此修改副本不会修改文档。
- 可以用 Int 表示的整数保持精确。更大的整数转换为 Double。
- 保持属性的顺序。属性名称重复时保留最后一个值。
- `JSONFIND` 使用 RFC 6901 定义的路径，如 `/itens/0/nome`。

**限制。** 最大嵌套深度为 256 层；所有库对象的总容量限制为 256 MiB。

**错误。** 尝试使用其他类型的读取函数读取值。`JSONTYPE` 可以提前查询其类型。

[可执行示例](../../../examples/libraries/akjson.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_JSONPARSE(Str Texto)` | Json | 解析文本得到文档,无效则为 NULL |
| `Fcc_JSONVALID(Str Texto)` | Bool | 判断文本是否为有效 JSON |
| `Fcc_JSONERR()` | Str | 最近一次失败的行、列和原因 |
| `Fcc_JSONSTR(Json Documento)` | Str | 紧凑 JSON 文本 |
| `Fcc_JSONPRETTY(Json Documento, Int Recuo)` | Str | 带缩进的 JSON 文本 |
| `Fcc_JSONOBJECT()` | Json | 空对象 |
| `Fcc_JSONARRAY()` | Json | 空数组 |
| `Fcc_JSONNULL()` | Json | null 值 |
| `Fcc_JSONFROMSTR(Str Texto)` | Json | 文本值 |
| `Fcc_JSONFROMINT(Int Valor)` | Json | 整数值 |
| `Fcc_JSONFROMDOUBLE(Double Valor)` | Json | 有限实数值 |
| `Fcc_JSONFROMBOOL(Bool Valor)` | Json | 布尔值 |
| `Fcc_JSONTYPE(Json Valor)` | Str | null、bool、int、double、string、array 或 object |
| `Fcc_JSONISNULL(Json Valor)` | Bool | 判断是否为 null 或不存在 |
| `Fcc_JSONTEXT(Json Valor)` | Str | 文本的内容 |
| `Fcc_JSONINT(Json Valor)` | Int | 整数的内容 |
| `Fcc_JSONDOUBLE(Json Valor)` | Double | 数字的内容 |
| `Fcc_JSONBOOL(Json Valor)` | Bool | 布尔值的内容 |
| `Fcc_JSONLEN(Json Valor)` | Int | 项或属性的数量 |
| `Fcc_JSONHAS(Json Objeto, Str Nome)` | Bool | 判断属性是否存在 |
| `Fcc_JSONGET(Json Objeto, Str Nome)` | Json | 属性的副本,不存在则为 NULL |
| `Fcc_JSONAT(Json Array, Int Indice)` | Json | 该项的副本 |
| `Fcc_JSONKEY(Json Objeto, Int Indice)` | Str | 指定位置的属性名 |
| `Fcc_JSONFIND(Json Documento, Str Caminho)` | Json | 由路径 /名称/0(RFC 6901)指定部分的副本,或 NULL |
| `Fcc_JSONSET(Json Objeto, Str Nome, Json Valor)` | Void | 创建或修改属性 |
| `Fcc_JSONDELETE(Json Objeto, Str Nome)` | Bool | 删除属性 |
| `Fcc_JSONPUSH(Json Array, Json Valor)` | Void | 在末尾添加一项 |
| `Fcc_JSONPUT(Json Array, Int Indice, Json Valor)` | Void | 替换一项 |
| `Fcc_JSONREMOVE(Json Array, Int Indice)` | Void | 删除一项 |
| `Fcc_JSONEQUAL(Json A, Json B)` | Bool | 比较值,属性顺序无关 |
| `Fcc_JSONREAD(Str Caminho)` | Json | 读取文档,失败为 NULL |
| `Fcc_JSONWRITE(Json Documento, Str Caminho)` | Bool | 以缩进格式写入文档 |
<!-- fim -->
