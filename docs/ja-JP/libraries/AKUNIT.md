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

## 計算例

### Fcc_UNITCONVERT

$$
\begin{gathered}v_{\mathrm{SI}}=a_xv_x+b_x,\quad v_y=(v_{\mathrm{SI}}-b_y)/a_y\\72\,\mathrm{km/h}=72(1000/3600)\,\mathrm{m/s}=20\,\mathrm{m/s}\\25\,^\circ\mathrm C=25(9/5)+32=77\,^\circ\mathrm F\end{gathered}
$$

SI の次元が一致する単位間で有限値を変換します。a は換算係数、b はオフセット（線形単位ではゼロ）です。例は速度と絶対温度の換算です。未知の単位、次元の不一致、表現範囲外の結果はエラーになります。絶対零度の検査は異なる記号間のオフセットを伴う換算に適用され、一般的な温度検証ではありません。

期待される出力:

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_UNITCONVERT(72, "km/h", "m/s"), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_UNITCONVERT(25, "degC", "degF"), 6) \L;
    ret 0;
::EFcc
```
```output
20.000000
77.000000
```

### Fcc_UNITCOMPATIBLE

$$
\begin{gathered}[U]=(d_m,d_{kg},d_s,d_A,d_K,d_{mol},d_{cd})\\{}[N\,m]=[J]=(2,1,-2,0,0,0,0),\quad[W]=(2,1,-3,0,0,0,0)\\{}[N\,m]=[J],\quad[N\,m]\ne[W]\end{gathered}
$$

m、kg、s、A、K、mol、cd の順に SI の七つの指数を比較します。次元が同じでも物理的意味が同じとは限りません（例：トルクとエネルギー）。次元が一致すれば 1、それ以外は 0 を返し、未知の単位ではエラーになります。

期待される出力:

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_UNITCOMPATIBLE("N*m", "J") >> " " >> Fcc_UNITCOMPATIBLE("N*m", "W") \L;
    ret 0;
::EFcc
```
```output
1 0
```

### Fcc_UNITVALID

$$
\begin{gathered}[kg\,m/s^2]=(1,1,-2,0,0,0,0)\\\operatorname{valid}(\mathrm{kg*m/s^2})=1,\quad\operatorname{valid}(\mathrm{unknown})=0\end{gathered}
$$

プログラムを終了せずに単位の認識と構文を検査します。記号は大文字と小文字を区別し、整数指数はゼロ以外の −20 から 20 までです。オフセット単位 degC、degF は単独での使用を想定しています。

期待される出力:

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_UNITVALID("kg*m/s^2") >> " " >> Fcc_UNITVALID("unknown") \L;
    ret 0;
::EFcc
```
```output
1 0
```

### Fcc_UNITFACTOR

$$
\begin{gathered}a_{\mathrm{km/h}}=10^3/3600=5/18\\1\,\mathrm{km/h}=(5/18)\,\mathrm{m/s}\approx0.277778\,\mathrm{m/s}\end{gathered}
$$

対応する SI 単位への換算係数を Double で返します。温度のオフセットは含みません。km/h の結果は表示時に小数点以下 6 桁に丸めています。無効な単位ではエラーになります。

期待される出力:

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_UNITFACTOR("km/h"), 6) \L;
    ret 0;
::EFcc
```
```output
0.277778
```

### Fcc_UNITDIMENSION

$$
\begin{gathered}F=ma,\quad[N]=[kg][m][s]^{-2}\\d_N=(1,1,-2,0,0,0,0)\end{gathered}
$$

指数がゼロでない SI 基本単位の標準的な積を返します。無次元量は `1` を返します。例は力の次元です。無効な単位ではエラーになります。

期待される出力:

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_UNITDIMENSION("N") \L;
    ret 0;
::EFcc
```
```output
m*kg*s^-2
```

### Fcc_UNITERR

$$
\operatorname{valid}(\mathrm{unknown})=0\ \Longrightarrow\ \operatorname{len}(\mathrm{error})>0
$$

UNITVALID が単位を拒否した場合、UNITERR は理由を文字列で返します。例はメッセージの言語に依存せず、文字列が空でないことを確認します。失敗直後に取得してください。後続の解析が成功しても、保存されたエラーが消去されるとは限りません。

期待される出力:

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_UNITVALID("unknown") \L;
    Psh >> (Fcc_UNITERR() != "") \L;
    ret 0;
::EFcc
```
```output
0
1
```
