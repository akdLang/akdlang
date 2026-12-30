# AKSTR

[🇺🇸 English](../../en/libraries/AKSTR.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSTR.md) · [🇪🇸 Español](../../es-ES/libraries/AKSTR.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSTR.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSTR.md) · [🇯🇵 日本語](AKSTR.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSTR.md)

UTF-8 の Unicode 文字列としてのテキストと、テキストのリスト（`StrList`）。

- 位置は 0 から始まり、バイト数ではなく文字数を数えます。`STRBYTES` はバイト数を返します。
- `STRFIND` と `STRRFIND` は見つからなければ -1 を返します。
- `UPPER`、`LOWER`、`STRICMP` はラテン文字、ギリシャ文字、キリル文字を 1 文字ずつ処理します。`ß` は `SS` にならず、システムの言語設定は影響しません。
- 1 文字は 1 Unicode コードポイントです。複合絵文字や結合アクセント付きの文字は複数文字として数えられます。
- `StrList` は共有されます。別の変数への代入は項目をコピーしません。

**エラー。** 不正な UTF-8、テキストの範囲外の位置、リストの範囲外の添字はプログラムを停止させます。`STRVALID` でテキストを事前に検証できます。

[実行可能なサンプル](../../../examples/libraries/akstr.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_STRLEN(Str Texto)` | Int | Unicode 文字数 |
| `Fcc_STRBYTES(Str Texto)` | Int | UTF-8 のバイト数 |
| `Fcc_STRVALID(Str Texto)` | Bool | テキストが有効な UTF-8 かどうか |
| `Fcc_STRCAT(Str A, Str B)` | Str | 2つのテキストを連結する |
| `Fcc_SUBSTR(Str Texto, Int Inicio, Int Quantidade)` | Str | テキストの一部。末尾で打ち切る |
| `Fcc_STRAT(Str Texto, Int Posicao)` | Char | 指定位置の文字(0 から) |
| `Fcc_STRFIND(Str Texto, Str Procurado, Int Inicio)` | Int | Inicio 以降で最初に現れる位置、または -1 |
| `Fcc_STRRFIND(Str Texto, Str Procurado)` | Int | 最後に現れる位置、または -1 |
| `Fcc_STRCOUNT(Str Texto, Str Procurado)` | Int | 重なりを除いた出現回数 |
| `Fcc_STRREPLACE(Str Texto, Str Antigo, Str Novo)` | Str | すべての出現を置き換える |
| `Fcc_UPPER(Str Texto)` | Str | 大文字にする。アクセント付き文字も対象 |
| `Fcc_LOWER(Str Texto)` | Str | 小文字にする。アクセント付き文字も対象 |
| `Fcc_TRIM(Str Texto)` | Str | 両端の空白を除く |
| `Fcc_LTRIM(Str Texto)` | Str | 先頭の空白を除く |
| `Fcc_RTRIM(Str Texto)` | Str | 末尾の空白を除く |
| `Fcc_SPLIT(Str Texto, Str Separador)` | StrList | テキストを分割する。空の区切りは1文字ごと |
| `Fcc_JOIN(StrList Lista, Str Separador)` | Str | リストの項目をつなぐ |
| `Fcc_LISTNEW()` | StrList | 空のテキストリスト |
| `Fcc_LISTLEN(StrList Lista)` | Int | 項目数 |
| `Fcc_LISTGET(StrList Lista, Int Indice)` | Str | リストの項目(0 から) |
| `Fcc_LISTSET(StrList Lista, Int Indice, Str Texto)` | Void | リストの項目を置き換える |
| `Fcc_LISTADD(StrList Lista, Str Texto)` | Void | 末尾に項目を追加する |
| `Fcc_STRCMP(Str A, Str B)` | Int | Unicode コード順で -1、0、1 |
| `Fcc_STRICMP(Str A, Str B)` | Int | 大文字と小文字を区別しない比較 |
| `Fcc_STARTSWITH(Str Texto, Str Prefixo)` | Bool | テキストが Prefixo で始まるかどうか |
| `Fcc_ENDSWITH(Str Texto, Str Sufixo)` | Bool | テキストが Sufixo で終わるかどうか |
| `Fcc_STRREPEAT(Str Texto, Int Vezes)` | Str | テキストを繰り返す |
| `Fcc_STRREVERSE(Str Texto)` | Str | 文字の順序を逆にする |
<!-- fim -->
