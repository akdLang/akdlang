# AKPROB

[🇺🇸 English](../../en/libraries/AKPROB.md) · [🇧🇷 Português (Brasil)](../../libraries/AKPROB.md) · [🇪🇸 Español](AKPROB.md) · [🇫🇷 Français](../../fr-FR/libraries/AKPROB.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKPROB.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKPROB.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKPROB.md)

Distribuciones de probabilidad.

[Ejemplo ejecutable](../../../examples/estatistica.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_FACTORIAL(Int)` | Int | Factorial exacto Int64; 0&lt;=n&lt;=20 |
| `Fcc_COMBINATION(Int, Int)` | Int | C(n,k) exacto Int64, 0&lt;=k&lt;=n; rechaza el desbordamiento |
| `Fcc_PERMUTATION(Int, Int)` | Int | P(n,k) exacto Int64, 0&lt;=k&lt;=n; rechaza el desbordamiento |
| `Fcc_BINOMIAL(Int, Int, Double)` | Double | P(X=k) binomial, 0&lt;=n&lt;=1000000, 0&lt;=k&lt;=n, 0&lt;=p&lt;=1 |
| `Fcc_POISSON(Double, Int)` | Double | P(X=k) de Poisson, lambda>=0, 0&lt;=k&lt;=1000000 |
| `Fcc_GAUSSIAN(Double, Double, Double)` | Double | Densidad normal (no CDF), desviación>0 |
<!-- fim -->

## Ejemplos resueltos

Cada programa independiente demuestra un recuento combinatorio o una distribución de probabilidad. Los recuentos son valores Int exactos; se rechazan los valores que superan el límite de 64 bits con signo. Los resultados binomial y de Poisson son probabilidades puntuales, no acumuladas. Gaussian devuelve una densidad de probabilidad, no una probabilidad ni una distribución acumulada. Aquí x, μ y σ son adimensionales; si x tiene una unidad física, μ y σ tienen la misma unidad y la densidad tiene la unidad inversa. Las entradas de coma flotante deben ser finitas; los seis decimales son un formato de presentación, no una garantía de precisión.

### Fcc_FACTORIAL

$$
\begin{gathered}
n!=\prod_{k=1}^n k \\
5!=120 
\end{gathered}
$$

- **Cálculo:** 5! = 5·4·3·2·1 = 120.
- **Dominio en el ejemplo:** n ∈ ℤ; 0 ≤ n ≤ 20.

Salida esperada:

```akdlang
CALL_LIB AKPROB;

Int Fcc_MAIN() ::
    Psh >> Fcc_FACTORIAL(5) \L;
    ret 0;
::EFcc
```
```output
120
```

### Fcc_COMBINATION

$$
\begin{gathered}
\binom nk=\frac{n!}{k!(n-k)!} \\
\binom{10}{3}=120 
\end{gathered}
$$

- **Cálculo:** C(10,3) = 10!/(3!·7!) = 120.
- **Dominio en el ejemplo:** n,k ∈ ℤ; 0 ≤ k ≤ n.

Salida esperada:

```akdlang
CALL_LIB AKPROB;

Int Fcc_MAIN() ::
    Psh >> Fcc_COMBINATION(10, 3) \L;
    ret 0;
::EFcc
```
```output
120
```

### Fcc_PERMUTATION

$$
\begin{gathered}
P(n,k)=\frac{n!}{(n-k)!} \\
 P(10,3)=720 
\end{gathered}
$$

- **Cálculo:** P(10,3) = 10!/7! = 720.
- **Dominio en el ejemplo:** n,k ∈ ℤ; 0 ≤ k ≤ n.

Salida esperada:

```akdlang
CALL_LIB AKPROB;

Int Fcc_MAIN() ::
    Psh >> Fcc_PERMUTATION(10, 3) \L;
    ret 0;
::EFcc
```
```output
720
```

### Fcc_BINOMIAL

$$
\begin{gathered}
\Pr(X=k)=\binom nk p^k(1-p)^{n-k} \\
 \binom42(0.5)^4=\frac{6}{16}=0.375 
\end{gathered}
$$

- **Cálculo:** P(X=2) = C(4,2)·0.5²·(1−0.5)² = 6/16 = 0.375.
- **Dominio en el ejemplo:** n,k ∈ ℤ; 0 ≤ k ≤ n ≤ 10⁶; 0 ≤ p ≤ 1.

Salida esperada:

```akdlang
CALL_LIB AKPROB;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BINOMIAL(4, 2, 0.5), 6) \L;
    ret 0;
::EFcc
```
```output
0.375000
```

### Fcc_POISSON

$$
\begin{gathered}
\Pr(X=k)=e^{-\lambda}\frac{\lambda^k}{k!} \\
 e^{-2}\frac{2^3}{3!}\approx0.180447 
\end{gathered}
$$

- **Cálculo:** P(X=3) = e⁻²·2³/3! ≈ 0.180447.
- **Dominio en el ejemplo:** λ ≥ 0; k ∈ ℤ; 0 ≤ k ≤ 10⁶.

Salida esperada:

```akdlang
CALL_LIB AKPROB;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_POISSON(2.0, 3), 6) \L;
    ret 0;
::EFcc
```
```output
0.180447
```

### Fcc_GAUSSIAN

$$
\begin{gathered}
f(x;\mu,\sigma)=\frac{1}{\sigma\sqrt{2\pi}}\exp\left(-\frac{(x-\mu)^2}{2\sigma^2}\right) \\
 f(0;0,1)=\frac1{\sqrt{2\pi}} 
\end{gathered}
$$

- **Cálculo:** f(x;μ,σ) = exp(−(x−μ)²/(2σ²))/(σ√(2π)); f(0;0,1)=1/√(2π) ≈ 0.398942.
- **Dominio en el ejemplo:** x,μ,σ ∈ ℝ; σ > 0.

Salida esperada:

```akdlang
CALL_LIB AKPROB;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_GAUSSIAN(0.0, 0.0, 1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.398942
```
