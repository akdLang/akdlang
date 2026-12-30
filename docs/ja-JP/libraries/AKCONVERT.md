# AKCONVERT

[🇺🇸 English](../../en/libraries/AKCONVERT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCONVERT.md) · [🇪🇸 Español](../../es-ES/libraries/AKCONVERT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKCONVERT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKCONVERT.md) · [🇯🇵 日本語](AKCONVERT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKCONVERT.md)

テキスト、数値、Bool の間の明示的な型変換。

- 失敗する可能性のある各変換には事前チェック用の関数があります。`CANINT`、`CANDOUBLE`、`CANBOOL`、`FITSINT`、`FITSBYTE`、`FITSCHAR`、`ISEXACT` です。
- `PARSEINT` は 2 から 36 の基数、符号、および基数に対応する接頭辞 `0x`、`0b`、`0o` を受け付けます。
- `ROUNDINT` は中間値をゼロから離れる方向に丸めます。
- `DOUBLESTR` で桁数を 0 にすると、読み戻したとき同じ値になる最短のテキストを生成します。
- `DOUBLEBITS` と `BITSDOUBLE` は IEEE 754 の 64 ビットを公開します。

**エラー。** 不正なテキストや表現範囲外の値はプログラムを停止させます。

[実行可能なサンプル](../../../examples/libraries/akconvert.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_CANINT(Str Texto, Int Base)` | Bool | テキストがその基数で有効な Int かどうか |
| `Fcc_PARSEINT(Str Texto, Int Base)` | Int | 2~36 進のテキストを Int に変換。接頭辞 0x、0b、0o は任意 |
| `Fcc_CANDOUBLE(Str Texto)` | Bool | Double(テキスト) が可能かどうか |
| `Fcc_TOBASE(Int Valor, Int Base)` | Str | 符号付き Int を 2~36 進で表す |
| `Fcc_TOHEX(Int Valor, Int Digitos)` | Str | 64ビットの16進表記。Digitos 桁まで0で埋める |
| `Fcc_TOBIN(Int Valor, Int Digitos)` | Str | 64ビットの2進表記。Digitos 桁まで0で埋める |
| `Fcc_TOOCT(Int Valor, Int Digitos)` | Str | 64ビットの8進表記。Digitos 桁まで0で埋める |
| `Fcc_CANBOOL(Str Texto)` | Bool | テキストが TRUE、FALSE、true、false、1、0 のいずれかどうか |
| `Fcc_PARSEBOOL(Str Texto)` | Bool | テキストを Bool に変換 |
| `Fcc_BOOLSTR(Bool Valor)` | Str | TRUE または FALSE |
| `Fcc_FITSINT(Double Valor)` | Bool | Double が整数で Int に収まるかどうか |
| `Fcc_FITSBYTE(Int Valor)` | Bool | Int が Byte に収まるかどうか |
| `Fcc_FITSCHAR(Int Valor)` | Bool | Int が Unicode 文字かどうか |
| `Fcc_ISEXACT(Int Valor)` | Bool | Int が損失なく Double に収まるかどうか |
| `Fcc_ROUNDINT(Double Valor)` | Int | 最も近い Int。半分は0から遠い方へ |
| `Fcc_CLAMP(Int Valor, Int Minimo, Int Maximo)` | Int | 値を範囲内に収める |
| `Fcc_DOUBLESTR(Double Valor, Int Digitos)` | Str | 有効桁数 Digitos のテキスト。0 なら値を復元できる最短表記 |
| `Fcc_DOUBLEBITS(Double Valor)` | Int | Double の IEEE 754 64ビット |
| `Fcc_BITSDOUBLE(Int Bits)` | Double | 指定した64ビットをもつ Double |
<!-- fim -->
