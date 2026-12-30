# AKFORMAT

[🇺🇸 English](../../en/libraries/AKFORMAT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFORMAT.md) · [🇪🇸 Español](../../es-ES/libraries/AKFORMAT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKFORMAT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKFORMAT.md) · [🇯🇵 日本語](AKFORMAT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKFORMAT.md)

表示用の数値とテキスト。

- 区切り文字は常に指定します。システムの言語設定に依存しません。
- `FMTMONEY` は通貨の最小単位（セント）で Int 値を受け取るため、厳密です。
- `printf` と同様に、ちょうど中間にある値は正確な 2 進値に基づいて判定します。2.675 を小数点以下 2 桁で表示すると 2.67 になります。Double の値が 2.675 より小さいためです。
- `PADLEFT`、`PADRIGHT`、`CENTER` は文字数を数え、テキストを切り詰めません。
- `ZEROFILL` は符号を除いた数字の桁数だけを数えます。

**エラー。** 小数点以下が 100 桁を超える場合、幅が負の場合、埋め込み文字が 1 文字を超える場合。

[実行可能なサンプル](../../../examples/libraries/akformat.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_FMTFIXED(Double Valor, Int Casas)` | Str | 小数桁数を固定した数値 |
| `Fcc_FMTSCI(Double Valor, Int Casas)` | Str | 指数表記 |
| `Fcc_FMTINT(Int Valor, Str Milhar)` | Str | 桁区切り付きの Int |
| `Fcc_FMTNUM(Double Valor, Int Casas, Str Decimal, Str Milhar)` | Str | 指定した区切り文字の数値 |
| `Fcc_FMTPERCENT(Double Fracao, Int Casas)` | Str | 百分率。0.125 を1桁で表すと 12.5% |
| `Fcc_FMTMONEY(Int Centavos, Str Simbolo, Str Decimal, Str Milhar)` | Str | セント単位の正確な金額 |
| `Fcc_PADLEFT(Str Texto, Int Largura, Str Caractere)` | Str | 右寄せ。先頭を埋める |
| `Fcc_PADRIGHT(Str Texto, Int Largura, Str Caractere)` | Str | 左寄せ。末尾を埋める |
| `Fcc_CENTER(Str Texto, Int Largura, Str Caractere)` | Str | テキストを中央に置く |
| `Fcc_ZEROFILL(Int Valor, Int Digitos)` | Str | 先頭を0で埋めた Int |
<!-- fim -->
