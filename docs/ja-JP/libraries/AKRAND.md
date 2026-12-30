# AKRAND

[🇺🇸 English](../../en/libraries/AKRAND.md) · [🇧🇷 Português (Brasil)](../../libraries/AKRAND.md) · [🇪🇸 Español](../../es-ES/libraries/AKRAND.md) · [🇫🇷 Français](../../fr-FR/libraries/AKRAND.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKRAND.md) · [🇯🇵 日本語](AKRAND.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKRAND.md)

シードから再現可能な疑似乱数。セキュリティ用途には適しません。[AKCRYPTO](AKCRYPTO.md) の `RANDOMHEX` を使用してください。

[実行可能なサンプル](../../../examples/montecarlo.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_SEED(Int)` | Int | シードを設定し、Int 0 を返す |
| `Fcc_RANDOM()` | Double | [0,1) の一様な Double |
| `Fcc_RANDINT(Int, Int)` | Int | 区間 [a,b] の一様乱数（両端を含む Int）。Int64 の全範囲に対応 |
| `Fcc_UNIFORM(Double, Double)` | Double | [a,b) の Double。等しければ a |
| `Fcc_NORMAL(Double, Double)` | Double | 正規乱数。標準偏差 >= 0、0 の場合は平均を返す |
| `Fcc_SHUFFLE(Vector)` | Vector | シャッフルした新しいベクトル。元は変わらない |
<!-- fim -->

## 計算例

各プログラムは特定の乱数列を仮定せず、決定的な性質を検証します。条件を満たす場合は 1、そうでなければ 0 を出力します。同一の実装では固定シードにより乱数列を再現できますが、バージョン間の再現性は保証されません。これらのテストは分布の品質や暗号学的安全性を検証するものではありません。

### Fcc_SEED

$$
R_1(s)=R_2(s),\quad s=42
$$

- **計算:** R₁ = R₂ (seed = 42).
- **例の定義域:** 整数シード。関数は 0 を返す。

期待される出力:

```akdlang
CALL_LIB AKRAND;

Int Fcc_MAIN() ::
    Int $VR_STATUS = Fcc_SEED(42);
    Double $VR_A = Fcc_RANDOM();
    Fcc_SEED(42);
    Double $VR_B = Fcc_RANDOM();
    IF $VR_STATUS == 0 && $VR_A == $VR_B ::
        Psh >> 1 \L;
    ELSE ::
        Psh >> 0 \L;
    ::EIF
    ret 0;
::EFcc
```
```output
1
```

### Fcc_RANDOM

$$
X\in[0,1)
$$

- **計算:** 0 ≤ x < 1.
- **例の定義域:** [0,1) の一様乱数。

期待される出力:

```akdlang
CALL_LIB AKRAND;

Int Fcc_MAIN() ::
    Fcc_SEED(42);
    Double $VR_X = Fcc_RANDOM();
    IF $VR_X >= 0.0 && $VR_X < 1.0 ::
        Psh >> 1 \L;
    ELSE ::
        Psh >> 0 \L;
    ::EIF
    ret 0;
::EFcc
```
```output
1
```

### Fcc_RANDINT

$$
\begin{gathered}
X\in\{a,a+1,\ldots,b\} \\
 3\le X\le7,\quad X\in\mathbb Z 
\end{gathered}
$$

- **計算:** 3 ≤ k ≤ 7; k ∈ ℤ.
- **例の定義域:** 整数の上下限 a ≤ b（両端を含む）。

期待される出力:

```akdlang
CALL_LIB AKRAND;

Int Fcc_MAIN() ::
    Fcc_SEED(42);
    Int $VR_X = Fcc_RANDINT(3, 7);
    IF $VR_X >= 3 && $VR_X <= 7 && Fcc_RANDINT(5, 5) == 5 ::
        Psh >> 1 \L;
    ELSE ::
        Psh >> 0 \L;
    ::EIF
    ret 0;
::EFcc
```
```output
1
```

### Fcc_UNIFORM

$$
\begin{gathered}
a\le X<b,\quad a<b \\
2\le X<5,\quad U(2,2)=2 
\end{gathered}
$$

- **計算:** 2 ≤ x < 5; U(2,2)=2.
- **例の定義域:** 有限の上下限 a ≤ b。等しい場合は a を返す。

期待される出力:

```akdlang
CALL_LIB AKRAND;

Int Fcc_MAIN() ::
    Fcc_SEED(42);
    Double $VR_X = Fcc_UNIFORM(2.0, 5.0);
    IF $VR_X >= 2.0 && $VR_X < 5.0 && Fcc_UNIFORM(2.0, 2.0) == 2.0 ::
        Psh >> 1 \L;
    ELSE ::
        Psh >> 0 \L;
    ::EIF
    ret 0;
::EFcc
```
```output
1
```

### Fcc_NORMAL

$$
\begin{gathered}
X=\mu+\sigma Z,\quad Z\sim\mathcal N(0,1) \\
\sigma=0\Rightarrow X=\mu=4 
\end{gathered}
$$

- **計算:** σ=0 ⇒ X=μ=4.
- **例の定義域:** 有限の平均と有限の標準偏差 σ ≥ 0。σ=0 の場合は平均を返す。

期待される出力:

```akdlang
CALL_LIB AKRAND;

Int Fcc_MAIN() ::
    Fcc_SEED(42);
    Double $VR_X = Fcc_NORMAL(4.0, 0.0);
    IF $VR_X == 4.0 ::
        Psh >> 1 \L;
    ELSE ::
        Psh >> 0 \L;
    ::EIF
    ret 0;
::EFcc
```
```output
1
```

### Fcc_SHUFFLE

$$
\begin{gathered}
Y=(x_{\pi(1)},\ldots,x_{\pi(n)}),\quad\pi\in S_n \\
 \operatorname{sort}(Y)=(1,2,3) 
\end{gathered}
$$

- **計算:** sort(Y)=[1,2,3]; X=[1,2,3].
- **例の定義域:** 戻り値は入力の順列であり、入力は変更されない。

期待される出力:

```akdlang
CALL_LIB AKRAND;

Int Fcc_MAIN() ::
    Fcc_SEED(42);
    Vector $VT_X[3] = {1, 2, 3};
    Vector $VT_Y = Fcc_SHUFFLE($VT_X);
    IF $VT_X[0] == 1.0 && $VT_X[1] == 2.0 && $VT_X[2] == 3.0 && ($VT_Y[0] == 1.0 || $VT_Y[1] == 1.0 || $VT_Y[2] == 1.0) && ($VT_Y[0] == 2.0 || $VT_Y[1] == 2.0 || $VT_Y[2] == 2.0) && ($VT_Y[0] == 3.0 || $VT_Y[1] == 3.0 || $VT_Y[2] == 3.0) ::
        Psh >> 1 \L;
    ELSE ::
        Psh >> 0 \L;
    ::EIF
    ret 0;
::EFcc
```
```output
1
```
