# AKCSV

[🇺🇸 English](AKCSV.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCSV.md) · [🇪🇸 Español](../../es-ES/libraries/AKCSV.md) · [🇫🇷 Français](../../fr-FR/libraries/AKCSV.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKCSV.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKCSV.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKCSV.md)

CSV according to RFC 4180, with any single ASCII character as a separator.

- Every row must have the same number of columns. A mismatch results in an error with the row's line number.
- The header is optional and is excluded from the rows. `CSVCOLUMN` returns the position by name, or -1.
- `CSVSTR` and `CSVWRITE` add quotation marks only where needed.
- `CSVVECTOR` supplies a numeric column to AKSTAT and other libraries. A Vector has up to 8,192 elements.
- Text is read as it is. It must be UTF-8 for use with AKSTR.

**Errors.** A cell outside the table, and a nonnumeric cell in `CSVINT`, `CSVDOUBLE` and `CSVVECTOR`.

[Executable example](../../../examples/libraries/akcsv.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_CSVPARSE(Str Texto, Str Separador, Bool Cabecalho)` | Csv | Table of the text, or NULL if it is invalid |
| `Fcc_CSVREAD(Str Caminho, Str Separador, Bool Cabecalho)` | Csv | Reads a table, or NULL on failure |
| `Fcc_CSVERR()` | Str | Line and reason of the last failure |
| `Fcc_CSVNEW(Int Colunas)` | Csv | Empty table |
| `Fcc_CSVSTR(Csv Tabela, Str Separador)` | Str | CSV text, with quotes where needed |
| `Fcc_CSVWRITE(Csv Tabela, Str Caminho, Str Separador)` | Bool | Writes the table |
| `Fcc_CSVROWS(Csv Tabela)` | Int | Number of rows, without the header |
| `Fcc_CSVCOLS(Csv Tabela)` | Int | Number of columns |
| `Fcc_CSVADDROW(Csv Tabela)` | Void | Adds an empty row |
| `Fcc_CSVCELL(Csv Tabela, Int Linha, Int Coluna)` | Str | Text of the cell |
| `Fcc_CSVSETCELL(Csv Tabela, Int Linha, Int Coluna, Str Texto)` | Void | Changes the cell |
| `Fcc_CSVHEADER(Csv Tabela, Int Coluna)` | Str | Name of the column |
| `Fcc_CSVSETHEADER(Csv Tabela, Int Coluna, Str Nome)` | Void | Changes the name of the column |
| `Fcc_CSVCOLUMN(Csv Tabela, Str Nome)` | Int | Position of the column with the name, or -1 |
| `Fcc_CSVINT(Csv Tabela, Int Linha, Int Coluna)` | Int | Cell as Int |
| `Fcc_CSVDOUBLE(Csv Tabela, Int Linha, Int Coluna)` | Double | Cell as Double |
| `Fcc_CSVVECTOR(Csv Tabela, Int Coluna)` | Vector | Numeric column as Vector, for AKSTAT |
