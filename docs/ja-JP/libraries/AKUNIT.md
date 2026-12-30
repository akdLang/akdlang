# AKUNIT

[🇺🇸 English](../../en/libraries/AKUNIT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKUNIT.md) · [🇪🇸 Español](../../es-ES/libraries/AKUNIT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKUNIT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKUNIT.md) · [🇯🇵 日本語](AKUNIT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKUNIT.md)

次元を検証しながら単位を変換します。

- 単位は整数乗された単位記号の積として表します。例：`kg*m/s^2`、`km/h`、`m^-1`。
- `m/s/s` は `m/s^2` と同じです。それぞれのスラッシュは直後の記号だけを分母にします。
- SI 接頭辞 `y` から `Y` は SI 単位に適用できます。完全に一致する単位記号は、接頭辞として解釈する場合よりも優先されます。`min` は分、`cd` はカンデラです。
- `degC` と `degF` は独自のゼロ点を持ち、単独でのみ使用できます。温度差には `K` または `degR` を使用してください。
- ラジアンと回転は無次元量なので、`rad/s` と `Hz` は互換です。物理的な意味を確認してください。
- `kn` はノットです。変換係数は SI、CODATA 2022、IAU の厳密値です。

**エラー。** 未知の単位、異なる次元、絶対零度未満の温度。`UNITVALID` と `UNITCOMPATIBLE` で事前チェックができます。

[実行可能なサンプル](../../../examples/libraries/akunit.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_UNITCONVERT(Double Valor, Str De, Str Para)` | Double | 同じ量の単位どうしを変換する |
| `Fcc_UNITCOMPATIBLE(Str A, Str B)` | Bool | 単位が同じ量を表すかどうか |
| `Fcc_UNITVALID(Str Unidade)` | Bool | 単位が認識されるかどうか |
| `Fcc_UNITFACTOR(Str Unidade)` | Double | 単位の SI での値 |
| `Fcc_UNITDIMENSION(Str Unidade)` | Str | m*kg*s^-2 のような SI 基本単位 |
| `Fcc_UNITERR()` | Str | 直前の無効な単位の理由 |
<!-- fim -->
