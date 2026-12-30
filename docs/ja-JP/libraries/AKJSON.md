# AKJSON

[🇺🇸 English](../../en/libraries/AKJSON.md) · [🇧🇷 Português (Brasil)](../../libraries/AKJSON.md) · [🇪🇸 Español](../../es-ES/libraries/AKJSON.md) · [🇫🇷 Français](../../fr-FR/libraries/AKJSON.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKJSON.md) · [🇯🇵 日本語](AKJSON.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKJSON.md)

RFC 8259 に準拠した JSON。

- `JSONPARSE` と `JSONREAD` はエラー時に `NULL` を返します。`JSONERR` が行と理由を返します。
- `Json` は内部のすべての要素を所有します。部分の読み取りや値の挿入はコピーを作成するため、コピーの変更で文書が変わることはありません。
- Int で表現できる整数は正確なままです。それより大きな整数は Double になります。
- プロパティの順序は保持されます。重複した名前には最後の値が設定されます。
- `JSONFIND` は `/itens/0/nome` のような RFC 6901 のパスを使用します。

**制限。** 深さは最大 256 レベル、すべてのライブラリオブジェクトの合計は最大 256 MiB です。

**エラー。** 値の型と異なる関数で値を読み込もうとした場合。事前に `JSONTYPE` で型を確認できます。

[実行可能なサンプル](../../../examples/libraries/akjson.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_JSONPARSE(Str Texto)` | Json | テキストの文書。無効なら NULL |
| `Fcc_JSONVALID(Str Texto)` | Bool | テキストが有効な JSON かどうか |
| `Fcc_JSONERR()` | Str | 直前の失敗の行、列、理由 |
| `Fcc_JSONSTR(Json Documento)` | Str | 詰めた JSON テキスト |
| `Fcc_JSONPRETTY(Json Documento, Int Recuo)` | Str | 字下げした JSON テキスト |
| `Fcc_JSONOBJECT()` | Json | 空のオブジェクト |
| `Fcc_JSONARRAY()` | Json | 空の配列 |
| `Fcc_JSONNULL()` | Json | null 値 |
| `Fcc_JSONFROMSTR(Str Texto)` | Json | テキスト値 |
| `Fcc_JSONFROMINT(Int Valor)` | Json | 整数値 |
| `Fcc_JSONFROMDOUBLE(Double Valor)` | Json | 有限の実数値 |
| `Fcc_JSONFROMBOOL(Bool Valor)` | Json | 真偽値 |
| `Fcc_JSONTYPE(Json Valor)` | Str | null、bool、int、double、string、array、object のいずれか |
| `Fcc_JSONISNULL(Json Valor)` | Bool | null または存在しないかどうか |
| `Fcc_JSONTEXT(Json Valor)` | Str | テキストの内容 |
| `Fcc_JSONINT(Json Valor)` | Int | 整数の内容 |
| `Fcc_JSONDOUBLE(Json Valor)` | Double | 数値の内容 |
| `Fcc_JSONBOOL(Json Valor)` | Bool | 真偽値の内容 |
| `Fcc_JSONLEN(Json Valor)` | Int | 項目またはプロパティの数 |
| `Fcc_JSONHAS(Json Objeto, Str Nome)` | Bool | プロパティが存在するかどうか |
| `Fcc_JSONGET(Json Objeto, Str Nome)` | Json | プロパティの複製。なければ NULL |
| `Fcc_JSONAT(Json Array, Int Indice)` | Json | 項目の複製 |
| `Fcc_JSONKEY(Json Objeto, Int Indice)` | Str | 指定位置のプロパティ名 |
| `Fcc_JSONFIND(Json Documento, Str Caminho)` | Json | パス /名前/0(RFC 6901)が示す部分の複製、または NULL |
| `Fcc_JSONSET(Json Objeto, Str Nome, Json Valor)` | Void | プロパティを作成または変更する |
| `Fcc_JSONDELETE(Json Objeto, Str Nome)` | Bool | プロパティを削除する |
| `Fcc_JSONPUSH(Json Array, Json Valor)` | Void | 末尾に項目を追加する |
| `Fcc_JSONPUT(Json Array, Int Indice, Json Valor)` | Void | 項目を置き換える |
| `Fcc_JSONREMOVE(Json Array, Int Indice)` | Void | 項目を削除する |
| `Fcc_JSONEQUAL(Json A, Json B)` | Bool | 値を比較する。プロパティの順序は問わない |
| `Fcc_JSONREAD(Str Caminho)` | Json | 文書を読む。失敗時は NULL |
| `Fcc_JSONWRITE(Json Documento, Str Caminho)` | Bool | 字下げして文書を保存する |
<!-- fim -->
