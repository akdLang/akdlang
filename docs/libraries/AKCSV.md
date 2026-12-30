# AKCSV

[🇺🇸 English](../en/libraries/AKCSV.md) · [🇧🇷 Português (Brasil)](AKCSV.md) · [🇪🇸 Español](../es-ES/libraries/AKCSV.md) · [🇫🇷 Français](../fr-FR/libraries/AKCSV.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKCSV.md) · [🇯🇵 日本語](../ja-JP/libraries/AKCSV.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKCSV.md)

CSV conforme a RFC 4180, com qualquer separador de um caractere ASCII.

- Todas as linhas têm a mesma quantidade de colunas. Uma diferença é erro, com o número da linha.
- O cabeçalho é opcional e fica fora das linhas. `CSVCOLUMN` devolve a posição pelo nome, ou -1.
- `CSVSTR` e `CSVWRITE` põem aspas só onde é preciso.
- `CSVVECTOR` entrega uma coluna numérica à AKSTAT e às demais. Um Vector tem até 8.192 elementos.
- O texto é lido como está. Ele deve estar em UTF-8 para uso com a AKSTR.

**Erros.** Célula fora da tabela e célula não numérica em `CSVINT`, `CSVDOUBLE` e `CSVVECTOR`.

[Exemplo executável](../../examples/libraries/akcsv.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_CSVPARSE(Str Texto, Str Separador, Bool Cabecalho)` | Csv | Tabela do texto, ou NULL se for inválido |
| `Fcc_CSVREAD(Str Caminho, Str Separador, Bool Cabecalho)` | Csv | Lê uma tabela, ou NULL em caso de falha |
| `Fcc_CSVERR()` | Str | Linha e motivo da última falha |
| `Fcc_CSVNEW(Int Colunas)` | Csv | Tabela vazia |
| `Fcc_CSVSTR(Csv Tabela, Str Separador)` | Str | Texto CSV, com aspas onde necessário |
| `Fcc_CSVWRITE(Csv Tabela, Str Caminho, Str Separador)` | Bool | Grava a tabela |
| `Fcc_CSVROWS(Csv Tabela)` | Int | Quantidade de linhas, sem o cabeçalho |
| `Fcc_CSVCOLS(Csv Tabela)` | Int | Quantidade de colunas |
| `Fcc_CSVADDROW(Csv Tabela)` | Void | Acrescenta uma linha vazia |
| `Fcc_CSVCELL(Csv Tabela, Int Linha, Int Coluna)` | Str | Texto da célula |
| `Fcc_CSVSETCELL(Csv Tabela, Int Linha, Int Coluna, Str Texto)` | Void | Altera a célula |
| `Fcc_CSVHEADER(Csv Tabela, Int Coluna)` | Str | Nome da coluna |
| `Fcc_CSVSETHEADER(Csv Tabela, Int Coluna, Str Nome)` | Void | Altera o nome da coluna |
| `Fcc_CSVCOLUMN(Csv Tabela, Str Nome)` | Int | Posição da coluna com o nome, ou -1 |
| `Fcc_CSVINT(Csv Tabela, Int Linha, Int Coluna)` | Int | Célula como Int |
| `Fcc_CSVDOUBLE(Csv Tabela, Int Linha, Int Coluna)` | Double | Célula como Double |
| `Fcc_CSVVECTOR(Csv Tabela, Int Coluna)` | Vector | Coluna numérica como Vector, para a AKSTAT |
<!-- fim -->
