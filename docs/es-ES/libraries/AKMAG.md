# AKMAG

[🇺🇸 English](../../en/libraries/AKMAG.md) · [🇧🇷 Português (Brasil)](../../libraries/AKMAG.md) · [🇪🇸 Español](AKMAG.md) · [🇫🇷 Français](../../fr-FR/libraries/AKMAG.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKMAG.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKMAG.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKMAG.md)

Enteros y fracciones exactos, de hasta 16384 bits, mediante GMP. Consulte también el [README](../libraries.md#akmag) (documento original).

[Ejemplo ejecutable](../../../examples/precisao.akdl) · [Todas las bibliotecas](../libraries.md)

## Límite de tamaño

Un BigInt tiene hasta 16384 bits, como máximo 4933 dígitos. Un resultado mayor termina el programa con `limite de precisao AKMAG excedido`. Las funciones de teoría de números y combinatoria comprueban el tamaño antes de calcular o, cuando el resultado es un producto de muchos factores, en cada factor. Así, un argumento enorme no consume memoria: `Fcc_BIGPERMUTATION(9223372036854775807, 9223372036854775807)` se detiene en aproximadamente un milisegundo.

Las diez funciones a partir de `BIGFIBONACCI` no reservan el nombre. Un programa que ya tiene una `Fcc_BIGSQRT` sigue utilizando la suya.

## Teoría de números y combinatoria

Un argumento fuera del dominio termina el programa con error.

| Función | Dominio | En los límites |
|---|---|---|
| `Fcc_BIGFIBONACCI` | N de 0 a 23601 | El término 23602 no cabe |
| `Fcc_BIGCATALAN` | N de 0 a 8202 | El número 8203 no cabe |
| `Fcc_BIGCOMBINATION`, `Fcc_BIGPERMUTATION` | 0 <= K <= N | Con K = 0, da 1. El mayor resultado depende de N y de K |
| `Fcc_BIGLCM` | Todos | Signo ignorado. Con cero, da 0 |
| `Fcc_BIGSQRT` | N a partir de 0 | Redondea hacia abajo: la raíz de 10 es 3 |
| `Fcc_BIGMODPOW` | Exponente a partir de 0 y módulo mayor que cero | Admite base negativa. Módulo 1 da 0. Base 0 con exponente 0 da 1 |
| `Fcc_BIGMODINV` | Módulo mayor que 1, sin factor común con N | Admite N negativo |
| `Fcc_BIGISPRIME` | Todos | Negativos, 0 y 1 dan 0 |
| `Fcc_BIGNEXTPRIME` | Todos | Para N menor que 2, da 2 |

```akdl
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGFIBONACCI(100) \L;                                               // 354224848179261915075
    Psh >> Fcc_BIGMODPOW(Fcc_BIGINT("2"), Fcc_BIGINT("10"), Fcc_BIGINT("1000")) \L; // 24
    Psh >> Fcc_BIGNEXTPRIME(Fcc_BIGINT("7")) \L;                                    // 11
    ret 0;
::EFcc
```

## Números primos

`Fcc_BIGISPRIME` devuelve un Int con el grado de certeza:

| Resultado | Significado |
|---|---|
| 0 | Compuesto, o menor que 2. Es siempre cierto |
| 1 | Probablemente primo. No es una demostración |
| 2 | Primo, con demostración. Vale para todo N menor que 2^64 |

A partir de 2^64, la prueba es Baillie-PSW, seguida de una ronda de Miller-Rabin con una base pseudoaleatoria que se repite para el mismo N. No se conoce ningún compuesto que supere Baillie-PSW, pero tampoco hay demostración de que no exista. Por eso la respuesta es 1. Para saber solo si es primo, compare con `> 0`, no con `== 1`.

`Fcc_BIGNEXTPRIME` utiliza el mismo tipo de prueba: el resultado menor que 2^64 es primo con certeza, y por encima es un probable primo. Todo número omitido es compuesto.

El tiempo crece deprisa con el tamaño. `Fcc_BIGNEXTPRIME` prueba varios candidatos: una medición histórica registró fracciones de segundo con 2048 bits y una búsqueda a partir de un número de 16384 bits tardó casi 15 minutos; los tiempos dependen de la entrada y del entorno. Allí la búsqueda también puede terminar en el error de límite, si no hay otro primo que quepa.

## Criptografía

**No utilice `Fcc_BIGMODPOW` con claves secretas.** El tiempo de cálculo depende del exponente y de los otros números, y quien mida ese tiempo puede descubrir la clave. La misma precaución se aplica a `Fcc_BIGMODINV` y a las demás funciones de AKMAG, que tampoco tienen tiempo constante. Además, los valores permanecen en memoria hasta la recolección y no se borran.

Las funciones sirven para estudio, para datos públicos y para cálculos en los que el tiempo no revela nada. Para proteger datos, utilice [AKCRYPTO](AKCRYPTO.md).

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_BIGINT(Str)` | BigInt | Entero exacto a partir de un texto |
| `Fcc_BIGADD(BigInt, BigInt)` | BigInt | Suma entera exacta |
| `Fcc_BIGSUB(BigInt, BigInt)` | BigInt | Resta entera exacta |
| `Fcc_BIGMUL(BigInt, BigInt)` | BigInt | Producto entero exacto |
| `Fcc_BIGQUOT(BigInt, BigInt)` | BigInt | Cociente entero truncado |
| `Fcc_BIGMOD(BigInt, BigInt)` | BigInt | Resto entero |
| `Fcc_BIGPOW(BigInt, Int)` | BigInt | Potencia entera no negativa |
| `Fcc_BIGGCD(BigInt, BigInt)` | BigInt | Máximo común divisor |
| `Fcc_BIGCMP(BigInt, BigInt)` | Int | Comparación entera -1, 0, 1 |
| `Fcc_BIGFACT(Int)` | BigInt | Factorial exacto |
| `Fcc_BIGRAT(Str)` | BigRat | Racional exacto a partir de un decimal o fracción en texto |
| `Fcc_RATFROM(BigInt, BigInt)` | BigRat | Racional a partir de dos BigInt |
| `Fcc_RATADD(BigRat, BigRat)` | BigRat | Suma racional exacta |
| `Fcc_RATSUB(BigRat, BigRat)` | BigRat | Resta racional exacta |
| `Fcc_RATMUL(BigRat, BigRat)` | BigRat | Producto racional exacto |
| `Fcc_RATDIV(BigRat, BigRat)` | BigRat | División racional exacta |
| `Fcc_RATCMP(BigRat, BigRat)` | Int | Comparación racional -1, 0, 1 |
| `Fcc_BIGDECIMAL(BigRat, Int)` | Str | Decimal con decimales explícitos y redondeo de empates al par |
| `Fcc_RATNUM(BigRat)` | BigInt | Numerador reducido |
| `Fcc_RATDEN(BigRat)` | BigInt | Denominador positivo reducido |
| `Fcc_BIGFIBONACCI(Int N)` | BigInt | Término N exacto de la sucesión de Fibonacci, con N de 0 a 23601 |
| `Fcc_BIGLCM(BigInt A, BigInt B)` | BigInt | Mínimo común múltiplo, nunca negativo. Con cero, da cero |
| `Fcc_BIGISPRIME(BigInt N)` | Int | 0 si N es compuesto o menor que 2, 1 si es probablemente primo, 2 si está demostrado que es primo |
| `Fcc_BIGNEXTPRIME(BigInt N)` | BigInt | Siguiente primo probable, mayor que N |
| `Fcc_BIGMODPOW(BigInt Base, BigInt Expoente, BigInt Modulo)` | BigInt | Resto de Base elevada a Expoente, de 0 a Modulo-1. No utilizar con claves secretas |
| `Fcc_BIGMODINV(BigInt N, BigInt Modulo)` | BigInt | Inverso de N en el módulo, de 1 a Modulo-1. Exige números coprimos |
| `Fcc_BIGSQRT(BigInt N)` | BigInt | Raíz cuadrada entera, redondeada hacia abajo |
| `Fcc_BIGCOMBINATION(Int N, Int K)` | BigInt | Combinaciones exactas de N elementos tomados de K en K, con 0&lt;=K&lt;=N |
| `Fcc_BIGPERMUTATION(Int N, Int K)` | BigInt | Variaciones exactas sin repetición de N elementos tomados de K en K, con 0&lt;=K&lt;=N |
| `Fcc_BIGCATALAN(Int N)` | BigInt | Número de Catalan exacto de orden N, con N de 0 a 8202 |
<!-- fim -->

## Ejemplos resueltos

Estos ejemplos abarcan las 30 funciones de AKMAG. Cada programa es independiente y emplea aritmética entera o racional exacta, sin unidades. La magnitud de BigInt, el numerador reducido y el denominador positivo de BigRat están limitados a 16 384 bits cada uno. Los valores sin inicializar, las entradas no válidas, la división por cero y los resultados que superan el tamaño admitido provocan un error de ejecución. Fcc_BIGDECIMAL devuelve texto redondeado al número de decimales solicitado, no una fracción exacta cuando es necesario redondear. Las pruebas de primalidad tienen los grados de certeza descritos anteriormente. Aquí la aritmética modular utiliza únicamente valores públicos, no claves secretas. Las salidas esperadas se deducen de los cálculos mostrados.

### Fcc_BIGINT

$$
2^{63}=9223372036854775808
$$

- **Cálculo:** 2⁶³ = 9223372036854775808.
- **Dominio y límites:** Texto de un entero decimal con signo opcional, sin espacios ni notación exponencial.

Salida esperada:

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

- **Cálculo:** (2⁶³ − 1) + 1 = 2⁶³.
- **Dominio y límites:** a,b ∈ ℤ.

Salida esperada:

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

- **Cálculo:** 10²⁰ − 1 = 99999999999999999999.
- **Dominio y límites:** a,b ∈ ℤ.

Salida esperada:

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

- **Cálculo:** 10¹⁰ · 10¹⁰ = 10²⁰.
- **Dominio y límites:** a,b ∈ ℤ.

Salida esperada:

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

- **Cálculo:** trunc(−17/5) = −3.
- **Dominio y límites:** a,b ∈ ℤ; b ≠ 0. Cociente truncado hacia cero.

Salida esperada:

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

- **Cálculo:** −17 − 5·(−3) = −2.
- **Dominio y límites:** a,b ∈ ℤ; b ≠ 0. Resto de la división truncada, con el signo del dividendo cuando no es cero.

Salida esperada:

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

- **Cálculo:** 2⁶⁴ = 18446744073709551616.
- **Dominio y límites:** a ∈ ℤ; e ∈ ℤ; 0 ≤ e ≤ 16384.

Salida esperada:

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

- **Cálculo:** gcd(48,18) = gcd(18,12) = gcd(12,6) = 6.
- **Dominio y límites:** a,b ∈ ℤ.

Salida esperada:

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

- **Cálculo:** 10 < 20 ⇒ −1.
- **Dominio y límites:** a,b ∈ ℤ. Resultado −1, 0 o 1 según el orden de los valores.

Salida esperada:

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

- **Cálculo:** 30! = ∏ₖ₌₁³⁰ k = 265252859812191058636308480000000.
- **Dominio y límites:** 0 ≤ n ≤ 1754 cabe; 1755! supera el límite de bits. La validación de entrada rechaza n fuera de 0…2000.

Salida esperada:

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

- **Cálculo:** 0.125 = 125/1000 = 1/8.
- **Dominio y límites:** Texto de un entero decimal, decimal finito o fracción, con signo opcional y punto decimal '.'; denominador distinto de cero.

Salida esperada:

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

- **Cálculo:** 6/(−8) = −3/4.
- **Dominio y límites:** a,b ∈ ℤ; b ≠ 0.

Salida esperada:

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

- **Cálculo:** 1/3 + 1/6 = 3/6 = 1/2.
- **Dominio y límites:** a,b ∈ ℚ.

Salida esperada:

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

- **Cálculo:** 5/6 − 1/4 = (10−3)/12 = 7/12.
- **Dominio y límites:** a,b ∈ ℚ.

Salida esperada:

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

- **Cálculo:** (2/3)·(9/10) = 18/30 = 3/5.
- **Dominio y límites:** a,b ∈ ℚ.

Salida esperada:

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

- **Cálculo:** (3/4)/(2/5) = (3/4)·(5/2) = 15/8.
- **Dominio y límites:** a,b ∈ ℚ; b ≠ 0.

Salida esperada:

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

- **Cálculo:** 2·4 = 8 < 9 = 3·3 ⇒ −1.
- **Dominio y límites:** a,b ∈ ℚ. Resultado −1, 0 o 1 según el orden de los valores.

Salida esperada:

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

- **Cálculo:** 1/8 = 0.125 → 0.12.
- **Dominio y límites:** x ∈ ℚ; d ∈ ℤ. 0 ≤ d ≤ 4096 decimales; en caso de empate, se redondea al último dígito par más cercano, aquí 2.

Salida esperada:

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

- **Cálculo:** −6/8 = −3/4 ⇒ −3.
- **Dominio y límites:** x ∈ ℚ.

Salida esperada:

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

- **Cálculo:** −6/8 = −3/4 ⇒ 4.
- **Dominio y límites:** x ∈ ℚ.

Salida esperada:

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

- **Cálculo:** F₀=0, F₁=1, Fₙ=Fₙ₋₁+Fₙ₋₂ ⇒ F₁₀=55.
- **Dominio y límites:** n ∈ ℤ; 0 ≤ n ≤ 23601.

Salida esperada:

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

- **Cálculo:** lcm(12,18) = |12·18|/gcd(12,18) = 36.
- **Dominio y límites:** a,b ∈ ℤ. Si cualquiera de los argumentos es cero, el resultado es 0; de lo contrario, el mínimo común múltiplo no es negativo.

Salida esperada:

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

- **Cálculo:** √97 < 10; 97 mod 2 = 1, mod 3 = 1, mod 5 = 2, mod 7 = 6 ⇒ 2.
- **Dominio y límites:** n ∈ ℤ. Para n ≤ 1 el resultado es 0; 2 indica primo demostrado y 1, probablemente primo.

Salida esperada:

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

- **Cálculo:** 13 < 14 < 15 < 16 < 17; 14=2·7, 15=3·5, 16=2⁴; 17.
- **Dominio y límites:** n ∈ ℤ. El siguiente candidato a primo es estrictamente mayor que n; para n < 2 el resultado es 2. Para valores grandes, consulte la advertencia sobre la certeza anterior.

Salida esperada:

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

- **Cálculo:** 2¹⁰ mod 1000 = 1024 mod 1000 = 24.
- **Dominio y límites:** a,e,m ∈ ℤ; e ≥ 0; m > 0.

Salida esperada:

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

- **Cálculo:** 3·4 = 12 ≡ 1 (mod 11).
- **Dominio y límites:** a,m ∈ ℤ; m > 1; gcd(a,m)=1.

Salida esperada:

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

- **Cálculo:** 3² ≤ 10 < 4² ⇒ ⌊√10⌋ = 3.
- **Dominio y límites:** n ∈ ℤ; n ≥ 0.

Salida esperada:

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

- **Cálculo:** C(10,3) = 10!/(3!·7!) = 120.
- **Dominio y límites:** n,k ∈ ℤ; 0 ≤ k ≤ n ≤ 2⁶³−1.

Salida esperada:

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

- **Cálculo:** P(10,3) = 10!/7! = 10·9·8 = 720.
- **Dominio y límites:** n,k ∈ ℤ; 0 ≤ k ≤ n ≤ 2⁶³−1.

Salida esperada:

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

- **Cálculo:** C₄ = (1/5)·C(8,4) = 70/5 = 14.
- **Dominio y límites:** n ∈ ℤ; 0 ≤ n ≤ 8202.

Salida esperada:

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
