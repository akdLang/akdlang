# AKRAND

[🇺🇸 English](AKRAND.md) · [🇧🇷 Português (Brasil)](../../libraries/AKRAND.md) · [🇪🇸 Español](../../es-ES/libraries/AKRAND.md) · [🇫🇷 Français](../../fr-FR/libraries/AKRAND.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKRAND.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKRAND.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKRAND.md)

Pseudorandom numbers reproducible from a seed. They are not suitable for security: use `RANDOMHEX`, from [AKCRYPTO](AKCRYPTO.md).

[Executable example](../../../examples/montecarlo.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_SEED(Int)` | Int | Sets the seed; returns Int 0 |
| `Fcc_RANDOM()` | Double | Uniform Double in [0,1) |
| `Fcc_RANDINT(Int, Int)` | Int | Uniform Int in [a,b], inclusive, even for the whole Int64 |
| `Fcc_UNIFORM(Double, Double)` | Double | Double in [a,b); if they are equal, returns a |
| `Fcc_NORMAL(Double, Double)` | Double | Normal sample; deviation >=0, if zero returns the mean |
| `Fcc_SHUFFLE(Vector)` | Vector | New shuffled vector; the original does not change |

## Worked examples

Each program checks a deterministic property rather than claiming a particular random sequence. It prints 1 if the property holds and 0 otherwise. A fixed seed makes a sequence reproducible for the same implementation; it is not a guarantee across versions. These tests do not validate distribution quality or cryptographic security.

### Fcc_SEED

$$
R_1(s)=R_2(s),\quad s=42
$$

- **Calculation:** R₁ = R₂ (seed = 42).
- **Domain in the example:** Integer seed; the function returns 0.

Expected output:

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

- **Calculation:** 0 ≤ x < 1.
- **Domain in the example:** Uniform value in [0,1).

Expected output:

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

- **Calculation:** 3 ≤ k ≤ 7; k ∈ ℤ.
- **Domain in the example:** Integer bounds a ≤ b, both inclusive.

Expected output:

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

- **Calculation:** 2 ≤ x < 5; U(2,2)=2.
- **Domain in the example:** Finite bounds a ≤ b; when equal, returns a.

Expected output:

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

- **Calculation:** σ=0 ⇒ X=μ=4.
- **Domain in the example:** Finite mean and standard deviation σ ≥ 0; zero deviation returns the mean.

Expected output:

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

- **Calculation:** sort(Y)=[1,2,3]; X=[1,2,3].
- **Domain in the example:** The returned vector is a permutation; the input is unchanged.

Expected output:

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
