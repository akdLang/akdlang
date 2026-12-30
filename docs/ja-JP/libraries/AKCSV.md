# AKCSV

[🇺🇸 English](../../en/libraries/AKCSV.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCSV.md) · [🇪🇸 Español](../../es-ES/libraries/AKCSV.md) · [🇫🇷 Français](../../fr-FR/libraries/AKCSV.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKCSV.md) · [🇯🇵 日本語](AKCSV.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKCSV.md)

RFC 4180 準拠の CSV。1 文字の任意の ASCII 区切り文字を使用できます。

- 全行で列数が同じである必要があります。不一致の場合は行番号付きでエラーになります。
- ヘッダーは任意で、データ行には含まれません。`CSVCOLUMN` は列名から位置を返し、見つからない場合は -1 を返します。
- `CSVSTR` と `CSVWRITE` は必要な箇所だけを引用符で囲みます。
- `CSVVECTOR` は数値の列を AKSTAT などに渡します。Vector は最大 8,192 要素です。
- テキストはそのまま読み込まれます。AKSTR で使うには UTF-8 である必要があります。

**エラー。** セルが表の範囲外の場合、または `CSVINT`、`CSVDOUBLE`、`CSVVECTOR` に渡すセルが数値でない場合。

[実行可能なサンプル](../../../examples/libraries/akcsv.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_CSVPARSE(Str Texto, Str Separador, Bool Cabecalho)` | Csv | テキストの表。無効なら NULL |
| `Fcc_CSVREAD(Str Caminho, Str Separador, Bool Cabecalho)` | Csv | 表を読む。失敗時は NULL |
| `Fcc_CSVERR()` | Str | 直前の失敗の行と理由 |
| `Fcc_CSVNEW(Int Colunas)` | Csv | 空の表 |
| `Fcc_CSVSTR(Csv Tabela, Str Separador)` | Str | CSV テキスト。必要な箇所に引用符を付ける |
| `Fcc_CSVWRITE(Csv Tabela, Str Caminho, Str Separador)` | Bool | 表を保存する |
| `Fcc_CSVROWS(Csv Tabela)` | Int | 見出しを除く行数 |
| `Fcc_CSVCOLS(Csv Tabela)` | Int | 列数 |
| `Fcc_CSVADDROW(Csv Tabela)` | Void | 空の行を追加する |
| `Fcc_CSVCELL(Csv Tabela, Int Linha, Int Coluna)` | Str | セルのテキスト |
| `Fcc_CSVSETCELL(Csv Tabela, Int Linha, Int Coluna, Str Texto)` | Void | セルを変更する |
| `Fcc_CSVHEADER(Csv Tabela, Int Coluna)` | Str | 列の名前 |
| `Fcc_CSVSETHEADER(Csv Tabela, Int Coluna, Str Nome)` | Void | 列の名前を変更する |
| `Fcc_CSVCOLUMN(Csv Tabela, Str Nome)` | Int | その名前の列の位置、または -1 |
| `Fcc_CSVINT(Csv Tabela, Int Linha, Int Coluna)` | Int | セルを Int として得る |
| `Fcc_CSVDOUBLE(Csv Tabela, Int Linha, Int Coluna)` | Double | セルを Double として得る |
| `Fcc_CSVVECTOR(Csv Tabela, Int Coluna)` | Vector | 数値列を Vector として得る(AKSTAT 用) |
<!-- fim -->
