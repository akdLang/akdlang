# AKRAND

[🇺🇸 English](../en/libraries/AKRAND.md) · [🇧🇷 Português (Brasil)](AKRAND.md) · [🇪🇸 Español](../es-ES/libraries/AKRAND.md) · [🇫🇷 Français](../fr-FR/libraries/AKRAND.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKRAND.md) · [🇯🇵 日本語](../ja-JP/libraries/AKRAND.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKRAND.md)

Números pseudoaleatórios reproduzíveis a partir de uma semente. Não servem para segurança: use `RANDOMHEX`, da [AKCRYPTO](AKCRYPTO.md).

[Exemplo executável](../../examples/montecarlo.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_SEED(Int)` | Int | Define semente; retorna Int 0 |
| `Fcc_RANDOM()` | Double | Double uniforme em [0,1) |
| `Fcc_RANDINT(Int, Int)` | Int | Int uniforme em [a,b], inclusivo, inclusive todo Int64 |
| `Fcc_UNIFORM(Double, Double)` | Double | Double em [a,b); se iguais, retorna a |
| `Fcc_NORMAL(Double, Double)` | Double | Amostra normal; desvio >=0, se zero retorna média |
| `Fcc_SHUFFLE(Vector)` | Vector | Novo vetor embaralhado, sem alterar original |
<!-- fim -->

## Exemplos resolvidos

Cada programa verifica uma propriedade determinística, sem pressupor uma sequência aleatória específica. Exibe 1 se a propriedade for satisfeita e 0 caso contrário. Uma semente fixa permite reproduzir a sequência na mesma implementação, mas não garante a reprodução entre versões. Esses testes não validam a qualidade da distribuição nem a segurança criptográfica.

### Fcc_SEED

$$
R_1(s)=R_2(s),\quad s=42
$$

- **Cálculo:** R₁ = R₂ (seed = 42).
- **Domínio no exemplo:** Semente inteira; a função retorna 0.

Saída esperada:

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

- **Cálculo:** 0 ≤ x < 1.
- **Domínio no exemplo:** Valor uniforme em [0,1).

Saída esperada:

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

- **Cálculo:** 3 ≤ k ≤ 7; k ∈ ℤ.
- **Domínio no exemplo:** Limites inteiros a ≤ b, ambos inclusivos.

Saída esperada:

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

- **Cálculo:** 2 ≤ x < 5; U(2,2)=2.
- **Domínio no exemplo:** Limites finitos a ≤ b; quando iguais, retorna a.

Saída esperada:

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

- **Cálculo:** σ=0 ⇒ X=μ=4.
- **Domínio no exemplo:** Média finita e desvio padrão finito σ ≥ 0; se σ=0, retorna a média.

Saída esperada:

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

- **Cálculo:** sort(Y)=[1,2,3]; X=[1,2,3].
- **Domínio no exemplo:** O vetor retornado é uma permutação; a entrada permanece inalterada.

Saída esperada:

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
