# AKCSV

RFC 4180 CSV with any single ASCII delimiter.

All rows must have equal column counts; errors report the line. Headers are optional and separate from rows; CSVCOLUMN returns the named index or -1. CSVSTR and CSVWRITE quote only when needed. CSVVECTOR produces numeric vectors of at most 8192 elements. Text is preserved and must be UTF-8 for AKSTR. Out-of-range cells or nonnumeric cells passed to CSVINT, CSVDOUBLE or CSVVECTOR are fatal.

[Runnable example](../../examples/libraries/akcsv.akdl) · [All libraries](README.md)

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
| `Fcc_CSVADDROW(Csv Tabela)` | VOID | Adds an empty row |
| `Fcc_CSVCELL(Csv Tabela, Int Linha, Int Coluna)` | Str | Text of the cell |
| `Fcc_CSVSETCELL(Csv Tabela, Int Linha, Int Coluna, Str Texto)` | VOID | Changes the cell |
| `Fcc_CSVHEADER(Csv Tabela, Int Coluna)` | Str | Name of the column |
| `Fcc_CSVSETHEADER(Csv Tabela, Int Coluna, Str Nome)` | VOID | Changes the name of the column |
| `Fcc_CSVCOLUMN(Csv Tabela, Str Nome)` | Int | Position of the column with the name, or -1 |
| `Fcc_CSVINT(Csv Tabela, Int Linha, Int Coluna)` | Int | Cell as Int |
| `Fcc_CSVDOUBLE(Csv Tabela, Int Linha, Int Coluna)` | Double | Cell as Double |
| `Fcc_CSVVECTOR(Csv Tabela, Int Coluna)` | Vector | Numeric column as Vector, for AKSTAT |
<!-- fim -->
