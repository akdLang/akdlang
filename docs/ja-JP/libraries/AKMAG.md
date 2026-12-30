# AKMAG

[🇺🇸 English](../../en/libraries/AKMAG.md) · [🇧🇷 Português (Brasil)](../../libraries/AKMAG.md) · [🇪🇸 Español](../../es-ES/libraries/AKMAG.md) · [🇫🇷 Français](../../fr-FR/libraries/AKMAG.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKMAG.md) · [🇯🇵 日本語](AKMAG.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKMAG.md)

GMP による最大 16384 ビットの厳密な整数と分数。[標準ライブラリ API](../libraries.md#akmag) も参照してください。

[実行可能なサンプル](../../../examples/precisao.akdl) · [ライブラリ一覧](README.md)

## サイズの上限

BigInt は最大 16384 ビット、10 進数で最大 4933 桁です。これを超える結果は `limite de precisao AKMAG excedido` エラーでプログラムが停止します。整数論と組合せ論の関数は計算前、または結果が多数の因子の積になる場合は各因子ごとにサイズを検証します。このため巨大な引数によるメモリ消費を防ぎます。`Fcc_BIGPERMUTATION(9223372036854775807, 9223372036854775807)` は原文の測定で約 1 ミリ秒で停止しています。

`BIGFIBONACCI` 以降の 10 関数は名前を予約しません。すでに `Fcc_BIGSQRT` を持つプログラムは従来どおり独自の関数を使用します。

## 整数論と組合せ論

定義域外の引数はエラーでプログラムを停止します。

| 関数 | 定義域 | 境界での動作 |
|---|---|---|
| `Fcc_BIGFIBONACCI` | N は 0 から 23601 | 第 23602 項を表現できない |
| `Fcc_BIGCATALAN` | N は 0 から 8202 | 第 8203 数を表現できない |
| `Fcc_BIGCOMBINATION`、`Fcc_BIGPERMUTATION` | 0 <= K <= N | K = 0 で 1。最大結果は N と K に依存 |
| `Fcc_BIGLCM` | すべて | 符号は無視。ゼロなら 0 |
| `Fcc_BIGSQRT` | N は 0 以上 | 下に丸める。10 の平方根は 3 |
| `Fcc_BIGMODPOW` | 指数は 0 以上、法は正 | 負の底も受け付ける。法が 1 の場合は 0。法が 1 より大きく、底と指数がともに 0 の場合は 1 |
| `Fcc_BIGMODINV` | 法は 1 より大きく、N と互いに素 | 負の N も受け付ける |
| `Fcc_BIGISPRIME` | すべて | 負数、0、1 で 0 |
| `Fcc_BIGNEXTPRIME` | すべて | N が 2 より小さい場合は 2 |

```akdl
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGFIBONACCI(100) \L;                                               // 354224848179261915075
    Psh >> Fcc_BIGMODPOW(Fcc_BIGINT("2"), Fcc_BIGINT("10"), Fcc_BIGINT("1000")) \L; // 24
    Psh >> Fcc_BIGNEXTPRIME(Fcc_BIGINT("7")) \L;                                    // 11
    ret 0;
::EFcc
```

## 素数

`Fcc_BIGISPRIME` は確実性の度合いを Int で返します。

| 結果 | 意味 |
|---|---|
| 0 | 合成数または 2 未満。常に確実 |
| 1 | 確率的に素数と判定された数（素数である証明ではない） |
| 2 | 証明済みの素数。2^64 未満のすべての N について有効 |

2^64 以上では Baillie-PSW テストの後、同じ N に対して再現される擬似乱数の底による Miller-Rabin テストを 1 回行います。Baillie-PSW を通過する合成数は知られていませんが、存在しないことは証明されていません。したがって結果は 1 です。素数と判定されたかだけを知るには `== 1` ではなく `> 0` で比較してください。

`Fcc_BIGNEXTPRIME` も同じ種類のテストを使用します。結果が 2^64 未満なら確実に素数で、それ以上では素数である可能性が高い数です。飛ばされた 2 以上の整数はすべて合成数です。

計算時間はサイズとともに急増します。`Fcc_BIGNEXTPRIME` は複数の候補を検証します。過去の測定では 2048 ビットで 1 秒未満でしたが、16384 ビットの数から開始した探索には約 15 分かかりました。実行時間は入力や環境に依存します。表現可能な次の素数が存在しない場合は、この付近で上限エラーにより探索が停止することもあります。

## 暗号

**秘密鍵を使って `Fcc_BIGMODPOW` を実行しないでください。** 計算時間は指数や他の数値によって異なり、時間を測定する者が鍵を推測できる可能性があります。同じ注意が `Fcc_BIGMODINV` およびその他の AKMAG 関数にも当てはまります。定数時間ではありません。また値は回収されるまでメモリに残り、消去されません。

これらの関数は学習用、公開データ、実行時間から重要な値が推測されない計算用です。データ保護には [AKCRYPTO](AKCRYPTO.md) を使用してください。

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_BIGINT(Str)` | BigInt | テキストから正確な整数を作る |
| `Fcc_BIGADD(BigInt, BigInt)` | BigInt | 正確な整数の和 |
| `Fcc_BIGSUB(BigInt, BigInt)` | BigInt | 正確な整数の差 |
| `Fcc_BIGMUL(BigInt, BigInt)` | BigInt | 正確な整数の積 |
| `Fcc_BIGQUOT(BigInt, BigInt)` | BigInt | 0方向に切り捨てた整数の商 |
| `Fcc_BIGMOD(BigInt, BigInt)` | BigInt | 整数の剰余 |
| `Fcc_BIGPOW(BigInt, Int)` | BigInt | 非負整数乗 |
| `Fcc_BIGGCD(BigInt, BigInt)` | BigInt | 最大公約数 |
| `Fcc_BIGCMP(BigInt, BigInt)` | Int | 整数の比較 -1、0、1 |
| `Fcc_BIGFACT(Int)` | BigInt | 正確な階乗 |
| `Fcc_BIGRAT(Str)` | BigRat | 小数または分数のテキストから正確な有理数を作る |
| `Fcc_RATFROM(BigInt, BigInt)` | BigRat | 2つの BigInt から有理数を作る |
| `Fcc_RATADD(BigRat, BigRat)` | BigRat | 正確な有理数の和 |
| `Fcc_RATSUB(BigRat, BigRat)` | BigRat | 正確な有理数の差 |
| `Fcc_RATMUL(BigRat, BigRat)` | BigRat | 正確な有理数の積 |
| `Fcc_RATDIV(BigRat, BigRat)` | BigRat | 正確な有理数の商 |
| `Fcc_RATCMP(BigRat, BigRat)` | Int | 有理数の比較 -1、0、1 |
| `Fcc_BIGDECIMAL(BigRat, Int)` | Str | 小数点以下の桁数を指定した小数表記。中間値は偶数丸め |
| `Fcc_RATNUM(BigRat)` | BigInt | 約分後の分子 |
| `Fcc_RATDEN(BigRat)` | BigInt | 約分後の正の分母 |
| `Fcc_BIGFIBONACCI(Int N)` | BigInt | フィボナッチ数列の正確な第 N 項(N は 0 から 23601) |
| `Fcc_BIGLCM(BigInt A, BigInt B)` | BigInt | 最小公倍数(負にならない)。ゼロを含む場合はゼロ |
| `Fcc_BIGISPRIME(BigInt N)` | Int | N が合成数または 2 未満なら 0、おそらく素数なら 1、証明済みの素数なら 2 |
| `Fcc_BIGNEXTPRIME(BigInt N)` | BigInt | N より大きい次の確率的に素数と判定された数 |
| `Fcc_BIGMODPOW(BigInt Base, BigInt Expoente, BigInt Modulo)` | BigInt | Base の Expoente 乗の剰余(0 から Modulo-1)。秘密鍵には使わないこと |
| `Fcc_BIGMODINV(BigInt N, BigInt Modulo)` | BigInt | 法における N の逆元(1 から Modulo-1)。互いに素であることが必要 |
| `Fcc_BIGSQRT(BigInt N)` | BigInt | 整数の平方根(切り捨て) |
| `Fcc_BIGCOMBINATION(Int N, Int K)` | BigInt | N 個から K 個を選ぶ組合せの正確な数(0<=K<=N) |
| `Fcc_BIGPERMUTATION(Int N, Int K)` | BigInt | N 個から K 個を選んで並べる順列の正確な数(0<=K<=N) |
| `Fcc_BIGCATALAN(Int N)` | BigInt | N 番目の正確なカタラン数(N は 0 から 8202) |
<!-- fim -->

## 計算例

以下は AKMAG の全30関数の計算例です。各プログラムは単独で実行でき、単位を持たない整数または有理数の厳密な演算を行います。BigInt の絶対値と BigRat の約分後の分子および正の分母は、それぞれ16,384ビットに制限されます。未初期化の値、不正な入力、ゼロ除算、上限を超える結果は実行時エラーになります。Fcc_BIGDECIMAL は指定された小数桁数に丸めた文字列を返します。丸めが必要な場合、その文字列は厳密な有理数を表しません。素数判定の確実性については上記の説明を参照してください。ここでの剰余演算は公開された値のみを対象とし、秘密鍵には使用しません。期待される出力は示された計算から導かれます。

### Fcc_BIGINT

$$
2^{63}=9223372036854775808
$$

- **計算:** 2⁶³ = 9223372036854775808.
- **定義域と制限:** 任意の符号を付けた10進整数の文字列。空白と指数表記は使用できません。

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGINT("9223372036854775808") \L;
    ret 0;
::EFcc
```
```output
9223372036854775808
```

### Fcc_BIGADD

$$
\begin{gathered}
a+b \\
(2^{63}-1)+1=2^{63} 
\end{gathered}
$$

- **計算:** (2⁶³ − 1) + 1 = 2⁶³.
- **定義域と制限:** a,b ∈ ℤ.

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGADD(Fcc_BIGINT("9223372036854775807"), Fcc_BIGINT("1")) \L;
    ret 0;
::EFcc
```
```output
9223372036854775808
```

### Fcc_BIGSUB

$$
\begin{gathered}
a-b \\
10^{20}-1=99999999999999999999 
\end{gathered}
$$

- **計算:** 10²⁰ − 1 = 99999999999999999999.
- **定義域と制限:** a,b ∈ ℤ.

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGSUB(Fcc_BIGINT("100000000000000000000"), Fcc_BIGINT("1")) \L;
    ret 0;
::EFcc
```
```output
99999999999999999999
```

### Fcc_BIGMUL

$$
\begin{gathered}
ab \\
10^{10}\cdot10^{10}=10^{20} 
\end{gathered}
$$

- **計算:** 10¹⁰ · 10¹⁰ = 10²⁰.
- **定義域と制限:** a,b ∈ ℤ.

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGMUL(Fcc_BIGINT("10000000000"), Fcc_BIGINT("10000000000")) \L;
    ret 0;
::EFcc
```
```output
100000000000000000000
```

### Fcc_BIGQUOT

$$
\begin{gathered}
q=\operatorname{trunc}(a/b) \\
\operatorname{trunc}(-17/5)=-3 
\end{gathered}
$$

- **計算:** trunc(−17/5) = −3.
- **定義域と制限:** a,b ∈ ℤ; b ≠ 0. 商はゼロ方向に切り捨てます。

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGQUOT(Fcc_BIGINT("-17"), Fcc_BIGINT("5")) \L;
    ret 0;
::EFcc
```
```output
-3
```

### Fcc_BIGMOD

$$
\begin{gathered}
r=a-b\operatorname{trunc}(a/b) \\
-17-5(-3)=-2 
\end{gathered}
$$

- **計算:** −17 − 5·(−3) = −2.
- **定義域と制限:** a,b ∈ ℤ; b ≠ 0. ゼロ方向に切り捨てた除算の余り。ゼロでない場合、被除数と同じ符号になります。

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGMOD(Fcc_BIGINT("-17"), Fcc_BIGINT("5")) \L;
    ret 0;
::EFcc
```
```output
-2
```

### Fcc_BIGPOW

$$
\begin{gathered}
a^e \\
2^{64}=18446744073709551616 
\end{gathered}
$$

- **計算:** 2⁶⁴ = 18446744073709551616.
- **定義域と制限:** a ∈ ℤ; e ∈ ℤ; 0 ≤ e ≤ 16384.

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGPOW(Fcc_BIGINT("2"), 64) \L;
    ret 0;
::EFcc
```
```output
18446744073709551616
```

### Fcc_BIGGCD

$$
\begin{gathered}
\gcd(a,b)=\gcd(b,a\bmod b),\quad b>0 \\
\gcd(48,18)=6 
\end{gathered}
$$

- **計算:** gcd(48,18) = gcd(18,12) = gcd(12,6) = 6.
- **定義域と制限:** a,b ∈ ℤ.

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGGCD(Fcc_BIGINT("48"), Fcc_BIGINT("18")) \L;
    ret 0;
::EFcc
```
```output
6
```

### Fcc_BIGCMP

$$
\begin{gathered}
\operatorname{cmp}(a,b)=\operatorname{sgn}(a-b) \\
\operatorname{cmp}(10,20)=-1 
\end{gathered}
$$

- **計算:** 10 < 20 ⇒ −1.
- **定義域と制限:** a,b ∈ ℤ. 大小関係に応じて −1、0、1 を返します。

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGCMP(Fcc_BIGINT("10"), Fcc_BIGINT("20")) \L;
    ret 0;
::EFcc
```
```output
-1
```

### Fcc_BIGFACT

$$
\begin{gathered}
n!=\prod_{k=1}^n k \\
30!=265252859812191058636308480000000 
\end{gathered}
$$

- **計算:** 30! = ∏ₖ₌₁³⁰ k = 265252859812191058636308480000000.
- **定義域と制限:** 0 ≤ n ≤ 1754 は表現可能ですが、1755! はビット数の上限を超えます。入力検査では 0…2000 の範囲外の n を拒否します。

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGFACT(30) \L;
    ret 0;
::EFcc
```
```output
265252859812191058636308480000000
```

### Fcc_BIGRAT

$$
0.125=\frac{125}{1000}=\frac18
$$

- **計算:** 0.125 = 125/1000 = 1/8.
- **定義域と制限:** 任意の符号を付けた10進整数、有限小数、または分数の文字列。小数点は '.'、分母はゼロ以外とします。

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGRAT("0.125") \L;
    ret 0;
::EFcc
```
```output
1/8
```

### Fcc_RATFROM

$$
\begin{gathered}
\frac{a}{b},\ b\ne0 \\
\frac6{-8}=-\frac34 
\end{gathered}
$$

- **計算:** 6/(−8) = −3/4.
- **定義域と制限:** a,b ∈ ℤ; b ≠ 0.

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATFROM(Fcc_BIGINT("6"), Fcc_BIGINT("-8")) \L;
    ret 0;
::EFcc
```
```output
-3/4
```

### Fcc_RATADD

$$
\begin{gathered}
\frac ab+\frac cd=\frac{ad+bc}{bd} \\
\frac13+\frac16=\frac12 
\end{gathered}
$$

- **計算:** 1/3 + 1/6 = 3/6 = 1/2.
- **定義域と制限:** a,b ∈ ℚ.

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATADD(Fcc_BIGRAT("1/3"), Fcc_BIGRAT("1/6")) \L;
    ret 0;
::EFcc
```
```output
1/2
```

### Fcc_RATSUB

$$
\begin{gathered}
\frac ab-\frac cd=\frac{ad-bc}{bd} \\
\frac56-\frac14=\frac7{12} 
\end{gathered}
$$

- **計算:** 5/6 − 1/4 = (10−3)/12 = 7/12.
- **定義域と制限:** a,b ∈ ℚ.

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATSUB(Fcc_BIGRAT("5/6"), Fcc_BIGRAT("1/4")) \L;
    ret 0;
::EFcc
```
```output
7/12
```

### Fcc_RATMUL

$$
\begin{gathered}
\frac ab\frac cd=\frac{ac}{bd} \\
\frac23\cdot\frac9{10}=\frac35 
\end{gathered}
$$

- **計算:** (2/3)·(9/10) = 18/30 = 3/5.
- **定義域と制限:** a,b ∈ ℚ.

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATMUL(Fcc_BIGRAT("2/3"), Fcc_BIGRAT("9/10")) \L;
    ret 0;
::EFcc
```
```output
3/5
```

### Fcc_RATDIV

$$
\begin{gathered}
\frac ab\div\frac cd=\frac{ad}{bc} \\
\frac34\div\frac25=\frac{15}8 
\end{gathered}
$$

- **計算:** (3/4)/(2/5) = (3/4)·(5/2) = 15/8.
- **定義域と制限:** a,b ∈ ℚ; b ≠ 0.

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATDIV(Fcc_BIGRAT("3/4"), Fcc_BIGRAT("2/5")) \L;
    ret 0;
::EFcc
```
```output
15/8
```

### Fcc_RATCMP

$$
\begin{gathered}
\operatorname{cmp}(a/b,c/d)=\operatorname{sgn}(ad-bc),\quad b,d>0 \\
\operatorname{cmp}(2/3,3/4)=-1 
\end{gathered}
$$

- **計算:** 2·4 = 8 < 9 = 3·3 ⇒ −1.
- **定義域と制限:** a,b ∈ ℚ. 大小関係に応じて −1、0、1 を返します。

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATCMP(Fcc_BIGRAT("2/3"), Fcc_BIGRAT("3/4")) \L;
    ret 0;
::EFcc
```
```output
-1
```

### Fcc_BIGDECIMAL

$$
\begin{gathered}
q_d(x)=10^{-d}\operatorname{round}_{\mathrm{even}}(10^d x) \\
 q_2(1/8)=0.12 
\end{gathered}
$$

- **計算:** 1/8 = 0.125 → 0.12.
- **定義域と制限:** x ∈ ℚ; d ∈ ℤ. 小数桁数は 0 ≤ d ≤ 4096。ちょうど中間の場合は末尾の数字が偶数となる方に丸めます。ここでは 2 です。

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGDECIMAL(Fcc_BIGRAT("1/8"), 2) \L;
    ret 0;
::EFcc
```
```output
0.12
```

### Fcc_RATNUM

$$
\begin{gathered}
x=\frac pq,\quad q>0,\ \gcd(|p|,q)=1 \\
-\frac68=-\frac34\Rightarrow p=-3 
\end{gathered}
$$

- **計算:** −6/8 = −3/4 ⇒ −3.
- **定義域と制限:** x ∈ ℚ.

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATNUM(Fcc_BIGRAT("-6/8")) \L;
    ret 0;
::EFcc
```
```output
-3
```

### Fcc_RATDEN

$$
\begin{gathered}
x=\frac pq,\quad q>0,\ \gcd(|p|,q)=1 \\
-\frac68=-\frac34\Rightarrow q=4 
\end{gathered}
$$

- **計算:** −6/8 = −3/4 ⇒ 4.
- **定義域と制限:** x ∈ ℚ.

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATDEN(Fcc_BIGRAT("-6/8")) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_BIGFIBONACCI

$$
\begin{gathered}
F_0=0,\ F_1=1,\ F_n=F_{n-1}+F_{n-2} \\
 F_{10}=55 
\end{gathered}
$$

- **計算:** F₀=0, F₁=1, Fₙ=Fₙ₋₁+Fₙ₋₂ ⇒ F₁₀=55.
- **定義域と制限:** n ∈ ℤ; 0 ≤ n ≤ 23601.

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGFIBONACCI(10) \L;
    ret 0;
::EFcc
```
```output
55
```

### Fcc_BIGLCM

$$
\begin{gathered}
\operatorname{lcm}(a,b)=\frac{|ab|}{\gcd(a,b)},\ ab\ne0 \\
\operatorname{lcm}(12,18)=36 
\end{gathered}
$$

- **計算:** lcm(12,18) = |12·18|/gcd(12,18) = 36.
- **定義域と制限:** a,b ∈ ℤ. いずれかの引数がゼロなら結果は 0 です。それ以外の場合、最小公倍数は非負です。

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGLCM(Fcc_BIGINT("12"), Fcc_BIGINT("18")) \L;
    ret 0;
::EFcc
```
```output
36
```

### Fcc_BIGISPRIME

$$
\begin{gathered}
\sqrt{97}<10,\quad97\bmod2=1,\ 97\bmod3=1,\ 97\bmod5=2,\ 97\bmod7=6 \\
97\in\mathbb P 
\end{gathered}
$$

- **計算:** √97 < 10; 97 mod 2 = 1, mod 3 = 1, mod 5 = 2, mod 7 = 6 ⇒ 2.
- **定義域と制限:** n ∈ ℤ. n ≤ 1 では 0 を返します。2 は素数であることが確定、1 はおそらく素数であることを示します。

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGISPRIME(Fcc_BIGINT("97")) \L;
    ret 0;
::EFcc
```
```output
2
```

### Fcc_BIGNEXTPRIME

$$
\begin{gathered}
p(n)=\min\{p\in\mathbb P:p>n\} \\
 p(13)=17 
\end{gathered}
$$

- **計算:** 13 < 14 < 15 < 16 < 17; 14=2·7, 15=3·5, 16=2⁴; 17.
- **定義域と制限:** n ∈ ℤ. 次の素数候補は n より厳密に大きく、n < 2 の場合は 2 を返します。大きな値については、上記の判定の確実性に関する注意を参照してください。

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGNEXTPRIME(Fcc_BIGINT("13")) \L;
    ret 0;
::EFcc
```
```output
17
```

### Fcc_BIGMODPOW

$$
\begin{gathered}
r=a^e\bmod m,\quad0\le r<m \\
2^{10}\bmod1000=24 
\end{gathered}
$$

- **計算:** 2¹⁰ mod 1000 = 1024 mod 1000 = 24.
- **定義域と制限:** a,e,m ∈ ℤ; e ≥ 0; m > 0.

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGMODPOW(Fcc_BIGINT("2"), Fcc_BIGINT("10"), Fcc_BIGINT("1000")) \L;
    ret 0;
::EFcc
```
```output
24
```

### Fcc_BIGMODINV

$$
\begin{gathered}
ar\equiv1\pmod m,\quad1\le r<m \\
3\cdot4\equiv1\pmod{11} 
\end{gathered}
$$

- **計算:** 3·4 = 12 ≡ 1 (mod 11).
- **定義域と制限:** a,m ∈ ℤ; m > 1; gcd(a,m)=1.

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGMODINV(Fcc_BIGINT("3"), Fcc_BIGINT("11")) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_BIGSQRT

$$
\begin{gathered}
r=\lfloor\sqrt n\rfloor \\
\lfloor\sqrt{10}\rfloor=3 
\end{gathered}
$$

- **計算:** 3² ≤ 10 < 4² ⇒ ⌊√10⌋ = 3.
- **定義域と制限:** n ∈ ℤ; n ≥ 0.

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGSQRT(Fcc_BIGINT("10")) \L;
    ret 0;
::EFcc
```
```output
3
```

### Fcc_BIGCOMBINATION

$$
\begin{gathered}
\binom nk=\frac{n!}{k!(n-k)!} \\
\binom{10}{3}=120 
\end{gathered}
$$

- **計算:** C(10,3) = 10!/(3!·7!) = 120.
- **定義域と制限:** n,k ∈ ℤ; 0 ≤ k ≤ n ≤ 2⁶³−1.

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGCOMBINATION(10, 3) \L;
    ret 0;
::EFcc
```
```output
120
```

### Fcc_BIGPERMUTATION

$$
\begin{gathered}
P(n,k)=\frac{n!}{(n-k)!} \\
 P(10,3)=720 
\end{gathered}
$$

- **計算:** P(10,3) = 10!/7! = 10·9·8 = 720.
- **定義域と制限:** n,k ∈ ℤ; 0 ≤ k ≤ n ≤ 2⁶³−1.

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGPERMUTATION(10, 3) \L;
    ret 0;
::EFcc
```
```output
720
```

### Fcc_BIGCATALAN

$$
\begin{gathered}
C_n=\frac1{n+1}\binom{2n}{n} \\
 C_4=14 
\end{gathered}
$$

- **計算:** C₄ = (1/5)·C(8,4) = 70/5 = 14.
- **定義域と制限:** n ∈ ℤ; 0 ≤ n ≤ 8202.

期待される出力:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGCATALAN(4) \L;
    ret 0;
::EFcc
```
```output
14
```
