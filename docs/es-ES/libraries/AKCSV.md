# AKCSV

[🇺🇸 English](../../en/libraries/AKCSV.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCSV.md) · [🇪🇸 Español](AKCSV.md) · [🇫🇷 Français](../../fr-FR/libraries/AKCSV.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKCSV.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKCSV.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKCSV.md)

CSV conforme a RFC 4180, con cualquier separador de un carácter ASCII.

- Todas las filas tienen la misma cantidad de columnas. Una diferencia es un error, con el número de línea.
- La cabecera es opcional y queda fuera de las filas. `CSVCOLUMN` devuelve la posición por nombre, o -1.
- `CSVSTR` y `CSVWRITE` ponen comillas solo donde son necesarias.
- `CSVVECTOR` entrega una columna numérica a AKSTAT y a las demás bibliotecas. Un Vector tiene hasta 8.192 elementos.
- El texto se lee tal cual. Debe estar en UTF-8 para utilizarse con AKSTR.

**Errores.** Celda fuera de la tabla y celda no numérica en `CSVINT`, `CSVDOUBLE` y `CSVVECTOR`.

[Ejemplo ejecutable](../../../examples/libraries/akcsv.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_CSVPARSE(Str Texto, Str Separador, Bool Cabecalho)` | Csv | Tabla del texto, o NULL si no es válido |
| `Fcc_CSVREAD(Str Caminho, Str Separador, Bool Cabecalho)` | Csv | Lee una tabla, o NULL si falla |
| `Fcc_CSVERR()` | Str | Línea y motivo del último fallo |
| `Fcc_CSVNEW(Int Colunas)` | Csv | Tabla vacía |
| `Fcc_CSVSTR(Csv Tabela, Str Separador)` | Str | Texto CSV, con comillas donde hacen falta |
| `Fcc_CSVWRITE(Csv Tabela, Str Caminho, Str Separador)` | Bool | Guarda la tabla |
| `Fcc_CSVROWS(Csv Tabela)` | Int | Cantidad de filas, sin el encabezado |
| `Fcc_CSVCOLS(Csv Tabela)` | Int | Cantidad de columnas |
| `Fcc_CSVADDROW(Csv Tabela)` | Void | Añade una fila vacía |
| `Fcc_CSVCELL(Csv Tabela, Int Linha, Int Coluna)` | Str | Texto de la celda |
| `Fcc_CSVSETCELL(Csv Tabela, Int Linha, Int Coluna, Str Texto)` | Void | Cambia la celda |
| `Fcc_CSVHEADER(Csv Tabela, Int Coluna)` | Str | Nombre de la columna |
| `Fcc_CSVSETHEADER(Csv Tabela, Int Coluna, Str Nome)` | Void | Cambia el nombre de la columna |
| `Fcc_CSVCOLUMN(Csv Tabela, Str Nome)` | Int | Posición de la columna con el nombre, o -1 |
| `Fcc_CSVINT(Csv Tabela, Int Linha, Int Coluna)` | Int | Celda como Int |
| `Fcc_CSVDOUBLE(Csv Tabela, Int Linha, Int Coluna)` | Double | Celda como Double |
| `Fcc_CSVVECTOR(Csv Tabela, Int Coluna)` | Vector | Columna numérica como Vector, para AKSTAT |
<!-- fim -->
