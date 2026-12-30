# AKODE

[🇺🇸 English](../en/libraries/AKODE.md) · [🇧🇷 Português (Brasil)](AKODE.md) · [🇪🇸 Español](../es-ES/libraries/AKODE.md) · [🇫🇷 Français](../fr-FR/libraries/AKODE.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKODE.md) · [🇯🇵 日本語](../ja-JP/libraries/AKODE.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKODE.md)

Problemas de valor inicial, y' = f(t, y).

| Método | Uma equação | Sistema | Ordem |
|---|---|---|---:|
| Euler | `ODEEULER` | `ODEEULERSYS` | 1 |
| Euler melhorado (Heun) | `ODEHEUN` | `ODEHEUNSYS` | 2 |
| Runge-Kutta clássico | `ODERK4` | `ODERK4SYS` | 4 |
| Dormand-Prince com passo adaptativo | – | `ODEADAPT` | 5 |

- O tempo final pode ser anterior ao inicial.
- `ODEPATH` devolve toda a trajetória, com o tempo na primeira coluna. Uma Matrix tem até 8.192 elementos, então (passos + 1) × (componentes + 1) não pode passar disso.
- Em `ODEADAPT`, a tolerância é o erro por passo, relativo a max(1, |y|). O erro acumulado pode ser maior.
- `ODESTEPS` informa os passos aceitos, e `ODEREFUSED`, os refeitos.

**Limitações.** Os métodos são explícitos. Problemas rígidos pedem passos muito pequenos e podem parar no limite.

**Erros.** Solução que deixa o intervalo de Double, passo menor que a precisão do tempo, limite de passos atingido e derivada com outra dimensão.

[Exemplo executável](../../examples/libraries/akode.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_ODEEULER(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solução em T1 pelo método de Euler |
| `Fcc_ODEHEUN(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solução em T1 pelo método de Euler melhorado |
| `Fcc_ODERK4(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solução em T1 por Runge-Kutta de quarta ordem |
| `Fcc_ODEEULERSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | Sistema pelo método de Euler |
| `Fcc_ODEHEUNSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | Sistema pelo método de Euler melhorado |
| `Fcc_ODERK4SYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | Sistema por Runge-Kutta de quarta ordem |
| `Fcc_ODEPATH(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Matrix | Trajetória por Runge-Kutta: t e estado em cada linha |
| `Fcc_ODEADAPT(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Double Tolerancia, Int Limite)` | Vector | Sistema com passo automático (Dormand-Prince 5(4)) |
| `Fcc_ODESTEPS()` | Int | Passos aceitos na última solução |
| `Fcc_ODEREFUSED()` | Int | Passos refeitos pela última solução adaptativa |
<!-- fim -->

## Exemplos resolvidos

Os métodos de passo fixo aceitam de 1 a 10.000.000 de passos; `ODEADAPT` aceita tolerâncias de `1e-14` a `1`. A matriz de `ODEPATH` deve caber em 8.192 elementos, incluindo a coluna de tempo. A derivada deve ter a mesma dimensão do estado. Os exemplos usam grandezas adimensionais; seis casas decimais são formatação, não garantia de precisão.

### Fcc_ODEEULER

$$
h=\frac12,\quad y_{n+1}=y_n+h y_n,\quad y_2=(1+h)^2=\frac94
$$

Para o problema adimensional de valor inicial $y'=y,\ y(0)=1$, use dois passos iguais de 0 a 1. O valor exato é $e$; os resultados abaixo são aproximações numéricas.

Saída esperada:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Double Fcc_RATE(Double $VR_T, Double $VR_Y) ::
    ret $VR_Y;
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ODEEULER(Fcc_RATE, 0, 1, 1, 2), 6) \L;
    ret 0;
::EFcc
```
```output
2.250000
```

### Fcc_ODEHEUN

$$
h=\frac12,\quad y_{n+1}=y_n\left(1+h+\frac{h^2}{2}\right),\quad y_2=\left(\frac{13}{8}\right)^2=\frac{169}{64}
$$

Para o problema adimensional de valor inicial $y'=y,\ y(0)=1$, use dois passos iguais de 0 a 1. O valor exato é $e$; os resultados abaixo são aproximações numéricas.

Saída esperada:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Double Fcc_RATE(Double $VR_T, Double $VR_Y) ::
    ret $VR_Y;
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ODEHEUN(Fcc_RATE, 0, 1, 1, 2), 6) \L;
    ret 0;
::EFcc
```
```output
2.640625
```

### Fcc_ODERK4

$$
h=\frac12,\quad R(z)=1+z+\frac{z^2}{2}+\frac{z^3}{6}+\frac{z^4}{24},\quad y_2=R(h)^2=\left(\frac{211}{128}\right)^2\approx2.717346
$$

Para o problema adimensional de valor inicial $y'=y,\ y(0)=1$, use dois passos iguais de 0 a 1. O valor exato é $e$; os resultados abaixo são aproximações numéricas.

Saída esperada:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Double Fcc_RATE(Double $VR_T, Double $VR_Y) ::
    ret $VR_Y;
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ODERK4(Fcc_RATE, 0, 1, 1, 2), 6) \L;
    ret 0;
::EFcc
```
```output
2.717346
```

### Fcc_ODEEULERSYS

$$
A=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad h=\frac12,\quad y_2=(I+hA)^2\binom10=\binom{3/4}{-1}
$$

Para o oscilador adimensional $x'=v,\ v'=-x$, parta de $(1,0)$ e avance dois passos iguais até o instante 1. O estado exato é $(\cos 1,-\sin 1)$.

Saída esperada:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Vector Fcc_RATE(Double $VR_T, Vector $VT_Y) ::
    Vector $VT_D[2];
    $VT_D[0] = $VT_Y[1];
    $VT_D[1] = -$VT_Y[0];
    ret $VT_D;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_Y0[2] = {1, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_ODEEULERSYS(Fcc_RATE, 0, $VT_Y0, 1, 2);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
0.750000 -1.000000
```

### Fcc_ODEHEUNSYS

$$
A=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad h=\frac12,\quad y_2=\left(I+hA+\frac{h^2A^2}{2}\right)^2\binom10=\binom{33/64}{-7/8}
$$

Para o oscilador adimensional $x'=v,\ v'=-x$, parta de $(1,0)$ e avance dois passos iguais até o instante 1. O estado exato é $(\cos 1,-\sin 1)$.

Saída esperada:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Vector Fcc_RATE(Double $VR_T, Vector $VT_Y) ::
    Vector $VT_D[2];
    $VT_D[0] = $VT_Y[1];
    $VT_D[1] = -$VT_Y[0];
    ret $VT_D;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_Y0[2] = {1, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_ODEHEUNSYS(Fcc_RATE, 0, $VT_Y0, 1, 2);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
0.515625 -0.875000
```

### Fcc_ODERK4SYS

$$
A=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad h=\frac12,\quad R(Z)=I+Z+\frac{Z^2}{2}+\frac{Z^3}{6}+\frac{Z^4}{24},\quad y_2=R(hA)^2\binom10\approx\binom{0.540588}{-0.841037}
$$

Para o oscilador adimensional $x'=v,\ v'=-x$, parta de $(1,0)$ e avance dois passos iguais até o instante 1. O estado exato é $(\cos 1,-\sin 1)$.

Saída esperada:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Vector Fcc_RATE(Double $VR_T, Vector $VT_Y) ::
    Vector $VT_D[2];
    $VT_D[0] = $VT_Y[1];
    $VT_D[1] = -$VT_Y[0];
    ret $VT_D;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_Y0[2] = {1, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_ODERK4SYS(Fcc_RATE, 0, $VT_Y0, 1, 2);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
0.540588 -0.841037
```

### Fcc_ODEPATH

$$
A=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad R(Z)=I+Z+\frac{Z^2}{2}+\frac{Z^3}{6}+\frac{Z^4}{24},\quad h=\frac12,\quad P_n=(nh,x_n,v_n),\quad y_{n+1}=R(hA)y_n
$$

A trajetória pelo RK4 clássico tem três linhas, incluindo o estado inicial. Exiba tempo, posição e velocidade em cada linha, com seis casas decimais.

Saída esperada:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Vector Fcc_RATE(Double $VR_T, Vector $VT_Y) ::
    Vector $VT_D[2];
    $VT_D[0] = $VT_Y[1];
    $VT_D[1] = -$VT_Y[0];
    ret $VT_D;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_Y0[2] = {1, 0};
    Matrix $VT_R[1][1];
    $VT_R = Fcc_ODEPATH(Fcc_RATE, 0, $VT_Y0, 1, 2);
    Psh >> Fcc_FMTFIXED($VT_R[0][0], 6) >> " " >> Fcc_FMTFIXED($VT_R[0][1], 6) >> " " >> Fcc_FMTFIXED($VT_R[0][2], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1][0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1][1], 6) >> " " >> Fcc_FMTFIXED($VT_R[1][2], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[2][0], 6) >> " " >> Fcc_FMTFIXED($VT_R[2][1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2][2], 6) \L;
    ret 0;
::EFcc
```
```output
0.000000 1.000000 0.000000
0.500000 0.877604 -0.479167
1.000000 0.540588 -0.841037
```

### Fcc_ODEADAPT

$$
x'=v,\quad v'=-x,\quad (x(0),v(0))=(1,0),\quad (x(1),v(1))=(\cos 1,-\sin 1)\approx(0.540302,-0.841471)
$$

O método adaptativo de Dormand–Prince usa tolerância local `1e-10` e limite de 1000 passos. A tolerância não é um limite para o erro global.

Saída esperada:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Vector Fcc_RATE(Double $VR_T, Vector $VT_Y) ::
    Vector $VT_D[2];
    $VT_D[0] = $VT_Y[1];
    $VT_D[1] = -$VT_Y[0];
    ret $VT_D;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_Y0[2] = {1, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_ODEADAPT(Fcc_RATE, 0, $VT_Y0, 1, 1e-10, 1000);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
0.540302 -0.841471
```

### Fcc_ODESTEPS

$$
h=\frac{1-0}{4}=\frac14,\quad N_{\mathrm{accepted}}=4
$$

Após uma solução RK4 bem-sucedida com quatro passos fixos, consulte o contador de passos aceitos.

Saída esperada:

```akdlang
CALL_LIB AKODE;

Double Fcc_RATE(Double $VR_T, Double $VR_Y) ::
    ret $VR_Y;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_ODERK4(Fcc_RATE, 0, 1, 1, 4);
    Psh >> Fcc_ODESTEPS() \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_ODEREFUSED

$$
y'=1,\quad y(0)=0,\quad y(t)=t,\quad N_{\mathrm{retried}}=0
$$

Uma derivada constante não produz erro de truncamento neste exemplo; o método adaptativo não precisa rejeitar passos de tentativa.

Saída esperada:

```akdlang
CALL_LIB AKODE;

Vector Fcc_RATE(Double $VR_T, Vector $VT_Y) ::
    Vector $VT_D[1] = {1};
    ret $VT_D;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_Y0[1] = {0};
    Vector $VT_R[1];
    $VT_R = Fcc_ODEADAPT(Fcc_RATE, 0, $VT_Y0, 1, 1e-8, 1000);
    Psh >> Fcc_ODEREFUSED() \L;
    ret 0;
::EFcc
```
```output
0
```
