# AKPROB

[🇺🇸 English](../../en/libraries/AKPROB.md) · [🇧🇷 Português (Brasil)](../../libraries/AKPROB.md) · [🇪🇸 Español](../../es-ES/libraries/AKPROB.md) · [🇫🇷 Français](AKPROB.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKPROB.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKPROB.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKPROB.md)

Distributions de probabilité.

[Exemple exécutable](../../../examples/estatistica.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_FACTORIAL(Int)` | Int | Factorielle exacte Int64 ; 0&lt;=n&lt;=20 |
| `Fcc_COMBINATION(Int, Int)` | Int | C(n,k) exact Int64, 0&lt;=k&lt;=n ; dépassement refusé |
| `Fcc_PERMUTATION(Int, Int)` | Int | P(n,k) exact Int64, 0&lt;=k&lt;=n ; dépassement refusé |
| `Fcc_BINOMIAL(Int, Int, Double)` | Double | P(X=k) binomiale, 0&lt;=n&lt;=1000000, 0&lt;=k&lt;=n, 0&lt;=p&lt;=1 |
| `Fcc_POISSON(Double, Int)` | Double | P(X=k) de Poisson, lambda>=0, 0&lt;=k&lt;=1000000 |
| `Fcc_GAUSSIAN(Double, Double, Double)` | Double | Densité normale (pas la CDF), écart>0 |
<!-- fim -->

## Exemples détaillés

Chaque programme autonome illustre un dénombrement combinatoire ou une loi de probabilité. Les dénombrements sont des valeurs Int exactes ; les valeurs dépassant la limite d’un entier signé sur 64 bits sont rejetées. Les résultats des lois binomiale et de Poisson sont des probabilités ponctuelles, et non cumulées. Gaussian renvoie une densité de probabilité, pas une probabilité ni une fonction de répartition. Ici, x, μ et σ sont sans unité ; si x possède une unité physique, μ et σ ont la même unité et la densité a l’unité inverse. Les entrées en virgule flottante doivent être finies ; les six décimales constituent un format d’affichage, pas une garantie de précision.

### Fcc_FACTORIAL

$$
\begin{gathered}
n!=\prod_{k=1}^n k \\
5!=120 
\end{gathered}
$$

- **Calcul:** 5! = 5·4·3·2·1 = 120.
- **Domaine de l’exemple:** n ∈ ℤ; 0 ≤ n ≤ 20.

Sortie attendue:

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

- **Calcul:** C(10,3) = 10!/(3!·7!) = 120.
- **Domaine de l’exemple:** n,k ∈ ℤ; 0 ≤ k ≤ n.

Sortie attendue:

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

- **Calcul:** P(10,3) = 10!/7! = 720.
- **Domaine de l’exemple:** n,k ∈ ℤ; 0 ≤ k ≤ n.

Sortie attendue:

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

- **Calcul:** P(X=2) = C(4,2)·0.5²·(1−0.5)² = 6/16 = 0.375.
- **Domaine de l’exemple:** n,k ∈ ℤ; 0 ≤ k ≤ n ≤ 10⁶; 0 ≤ p ≤ 1.

Sortie attendue:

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

- **Calcul:** P(X=3) = e⁻²·2³/3! ≈ 0.180447.
- **Domaine de l’exemple:** λ ≥ 0; k ∈ ℤ; 0 ≤ k ≤ 10⁶.

Sortie attendue:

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

- **Calcul:** f(x;μ,σ) = exp(−(x−μ)²/(2σ²))/(σ√(2π)); f(0;0,1)=1/√(2π) ≈ 0.398942.
- **Domaine de l’exemple:** x,μ,σ ∈ ℝ; σ > 0.

Sortie attendue:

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
