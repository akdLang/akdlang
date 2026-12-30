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
