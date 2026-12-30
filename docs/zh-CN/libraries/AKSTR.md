# AKSTR

[🇺🇸 English](../../en/libraries/AKSTR.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSTR.md) · [🇪🇸 Español](../../es-ES/libraries/AKSTR.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSTR.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSTR.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSTR.md) · [🇨🇳 简体中文](AKSTR.md)

将文本表示为 UTF-8 编码的 Unicode 字符序列，亦提供字符串列表（`StrList`）。

- 位置从 0 开始，按字符而非字节计数。`STRBYTES` 返回字节大小。
- `STRFIND` 和 `STRRFIND` 未找到内容时返回 -1。
- `UPPER`、`LOWER` 和 `STRICMP` 支持拉丁、希腊及西里尔字母，按字符一对一转换。`ß` 不会转换为 `SS`，系统语言不影响结果。
- 一个字符指一个 Unicode 码点。复合 emoji 或带组合附加符号的字母会按多个字符计数。
- `StrList` 是共享对象：将其赋值给另一个变量不会复制其中的元素。

**错误。** 无效 UTF-8、文本位置越界及列表索引越界均使程序停止。`STRVALID` 可提前验证文本。

[可执行示例](../../../examples/libraries/akstr.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_STRLEN(Str Texto)` | Int | Unicode 字符数 |
| `Fcc_STRBYTES(Str Texto)` | Int | UTF-8 字节数 |
| `Fcc_STRVALID(Str Texto)` | Bool | 判断文本是否为有效 UTF-8 |
| `Fcc_STRCAT(Str A, Str B)` | Str | 连接两个文本 |
| `Fcc_SUBSTR(Str Texto, Int Inicio, Int Quantidade)` | Str | 文本的一部分,以末尾为界 |
| `Fcc_STRAT(Str Texto, Int Posicao)` | Char | 指定位置的字符,从 0 开始 |
| `Fcc_STRFIND(Str Texto, Str Procurado, Int Inicio)` | Int | 从 Inicio 起首次出现的位置,或 -1 |
| `Fcc_STRRFIND(Str Texto, Str Procurado)` | Int | 最后一次出现的位置,或 -1 |
| `Fcc_STRCOUNT(Str Texto, Str Procurado)` | Int | 不重叠的出现次数 |
| `Fcc_STRREPLACE(Str Texto, Str Antigo, Str Novo)` | Str | 替换所有出现 |
| `Fcc_UPPER(Str Texto)` | Str | 转为大写,含重音字母 |
| `Fcc_LOWER(Str Texto)` | Str | 转为小写,含重音字母 |
| `Fcc_TRIM(Str Texto)` | Str | 去掉两端空格 |
| `Fcc_LTRIM(Str Texto)` | Str | 去掉开头空格 |
| `Fcc_RTRIM(Str Texto)` | Str | 去掉末尾空格 |
| `Fcc_SPLIT(Str Texto, Str Separador)` | StrList | 分割文本;空分隔符按字符分割 |
| `Fcc_JOIN(StrList Lista, Str Separador)` | Str | 连接列表各项 |
| `Fcc_LISTNEW()` | StrList | 空文本列表 |
| `Fcc_LISTLEN(StrList Lista)` | Int | 项数 |
| `Fcc_LISTGET(StrList Lista, Int Indice)` | Str | 列表项,从 0 开始 |
| `Fcc_LISTSET(StrList Lista, Int Indice, Str Texto)` | Void | 替换列表项 |
| `Fcc_LISTADD(StrList Lista, Str Texto)` | Void | 在末尾添加一项 |
| `Fcc_STRCMP(Str A, Str B)` | Int | 按 Unicode 码顺序返回 -1、0 或 1 |
| `Fcc_STRICMP(Str A, Str B)` | Int | 不区分大小写的比较 |
| `Fcc_STARTSWITH(Str Texto, Str Prefixo)` | Bool | 判断文本是否以 Prefixo 开头 |
| `Fcc_ENDSWITH(Str Texto, Str Sufixo)` | Bool | 判断文本是否以 Sufixo 结尾 |
| `Fcc_STRREPEAT(Str Texto, Int Vezes)` | Str | 重复文本 |
| `Fcc_STRREVERSE(Str Texto)` | Str | 反转字符顺序 |
<!-- fim -->
