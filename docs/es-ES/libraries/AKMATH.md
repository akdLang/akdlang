# AKMATH

[🇺🇸 English](../../en/libraries/AKMATH.md) · [🇧🇷 Português (Brasil)](../../libraries/AKMATH.md) · [🇪🇸 Español](AKMATH.md) · [🇫🇷 Français](../../fr-FR/libraries/AKMATH.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKMATH.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKMATH.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKMATH.md)

Funciones matemáticas elementales sobre Int y Double. Los ángulos se expresan en radianes y `PI` es una constante del lenguaje.

[Ejemplo ejecutable](../../../examples/calculo.akdl) · [Todas las bibliotecas](../libraries.md)

## Redondear y truncar

| Necesito | Utilice |
|---|---|
| Número con N decimales, para continuar el cálculo | `Fcc_ROUND(Valor, N)` |
| Texto con N decimales, para mostrar | `Fcc_FMTFIXED(Valor, N)`, de AKFORMAT |
| Entero más próximo | `Fcc_ROUNDINT(Valor)`, de AKCONVERT |
| Eliminar la parte decimal | `Int(Valor)` |
| Eliminar la parte decimal sin salir de Double, incluso fuera del intervalo de Int | `Fcc_TRUNC(Valor)` |
| Solo la parte decimal | `Fcc_FRAC(Valor)` |
| Dinero exacto | Céntimos como Int y `Fcc_FMTMONEY`, o BigRat |

`Fcc_ROUND` decide según el valor binario exacto, al igual que `Fcc_FMTFIXED`. Por eso 2.675 se convierte en 2.67: el Double más próximo a 2.675 está un poco por debajo de él.

Las funciones añadidas después de las 14 primeras, a partir de `ROUND`, no reservan el nombre. Un programa que ya tiene una `Fcc_ROUND` sigue utilizando la suya.

## Dominios y valores especiales

Una función que devuelve Double no termina el programa por causa del valor: fuera del dominio el resultado es NaN, y un resultado demasiado grande es infinito. `Fcc_SIGN` devuelve Int, que no representa NaN, y por eso termina con error cuando recibe uno. Dentro de un método de AKSOLVER o AKFLUX, también se aplican las reglas de subdesbordamiento (underflow) y de valores finitos del método.

| Función | NaN cuando | En los límites |
|---|---|---|
| `Fcc_CBRT` | Nunca, excepto si recibe NaN | Admite negativos: -8 da -2 |
| `Fcc_NROOT` | Orden menor que 1, o valor negativo con orden par | El orden impar admite negativos: la raíz quinta de -32 es -2 |
| `Fcc_LOG2` | Valor negativo | Cero da -infinito, como en `Fcc_LN` |
| `Fcc_LOGBASE` | Valor negativo, o base menor o igual a 0, igual a 1 o infinita | Cero da -infinito con base mayor que 1 y +infinito con base menor |
| `Fcc_LOG1P` | Valor menor que -1 | -1 da -infinito |
| `Fcc_FRAC` | Valor infinito | Mantiene el signo: -2.75 da -0.75 |
| `Fcc_HYPOT` | Un lado es NaN y el otro no es infinito | Un lado infinito da infinito |
| `Fcc_SINH`, `Fcc_COSH`, `Fcc_EXPM1` | Nunca, excepto si recibe NaN | Infinito cuando el resultado no cabe en Double |
| `Fcc_ACOSH` | Valor menor que 1 | 1 da 0 |
| `Fcc_ATANH` | Valor fuera de -1 a 1 | -1 y 1 dan -infinito y +infinito |
| `Fcc_HARMONIC` | N negativo | 0 da 0 |

**Precisión:** cerca de cero, prefiera `Fcc_LOG1P(X)` a `Fcc_LN(1+X)`, `Fcc_EXPM1(X)` a `Fcc_EXP(X)-1` y las funciones hiperbólicas a las fórmulas con `Fcc_EXP`. Las fórmulas pierden dígitos por cancelación. Las pruebas comprueban las funciones con un margen relativo de 1e-15 frente a valores calculados con 60 dígitos.

## Números enteros

Las funciones de teoría de números trabajan con Int y son exactas. Un Int no tiene un valor que signifique «fuera del dominio»; por eso un argumento no válido o un resultado que no cabe termina el programa con error. Las que devuelven Bool responden FALSE.

`Fcc_PRIMES`, `Fcc_DIVISORS` y `Fcc_PRIMEFACTORS` rellenan un array Int del programa y devuelven la cantidad. Las demás posiciones no cambian. Si los resultados no caben, el programa termina con error, que indica cuántos son. Nunca hay una lista parcial.

```akdl
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_F[62];
    Int $VR_N = Fcc_PRIMEFACTORS(360, $VR_F);
    FOR Int $VR_I = 0; $VR_I < $VR_N; $VR_I++ ::
        Psh >> $VR_F[$VR_I] >> " ";
    ::EFOR
    ret 0;
::EFcc
```

| Función | Tamaño que siempre basta |
|---|---|
| `Fcc_PRIMEFACTORS` | 62 |
| `Fcc_DIVISORS` | 103680, para cualquier Int; 1344, para números hasta mil millones |
| `Fcc_PRIMES` | La cantidad de números del intervalo. De 1 a 1.000.000, hay 78.498 primos |

| Función | Límites |
|---|---|
| `Fcc_ISPRIME` | Miller-Rabin con bases que demuestran el resultado en todo el intervalo de Int. No es probabilístico |
| `Fcc_PRIMES` | Hasta 10.000.000 de números por llamada, con Inicio menor o igual a Fim. Divida un intervalo mayor en partes |
| `Fcc_PRIMEFACTORS`, `Fcc_DIVISORS`, `Fcc_TOTIENT` | Número mayor que cero |
| `Fcc_GCD`, `Fcc_LCM` | El resultado nunca es negativo. `Fcc_GCD(0, 0)` es 0 |
| `Fcc_MODPOW` | Exponente a partir de 0 y módulo mayor que 0. Admite base negativa |
| `Fcc_MODINV` | Módulo mayor que 1 y números coprimos |

**Seguridad:** `Fcc_MODPOW` y `Fcc_MODINV` no sirven para criptografía. El tiempo de ejecución depende de los valores y puede revelar una clave, y 63 bits son pocos. Utilice [AKCRYPTO](AKCRYPTO.md).

## Sucesiones

Las sucesiones empiezan en el índice 0. Las que devuelven Int son exactas. Un índice negativo o un término que no cabe en Int termina el programa con error.

| Función | Primeros términos | Mayor índice |
|---|---|---:|
| `Fcc_FIBONACCI` | 0, 1, 1, 2, 3, 5 | 92 |
| `Fcc_LUCAS` | 2, 1, 3, 4, 7, 11 | 90 |
| `Fcc_TRIBONACCI` | 0, 0, 1, 1, 2, 4 | 74 |
| `Fcc_PELL` | 0, 1, 2, 5, 12, 29 | 50 |
| `Fcc_CATALAN` | 1, 1, 2, 5, 14, 42 | 35 |
| `Fcc_BELL` | 1, 1, 2, 5, 15, 52 | 25 |
| `Fcc_TRIANGULAR` | 0, 1, 3, 6, 10, 15 | 4294967295 |

`Fcc_FIBONACCI_RANGE` elige los términos por su **valor** y `Fcc_FIBONACCI_TERMS`, por su **índice**. Las dos incluyen los extremos, rellenan un array Int del programa y devuelven la cantidad, como `Fcc_PRIMES`. Un array de 93 posiciones siempre basta. Si es menor de lo necesario, el programa termina con un error que indica cuántos términos hay. El primer límite debe ser menor o igual al segundo: un intervalo invertido también termina con error.

```akdl
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_F[93];
    Int $VR_N = Fcc_FIBONACCI_RANGE(0, 1000, $VR_F);
    FOR Int $VR_I = 0; $VR_I < $VR_N; $VR_I++ ::
        Psh >> $VR_F[$VR_I] >> " ";
    ::EFOR
    ret 0;
::EFcc
```

El término 1 aparece dos veces, en los índices 1 y 2, y `Fcc_FIBONACCI_RANGE` mantiene ambos. El intervalo de valores puede comenzar en un negativo y puede no contener ningún término: en ese caso, la cantidad es 0. `Fcc_ISFIBONACCI` responde FALSE para negativos.

`Fcc_HARMONIC` devuelve Double y admite cualquier N a partir de 0, en tiempo constante. Hasta 64, suma los términos. Por encima, utiliza la serie de Euler-Maclaurin.

## Funciones especiales

Siguen la regla de las funciones que devuelven Double: NaN fuera del dominio e infinito cuando la función tiende a infinito o el resultado no cabe. NaN como argumento da NaN.

| Función | NaN cuando | En los límites |
|---|---|---|
| `Fcc_GAMMA` | Cero, entero negativo o -infinito | A partir de 171,63 da infinito. Utilice `Fcc_LGAMMA` |
| `Fcc_LGAMMA` | Nunca, excepto si recibe NaN | Cero, entero negativo e infinito dan infinito. Se pierde el signo de Gamma |
| `Fcc_BETA` | Un argumento negativo, o cero con infinito | Cero da infinito e infinito da 0 |
| `Fcc_ERF`, `Fcc_ERFC` | Nunca, excepto si recibe NaN | `Fcc_ERFC` da 0 a partir de 27,3 |
| `Fcc_BESSELJ` | Orden negativo o mayor que 1000000 | Admite X negativo. Infinito da 0 |
| `Fcc_BESSELY` | El mismo orden, o X negativo | Cero da -infinito. Infinito da 0 |
| `Fcc_ZETA` | X menor que 1 | 1 da infinito e infinito da 1 |
| `Fcc_LAMBERTW` | X menor que -1/e | -1/e da -1 |

El Double más próximo a -1/e está un poco por debajo del valor exacto. `Fcc_LAMBERTW` admite ese Double como -1/e, para que `Fcc_LAMBERTW(-1.0/Fcc_EXP(1.0))` dé -1.

**Precisión:** para X grande, prefiera `Fcc_ERFC(X)` a `1-Fcc_ERF(X)`, y `Fcc_BETA(X, Y)` a la fórmula con `Fcc_GAMMA`, que no cabe en Double, o con `Fcc_LGAMMA`, que pierde dígitos. El cálculo utiliza precisión extendida y el error queda en torno a una unidad en el último dígito. La excepción es `Fcc_BESSELJ` y `Fcc_BESSELY` muy cerca de un cero: allí crece el error relativo, pero el absoluto sigue por debajo de 1e-16 para resultados de hasta 1.

**Tiempo:** en `Fcc_BESSELJ` y `Fcc_BESSELY`, aumenta con el orden. En el orden 1000000, una llamada tarda unos milisegundos.

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_SQRT(Number)` | Double | Raíz cuadrada |
| `Fcc_SIN(Number)` | Double | Seno de un ángulo en radianes |
| `Fcc_COS(Number)` | Double | Coseno de un ángulo en radianes |
| `Fcc_TAN(Number)` | Double | Tangente de un ángulo en radianes |
| `Fcc_LN(Number)` | Double | Logaritmo natural |
| `Fcc_LOG(Number)` | Double | Logaritmo en base 10 |
| `Fcc_LOG10(Number)` | Double | Logaritmo en base 10 |
| `Fcc_EXP(Number)` | Double | Exponencial natural |
| `Fcc_ABS(Number)` | Int/Double | Valor absoluto (Int se conserva; los demás devuelven Double) |
| `Fcc_POW(Number, Number)` | Double | Potencia Double |
| `Fcc_FLOOR(Number)` | Double | Redondea hacia abajo (Double) |
| `Fcc_CEIL(Number)` | Double | Redondea hacia arriba (Double) |
| `Fcc_ISFINITE(Number)` | Int | Indica si el valor es finito |
| `Fcc_ISNAN(Number)` | Int | Indica si el valor es NaN |
| `Fcc_ROUND(Double Valor, Int Casas)` | Double | Double más próximo al valor con los decimales dados, como en Fcc_FMTFIXED |
| `Fcc_ASIN(Double Valor)` | Double | Arcoseno en radianes, de -PI/2 a PI/2 |
| `Fcc_ACOS(Double Valor)` | Double | Arcocoseno en radianes, de 0 a PI |
| `Fcc_ATAN(Double Valor)` | Double | Arcotangente en radianes, de -PI/2 a PI/2 |
| `Fcc_ATAN2(Double Y, Double X)` | Double | Ángulo del punto (X, Y) en radianes, de -PI a PI |
| `Fcc_CBRT(Double Valor)` | Double | Raíz cúbica real, también de negativos |
| `Fcc_NROOT(Double Valor, Int Ordem)` | Double | Raíz real de orden 1 o mayor. Negativos solo con orden impar |
| `Fcc_LOG2(Double Valor)` | Double | Logaritmo en base 2 |
| `Fcc_LOGBASE(Double Valor, Double Base)` | Double | Logaritmo en una base positiva distinta de 1 |
| `Fcc_LOG1P(Double Valor)` | Double | Logaritmo natural de 1 + Valor, preciso cerca de cero |
| `Fcc_EXPM1(Double Valor)` | Double | Exponencial natural menos 1, precisa cerca de cero |
| `Fcc_SIGN(Double Valor)` | Int | Signo del valor: -1, 0 o 1. NaN termina el programa |
| `Fcc_TRUNC(Double Valor)` | Double | Quita la parte fraccionaria, hacia cero (Double) |
| `Fcc_FRAC(Double Valor)` | Double | Parte fraccionaria, con el signo del valor |
| `Fcc_HYPOT(Double A, Double B)` | Double | Hipotenusa, sin desbordamiento ni subdesbordamiento intermedios |
| `Fcc_ISINF(Double Valor)` | Bool | Indica si el valor es infinito, positivo o negativo |
| `Fcc_SINH(Double Valor)` | Double | Seno hiperbólico |
| `Fcc_COSH(Double Valor)` | Double | Coseno hiperbólico |
| `Fcc_TANH(Double Valor)` | Double | Tangente hiperbólica |
| `Fcc_ASINH(Double Valor)` | Double | Inversa del seno hiperbólico |
| `Fcc_ACOSH(Double Valor)` | Double | Inversa del coseno hiperbólico, para valores desde 1 |
| `Fcc_ATANH(Double Valor)` | Double | Inversa de la tangente hiperbólica, de -1 a 1 |
| `Fcc_ISPRIME(Int N)` | Bool | Indica si N es primo, con prueba para todo Int |
| `Fcc_PRIMES(Int Inicio, Int Fim, Int[] Primos)` | Int | Llena el array con los primos de Inicio a Fim, en orden. Devuelve la cantidad |
| `Fcc_NEXTPRIME(Int N)` | Int | Menor primo mayor que N |
| `Fcc_GCD(Int A, Int B)` | Int | Máximo común divisor |
| `Fcc_LCM(Int A, Int B)` | Int | Mínimo común múltiplo. Con cero, da cero |
| `Fcc_DIVISORS(Int N, Int[] Divisores)` | Int | Llena el array con los divisores positivos, en orden. Devuelve la cantidad |
| `Fcc_PRIMEFACTORS(Int N, Int[] Fatores)` | Int | Llena el array con los factores primos, en orden y con repetición. Devuelve la cantidad |
| `Fcc_TOTIENT(Int N)` | Int | Cantidad de enteros de 1 a N coprimos con N (Euler) |
| `Fcc_ISEVEN(Int N)` | Bool | Indica si N es par |
| `Fcc_ISODD(Int N)` | Bool | Indica si N es impar |
| `Fcc_ISPERFECT(Int N)` | Bool | Indica si N es igual a la suma de sus divisores propios |
| `Fcc_ISPERFECTSQUARE(Int N)` | Bool | Indica si N es el cuadrado de un entero |
| `Fcc_MODPOW(Int Base, Int Expoente, Int Modulo)` | Int | Resto de Base elevada a Expoente, sin desbordamiento. El resultado va de 0 a Modulo-1 |
| `Fcc_MODINV(Int N, Int Modulo)` | Int | Inverso de N en el módulo, de 1 a Modulo-1. Exige números coprimos |
| `Fcc_ISQRT(Int N)` | Int | Raíz cuadrada entera, redondeada hacia abajo |
| `Fcc_FIBONACCI(Int N)` | Int | Término N de la sucesión de Fibonacci, con N de 0 a 92 |
| `Fcc_FIBONACCI_RANGE(Int Inicio, Int Fim, Int[] Termos)` | Int | Llena el array con los términos de Fibonacci de valor entre Inicio y Fim. Devuelve la cantidad |
| `Fcc_FIBONACCI_TERMS(Int Primeiro, Int Ultimo, Int[] Termos)` | Int | Llena el array con los términos de Fibonacci del índice Primeiro al Ultimo. Devuelve la cantidad |
| `Fcc_ISFIBONACCI(Int N)` | Bool | Indica si N pertenece a la sucesión de Fibonacci |
| `Fcc_LUCAS(Int N)` | Int | Término N de la sucesión de Lucas (2, 1, 3, 4...), con N de 0 a 90 |
| `Fcc_TRIBONACCI(Int N)` | Int | Término N de la sucesión de Tribonacci (0, 0, 1, 1, 2...), con N de 0 a 74 |
| `Fcc_CATALAN(Int N)` | Int | Número de Catalan de orden N, de 0 a 35 |
| `Fcc_BELL(Int N)` | Int | Número de particiones de un conjunto de N elementos, con N de 0 a 25 |
| `Fcc_PELL(Int N)` | Int | Término N de la sucesión de Pell (0, 1, 2, 5...), con N de 0 a 50 |
| `Fcc_TRIANGULAR(Int N)` | Int | Suma de los enteros de 1 a N, con N de 0 a 4294967295 |
| `Fcc_HARMONIC(Int N)` | Double | Suma de 1/K para K de 1 a N. Cero da 0 y un negativo da NaN |
| `Fcc_GAMMA(Double X)` | Double | Función Gamma. Para enteros positivos, es el factorial de X-1 |
| `Fcc_LGAMMA(Double X)` | Double | Logaritmo natural del valor absoluto de la función Gamma |
| `Fcc_BETA(Double X, Double Y)` | Double | Función Beta de números positivos |
| `Fcc_ERF(Double X)` | Double | Función error |
| `Fcc_ERFC(Double X)` | Double | Función error complementaria, 1 - erf(X), precisa también para X grande |
| `Fcc_BESSELJ(Int Ordem, Double X)` | Double | Función de Bessel de primera especie, de orden 0 a 1000000 |
| `Fcc_BESSELY(Int Ordem, Double X)` | Double | Función de Bessel de segunda especie, de orden 0 a 1000000, para X positivo |
| `Fcc_ZETA(Double X)` | Double | Función zeta de Riemann, para X desde 1 |
| `Fcc_LAMBERTW(Double X)` | Double | Rama principal de la función W de Lambert: W con W*exp(W) = X, para X desde -1/e |
<!-- fim -->

## Ejemplos resueltos

Los siguientes ejemplos abarcan todas las funciones de AKMATH, incluidos los alias. Cada programa es independiente. El dominio indicado es el dominio matemático habitual o el subconjunto utilizado en el ejemplo; el contrato anterior especifica los límites de implementación y el tratamiento de los valores especiales. Los argumentos trigonométricos y los resultados de las funciones trigonométricas inversas se expresan en radianes. Los demás ejemplos son adimensionales; en HYPOT, el resultado tiene la misma unidad que ambas entradas. Los resultados Double se muestran con seis cifras decimales; se trata de un formato de presentación, no de una garantía de precisión numérica. Las salidas esperadas se han obtenido de forma independiente a partir de las expresiones matemáticas indicadas y se comprueban mediante las pruebas de documentación.

### Fcc_SQRT

- **Cálculo:** √16 = 4.
- **Dominio:** x ≥ 0.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SQRT(16), 6) \L;
    ret 0;
::EFcc
```
```output
4.000000
```

### Fcc_SIN

- **Cálculo:** sin(π/6) = 1/2.
- **Dominio:** x ∈ ℝ.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SIN(PI/6.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.500000
```

### Fcc_COS

- **Cálculo:** cos(π/3) = 1/2.
- **Dominio:** x ∈ ℝ.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_COS(PI/3.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.500000
```

### Fcc_TAN

- **Cálculo:** tan(π/4) = 1.
- **Dominio:** x ∉ {π/2 + kπ}.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TAN(PI/4.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.000000
```

### Fcc_LN

- **Cálculo:** ln(10).
- **Dominio:** x > 0.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LN(10), 6) \L;
    ret 0;
::EFcc
```
```output
2.302585
```

### Fcc_LOG

- **Cálculo:** log₁₀(1000) = 3.
- **Dominio:** x > 0.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOG(1000), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
```

### Fcc_LOG10

- **Cálculo:** log₁₀(1000) = 3.
- **Dominio:** x > 0.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOG10(1000), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
```

### Fcc_EXP

- **Cálculo:** e¹ = e.
- **Dominio:** x ∈ ℝ.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_EXP(1), 6) \L;
    ret 0;
::EFcc
```
```output
2.718282
```

### Fcc_ABS

- **Cálculo:** abs(−7) = 7.
- **Dominio:** x ∈ ℝ.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_ABS(-7) \L;
    ret 0;
::EFcc
```
```output
7
```

### Fcc_POW

- **Cálculo:** 2¹⁰ = 1024.
- **Dominio:** x > 0; y ∈ ℝ.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_POW(2, 10), 6) \L;
    ret 0;
::EFcc
```
```output
1024.000000
```

### Fcc_FLOOR

- **Cálculo:** ⌊−2.25⌋ = −3.
- **Dominio:** x ∈ ℝ.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_FLOOR(-2.25), 6) \L;
    ret 0;
::EFcc
```
```output
-3.000000
```

### Fcc_CEIL

- **Cálculo:** ⌈−2.25⌉ = −2.
- **Dominio:** x ∈ ℝ.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CEIL(-2.25), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_ISFINITE

- **Cálculo:** 1 ∈ ℝ.
- **Dominio:** x ∈ Double.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_ISFINITE(1.0) \L;
    ret 0;
::EFcc
```
```output
1
```

### Fcc_ISNAN

- **Cálculo:** 1 ≠ NaN.
- **Dominio:** x ∈ Double.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_ISNAN(1.0) \L;
    ret 0;
::EFcc
```
```output
0
```

### Fcc_ROUND

- **Cálculo:** 2.375 → 2.38.
- **Dominio:** x ∈ ℝ.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ROUND(2.375, 2), 6) \L;
    ret 0;
::EFcc
```
```output
2.380000
```

### Fcc_ASIN

- **Cálculo:** arcsin(1/2) = π/6.
- **Dominio:** −1 ≤ x ≤ 1.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ASIN(0.5), 6) \L;
    ret 0;
::EFcc
```
```output
0.523599
```

### Fcc_ACOS

- **Cálculo:** arccos(1/2) = π/3.
- **Dominio:** −1 ≤ x ≤ 1.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ACOS(0.5), 6) \L;
    ret 0;
::EFcc
```
```output
1.047198
```

### Fcc_ATAN

- **Cálculo:** arctan(1) = π/4.
- **Dominio:** x ∈ ℝ.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ATAN(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.785398
```

### Fcc_ATAN2

- **Cálculo:** arg(−1+i) = 3π/4.
- **Dominio:** (x,y) ≠ (0,0).

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ATAN2(1.0, -1.0), 6) \L;
    ret 0;
::EFcc
```
```output
2.356194
```

### Fcc_CBRT

- **Cálculo:** ∛(−8) = −2.
- **Dominio:** x ∈ ℝ.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CBRT(-8.0), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_NROOT

- **Cálculo:** ⁵√(−32) = −2.
- **Dominio:** n ≥ 1; x ≥ 0 ∨ n ≡ 1 (mod 2).

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_NROOT(-32.0, 5), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_LOG2

- **Cálculo:** log₂(32) = 5.
- **Dominio:** x > 0.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOG2(32.0), 6) \L;
    ret 0;
::EFcc
```
```output
5.000000
```

### Fcc_LOGBASE

- **Cálculo:** log₃(81) = 4.
- **Dominio:** x > 0; b > 0; b ≠ 1.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOGBASE(81.0, 3.0), 6) \L;
    ret 0;
::EFcc
```
```output
4.000000
```

### Fcc_LOG1P

- **Cálculo:** ln(1+1/2) = ln(1.5).
- **Dominio:** x > −1.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOG1P(0.5), 6) \L;
    ret 0;
::EFcc
```
```output
0.405465
```

### Fcc_EXPM1

- **Cálculo:** e¹−1.
- **Dominio:** x ∈ ℝ.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_EXPM1(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.718282
```

### Fcc_SIGN

- **Cálculo:** sgn(−3) = −1.
- **Dominio:** x ∈ ℝ.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_SIGN(-3.0) \L;
    ret 0;
::EFcc
```
```output
-1
```

### Fcc_TRUNC

- **Cálculo:** trunc(−2.75) = −2.
- **Dominio:** x ∈ ℝ.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TRUNC(-2.75), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_FRAC

- **Cálculo:** −2.75 − (−2) = −0.75.
- **Dominio:** x ∈ ℝ.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_FRAC(-2.75), 6) \L;
    ret 0;
::EFcc
```
```output
-0.750000
```

### Fcc_HYPOT

- **Cálculo:** √(3²+4²) = 5.
- **Dominio:** a,b ∈ ℝ.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_HYPOT(3.0, 4.0), 6) \L;
    ret 0;
::EFcc
```
```output
5.000000
```

### Fcc_ISINF

- **Cálculo:** 1 ≠ ±∞.
- **Dominio:** x ∈ Double.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISINF(1.0) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
FALSE
```

### Fcc_SINH

- **Cálculo:** (e−1/e)/2.
- **Dominio:** x ∈ ℝ.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SINH(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.175201
```

### Fcc_COSH

- **Cálculo:** (e+1/e)/2.
- **Dominio:** x ∈ ℝ.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_COSH(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.543081
```

### Fcc_TANH

- **Cálculo:** (e−1/e)/(e+1/e).
- **Dominio:** x ∈ ℝ.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TANH(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.761594
```

### Fcc_ASINH

- **Cálculo:** ln(1+√2).
- **Dominio:** x ∈ ℝ.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ASINH(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.881374
```

### Fcc_ACOSH

- **Cálculo:** ln(2+√3).
- **Dominio:** x ≥ 1.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ACOSH(2.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.316958
```

### Fcc_ATANH

- **Cálculo:** ln(3)/2.
- **Dominio:** −1 &lt; x &lt; 1.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ATANH(0.5), 6) \L;
    ret 0;
::EFcc
```
```output
0.549306
```

### Fcc_ISPRIME

- **Cálculo:** 17: {1,17}.
- **Dominio:** n ∈ Int.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISPRIME(17) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_PRIMES

- **Cálculo:** {2,3,5,7}.
- **Dominio:** a ≤ b; b−a+1 ≤ 10⁷.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_PRIMES[93];
    Int $VR_COUNT = Fcc_PRIMES(2, 10, $VR_PRIMES);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_PRIMES[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
4
2
3
5
7
```

### Fcc_NEXTPRIME

- **Cálculo:** 19 > 17; 19 ∈ ℙ; 18 ∉ ℙ.
- **Dominio:** n ∈ Int.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_NEXTPRIME(17) \L;
    ret 0;
::EFcc
```
```output
19
```

### Fcc_GCD

- **Cálculo:** gcd(18,24) = 6.
- **Dominio:** a,b ∈ Int.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_GCD(18, 24) \L;
    ret 0;
::EFcc
```
```output
6
```

### Fcc_LCM

- **Cálculo:** lcm(18,24) = 72.
- **Dominio:** a,b ∈ Int.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_LCM(18, 24) \L;
    ret 0;
::EFcc
```
```output
72
```

### Fcc_DIVISORS

- **Cálculo:** {1,2,3,4,6,12}.
- **Dominio:** n > 0.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_DIVISORS[93];
    Int $VR_COUNT = Fcc_DIVISORS(12, $VR_DIVISORS);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_DIVISORS[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
6
1
2
3
4
6
12
```

### Fcc_PRIMEFACTORS

- **Cálculo:** 60 = 2·2·3·5.
- **Dominio:** n > 0.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_PRIMEFACTORS[93];
    Int $VR_COUNT = Fcc_PRIMEFACTORS(60, $VR_PRIMEFACTORS);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_PRIMEFACTORS[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
4
2
2
3
5
```

### Fcc_TOTIENT

- **Cálculo:** φ(12) = #{1,5,7,11} = 4.
- **Dominio:** n > 0.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_TOTIENT(12) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_ISEVEN

- **Cálculo:** 8 = 2·4.
- **Dominio:** n ∈ Int.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISEVEN(8) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_ISODD

- **Cálculo:** 7 = 2·3+1.
- **Dominio:** n ∈ Int.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISODD(7) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_ISPERFECT

- **Cálculo:** 28 = 1+2+4+7+14.
- **Dominio:** n ∈ Int.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISPERFECT(28) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_ISPERFECTSQUARE

- **Cálculo:** 49 = 7².
- **Dominio:** n ∈ Int.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISPERFECTSQUARE(49) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_MODPOW

- **Cálculo:** 1024 mod 7 = 2.
- **Dominio:** e ≥ 0; m > 0.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_MODPOW(2, 10, 7) \L;
    ret 0;
::EFcc
```
```output
2
```

### Fcc_MODINV

- **Cálculo:** 3·4 ≡ 1 (mod 11).
- **Dominio:** m > 1; gcd(n,m) = 1.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_MODINV(3, 11) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_ISQRT

- **Cálculo:** ⌊√20⌋ = 4.
- **Dominio:** n ≥ 0.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_ISQRT(20) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_FIBONACCI

- **Cálculo:** F₇ = 8+5 = 13.
- **Dominio:** 0 ≤ n ≤ 92.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_FIBONACCI(7) \L;
    ret 0;
::EFcc
```
```output
13
```

### Fcc_FIBONACCI_RANGE

- **Cálculo:** (F₁,F₂,F₃,F₄,F₅) = (1,1,2,3,5).
- **Dominio:** a ≤ b.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_FIBONACCI_RANGE[93];
    Int $VR_COUNT = Fcc_FIBONACCI_RANGE(1, 5, $VR_FIBONACCI_RANGE);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_FIBONACCI_RANGE[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
5
1
1
2
3
5
```

### Fcc_FIBONACCI_TERMS

- **Cálculo:** (F₂,F₃,F₄,F₅) = (1,2,3,5).
- **Dominio:** 0 ≤ a ≤ b ≤ 92.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_FIBONACCI_TERMS[93];
    Int $VR_COUNT = Fcc_FIBONACCI_TERMS(2, 5, $VR_FIBONACCI_TERMS);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_FIBONACCI_TERMS[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
4
1
2
3
5
```

### Fcc_ISFIBONACCI

- **Cálculo:** 13 = F₇.
- **Dominio:** n ∈ Int.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISFIBONACCI(13) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_LUCAS

- **Cálculo:** L₅ = 7+4 = 11.
- **Dominio:** 0 ≤ n ≤ 90.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_LUCAS(5) \L;
    ret 0;
::EFcc
```
```output
11
```

### Fcc_TRIBONACCI

- **Cálculo:** T₅ = 2+1+1 = 4.
- **Dominio:** 0 ≤ n ≤ 74.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_TRIBONACCI(5) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_CATALAN

- **Cálculo:** C₄ = (8!/(4!·4!))/5 = 14.
- **Dominio:** 0 ≤ n ≤ 35.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_CATALAN(4) \L;
    ret 0;
::EFcc
```
```output
14
```

### Fcc_BELL

- **Cálculo:** B₃ = 1+3+1 = 5.
- **Dominio:** 0 ≤ n ≤ 25.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_BELL(3) \L;
    ret 0;
::EFcc
```
```output
5
```

### Fcc_PELL

- **Cálculo:** P₅ = 2·12+5 = 29.
- **Dominio:** 0 ≤ n ≤ 50.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_PELL(5) \L;
    ret 0;
::EFcc
```
```output
29
```

### Fcc_TRIANGULAR

- **Cálculo:** 6·7/2 = 21.
- **Dominio:** 0 ≤ n ≤ 4294967295.

Salida esperada:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_TRIANGULAR(6) \L;
    ret 0;
::EFcc
```
```output
21
```

### Fcc_HARMONIC

- **Cálculo:** 1+1/2+1/3+1/4 = 25/12.
- **Dominio:** n ≥ 0.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_HARMONIC(4), 6) \L;
    ret 0;
::EFcc
```
```output
2.083333
```

### Fcc_GAMMA

- **Cálculo:** Γ(5) = 4! = 24.
- **Dominio:** x ∉ {0,−1,−2,…}.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_GAMMA(5.0), 6) \L;
    ret 0;
::EFcc
```
```output
24.000000
```

### Fcc_LGAMMA

- **Cálculo:** ln(abs(Γ(5))) = ln(24).
- **Dominio:** x ∉ {0,−1,−2,…}.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LGAMMA(5.0), 6) \L;
    ret 0;
::EFcc
```
```output
3.178054
```

### Fcc_BETA

- **Cálculo:** B(2,3) = 1!·2!/4! = 1/12.
- **Dominio:** x,y > 0.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BETA(2.0, 3.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.083333
```

### Fcc_ERF

- **Cálculo:** (2/√π) ∫₀¹ exp(−t²) dt.
- **Dominio:** x ∈ ℝ.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ERF(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.842701
```

### Fcc_ERFC

- **Cálculo:** 1−erf(1).
- **Dominio:** x ∈ ℝ.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ERFC(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.157299
```

### Fcc_BESSELJ

- **Cálculo:** J₀(0) = 1.
- **Dominio:** 0 ≤ n ≤ 10⁶; x ∈ ℝ.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BESSELJ(0, 0.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.000000
```

### Fcc_BESSELY

- **Cálculo:** Y₀(1) ≈ 0.088256964.
- **Dominio:** 0 ≤ n ≤ 10⁶; x > 0.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BESSELY(0, 1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.088257
```

### Fcc_ZETA

- **Cálculo:** ζ(2) = π²/6.
- **Dominio:** x > 1.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ZETA(2.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.644934
```

### Fcc_LAMBERTW

- **Cálculo:** W₀(0) = 0; 0·exp(0) = 0.
- **Dominio:** x ≥ −1/e.

Salida esperada:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LAMBERTW(0.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.000000
```
