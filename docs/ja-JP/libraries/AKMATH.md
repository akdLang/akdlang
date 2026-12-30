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
