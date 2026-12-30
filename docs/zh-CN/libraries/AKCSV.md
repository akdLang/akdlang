# AKCSV

[🇺🇸 English](../../en/libraries/AKCSV.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCSV.md) · [🇪🇸 Español](../../es-ES/libraries/AKCSV.md) · [🇫🇷 Français](../../fr-FR/libraries/AKCSV.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKCSV.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKCSV.md) · [🇨🇳 简体中文](AKCSV.md)

符合 RFC 4180 的 CSV，支持任何单字符 ASCII 分隔符。

- 每行的列数相同。列数不一致是错误，并报告行号。
- 表头可选，不包含在数据行中。`CSVCOLUMN` 根据名称返回列位置，若不存在则返回 -1。
- `CSVSTR` 和 `CSVWRITE` 仅在必要时加引号。
- `CSVVECTOR` 为 AKSTAT 及其他库提供数值列。一个 Vector 最多有 8192 个元素。
- 原样读取文本。若要与 AKSTR 一起使用，文本必须采用 UTF-8 编码。

**错误。** 单元格超出表格范围，或在 `CSVINT`、`CSVDOUBLE` 及 `CSVVECTOR` 中处理非数值单元格。

[可执行示例](../../../examples/libraries/akcsv.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_CSVPARSE(Str Texto, Str Separador, Bool Cabecalho)` | Csv | 解析文本得到表,无效则为 NULL |
| `Fcc_CSVREAD(Str Caminho, Str Separador, Bool Cabecalho)` | Csv | 读取表,失败为 NULL |
| `Fcc_CSVERR()` | Str | 最近一次失败的行和原因 |
| `Fcc_CSVNEW(Int Colunas)` | Csv | 空表 |
| `Fcc_CSVSTR(Csv Tabela, Str Separador)` | Str | CSV 文本,必要处加引号 |
| `Fcc_CSVWRITE(Csv Tabela, Str Caminho, Str Separador)` | Bool | 写入表 |
| `Fcc_CSVROWS(Csv Tabela)` | Int | 行数,不含表头 |
| `Fcc_CSVCOLS(Csv Tabela)` | Int | 列数 |
| `Fcc_CSVADDROW(Csv Tabela)` | Void | 添加空行 |
| `Fcc_CSVCELL(Csv Tabela, Int Linha, Int Coluna)` | Str | 单元格文本 |
| `Fcc_CSVSETCELL(Csv Tabela, Int Linha, Int Coluna, Str Texto)` | Void | 修改单元格 |
| `Fcc_CSVHEADER(Csv Tabela, Int Coluna)` | Str | 列名 |
| `Fcc_CSVSETHEADER(Csv Tabela, Int Coluna, Str Nome)` | Void | 修改列名 |
| `Fcc_CSVCOLUMN(Csv Tabela, Str Nome)` | Int | 具有该名称的列位置,或 -1 |
| `Fcc_CSVINT(Csv Tabela, Int Linha, Int Coluna)` | Int | 以 Int 取单元格 |
| `Fcc_CSVDOUBLE(Csv Tabela, Int Linha, Int Coluna)` | Double | 以 Double 取单元格 |
| `Fcc_CSVVECTOR(Csv Tabela, Int Coluna)` | Vector | 将数值列作为 Vector,供 AKSTAT 使用 |
<!-- fim -->
