# AKFLUX

[🇺🇸 English](../en/libraries/AKFLUX.md) · [🇧🇷 Português (Brasil)](AKFLUX.md) · [🇪🇸 Español](../es-ES/libraries/AKFLUX.md) · [🇫🇷 Français](../fr-FR/libraries/AKFLUX.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKFLUX.md) · [🇯🇵 日本語](../ja-JP/libraries/AKFLUX.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKFLUX.md)

Derivadas, integrais e interpolação. O contrato de cada método está em [AKFLUX.md](../../AKFLUX.md).

[Exemplo executável](../../examples/akflux.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_LAGRANGE(Vector X, Vector Y, Double XQ)` | Double | Interpolação polinomial global com 2 a 256 nós, sem extrapolação |
| `Fcc_INTERPLIN(Vector X, Vector Y, Double XQ)` | Double | Interpolação linear em X estritamente crescente, sem extrapolação |
| `Fcc_DERIV(Str, Number, Number)` | Double | Derivada central com nome literal de função Double(Double) |
| `Fcc_SIMPSON(Str, Number, Number, Int)` | Double | Simpson composto com nome literal de função Double(Double) |
| `Fcc_TRAPEZOID(Str, Number, Number, Int)` | Double | Trapézios compostos com nome literal de função Double(Double) |
<!-- fim -->

## Exemplos resolvidos

### Fcc_LAGRANGE

$$
\begin{gathered}
P(q)=\sum_{i=1}^{n}y_i\prod_{j\ne i}\frac{q-x_j}{x_i-x_j}\\
P(1.5)=0\cdot(-0.125)+1\cdot0.75+4\cdot0.375=2.25
\end{gathered}
$$

- **Domínio no exemplo:** Dois vetores de mesmo tamanho, de 2 a 256 nós finitos com abscissas estritamente crescentes; a consulta deve estar dentro do intervalo. A fórmula usa a base de Lagrange.

Saída esperada:

```akdlang
CALL_LIB AKFLUX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {0, 1, 2};
    Vector $VT_Y[3] = {0, 1, 4};
    Psh >> Fcc_FMTFIXED(Fcc_LAGRANGE($VT_X, $VT_Y, 1.5), 6) \L;
    ret 0;
::EFcc
```
```output
2.250000
```

### Fcc_INTERPLIN

$$
\begin{gathered}
L(q)=y_i+\frac{q-x_i}{x_{i+1}-x_i}(y_{i+1}-y_i)\\
L(1.5)=1+\frac{1.5-1}{2-1}(4-1)=2.5
\end{gathered}
$$

- **Domínio no exemplo:** Vetores de mesmo tamanho, de 2 a 8.192 pontos finitos com abscissas estritamente crescentes; não há extrapolação. A consulta fica entre 1 e 2.

Saída esperada:

```akdlang
CALL_LIB AKFLUX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {0, 1, 2};
    Vector $VT_Y[3] = {0, 1, 4};
    Psh >> Fcc_FMTFIXED(Fcc_INTERPLIN($VT_X, $VT_Y, 1.5), 6) \L;
    ret 0;
::EFcc
```
```output
2.500000
```

### Fcc_DERIV

$$
\begin{gathered}
D_h f(x)=\frac{f(x+h)-f(x-h)}{2h}\\
f(x)=x^2,\quad D_{0.125}f(2)=\frac{2.125^2-1.875^2}{0.25}=4
\end{gathered}
$$

- **Domínio no exemplo:** Passo h positivo; os valores amostrados devem ser finitos. A aproximação utiliza diferença central; se os pontos representáveis diferirem dos ideais, utiliza-se a distância efetiva.

Saída esperada:

```akdlang
CALL_LIB AKFLUX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_DERIV("Fcc_QUAD", 2, 0.125), 6) \L;
    ret 0;
::EFcc

Double Fcc_QUAD(Double $VR_X) ::
    ret $VR_X * $VR_X;
::EFcc
```
```output
4.000000
```

### Fcc_SIMPSON

$$
\begin{gathered}
h=\frac{b-a}{n},\quad x_i=a+ih,\quad n=2m\\
S_n=\frac h3\left(f(x_0)+4\sum_{j=1}^{m}f(x_{2j-1})+2\sum_{j=1}^{m-1}f(x_{2j})+f(x_n)\right)\\
f(x)=x^2,\quad S_2=\frac{0.5}{3}(0+4\cdot0.25+1)=\frac13
\end{gathered}
$$

- **Domínio no exemplo:** O número de subintervalos n deve ser par, de 2 a 1.000.000; todas as amostras devem ser finitas. A regra de Simpson é exata para essa quadrática em aritmética exata; o resultado exibido é arredondado.

Saída esperada:

```akdlang
CALL_LIB AKFLUX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SIMPSON("Fcc_QUAD", 0, 1, 2), 6) \L;
    ret 0;
::EFcc

Double Fcc_QUAD(Double $VR_X) ::
    ret $VR_X * $VR_X;
::EFcc
```
```output
0.333333
```

### Fcc_TRAPEZOID

$$
\begin{gathered}
h=\frac{b-a}{n},\quad x_i=a+ih\\
T_n=h\left(\frac{f(x_0)+f(x_n)}2+\sum_{i=1}^{n-1}f(x_i)\right)\\
f(x)=x^2,\quad T_2=0.5(0.5+0.25)=0.375
\end{gathered}
$$

- **Domínio no exemplo:** O número de subintervalos n é um inteiro de 1 a 1.000.000; todas as amostras devem ser finitas. O resultado pela regra dos trapézios é uma aproximação, não a integral exata 1/3.

Saída esperada:

```akdlang
CALL_LIB AKFLUX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TRAPEZOID("Fcc_QUAD", 0, 1, 2), 6) \L;
    ret 0;
::EFcc

Double Fcc_QUAD(Double $VR_X) ::
    ret $VR_X * $VR_X;
::EFcc
```
```output
0.375000
```
