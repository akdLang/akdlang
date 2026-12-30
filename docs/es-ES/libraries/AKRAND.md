# AKRAND

[🇺🇸 English](../../en/libraries/AKRAND.md) · [🇧🇷 Português (Brasil)](../../libraries/AKRAND.md) · [🇪🇸 Español](AKRAND.md) · [🇫🇷 Français](../../fr-FR/libraries/AKRAND.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKRAND.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKRAND.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKRAND.md)

Números pseudoaleatorios reproducibles a partir de una semilla. No sirven para seguridad: utilice `RANDOMHEX`, de [AKCRYPTO](AKCRYPTO.md).

[Ejemplo ejecutable](../../../examples/montecarlo.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_SEED(Int)` | Int | Define la semilla; devuelve Int 0 |
| `Fcc_RANDOM()` | Double | Double uniforme en [0,1) |
| `Fcc_RANDINT(Int, Int)` | Int | Int uniforme en [a,b], inclusivo, incluso todo Int64 |
| `Fcc_UNIFORM(Double, Double)` | Double | Double en [a,b); si son iguales, devuelve a |
| `Fcc_NORMAL(Double, Double)` | Double | Muestra normal; desviación >=0, si es cero devuelve la media |
| `Fcc_SHUFFLE(Vector)` | Vector | Nuevo vector barajado, sin cambiar el original |
<!-- fim -->

## Ejemplos resueltos

Cada programa comprueba una propiedad determinista en lugar de presuponer una secuencia aleatoria concreta. Muestra 1 si se cumple la propiedad y 0 en caso contrario. Una semilla fija permite reproducir la secuencia con la misma implementación, pero no garantiza la reproducción entre versiones. Estas pruebas no validan la calidad de la distribución ni la seguridad criptográfica.

### Fcc_SEED

$$
R_1(s)=R_2(s),\quad s=42
$$

- **Cálculo:** R₁ = R₂ (seed = 42).
- **Dominio del ejemplo:** Semilla entera; la función devuelve 0.

Salida esperada:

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
- **Dominio del ejemplo:** Valor uniforme en [0,1).

Salida esperada:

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
- **Dominio del ejemplo:** Límites enteros a ≤ b, ambos incluidos.

Salida esperada:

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
- **Dominio del ejemplo:** Límites finitos a ≤ b; si son iguales, devuelve a.

Salida esperada:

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
- **Dominio del ejemplo:** Media y desviación típica finitas, σ ≥ 0; si σ=0, devuelve la media.

Salida esperada:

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
- **Dominio del ejemplo:** El vector devuelto es una permutación; la entrada no se modifica.

Salida esperada:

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
