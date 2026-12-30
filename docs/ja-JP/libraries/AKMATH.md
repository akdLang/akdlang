# AKMATH

[🇺🇸 English](../../en/libraries/AKMATH.md) · [🇧🇷 Português (Brasil)](../../libraries/AKMATH.md) · [🇪🇸 Español](../../es-ES/libraries/AKMATH.md) · [🇫🇷 Français](../../fr-FR/libraries/AKMATH.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKMATH.md) · [🇯🇵 日本語](AKMATH.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKMATH.md)

Int と Double に対する初等数学関数。角度はラジアンであり、`PI` は言語の定数です。

[実行可能なサンプル](../../../examples/calculo.akdl) · [ライブラリ一覧](README.md)

## 丸めと切り捨て

| 目的 | 使用するもの |
|---|---|
| 計算を続けるために小数点以下 N 桁の数値を得る | `Fcc_ROUND(Valor, N)` |
| 表示のために小数点以下 N 桁のテキストを得る | AKFORMAT の `Fcc_FMTFIXED(Valor, N)` |
| 最も近い整数 | AKCONVERT の `Fcc_ROUNDINT(Valor)` |
| 小数部分を切り捨てる | `Int(Valor)` |
| Double のまま小数部分を切り捨てる（Int の表現範囲外を含む） | `Fcc_TRUNC(Valor)` |
| 小数部分だけを取り出す | `Fcc_FRAC(Valor)` |
| 金額を厳密に扱う | 通貨の最小単位の Int と `Fcc_FMTMONEY`、または BigRat |

`Fcc_ROUND` は `Fcc_FMTFIXED` と同様に正確な 2 進数の値で判定します。そのため 2.675 は 2.67 になります。2.675 に最も近い Double がこの値をわずかに下回っているためです。

最初の 14 関数の後に追加された `ROUND` 以降の関数は名前を予約しません。すでに `Fcc_ROUND` を持つプログラムは従来どおり独自の関数を使用します。

## 定義域と特殊値

Double を返す関数は値を理由にプログラムを終了させません。定義域外では NaN、表現できないほど大きな値では無限大になります。`Fcc_SIGN` は NaN を表現できない Int を返すので、NaN を受け取るとエラーで停止します。AKSOLVER や AKFLUX の手法内では、その手法のアンダーフローと有限値の規則も適用されます。

| 関数 | NaN になる条件 | 境界での動作 |
|---|---|---|
| `Fcc_CBRT` | NaN を受け取った場合のみ | 負数を受け付ける。-8 で -2 |
| `Fcc_NROOT` | 根の次数が 1 未満、または負数で根の次数が偶数 | 奇数次の根なら負数を受け付ける。-32 の 5 乗根は -2 |
| `Fcc_LOG2` | 負数 | `Fcc_LN` と同じく 0 で負の無限大 |
| `Fcc_LOGBASE` | 負数、または底が 0 以下、1、無限大 | 0 の場合、底が 1 より大きいと負の無限大、小さいと正の無限大 |
| `Fcc_LOG1P` | -1 未満 | -1 で負の無限大 |
| `Fcc_FRAC` | 無限大 | 符号を保持。-2.75 で -0.75 |
| `Fcc_HYPOT` | 一辺が NaN で他方が無限大ではない | 一辺が無限大なら無限大 |
| `Fcc_SINH`、`Fcc_COSH`、`Fcc_EXPM1` | NaN を受け取った場合のみ | 結果が Double で表現できなければ無限大 |
| `Fcc_ACOSH` | 1 未満 | 1 で 0 |
| `Fcc_ATANH` | -1 から 1 の範囲外 | -1 と 1 でそれぞれ負の無限大と正の無限大 |
| `Fcc_HARMONIC` | N が負 | 0 で 0 |

**精度：** ゼロ付近では `Fcc_LN(1+X)` より `Fcc_LOG1P(X)`、`Fcc_EXP(X)-1` より `Fcc_EXPM1(X)`、`Fcc_EXP` を使った公式より双曲線関数を優先してください。公式では桁落ちが起こります。テストは 60 桁で計算した値に対し、相対許容誤差 1e-15 で検証しています。

## 整数

整数論の関数は Int で動作し、厳密に計算します。Int には定義域外を示す値がないため、不正な引数や表現範囲外の結果はエラーでプログラムを終了します。Bool を返す関数は FALSE を返します。

`Fcc_PRIMES`、`Fcc_DIVISORS`、`Fcc_PRIMEFACTORS` はプログラムの Int 配列に結果を格納し、個数を返します。他の位置の値は変更されません。結果を格納する領域が不足している場合は必要な個数を示すエラーで停止します。部分的なリストが返ることはありません。

```akdl
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_F[62];
    Int $VR_N = Fcc_PRIMEFACTORS(360, $VR_F);
    FOR Int $VR_I = 0; $VR_I < $VR_N; $VR_I++ ::
        Psh >> $VR_F[$VR_I] >> " ";
    ::EFOR
    ret 0;
::EFcc
```

| 関数 | 常に十分なサイズ |
|---|---|
| `Fcc_PRIMEFACTORS` | 62 |
| `Fcc_DIVISORS` | 任意の Int に対して 103680、10 億以下の数に対して 1344 |
| `Fcc_PRIMES` | 区間にある整数の個数。1 から 1,000,000 までに素数は 78,498 個 |

| 関数 | 制限 |
|---|---|
| `Fcc_ISPRIME` | 全 Int 範囲で結果を証明する底を使用した Miller-Rabin 法。確率的ではない |
| `Fcc_PRIMES` | 1 回の呼び出しにつき最大 10,000,000 個の数。Inicio は Fim 以下。より広い区間は分割する |
| `Fcc_PRIMEFACTORS`、`Fcc_DIVISORS`、`Fcc_TOTIENT` | 正の数 |
| `Fcc_GCD`、`Fcc_LCM` | 結果は負にならない。`Fcc_GCD(0, 0)` は 0 |
| `Fcc_MODPOW` | 指数は 0 以上で、法が正。負の底も受け付ける |
| `Fcc_MODINV` | 法は 1 より大きく、引数どうしが互いに素 |

**セキュリティ：** `Fcc_MODPOW` と `Fcc_MODINV` は暗号用途には適しません。実行時間が値に依存して鍵が漏えいする可能性があり、63 ビットではサイズも不足しています。[AKCRYPTO](AKCRYPTO.md) を使用してください。

## 数列

数列は添字 0 から始まります。Int を返す数列は厳密です。添字が負である場合や項が Int で表現できない場合、エラーでプログラムを終了します。

| 関数 | 最初の項 | 最大添字 |
|---|---|---:|
| `Fcc_FIBONACCI` | 0, 1, 1, 2, 3, 5 | 92 |
| `Fcc_LUCAS` | 2, 1, 3, 4, 7, 11 | 90 |
| `Fcc_TRIBONACCI` | 0, 0, 1, 1, 2, 4 | 74 |
| `Fcc_PELL` | 0, 1, 2, 5, 12, 29 | 50 |
| `Fcc_CATALAN` | 1, 1, 2, 5, 14, 42 | 35 |
| `Fcc_BELL` | 1, 1, 2, 5, 15, 52 | 25 |
| `Fcc_TRIANGULAR` | 0, 1, 3, 6, 10, 15 | 4294967295 |

`Fcc_FIBONACCI_RANGE` は**値**で項を選択し、`Fcc_FIBONACCI_TERMS` は**添字**で選択します。いずれも両端を含み、`Fcc_PRIMES` のようにプログラムの Int 配列を埋めて個数を返します。93 要素の配列があれば常に十分です。不足している場合は必要な個数を示すエラーで停止します。最初の境界は 2 番目の境界以下でなければならず、逆転した区間もエラーになります。

```akdl
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_F[93];
    Int $VR_N = Fcc_FIBONACCI_RANGE(0, 1000, $VR_F);
    FOR Int $VR_I = 0; $VR_I < $VR_N; $VR_I++ ::
        Psh >> $VR_F[$VR_I] >> " ";
    ::EFOR
    ret 0;
::EFcc
```

値 1 は添字 1 と 2 に 2 回現れ、`Fcc_FIBONACCI_RANGE` は両方を保持します。値の区間は負数から始めることも、項を一切含まないこともあり、その場合の個数は 0 です。`Fcc_ISFIBONACCI` は負数に対して FALSE を返します。

`Fcc_HARMONIC` は Double を返し、0 以上の任意の N を定数時間で扱います。64 までは項を加算し、それより大きい場合は Euler–Maclaurin 公式による級数を使用します。

## 特殊関数

Double を返す関数の規則に従います。定義域外は NaN、関数が無限大に発散する場合や表現範囲外の結果は無限大です。引数が NaN の場合は NaN を返します。

| 関数 | NaN になる条件 | 境界での動作 |
|---|---|---|
| `Fcc_GAMMA` | 0、負の整数、負の無限大 | 171.63 以上で無限大になる。`Fcc_LGAMMA` を使う |
| `Fcc_LGAMMA` | NaN を受け取った場合のみ | 0、負の整数、無限大で無限大。Gamma 関数の符号は失われる |
| `Fcc_BETA` | いずれかの引数が負数、またはゼロと無限大の組合せ | ゼロで無限大、無限大で 0 |
| `Fcc_ERF`、`Fcc_ERFC` | NaN を受け取った場合のみ | `Fcc_ERFC` は 27.3 以上で 0 |
| `Fcc_BESSELJ` | 次数が負または 1000000 より大きい | 負の X を許可。無限大で 0 |
| `Fcc_BESSELY` | 同じ次数の制限、または X が負 | 0 で負の無限大、無限大で 0 |
| `Fcc_ZETA` | X が 1 未満 | 1 で無限大、無限大で 1 |
| `Fcc_LAMBERTW` | X が -1/e 未満 | -1/e で -1 |

-1/e に最も近い Double は正確な値よりもわずかに小さい値です。`Fcc_LAMBERTW` はこの Double を -1/e として受け付けるため、`Fcc_LAMBERTW(-1.0/Fcc_EXP(1.0))` は -1 を返します。

**精度：** 大きな X に対しては `1-Fcc_ERF(X)` より `Fcc_ERFC(X)` を使用してください。`Fcc_BETA(X, Y)` は Double の表現範囲を超える `Fcc_GAMMA` を使う公式や、桁落ちを起こす `Fcc_LGAMMA` を使う公式よりも適しています。計算には拡張精度が使われ、誤差は最下位桁の 1 単位程度です。例外は `Fcc_BESSELJ` と `Fcc_BESSELY` の零点のすぐ近くです。そこでは相対誤差が大きくなりますが、結果の絶対値が 1 以下の場合は絶対誤差が 1e-16 未満に収まります。

**時間：** `Fcc_BESSELJ` と `Fcc_BESSELY` では次数とともに計算時間が増加します。次数が 1000000 のとき、原文の測定では 1 回の呼び出しに数ミリ秒かかっています。

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_SQRT(Number)` | Double | 平方根 |
| `Fcc_SIN(Number)` | Double | ラジアンで指定した角度の正弦 |
| `Fcc_COS(Number)` | Double | ラジアンで指定した角度の余弦 |
| `Fcc_TAN(Number)` | Double | ラジアンで指定した角度の正接 |
| `Fcc_LN(Number)` | Double | 自然対数 |
| `Fcc_LOG(Number)` | Double | 常用対数(底10) |
| `Fcc_LOG10(Number)` | Double | 常用対数(底10) |
| `Fcc_EXP(Number)` | Double | 自然指数関数 |
| `Fcc_ABS(Number)` | Int/Double | 絶対値(Int はそのまま、他は Double を返す) |
| `Fcc_POW(Number, Number)` | Double | Double のべき乗 |
| `Fcc_FLOOR(Number)` | Double | 負の無限大方向へ丸める（Double） |
| `Fcc_CEIL(Number)` | Double | 正の無限大方向へ丸める（Double） |
| `Fcc_ISFINITE(Number)` | Int | 値が有限かどうか |
| `Fcc_ISNAN(Number)` | Int | 値が NaN かどうか |
| `Fcc_ROUND(Double Valor, Int Casas)` | Double | 指定した小数桁数に最も近い Double。Fcc_FMTFIXED と同じ規則 |
| `Fcc_ASIN(Double Valor)` | Double | 逆正弦(ラジアン、-PI/2~PI/2) |
| `Fcc_ACOS(Double Valor)` | Double | 逆余弦(ラジアン、0~PI) |
| `Fcc_ATAN(Double Valor)` | Double | 逆正接(ラジアン、-PI/2~PI/2) |
| `Fcc_ATAN2(Double Y, Double X)` | Double | 点 (X, Y) の角度(ラジアン、-PI~PI) |
| `Fcc_CBRT(Double Valor)` | Double | 実数の立方根(負の数も可) |
| `Fcc_NROOT(Double Valor, Int Ordem)` | Double | 1 次以上の実数の累乗根。負の数は奇数次のみ |
| `Fcc_LOG2(Double Valor)` | Double | 2 を底とする対数 |
| `Fcc_LOGBASE(Double Valor, Double Base)` | Double | 1 以外の正の底の対数 |
| `Fcc_LOG1P(Double Valor)` | Double | 1 + Valor の自然対数。ゼロ付近でも正確 |
| `Fcc_EXPM1(Double Valor)` | Double | 自然指数関数から 1 を引いた値。ゼロ付近でも正確 |
| `Fcc_SIGN(Double Valor)` | Int | 値の符号: -1、0、1。NaN はプログラムを終了する |
| `Fcc_TRUNC(Double Valor)` | Double | 小数部分をゼロ方向に切り捨てる (Double) |
| `Fcc_FRAC(Double Valor)` | Double | 小数部分。符号は値と同じ |
| `Fcc_HYPOT(Double A, Double B)` | Double | 斜辺の長さ。途中でオーバーフローやアンダーフローを起こさない |
| `Fcc_ISINF(Double Valor)` | Bool | 値が正または負の無限大かどうか |
| `Fcc_SINH(Double Valor)` | Double | 双曲線正弦 |
| `Fcc_COSH(Double Valor)` | Double | 双曲線余弦 |
| `Fcc_TANH(Double Valor)` | Double | 双曲線正接 |
| `Fcc_ASINH(Double Valor)` | Double | 逆双曲線正弦 |
| `Fcc_ACOSH(Double Valor)` | Double | 逆双曲線余弦(1 以上の値) |
| `Fcc_ATANH(Double Valor)` | Double | 逆双曲線正接(-1 から 1) |
| `Fcc_ISPRIME(Int N)` | Bool | N が素数かどうか(すべての Int で証明済み) |
| `Fcc_PRIMES(Int Inicio, Int Fim, Int[] Primos)` | Int | Inicio から Fim までの素数を順に配列へ入れ、個数を返す |
| `Fcc_NEXTPRIME(Int N)` | Int | N より大きい最小の素数 |
| `Fcc_GCD(Int A, Int B)` | Int | 最大公約数 |
| `Fcc_LCM(Int A, Int B)` | Int | 最小公倍数。ゼロを含む場合はゼロ |
| `Fcc_DIVISORS(Int N, Int[] Divisores)` | Int | 正の約数を順に配列へ入れ、個数を返す |
| `Fcc_PRIMEFACTORS(Int N, Int[] Fatores)` | Int | 素因数を重複も含めて順に配列へ入れ、個数を返す |
| `Fcc_TOTIENT(Int N)` | Int | 1 から N までで N と互いに素な整数の個数(オイラー) |
| `Fcc_ISEVEN(Int N)` | Bool | N が偶数かどうか |
| `Fcc_ISODD(Int N)` | Bool | N が奇数かどうか |
| `Fcc_ISPERFECT(Int N)` | Bool | N が真の約数の和に等しいかどうか |
| `Fcc_ISPERFECTSQUARE(Int N)` | Bool | N が整数の平方かどうか |
| `Fcc_MODPOW(Int Base, Int Expoente, Int Modulo)` | Int | Base の Expoente 乗の剰余。オーバーフローしない。結果は 0 から Modulo-1 |
| `Fcc_MODINV(Int N, Int Modulo)` | Int | 法における N の逆元(1 から Modulo-1)。互いに素であることが必要 |
| `Fcc_ISQRT(Int N)` | Int | 整数の平方根(切り捨て) |
| `Fcc_FIBONACCI(Int N)` | Int | フィボナッチ数列の第 N 項(N は 0 から 92) |
| `Fcc_FIBONACCI_RANGE(Int Inicio, Int Fim, Int[] Termos)` | Int | 値が Inicio から Fim までのフィボナッチ数列の項を配列へ入れ、個数を返す |
| `Fcc_FIBONACCI_TERMS(Int Primeiro, Int Ultimo, Int[] Termos)` | Int | 添字 Primeiro から Ultimo までのフィボナッチ数列の項を配列へ入れ、個数を返す |
| `Fcc_ISFIBONACCI(Int N)` | Bool | N がフィボナッチ数列に含まれるかどうか |
| `Fcc_LUCAS(Int N)` | Int | リュカ数列(2, 1, 3, 4...)の第 N 項(N は 0 から 90) |
| `Fcc_TRIBONACCI(Int N)` | Int | トリボナッチ数列(0, 0, 1, 1, 2...)の第 N 項(N は 0 から 74) |
| `Fcc_CATALAN(Int N)` | Int | N 番目のカタラン数(N は 0 から 35) |
| `Fcc_BELL(Int N)` | Int | N 個の要素をもつ集合の分割の総数(N は 0 から 25) |
| `Fcc_PELL(Int N)` | Int | ペル数列(0, 1, 2, 5...)の第 N 項(N は 0 から 50) |
| `Fcc_TRIANGULAR(Int N)` | Int | 1 から N までの整数の和(N は 0 から 4294967295) |
| `Fcc_HARMONIC(Int N)` | Double | K が 1 から N までの 1/K の和。0 は 0、負数は NaN |
| `Fcc_GAMMA(Double X)` | Double | ガンマ関数。正の整数 X に対して (X-1)! |
| `Fcc_LGAMMA(Double X)` | Double | ガンマ関数の絶対値の自然対数 |
| `Fcc_BETA(Double X, Double Y)` | Double | 正の数のベータ関数 |
| `Fcc_ERF(Double X)` | Double | 誤差関数 |
| `Fcc_ERFC(Double X)` | Double | 相補誤差関数 1 - erf(X)。大きな X でも正確 |
| `Fcc_BESSELJ(Int Ordem, Double X)` | Double | 第 1 種ベッセル関数(次数は 0 から 1000000) |
| `Fcc_BESSELY(Int Ordem, Double X)` | Double | 第 2 種ベッセル関数(次数は 0 から 1000000、X は正) |
| `Fcc_ZETA(Double X)` | Double | リーマンのゼータ関数(1 以上の X) |
| `Fcc_LAMBERTW(Double X)` | Double | ランベルトの W 関数の主枝。W*exp(W) = X となる W(X は -1/e 以上) |
<!-- fim -->

## 計算例

以下の例は、別名を含む AKMATH のすべての関数を対象とします。各プログラムは単独で実行できます。定義域には通常の数学的な定義域、または例で使用する部分集合を示します。実装上の制限や特殊値の扱いについては、上記の仕様を参照してください。三角関数の引数と逆三角関数の戻り値の単位はラジアンです。その他の例は無次元であり、HYPOT の結果は両入力と同じ単位になります。Double 型の結果は小数点以下6桁で表示します。これは表示形式であり、数値精度を保証するものではありません。期待される出力は、示した数式から独立に求めた値であり、ドキュメントのテストで検証されます。

### Fcc_SQRT

$$
\begin{gathered}
\sqrt{x}=y,\quad y\ge0,\ y^2=x \\
 \sqrt{16}=4 
\end{gathered}
$$

- **計算:** √16 = 4.
- **定義域:** x ≥ 0.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SQRT(16), 6) \L;
    ret 0;
::EFcc
```
```output
4.000000
```

### Fcc_SIN

$$
\begin{gathered}
\sin\theta=\frac yr,\quad x^2+y^2=r^2 \\
 \sin(\pi/6)=\frac12 
\end{gathered}
$$

- **計算:** sin(π/6) = 1/2.
- **定義域:** x ∈ ℝ.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SIN(PI/6.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.500000
```

### Fcc_COS

$$
\begin{gathered}
\cos\theta=\frac xr,\quad x^2+y^2=r^2 \\
 \cos(\pi/3)=\frac12 
\end{gathered}
$$

- **計算:** cos(π/3) = 1/2.
- **定義域:** x ∈ ℝ.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_COS(PI/3.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.500000
```

### Fcc_TAN

$$
\begin{gathered}
\tan x=\frac{\sin x}{\cos x} \\
 \tan(\pi/4)=1 
\end{gathered}
$$

- **計算:** tan(π/4) = 1.
- **定義域:** x ∉ {π/2 + kπ}.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TAN(PI/4.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.000000
```

### Fcc_LN

$$
\begin{gathered}
\ln x=y\Longleftrightarrow e^y=x \\
 \ln 10\approx2.302585 
\end{gathered}
$$

- **計算:** ln(10).
- **定義域:** x > 0.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LN(10), 6) \L;
    ret 0;
::EFcc
```
```output
2.302585
```

### Fcc_LOG

$$
\begin{gathered}
\log_{10}x=y\Longleftrightarrow 10^y=x \\
 \log_{10}1000=3 
\end{gathered}
$$

- **計算:** log₁₀(1000) = 3.
- **定義域:** x > 0.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOG(1000), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
```

### Fcc_LOG10

$$
\begin{gathered}
\log_{10}x=y\Longleftrightarrow 10^y=x \\
 \log_{10}1000=3 
\end{gathered}
$$

- **計算:** log₁₀(1000) = 3.
- **定義域:** x > 0.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOG10(1000), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
```

### Fcc_EXP

$$
\begin{gathered}
\exp(x)=e^x \\
 \exp(1)=e 
\end{gathered}
$$

- **計算:** e¹ = e.
- **定義域:** x ∈ ℝ.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_EXP(1), 6) \L;
    ret 0;
::EFcc
```
```output
2.718282
```

### Fcc_ABS

$$
\begin{gathered}
|x|=\begin{cases}x&x\ge0\\-x&x<0\end{cases} \\
 |-7|=7 
\end{gathered}
$$

- **計算:** abs(−7) = 7.
- **定義域:** x ∈ ℝ.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_ABS(-7) \L;
    ret 0;
::EFcc
```
```output
7
```

### Fcc_POW

$$
\begin{gathered}
f(x,y)=x^y \\
 2^{10}=1024 
\end{gathered}
$$

- **計算:** 2¹⁰ = 1024.
- **定義域:** x > 0; y ∈ ℝ.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_POW(2, 10), 6) \L;
    ret 0;
::EFcc
```
```output
1024.000000
```

### Fcc_FLOOR

$$
\begin{gathered}
\lfloor x\rfloor=\max\{k\in\mathbb Z:k\le x\} \\
 \lfloor-2.25\rfloor=-3 
\end{gathered}
$$

- **計算:** ⌊−2.25⌋ = −3.
- **定義域:** x ∈ ℝ.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_FLOOR(-2.25), 6) \L;
    ret 0;
::EFcc
```
```output
-3.000000
```

### Fcc_CEIL

$$
\begin{gathered}
\lceil x\rceil=\min\{k\in\mathbb Z:k\ge x\} \\
 \lceil-2.25\rceil=-2 
\end{gathered}
$$

- **計算:** ⌈−2.25⌉ = −2.
- **定義域:** x ∈ ℝ.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CEIL(-2.25), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_ISFINITE

$$
\begin{gathered}
\operatorname{isfinite}(x)=\mathbf1_{\mathbb R}(x) \\
\operatorname{isfinite}(1)=1 
\end{gathered}
$$

- **計算:** 1 ∈ ℝ.
- **定義域:** x ∈ Double.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_ISFINITE(1.0) \L;
    ret 0;
::EFcc
```
```output
1
```

### Fcc_ISNAN

$$
\begin{gathered}
\operatorname{isnan}(x)=\mathbf1_{\{\mathrm{NaN}\}}(x) \\
\operatorname{isnan}(1)=0 
\end{gathered}
$$

- **計算:** 1 ≠ NaN.
- **定義域:** x ∈ Double.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_ISNAN(1.0) \L;
    ret 0;
::EFcc
```
```output
0
```

### Fcc_ROUND

$$
\begin{gathered}
q_d(x)=10^{-d}\operatorname{round}_{\mathrm{even}}(10^d x) \\
 q_2(2.375)=2.38 
\end{gathered}
$$

- **計算:** 2.375 → 2.38.
- **定義域:** x ∈ ℝ.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ROUND(2.375, 2), 6) \L;
    ret 0;
::EFcc
```
```output
2.380000
```

### Fcc_ASIN

$$
\begin{gathered}
\sin y=x,\quad -\pi/2\le y\le\pi/2 \\
 \arcsin(1/2)=\pi/6 
\end{gathered}
$$

- **計算:** arcsin(1/2) = π/6.
- **定義域:** −1 ≤ x ≤ 1.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ASIN(0.5), 6) \L;
    ret 0;
::EFcc
```
```output
0.523599
```

### Fcc_ACOS

$$
\begin{gathered}
\cos y=x,\quad 0\le y\le\pi \\
 \arccos(1/2)=\pi/3 
\end{gathered}
$$

- **計算:** arccos(1/2) = π/3.
- **定義域:** −1 ≤ x ≤ 1.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ACOS(0.5), 6) \L;
    ret 0;
::EFcc
```
```output
1.047198
```

### Fcc_ATAN

$$
\begin{gathered}
\tan y=x,\quad -\pi/2<y<\pi/2 \\
 \arctan(1)=\pi/4 
\end{gathered}
$$

- **計算:** arctan(1) = π/4.
- **定義域:** x ∈ ℝ.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ATAN(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.785398
```

### Fcc_ATAN2

$$
\begin{gathered}
\theta=\arg(x+iy) \\
 \operatorname{atan2}(1,-1)=3\pi/4 
\end{gathered}
$$

- **計算:** arg(−1+i) = 3π/4.
- **定義域:** (x,y) ≠ (0,0).

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ATAN2(1.0, -1.0), 6) \L;
    ret 0;
::EFcc
```
```output
2.356194
```

### Fcc_CBRT

$$
\begin{gathered}
y=\sqrt[3]{x}\Longleftrightarrow y^3=x \\
 \sqrt[3]{-8}=-2 
\end{gathered}
$$

- **計算:** ∛(−8) = −2.
- **定義域:** x ∈ ℝ.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CBRT(-8.0), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_NROOT

$$
\begin{gathered}
y=\sqrt[n]{x},\quad y^n=x \\
 \sqrt[5]{-32}=-2 
\end{gathered}
$$

- **計算:** ⁵√(−32) = −2.
- **定義域:** n ≥ 1; x ≥ 0 ∨ n ≡ 1 (mod 2).

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_NROOT(-32.0, 5), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_LOG2

$$
\begin{gathered}
\log_2x=y\Longleftrightarrow 2^y=x \\
 \log_2 32=5 
\end{gathered}
$$

- **計算:** log₂(32) = 5.
- **定義域:** x > 0.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOG2(32.0), 6) \L;
    ret 0;
::EFcc
```
```output
5.000000
```

### Fcc_LOGBASE

$$
\begin{gathered}
\log_b x=\frac{\ln x}{\ln b} \\
 \log_3 81=\frac{\ln81}{\ln3}=4 
\end{gathered}
$$

- **計算:** log₃(81) = 4.
- **定義域:** x > 0; b > 0; b ≠ 1.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOGBASE(81.0, 3.0), 6) \L;
    ret 0;
::EFcc
```
```output
4.000000
```

### Fcc_LOG1P

$$
\begin{gathered}
f(x)=\ln(1+x) \\
 f(0.5)=\ln(1.5) 
\end{gathered}
$$

- **計算:** ln(1+1/2) = ln(1.5).
- **定義域:** x > −1.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOG1P(0.5), 6) \L;
    ret 0;
::EFcc
```
```output
0.405465
```

### Fcc_EXPM1

$$
\begin{gathered}
f(x)=e^x-1 \\
 f(1)=e-1 
\end{gathered}
$$

- **計算:** e¹−1.
- **定義域:** x ∈ ℝ.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_EXPM1(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.718282
```

### Fcc_SIGN

$$
\begin{gathered}
\operatorname{sgn}(x)=\begin{cases}-1&x<0\\0&x=0\\1&x>0\end{cases} \\
 \operatorname{sgn}(-3)=-1 
\end{gathered}
$$

- **計算:** sgn(−3) = −1.
- **定義域:** x ∈ ℝ.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_SIGN(-3.0) \L;
    ret 0;
::EFcc
```
```output
-1
```

### Fcc_TRUNC

$$
\begin{gathered}
\operatorname{trunc}(x)=\operatorname{sgn}(x)\lfloor|x|\rfloor \\
 \operatorname{trunc}(-2.75)=-2 
\end{gathered}
$$

- **計算:** trunc(−2.75) = −2.
- **定義域:** x ∈ ℝ.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TRUNC(-2.75), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_FRAC

$$
\begin{gathered}
f(x)=x-\operatorname{trunc}(x) \\
 -2.75-(-2)=-0.75 
\end{gathered}
$$

- **計算:** −2.75 − (−2) = −0.75.
- **定義域:** x ∈ ℝ.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_FRAC(-2.75), 6) \L;
    ret 0;
::EFcc
```
```output
-0.750000
```

### Fcc_HYPOT

$$
\begin{gathered}
h=\sqrt{a^2+b^2} \\
 \sqrt{3^2+4^2}=5 
\end{gathered}
$$

- **計算:** √(3²+4²) = 5.
- **定義域:** a,b ∈ ℝ.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_HYPOT(3.0, 4.0), 6) \L;
    ret 0;
::EFcc
```
```output
5.000000
```

### Fcc_ISINF

$$
\begin{gathered}
\operatorname{isinf}(x)=(x=+\infty)\lor(x=-\infty) \\
\operatorname{isinf}(1)=\mathrm{false} 
\end{gathered}
$$

- **計算:** 1 ≠ ±∞.
- **定義域:** x ∈ Double.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISINF(1.0) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
FALSE
```

### Fcc_SINH

$$
\begin{gathered}
\sinh x=\frac{e^x-e^{-x}}2 \\
\sinh1=\frac{e-e^{-1}}2 
\end{gathered}
$$

- **計算:** (e−1/e)/2.
- **定義域:** x ∈ ℝ.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SINH(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.175201
```

### Fcc_COSH

$$
\begin{gathered}
\cosh x=\frac{e^x+e^{-x}}2 \\
\cosh1=\frac{e+e^{-1}}2 
\end{gathered}
$$

- **計算:** (e+1/e)/2.
- **定義域:** x ∈ ℝ.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_COSH(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.543081
```

### Fcc_TANH

$$
\begin{gathered}
\tanh x=\frac{e^x-e^{-x}}{e^x+e^{-x}} \\
\tanh1=\frac{e-e^{-1}}{e+e^{-1}} 
\end{gathered}
$$

- **計算:** (e−1/e)/(e+1/e).
- **定義域:** x ∈ ℝ.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TANH(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.761594
```

### Fcc_ASINH

$$
\begin{gathered}
\operatorname{arsinh}x=\ln(x+\sqrt{x^2+1}) \\
\operatorname{arsinh}1=\ln(1+\sqrt2) 
\end{gathered}
$$

- **計算:** ln(1+√2).
- **定義域:** x ∈ ℝ.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ASINH(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.881374
```

### Fcc_ACOSH

$$
\begin{gathered}
\operatorname{arcosh}x=\ln(x+\sqrt{x^2-1}) \\
\operatorname{arcosh}2=\ln(2+\sqrt3) 
\end{gathered}
$$

- **計算:** ln(2+√3).
- **定義域:** x ≥ 1.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ACOSH(2.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.316958
```

### Fcc_ATANH

$$
\begin{gathered}
\operatorname{artanh}x=\frac12\ln\frac{1+x}{1-x} \\
\operatorname{artanh}(1/2)=\frac{\ln3}2 
\end{gathered}
$$

- **計算:** ln(3)/2.
- **定義域:** −1 &lt; x &lt; 1.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ATANH(0.5), 6) \L;
    ret 0;
::EFcc
```
```output
0.549306
```

### Fcc_ISPRIME

$$
\begin{gathered}
n\in\mathbb P\Longleftrightarrow n>1\land\{d\in\mathbb N:d\mid n\}=\{1,n\} \\
17\in\mathbb P 
\end{gathered}
$$

- **計算:** 17: {1,17}.
- **定義域:** n ∈ Int.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISPRIME(17) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_PRIMES

$$
\begin{gathered}
P(a,b)=\{p\in\mathbb P:a\le p\le b\} \\
 P(2,10)=\{2,3,5,7\} 
\end{gathered}
$$

- **計算:** {2,3,5,7}.
- **定義域:** a ≤ b; b−a+1 ≤ 10⁷.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_PRIMES[93];
    Int $VR_COUNT = Fcc_PRIMES(2, 10, $VR_PRIMES);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_PRIMES[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
4
2
3
5
7
```

### Fcc_NEXTPRIME

$$
\begin{gathered}
p(n)=\min\{p\in\mathbb P:p>n\} \\
 p(17)=19 
\end{gathered}
$$

- **計算:** 19 > 17; 19 ∈ ℙ; 18 ∉ ℙ.
- **定義域:** n ∈ Int.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_NEXTPRIME(17) \L;
    ret 0;
::EFcc
```
```output
19
```

### Fcc_GCD

$$
\begin{gathered}
\gcd(a,b)=\max\{d\in\mathbb N:d\mid a,\ d\mid b\},\ (a,b)\ne(0,0) \\
 \gcd(18,24)=6 
\end{gathered}
$$

- **計算:** gcd(18,24) = 6.
- **定義域:** a,b ∈ Int.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_GCD(18, 24) \L;
    ret 0;
::EFcc
```
```output
6
```

### Fcc_LCM

$$
\begin{gathered}
\operatorname{lcm}(a,b)=\frac{|ab|}{\gcd(a,b)},\ ab\ne0 \\
\operatorname{lcm}(18,24)=72 
\end{gathered}
$$

- **計算:** lcm(18,24) = 72.
- **定義域:** a,b ∈ Int.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_LCM(18, 24) \L;
    ret 0;
::EFcc
```
```output
72
```

### Fcc_DIVISORS

$$
\begin{gathered}
D(n)=\{d\in\mathbb N_{>0}:d\mid n\} \\
 D(12)=\{1,2,3,4,6,12\} 
\end{gathered}
$$

- **計算:** {1,2,3,4,6,12}.
- **定義域:** n > 0.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_DIVISORS[93];
    Int $VR_COUNT = Fcc_DIVISORS(12, $VR_DIVISORS);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_DIVISORS[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
6
1
2
3
4
6
12
```

### Fcc_PRIMEFACTORS

$$
\begin{gathered}
n=\prod_{j=1}^{k}p_j,\quad p_j\in\mathbb P \\
60=2^2\cdot3\cdot5 
\end{gathered}
$$

- **計算:** 60 = 2·2·3·5.
- **定義域:** n > 0.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_PRIMEFACTORS[93];
    Int $VR_COUNT = Fcc_PRIMEFACTORS(60, $VR_PRIMEFACTORS);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_PRIMEFACTORS[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
4
2
2
3
5
```

### Fcc_TOTIENT

$$
\begin{gathered}
\varphi(n)=|\{k:1\le k\le n,\ \gcd(k,n)=1\}| \\
\varphi(12)=4 
\end{gathered}
$$

- **計算:** φ(12) = #{1,5,7,11} = 4.
- **定義域:** n > 0.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_TOTIENT(12) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_ISEVEN

$$
\begin{gathered}
n\equiv0\pmod2 \\
8=2\cdot4 
\end{gathered}
$$

- **計算:** 8 = 2·4.
- **定義域:** n ∈ Int.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISEVEN(8) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_ISODD

$$
\begin{gathered}
n\equiv1\pmod2 \\
7=2\cdot3+1 
\end{gathered}
$$

- **計算:** 7 = 2·3+1.
- **定義域:** n ∈ Int.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISODD(7) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_ISPERFECT

$$
\begin{gathered}
n=\sum_{\substack{d\mid n\\1\le d<n}}d \\
28=1+2+4+7+14 
\end{gathered}
$$

- **計算:** 28 = 1+2+4+7+14.
- **定義域:** n ∈ Int.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISPERFECT(28) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_ISPERFECTSQUARE

$$
\begin{gathered}
\exists k\in\mathbb Z:\ n=k^2 \\
49=7^2 
\end{gathered}
$$

- **計算:** 49 = 7².
- **定義域:** n ∈ Int.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISPERFECTSQUARE(49) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_MODPOW

$$
\begin{gathered}
r=a^e\bmod m,\quad0\le r<m \\
2^{10}\bmod7=2 
\end{gathered}
$$

- **計算:** 1024 mod 7 = 2.
- **定義域:** e ≥ 0; m > 0.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_MODPOW(2, 10, 7) \L;
    ret 0;
::EFcc
```
```output
2
```

### Fcc_MODINV

$$
\begin{gathered}
ar\equiv1\pmod m,\quad1\le r<m \\
3\cdot4\equiv1\pmod{11} 
\end{gathered}
$$

- **計算:** 3·4 ≡ 1 (mod 11).
- **定義域:** m > 1; gcd(n,m) = 1.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_MODINV(3, 11) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_ISQRT

$$
\begin{gathered}
r=\lfloor\sqrt n\rfloor \\
\lfloor\sqrt{20}\rfloor=4 
\end{gathered}
$$

- **計算:** ⌊√20⌋ = 4.
- **定義域:** n ≥ 0.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_ISQRT(20) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_FIBONACCI

$$
\begin{gathered}
F_0=0,\ F_1=1,\ F_n=F_{n-1}+F_{n-2} \\
 F_7=13 
\end{gathered}
$$

- **計算:** F₇ = 8+5 = 13.
- **定義域:** 0 ≤ n ≤ 92.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_FIBONACCI(7) \L;
    ret 0;
::EFcc
```
```output
13
```

### Fcc_FIBONACCI_RANGE

$$
\begin{gathered}
(F_k)_{k\ge0,\ a\le F_k\le b} \\
 (F_1,F_2,F_3,F_4,F_5)=(1,1,2,3,5) 
\end{gathered}
$$

- **計算:** (F₁,F₂,F₃,F₄,F₅) = (1,1,2,3,5).
- **定義域:** a ≤ b.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_FIBONACCI_RANGE[93];
    Int $VR_COUNT = Fcc_FIBONACCI_RANGE(1, 5, $VR_FIBONACCI_RANGE);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_FIBONACCI_RANGE[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
5
1
1
2
3
5
```

### Fcc_FIBONACCI_TERMS

$$
\begin{gathered}
(F_a,\ldots,F_b) \\
(F_2,F_3,F_4,F_5)=(1,2,3,5) 
\end{gathered}
$$

- **計算:** (F₂,F₃,F₄,F₅) = (1,2,3,5).
- **定義域:** 0 ≤ a ≤ b ≤ 92.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_FIBONACCI_TERMS[93];
    Int $VR_COUNT = Fcc_FIBONACCI_TERMS(2, 5, $VR_FIBONACCI_TERMS);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_FIBONACCI_TERMS[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
4
1
2
3
5
```

### Fcc_ISFIBONACCI

$$
\begin{gathered}
\exists k\ge0:\ n=F_k \\
13=F_7 
\end{gathered}
$$

- **計算:** 13 = F₇.
- **定義域:** n ∈ Int.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISFIBONACCI(13) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_LUCAS

$$
\begin{gathered}
L_0=2,\ L_1=1,\ L_n=L_{n-1}+L_{n-2} \\
 L_5=11 
\end{gathered}
$$

- **計算:** L₅ = 7+4 = 11.
- **定義域:** 0 ≤ n ≤ 90.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_LUCAS(5) \L;
    ret 0;
::EFcc
```
```output
11
```

### Fcc_TRIBONACCI

$$
\begin{gathered}
T_0=T_1=0,\ T_2=1,\ T_n=T_{n-1}+T_{n-2}+T_{n-3} \\
 T_5=4 
\end{gathered}
$$

- **計算:** T₅ = 2+1+1 = 4.
- **定義域:** 0 ≤ n ≤ 74.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_TRIBONACCI(5) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_CATALAN

$$
\begin{gathered}
C_n=\frac1{n+1}\binom{2n}{n} \\
 C_4=\frac15\binom84=14 
\end{gathered}
$$

- **計算:** C₄ = (8!/(4!·4!))/5 = 14.
- **定義域:** 0 ≤ n ≤ 35.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_CATALAN(4) \L;
    ret 0;
::EFcc
```
```output
14
```

### Fcc_BELL

$$
\begin{gathered}
B_n=\sum_{k=0}^n\left\{\begin{matrix}n\\k\end{matrix}\right\} \\
 B_3=1+3+1=5 
\end{gathered}
$$

- **計算:** B₃ = 1+3+1 = 5.
- **定義域:** 0 ≤ n ≤ 25.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_BELL(3) \L;
    ret 0;
::EFcc
```
```output
5
```

### Fcc_PELL

$$
\begin{gathered}
P_0=0,\ P_1=1,\ P_n=2P_{n-1}+P_{n-2} \\
 P_5=29 
\end{gathered}
$$

- **計算:** P₅ = 2·12+5 = 29.
- **定義域:** 0 ≤ n ≤ 50.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_PELL(5) \L;
    ret 0;
::EFcc
```
```output
29
```

### Fcc_TRIANGULAR

$$
\begin{gathered}
S_n=\sum_{k=1}^n k=\frac{n(n+1)}2 \\
 S_6=21 
\end{gathered}
$$

- **計算:** 6·7/2 = 21.
- **定義域:** 0 ≤ n ≤ 4294967295.

期待される出力:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_TRIANGULAR(6) \L;
    ret 0;
::EFcc
```
```output
21
```

### Fcc_HARMONIC

$$
\begin{gathered}
H_n=\sum_{k=1}^n\frac1k \\
 H_4=\frac{25}{12} 
\end{gathered}
$$

- **計算:** 1+1/2+1/3+1/4 = 25/12.
- **定義域:** n ≥ 0.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_HARMONIC(4), 6) \L;
    ret 0;
::EFcc
```
```output
2.083333
```

### Fcc_GAMMA

$$
\begin{gathered}
\Gamma(x)=\int_0^\infty t^{x-1}e^{-t}\,dt,\quad x>0 \\
\Gamma(5)=4!=24 
\end{gathered}
$$

- **計算:** Γ(5) = 4! = 24.
- **定義域:** x ∉ {0,−1,−2,…}.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_GAMMA(5.0), 6) \L;
    ret 0;
::EFcc
```
```output
24.000000
```

### Fcc_LGAMMA

$$
\begin{gathered}
f(x)=\ln|\Gamma(x)| \\
 f(5)=\ln24 
\end{gathered}
$$

- **計算:** ln(abs(Γ(5))) = ln(24).
- **定義域:** x ∉ {0,−1,−2,…}.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LGAMMA(5.0), 6) \L;
    ret 0;
::EFcc
```
```output
3.178054
```

### Fcc_BETA

$$
\begin{gathered}
B(x,y)=\frac{\Gamma(x)\Gamma(y)}{\Gamma(x+y)} \\
 B(2,3)=\frac{1!\,2!}{4!}=\frac1{12} 
\end{gathered}
$$

- **計算:** B(2,3) = 1!·2!/4! = 1/12.
- **定義域:** x,y > 0.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BETA(2.0, 3.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.083333
```

### Fcc_ERF

$$
\begin{gathered}
\operatorname{erf}(x)=\frac2{\sqrt\pi}\int_0^x e^{-t^2}\,dt \\
\operatorname{erf}(1)\approx0.842701 
\end{gathered}
$$

- **計算:** (2/√π) ∫₀¹ exp(−t²) dt.
- **定義域:** x ∈ ℝ.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ERF(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.842701
```

### Fcc_ERFC

$$
\begin{gathered}
\operatorname{erfc}(x)=1-\operatorname{erf}(x) \\
\operatorname{erfc}(1)\approx0.157299 
\end{gathered}
$$

- **計算:** 1−erf(1).
- **定義域:** x ∈ ℝ.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ERFC(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.157299
```

### Fcc_BESSELJ

$$
\begin{gathered}
J_n(x)=\sum_{k=0}^{\infty}\frac{(-1)^k}{k!(n+k)!}\left(\frac x2\right)^{2k+n} \\
 J_0(0)=1 
\end{gathered}
$$

- **計算:** J₀(0) = 1.
- **定義域:** 0 ≤ n ≤ 10⁶; x ∈ ℝ.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BESSELJ(0, 0.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.000000
```

### Fcc_BESSELY

$$
\begin{gathered}
Y_n(x)=\lim_{\nu\to n}\frac{J_\nu(x)\cos(\pi\nu)-J_{-\nu}(x)}{\sin(\pi\nu)} \\
 Y_0(1)\approx0.088256964 
\end{gathered}
$$

- **計算:** Y₀(1) ≈ 0.088256964.
- **定義域:** 0 ≤ n ≤ 10⁶; x > 0.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BESSELY(0, 1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.088257
```

### Fcc_ZETA

$$
\begin{gathered}
\zeta(s)=\sum_{n=1}^{\infty}n^{-s},\quad s>1 \\
\zeta(2)=\frac{\pi^2}{6} 
\end{gathered}
$$

- **計算:** ζ(2) = π²/6.
- **定義域:** x > 1.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ZETA(2.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.644934
```

### Fcc_LAMBERTW

$$
\begin{gathered}
W_0(x)e^{W_0(x)}=x,\quad W_0(x)\ge-1 \\
 W_0(0)=0 
\end{gathered}
$$

- **計算:** W₀(0) = 0; 0·exp(0) = 0.
- **定義域:** x ≥ −1/e.

期待される出力:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LAMBERTW(0.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.000000
```
