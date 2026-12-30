# Bibliotecas

[🇺🇸 English](../en/libraries.md) · [🇧🇷 Português (Brasil)](../pt-BR/libraries.md) · [🇪🇸 Español](../es-ES/libraries.md) · [🇫🇷 Français](../fr-FR/libraries.md) · [🇩🇪 Deutsch](../de-DE/libraries.md) · [🇯🇵 日本語](../ja-JP/libraries.md) · [🇨🇳 简体中文](../zh-CN/libraries.md)

31 bibliotecas, 700 funciones. Escriba `CALL_LIB NAME;` al principio del archivo. Los nombres de los parámetros siguen al compilador. Consulte los contratos para conocer los límites y supuestos.

- [AKMATH](#akmath): Matemáticas
- [AKFILE](#akfile): Archivos y carpetas
- [AKTRIX](#aktrix): Matrices y vectores
- [AKSOLVER](#aksolver): Sistemas lineales y raíces
- [AKSTAT](#akstat): Estadística
- [AKRAND](#akrand): Números aleatorios
- [AKPROB](#akprob): Probabilidad
- [AKCOMPLEX](#akcomplex): Números complejos
- [AKMAG](#akmag): Números exactos de precisión arbitraria
- [AKFLUX](#akflux): Interpolación, derivadas e integrales
- [AKSTR](#akstr): Textos y listas de textos
- [AKCONVERT](#akconvert): Conversiones
- [AKFORMAT](#akformat): Formato
- [AKTIME](#aktime): Fechas y horas
- [AKJSON](#akjson): JSON
- [AKCSV](#akcsv): Tablas CSV
- [AKSYS](#aksys): Sistema operativo
- [AKGEOMATH](#akgeomath): Geometría
- [AKUNIT](#akunit): Unidades de medida
- [AKPHYS](#akphys): Física
- [AKASTRO](#akastro): Astronomía
- [AKOPT](#akopt): Optimización
- [AKODE](#akode): Ecuaciones diferenciales
- [AKFFT](#akfft): Transformada de Fourier
- [AKSIGNAL](#aksignal): Señales y filtros
- [AKPIXEL](#akpixel): Imágenes
- [AKQUALY](#akqualy): Pruebas e informes de calidad
- [AKREGEX](#akregex): Expresiones regulares
- [AKCRYPTO](#akcrypto): Criptografía
- [AKDB](#akdb): Bases de datos
- [AKNET](#aknet): Red y HTTP

## AKMATH

Matemáticas. [Contrato y límites (portugués)](../libraries/AKMATH.md).

| Función | Retorno | Descripción |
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
| `Fcc_HYPOT(Double A, Double B)` | Double | Hipotenusa, sin overflow ni underflow intermedio |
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
| `Fcc_MODPOW(Int Base, Int Expoente, Int Modulo)` | Int | Resto de Base elevada a Expoente, sin overflow. El resultado va de 0 a Modulo-1 |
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
| `Fcc_GAMMA(Double X)` | Double | Función Gamma. Para enteros, es el factorial de X-1 |
| `Fcc_LGAMMA(Double X)` | Double | Logaritmo natural del valor absoluto de la función Gamma |
| `Fcc_BETA(Double X, Double Y)` | Double | Función Beta de números positivos |
| `Fcc_ERF(Double X)` | Double | Función error |
| `Fcc_ERFC(Double X)` | Double | Función error complementaria, 1 - erf(X), precisa también para X grande |
| `Fcc_BESSELJ(Int Ordem, Double X)` | Double | Función de Bessel de primera especie, de orden 0 a 1000000 |
| `Fcc_BESSELY(Int Ordem, Double X)` | Double | Función de Bessel de segunda especie, de orden 0 a 1000000, para X positivo |
| `Fcc_ZETA(Double X)` | Double | Función zeta de Riemann, para X desde 1 |
| `Fcc_LAMBERTW(Double X)` | Double | Rama principal de la función W de Lambert: W con W*exp(W) = X, para X desde -1/e |

## AKFILE

Archivos y carpetas. [Contrato y límites (portugués)](../libraries/AKFILE.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_OPEN(Str, Str)` | File | File; NULL si falla; modos r (leer), w (truncar y escribir), a (añadir) |
| `Fcc_CLOSE(File)` | Int | Int 1 si cerró bien, 0 si hubo error al cerrar |
| `Fcc_READ(File)` | Str | Str con el texto restante; conserva los saltos de línea |
| `Fcc_WRITE(File, Str)` | Int | Int número de bytes escritos; no añade salto de línea |
| `Fcc_EOF(File)` | Int | Int 1 al final, 0 en otro caso (lee por adelantado) |
| `Fcc_DELETE(Str)` | Int | Int 1 si borró el archivo, 0 si falló; no borra carpetas |
| `Fcc_EXISTS(Str)` | Int | Int 1 si existe el archivo regular, 0 en otro caso |
| `Fcc_READLINE(File, Str (variável))` | Int | Int 1 si leyó una línea (aunque vacía), 0 en EOF; actualiza la variable Str; quita LF y CR finales |
| `Fcc_FILEERR()` | Str | Motivo del último fallo de AKFILE |
| `Fcc_FILESIZE(Str Caminho)` | Int | Tamaño en bytes, o -1 |
| `Fcc_FILETIME(Str Caminho)` | Int | Instante del último cambio, o -1 |
| `Fcc_FILEMODE(Str Caminho)` | Int | Bits de permiso, o -1 |
| `Fcc_CHMOD(Str Caminho, Int Modo)` | Bool | Cambia los permisos |
| `Fcc_CANREAD(Str Caminho)` | Bool | Indica si la ruta se puede leer |
| `Fcc_CANWRITE(Str Caminho)` | Bool | Indica si la ruta se puede modificar |
| `Fcc_FILECOPY(Str Origem, Str Destino)` | Bool | Copia un archivo y reemplaza el destino |
| `Fcc_FILEMOVE(Str Origem, Str Destino)` | Bool | Mueve un archivo, también entre discos |
| `Fcc_RENAME(Str Antigo, Str Novo)` | Bool | Cambia el nombre de un archivo o carpeta |
| `Fcc_ISDIR(Str Caminho)` | Bool | Indica si la ruta es una carpeta |
| `Fcc_MKDIR(Str Caminho)` | Bool | Crea una carpeta |
| `Fcc_RMDIR(Str Caminho)` | Bool | Elimina una carpeta vacía |
| `Fcc_DIRLIST(Str Caminho)` | StrList | Nombres de la carpeta en orden, o NULL. El tipo StrList viene de AKSTR |
| `Fcc_FILEOPEN(Str Caminho, Str Modo)` | File | Abre con r, w, a, r+, w+ o a+. NULL si falla |
| `Fcc_READBYTES(File Arquivo, Int[] Bytes)` | Int | Lee hasta llenar el array Int. Devuelve la cantidad, 0 al final o -1 |
| `Fcc_WRITEBYTES(File Arquivo, Int[] Bytes, Int Quantidade)` | Int | Escribe los primeros bytes del array Int, o devuelve -1 |
| `Fcc_SEEK(File Arquivo, Int Posicao)` | Bool | Va a la posición en bytes |
| `Fcc_TELL(File Arquivo)` | Int | Posición actual en bytes, o -1 |
| `Fcc_FLUSH(File Arquivo)` | Bool | Entrega al sistema los datos pendientes |

## AKTRIX

Matrices y vectores. [Contrato y límites (portugués)](../libraries/AKTRIX.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_MATMUL(Matrix, Matrix)` | Matrix | Producto de matrices: Matrix |
| `Fcc_MATADD(Matrix, Matrix)` | Matrix | Suma: Matrix |
| `Fcc_MATSUB(Matrix, Matrix)` | Matrix | Resta: Matrix |
| `Fcc_DET(Matrix)` | Double | Determinante de una matriz cuadrada: Double |
| `Fcc_INV(Matrix)` | Matrix | Inversa de una matriz cuadrada no singular: Matrix |
| `Fcc_TRANSPOSE(Matrix)` | Matrix | Traspuesta: Matrix |
| `Fcc_IDENTITY(Int)` | Matrix | Identidad n × n: Matrix |
| `Fcc_TRACE(Matrix)` | Double | Traza de una matriz cuadrada: Double |
| `Fcc_SOLVE(Matrix, Vector)` | Vector | Solución de Ax=b por Gauss con pivoteo parcial. Disponible en AKTRIX o AKSOLVER. |
| `Fcc_DOT(Vector, Vector)` | Double | Producto escalar de vectores del mismo tamaño: Double |
| `Fcc_CROSS(Vector, Vector)` | Vector | Producto vectorial de dos vectores de 3 elementos: Vector |
| `Fcc_NORM(Vector)` | Double | Norma euclidiana: Double |
| `Fcc_ROWS(Matrix)` | Int | Número de filas: Int |
| `Fcc_COLS(Matrix)` | Int | Número de columnas: Int |
| `Fcc_LEN(Vector)` | Int | Tamaño: Int. También acepta un array numérico, sin biblioteca, y devuelve el total de elementos |

## AKSOLVER

Sistemas lineales y raíces. [Contrato y límites (portugués)](../libraries/AKSOLVER.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_LUDET(Matrix)` | Double | Calcula el determinante a partir de Fcc_LU, con el signo de las permutaciones. |
| `Fcc_LUSOLVE(Matrix, Vector)` | Vector | Resuelve Ax=b reutilizando la matriz de factores devuelta por Fcc_LU. |
| `Fcc_JACOBI(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | Resuelve Ax=B por Jacobi desde X0. Exige tolerancia positiva finita, MaxIter positivo y diagonal segura. Comprueba el residuo en Double. |
| `Fcc_GAUSSSEIDEL(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | Resuelve Ax=B por Gauss-Seidel secuencial desde X0. Exige tolerancia positiva finita, MaxIter positivo y diagonal segura. Comprueba el residuo en Double. |
| `Fcc_LU(Matrix)` | Matrix | Factoriza PA=LU con pivoteo parcial. La última columna guarda la permutación. |
| `Fcc_RANK(Matrix)` | Int | Rango numérico con corte relativo por columna. |
| `Fcc_RREF(Matrix)` | Matrix | Forma escalonada reducida de una matriz cuadrada o rectangular. |
| `Fcc_GAUSSJORDAN(Matrix, Vector)` | Vector | Resuelve Ax=b por Gauss-Jordan con pivoteo parcial y solución única. |
| `Fcc_NEWTONSYSTEM(Str Func, Vector X0, Double Tol, Int MaxIter)` | Vector | Newton multivariable con nombre literal de una función Vector(Vector), jacobiana centrada y tolerancia absoluta por ecuación. |
| `Fcc_NEWTON(Str, Number, Number, Int)` | Double | Newton-Raphson con función Double(Double), tolerancia y límite de iteraciones |
| `Fcc_BISECTION(Str, Number, Number, Number, Int)` | Double | Bisección con función Double(Double), tolerancia y límite de iteraciones |
| `Fcc_SECANT(Str, Number, Number, Number, Int)` | Double | Secante con función Double(Double), dos estimaciones, tolerancia y límite de iteraciones |

## AKSTAT

Estadística. [Contrato y límites (portugués)](../libraries/AKSTAT.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_MEAN(Vector)` | Double | Media aritmética: Double |
| `Fcc_MEDIAN(Vector)` | Double | Mediana: Double |
| `Fcc_MODE(Vector)` | Double | Moda: Double; en empate, el menor valor (aunque todos sean únicos) |
| `Fcc_VARIANCE(Vector)` | Double | Varianza poblacional (divisor n): Double |
| `Fcc_STDDEV(Vector)` | Double | Desviación estándar poblacional: Double |
| `Fcc_MIN(Vector)` | Double | Valor menor: Double |
| `Fcc_MAX(Vector)` | Double | Valor mayor: Double |
| `Fcc_SUM(Vector)` | Double | Suma compensada: Double |
| `Fcc_PERCENTILE(Vector, Double)` | Double | Percentil p entre 0 y 100; interpolación lineal h=(n-1)p/100 |
| `Fcc_COVARIANCE(Vector, Vector)` | Double | Covarianza poblacional: Double |
| `Fcc_CORRELATION(Vector, Vector)` | Double | Correlación de Pearson: Double; ninguno constante |
| `Fcc_REGRESSION(Vector, Vector)` | Vector | Regresión lineal y=a*x+b; devuelve Vector [a,b]; x no constante |
| `Fcc_GEOMEAN(Vector)` | Double | Media geométrica; valores estrictamente positivos |
| `Fcc_HARMEAN(Vector)` | Double | Media armónica; valores estrictamente positivos |
| `Fcc_QUARTILE(Vector, Int)` | Double | Cuartil 0 a 4, equivale al percentil 25q |
| `Fcc_SAMPLEVAR(Vector)` | Double | Varianza muestral (n-1): Double; n>=2 |
| `Fcc_SAMPLESTD(Vector)` | Double | Desviación estándar muestral: Double; n>=2 |

## AKRAND

Números aleatorios. [Contrato y límites (portugués)](../libraries/AKRAND.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_SEED(Int)` | Int | Define la semilla; devuelve Int 0 |
| `Fcc_RANDOM()` | Double | Double uniforme en [0,1) |
| `Fcc_RANDINT(Int, Int)` | Int | Int uniforme en [a,b], inclusivo, incluso todo Int64 |
| `Fcc_UNIFORM(Double, Double)` | Double | Double en [a,b); si son iguales, devuelve a |
| `Fcc_NORMAL(Double, Double)` | Double | Muestra normal; desviación >=0, si es cero devuelve la media |
| `Fcc_SHUFFLE(Vector)` | Vector | Nuevo vector barajado, sin cambiar el original |

## AKPROB

Probabilidad. [Contrato y límites (portugués)](../libraries/AKPROB.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_FACTORIAL(Int)` | Int | Factorial exacto Int64; 0&lt;=n&lt;=20 |
| `Fcc_COMBINATION(Int, Int)` | Int | C(n,k) exacto Int64, 0&lt;=k&lt;=n; rechaza el desbordamiento |
| `Fcc_PERMUTATION(Int, Int)` | Int | P(n,k) exacto Int64, 0&lt;=k&lt;=n; rechaza el desbordamiento |
| `Fcc_BINOMIAL(Int, Int, Double)` | Double | P(X=k) binomial, 0&lt;=n&lt;=1000000, 0&lt;=k&lt;=n, 0&lt;=p&lt;=1 |
| `Fcc_POISSON(Double, Int)` | Double | P(X=k) de Poisson, lambda>=0, 0&lt;=k&lt;=1000000 |
| `Fcc_GAUSSIAN(Double, Double, Double)` | Double | Densidad normal (no CDF), desviación>0 |

## AKCOMPLEX

Números complejos. [Contrato y límites (portugués)](../libraries/AKCOMPLEX.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_COMPLEX(Double, Double)` | Complex | Crea un número complejo |
| `Fcc_REAL(Complex)` | Double | Parte real |
| `Fcc_IMAG(Complex)` | Double | Parte imaginaria |
| `Fcc_CABS(Complex)` | Double | Módulo de un complejo |
| `Fcc_CARG(Complex)` | Double | Argumento en radianes |
| `Fcc_CONJ(Complex)` | Complex | Conjugado |
| `Fcc_CADD(Complex, Complex)` | Complex | Suma compleja |
| `Fcc_CSUB(Complex, Complex)` | Complex | Resta compleja |
| `Fcc_CMUL(Complex, Complex)` | Complex | Producto complejo |
| `Fcc_CDIV(Complex, Complex)` | Complex | División compleja |
| `Fcc_CSQRT(Complex)` | Complex | Raíz compleja principal |
| `Fcc_CEXP(Complex)` | Complex | Exponencial compleja |
| `Fcc_CLOG(Complex)` | Complex | Logaritmo complejo principal |
| `Fcc_CSIN(Complex)` | Complex | Seno complejo |
| `Fcc_CCOS(Complex)` | Complex | Coseno complejo |
| `Fcc_CPOW(Complex, Complex)` | Complex | Potencia compleja |

## AKMAG

Números exactos de precisión arbitraria. [Contrato y límites (portugués)](../libraries/AKMAG.md).

| Función | Retorno | Descripción |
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
| `Fcc_BIGDECIMAL(BigRat, Int)` | Str | Decimal con decimales explícitos, redondeo de la mitad al par |
| `Fcc_RATNUM(BigRat)` | BigInt | Numerador reducido |
| `Fcc_RATDEN(BigRat)` | BigInt | Denominador positivo reducido |
| `Fcc_BIGFIBONACCI(Int N)` | BigInt | Término N exacto de la sucesión de Fibonacci, con N de 0 a 23601 |
| `Fcc_BIGLCM(BigInt A, BigInt B)` | BigInt | Mínimo común múltiplo, nunca negativo. Con cero, da cero |
| `Fcc_BIGISPRIME(BigInt N)` | Int | 0 si N es compuesto o menor que 2, 1 si es probablemente primo, 2 si está demostrado que es primo |
| `Fcc_BIGNEXTPRIME(BigInt N)` | BigInt | Siguiente primo probable, mayor que N |
| `Fcc_BIGMODPOW(BigInt Base, BigInt Expoente, BigInt Modulo)` | BigInt | Resto de Base elevada a Expoente, de 0 a Modulo-1. No la use con claves secretas |
| `Fcc_BIGMODINV(BigInt N, BigInt Modulo)` | BigInt | Inverso de N en el módulo, de 1 a Modulo-1. Exige números coprimos |
| `Fcc_BIGSQRT(BigInt N)` | BigInt | Raíz cuadrada entera, redondeada hacia abajo |
| `Fcc_BIGCOMBINATION(Int N, Int K)` | BigInt | Combinaciones exactas de N elementos tomados de K en K, con 0&lt;=K&lt;=N |
| `Fcc_BIGPERMUTATION(Int N, Int K)` | BigInt | Permutaciones exactas de N elementos tomados de K en K, con 0&lt;=K&lt;=N |
| `Fcc_BIGCATALAN(Int N)` | BigInt | Número de Catalan exacto de orden N, con N de 0 a 8202 |

## AKFLUX

Interpolación, derivadas e integrales. [Contrato y límites (portugués)](../libraries/AKFLUX.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_LAGRANGE(Vector X, Vector Y, Double XQ)` | Double | Interpolación polinómica global con 2 a 256 nodos, sin extrapolación |
| `Fcc_INTERPLIN(Vector X, Vector Y, Double XQ)` | Double | Interpolación lineal en X estrictamente creciente, sin extrapolación |
| `Fcc_DERIV(Str, Number, Number)` | Double | Derivada central con nombre literal de una función Double(Double) |
| `Fcc_SIMPSON(Str, Number, Number, Int)` | Double | Simpson compuesto con nombre literal de una función Double(Double) |
| `Fcc_TRAPEZOID(Str, Number, Number, Int)` | Double | Trapecios compuestos con nombre literal de una función Double(Double) |

## AKSTR

Textos y listas de textos. [Contrato y límites (portugués)](../libraries/AKSTR.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_STRLEN(Str Texto)` | Int | Cantidad de caracteres Unicode |
| `Fcc_STRBYTES(Str Texto)` | Int | Cantidad de bytes en UTF-8 |
| `Fcc_STRVALID(Str Texto)` | Bool | Indica si el texto es UTF-8 válido |
| `Fcc_STRCAT(Str A, Str B)` | Str | Concatena dos textos |
| `Fcc_SUBSTR(Str Texto, Int Inicio, Int Quantidade)` | Str | Parte del texto, limitada al final |
| `Fcc_STRAT(Str Texto, Int Posicao)` | Char | Carácter en la posición, desde 0 |
| `Fcc_STRFIND(Str Texto, Str Procurado, Int Inicio)` | Int | Posición de la primera aparición desde Inicio, o -1 |
| `Fcc_STRRFIND(Str Texto, Str Procurado)` | Int | Posición de la última aparición, o -1 |
| `Fcc_STRCOUNT(Str Texto, Str Procurado)` | Int | Cantidad de apariciones sin solapamiento |
| `Fcc_STRREPLACE(Str Texto, Str Antigo, Str Novo)` | Str | Sustituye todas las apariciones |
| `Fcc_UPPER(Str Texto)` | Str | Mayúsculas, también con acentos |
| `Fcc_LOWER(Str Texto)` | Str | Minúsculas, también con acentos |
| `Fcc_TRIM(Str Texto)` | Str | Quita espacios de ambos extremos |
| `Fcc_LTRIM(Str Texto)` | Str | Quita espacios del inicio |
| `Fcc_RTRIM(Str Texto)` | Str | Quita espacios del final |
| `Fcc_SPLIT(Str Texto, Str Separador)` | StrList | Divide el texto. Un separador vacío divide por carácter |
| `Fcc_JOIN(StrList Lista, Str Separador)` | Str | Une los elementos de la lista |
| `Fcc_LISTNEW()` | StrList | Lista de textos vacía |
| `Fcc_LISTLEN(StrList Lista)` | Int | Cantidad de elementos |
| `Fcc_LISTGET(StrList Lista, Int Indice)` | Str | Elemento de la lista, desde 0 |
| `Fcc_LISTSET(StrList Lista, Int Indice, Str Texto)` | Void | Cambia un elemento de la lista |
| `Fcc_LISTADD(StrList Lista, Str Texto)` | Void | Añade un elemento al final |
| `Fcc_STRCMP(Str A, Str B)` | Int | -1, 0 o 1 por el orden de los códigos Unicode |
| `Fcc_STRICMP(Str A, Str B)` | Int | Comparación sin distinguir mayúsculas |
| `Fcc_STARTSWITH(Str Texto, Str Prefixo)` | Bool | Indica si el texto empieza por Prefixo |
| `Fcc_ENDSWITH(Str Texto, Str Sufixo)` | Bool | Indica si el texto termina en Sufixo |
| `Fcc_STRREPEAT(Str Texto, Int Vezes)` | Str | Repite el texto |
| `Fcc_STRREVERSE(Str Texto)` | Str | Invierte el orden de los caracteres |

## AKCONVERT

Conversiones. [Contrato y límites (portugués)](../libraries/AKCONVERT.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_CANINT(Str Texto, Int Base)` | Bool | Indica si el texto es un Int válido en la base |
| `Fcc_PARSEINT(Str Texto, Int Base)` | Int | Texto a Int en base de 2 a 36, con prefijo 0x, 0b o 0o opcional |
| `Fcc_CANDOUBLE(Str Texto)` | Bool | Indica si Double(Texto) se acepta |
| `Fcc_TOBASE(Int Valor, Int Base)` | Str | Int con signo en base de 2 a 36 |
| `Fcc_TOHEX(Int Valor, Int Digitos)` | Str | Hexadecimal de los 64 bits, con ceros hasta Digitos |
| `Fcc_TOBIN(Int Valor, Int Digitos)` | Str | Binario de los 64 bits, con ceros hasta Digitos |
| `Fcc_TOOCT(Int Valor, Int Digitos)` | Str | Octal de los 64 bits, con ceros hasta Digitos |
| `Fcc_CANBOOL(Str Texto)` | Bool | Indica si el texto es TRUE, FALSE, true, false, 1 o 0 |
| `Fcc_PARSEBOOL(Str Texto)` | Bool | Texto a Bool |
| `Fcc_BOOLSTR(Bool Valor)` | Str | TRUE o FALSE |
| `Fcc_FITSINT(Double Valor)` | Bool | Indica si el Double es entero y cabe en Int |
| `Fcc_FITSBYTE(Int Valor)` | Bool | Indica si el Int cabe en Byte |
| `Fcc_FITSCHAR(Int Valor)` | Bool | Indica si el Int es un carácter Unicode |
| `Fcc_ISEXACT(Int Valor)` | Bool | Indica si el Int cabe en Double sin pérdida |
| `Fcc_ROUNDINT(Double Valor)` | Int | Int más próximo. Las mitades se alejan de cero |
| `Fcc_CLAMP(Int Valor, Int Minimo, Int Maximo)` | Int | Limita el valor al intervalo |
| `Fcc_DOUBLESTR(Double Valor, Int Digitos)` | Str | Texto con Digitos significativos. Con 0, el más corto que recupera el valor |
| `Fcc_DOUBLEBITS(Double Valor)` | Int | Los 64 bits IEEE 754 del Double |
| `Fcc_BITSDOUBLE(Int Bits)` | Double | Double con los 64 bits indicados |

## AKFORMAT

Formato. [Contrato y límites (portugués)](../libraries/AKFORMAT.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_FMTFIXED(Double Valor, Int Casas)` | Str | Número con decimales fijos |
| `Fcc_FMTSCI(Double Valor, Int Casas)` | Str | Notación científica |
| `Fcc_FMTINT(Int Valor, Str Milhar)` | Str | Int con separador de miles |
| `Fcc_FMTNUM(Double Valor, Int Casas, Str Decimal, Str Milhar)` | Str | Número con los separadores indicados |
| `Fcc_FMTPERCENT(Double Fracao, Int Casas)` | Str | Porcentaje: 0.125 con 1 decimal es 12.5% |
| `Fcc_FMTMONEY(Int Centavos, Str Simbolo, Str Decimal, Str Milhar)` | Str | Valor monetario exacto, en céntimos |
| `Fcc_PADLEFT(Str Texto, Int Largura, Str Caractere)` | Str | Alinea a la derecha, rellenando el inicio |
| `Fcc_PADRIGHT(Str Texto, Int Largura, Str Caractere)` | Str | Alinea a la izquierda, rellenando el final |
| `Fcc_CENTER(Str Texto, Int Largura, Str Caractere)` | Str | Centra el texto |
| `Fcc_ZEROFILL(Int Valor, Int Digitos)` | Str | Int con ceros a la izquierda |

## AKTIME

Fechas y horas. [Contrato y límites (portugués)](../libraries/AKTIME.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_NOW()` | Int | Instante actual en segundos Unix |
| `Fcc_NOWMS()` | Int | Instante actual en milisegundos Unix |
| `Fcc_MONOTONIC()` | Int | Reloj monótono en nanosegundos, para medir intervalos |
| `Fcc_DATEUTC(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | Instante de una fecha UTC |
| `Fcc_DATELOCAL(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | Instante de una fecha en la zona local |
| `Fcc_TIMEPART(Int Instante, Str Parte, Bool Utc)` | Int | year, month, day, hour, minute, second, weekday (0 es domingo) o yearday |
| `Fcc_TIMEFORMAT(Int Instante, Str Formato, Bool Utc)` | Str | Texto con %Y %m %d %H %M %S %j %w %z |
| `Fcc_TIMEISO(Int Instante)` | Str | Texto ISO 8601 en UTC |
| `Fcc_TIMEVALID(Str Texto, Str Formato)` | Bool | Indica si el texto es una fecha válida en el formato |
| `Fcc_TIMEPARSE(Str Texto, Str Formato, Bool Utc)` | Int | Instante de un texto con %Y %m %d %H %M %S %z |
| `Fcc_TIMEDIFF(Int Fim, Int Inicio)` | Int | Diferencia en segundos |
| `Fcc_DAYDIFF(Int Fim, Int Inicio)` | Int | Diferencia en días de calendario UTC |
| `Fcc_ADDDAYS(Int Instante, Int Dias)` | Int | Suma días de 24 horas |
| `Fcc_ADDMONTHS(Int Instante, Int Meses)` | Int | Suma meses en UTC, limitando el día al fin de mes |
| `Fcc_ISLEAP(Int Ano)` | Bool | Indica si el año es bisiesto |
| `Fcc_DAYSINMONTH(Int Ano, Int Mes)` | Int | Cantidad de días del mes |
| `Fcc_UTCOFFSET(Int Instante)` | Int | Diferencia de la zona local con UTC, en segundos |
| `Fcc_SLEEP(Int Milissegundos)` | Void | Suspende el programa |

## AKJSON

JSON. [Contrato y límites (portugués)](../libraries/AKJSON.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_JSONPARSE(Str Texto)` | Json | Documento del texto, o NULL si no es válido |
| `Fcc_JSONVALID(Str Texto)` | Bool | Indica si el texto es JSON válido |
| `Fcc_JSONERR()` | Str | Línea, columna y motivo del último fallo |
| `Fcc_JSONSTR(Json Documento)` | Str | Texto JSON compacto |
| `Fcc_JSONPRETTY(Json Documento, Int Recuo)` | Str | Texto JSON con sangría |
| `Fcc_JSONOBJECT()` | Json | Objeto vacío |
| `Fcc_JSONARRAY()` | Json | Array vacío |
| `Fcc_JSONNULL()` | Json | Valor null |
| `Fcc_JSONFROMSTR(Str Texto)` | Json | Valor de texto |
| `Fcc_JSONFROMINT(Int Valor)` | Json | Valor entero |
| `Fcc_JSONFROMDOUBLE(Double Valor)` | Json | Valor real finito |
| `Fcc_JSONFROMBOOL(Bool Valor)` | Json | Valor booleano |
| `Fcc_JSONTYPE(Json Valor)` | Str | null, bool, int, double, string, array u object |
| `Fcc_JSONISNULL(Json Valor)` | Bool | Indica si es null o está ausente |
| `Fcc_JSONTEXT(Json Valor)` | Str | Contenido de un texto |
| `Fcc_JSONINT(Json Valor)` | Int | Contenido de un entero |
| `Fcc_JSONDOUBLE(Json Valor)` | Double | Contenido de un número |
| `Fcc_JSONBOOL(Json Valor)` | Bool | Contenido de un booleano |
| `Fcc_JSONLEN(Json Valor)` | Int | Cantidad de elementos o propiedades |
| `Fcc_JSONHAS(Json Objeto, Str Nome)` | Bool | Indica si la propiedad existe |
| `Fcc_JSONGET(Json Objeto, Str Nome)` | Json | Copia de la propiedad, o NULL si no existe |
| `Fcc_JSONAT(Json Array, Int Indice)` | Json | Copia del elemento |
| `Fcc_JSONKEY(Json Objeto, Int Indice)` | Str | Nombre de la propiedad en la posición |
| `Fcc_JSONFIND(Json Documento, Str Caminho)` | Json | Copia de la parte indicada por una ruta /nombre/0 (RFC 6901), o NULL |
| `Fcc_JSONSET(Json Objeto, Str Nome, Json Valor)` | Void | Crea o cambia una propiedad |
| `Fcc_JSONDELETE(Json Objeto, Str Nome)` | Bool | Elimina una propiedad |
| `Fcc_JSONPUSH(Json Array, Json Valor)` | Void | Añade un elemento al final |
| `Fcc_JSONPUT(Json Array, Int Indice, Json Valor)` | Void | Cambia un elemento |
| `Fcc_JSONREMOVE(Json Array, Int Indice)` | Void | Elimina un elemento |
| `Fcc_JSONEQUAL(Json A, Json B)` | Bool | Compara los valores. El orden de las propiedades no importa |
| `Fcc_JSONREAD(Str Caminho)` | Json | Lee un documento, o NULL si falla |
| `Fcc_JSONWRITE(Json Documento, Str Caminho)` | Bool | Guarda el documento con sangría |

## AKCSV

Tablas CSV. [Contrato y límites (portugués)](../libraries/AKCSV.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_CSVPARSE(Str Texto, Str Separador, Bool Cabecalho)` | Csv | Tabla del texto, o NULL si no es válido |
| `Fcc_CSVREAD(Str Caminho, Str Separador, Bool Cabecalho)` | Csv | Lee una tabla, o NULL si falla |
| `Fcc_CSVERR()` | Str | Línea y motivo del último fallo |
| `Fcc_CSVNEW(Int Colunas)` | Csv | Tabla vacía |
| `Fcc_CSVSTR(Csv Tabela, Str Separador)` | Str | Texto CSV, con comillas donde hacen falta |
| `Fcc_CSVWRITE(Csv Tabela, Str Caminho, Str Separador)` | Bool | Guarda la tabla |
| `Fcc_CSVROWS(Csv Tabela)` | Int | Cantidad de filas, sin el encabezado |
| `Fcc_CSVCOLS(Csv Tabela)` | Int | Cantidad de columnas |
| `Fcc_CSVADDROW(Csv Tabela)` | Void | Añade una fila vacía |
| `Fcc_CSVCELL(Csv Tabela, Int Linha, Int Coluna)` | Str | Texto de la celda |
| `Fcc_CSVSETCELL(Csv Tabela, Int Linha, Int Coluna, Str Texto)` | Void | Cambia la celda |
| `Fcc_CSVHEADER(Csv Tabela, Int Coluna)` | Str | Nombre de la columna |
| `Fcc_CSVSETHEADER(Csv Tabela, Int Coluna, Str Nome)` | Void | Cambia el nombre de la columna |
| `Fcc_CSVCOLUMN(Csv Tabela, Str Nome)` | Int | Posición de la columna con el nombre, o -1 |
| `Fcc_CSVINT(Csv Tabela, Int Linha, Int Coluna)` | Int | Celda como Int |
| `Fcc_CSVDOUBLE(Csv Tabela, Int Linha, Int Coluna)` | Double | Celda como Double |
| `Fcc_CSVVECTOR(Csv Tabela, Int Coluna)` | Vector | Columna numérica como Vector, para AKSTAT |

## AKSYS

Sistema operativo. [Contrato y límites (portugués)](../libraries/AKSYS.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_OSNAME()` | Str | Nombre del sistema operativo |
| `Fcc_OSVERSION()` | Str | Versión del núcleo |
| `Fcc_OSARCH()` | Str | Arquitectura de la máquina |
| `Fcc_HOSTNAME()` | Str | Nombre de la máquina |
| `Fcc_CPUCOUNT()` | Int | Procesadores activos |
| `Fcc_PAGESIZE()` | Int | Bytes de una página de memoria |
| `Fcc_MEMTOTAL()` | Int | Bytes de memoria de la máquina |
| `Fcc_MEMFREE()` | Int | Bytes de memoria disponibles |
| `Fcc_MEMUSED()` | Int | Bytes de memoria del programa |
| `Fcc_DISKFREE(Str Caminho)` | Int | Bytes libres en el disco de la ruta, o -1 |
| `Fcc_UPTIME()` | Int | Segundos desde el inicio de la máquina |
| `Fcc_CPUTIME()` | Double | Segundos de procesador usados por el programa |
| `Fcc_PID()` | Int | Número del proceso |
| `Fcc_PARENTPID()` | Int | Número del proceso padre |
| `Fcc_USERID()` | Int | Número del usuario |
| `Fcc_PROGRAMPATH()` | Str | Ruta del programa |
| `Fcc_ARGCOUNT()` | Int | Cantidad de argumentos, sin el nombre del programa |
| `Fcc_ARG(Int Indice)` | Str | Argumento en la posición, desde 0 |
| `Fcc_HASENV(Str Nome)` | Bool | Indica si la variable de entorno existe |
| `Fcc_ENV(Str Nome)` | Str | Variable de entorno, o texto vacío |
| `Fcc_SETENV(Str Nome, Str Valor)` | Bool | Cambia la variable solo en este programa |
| `Fcc_CWD()` | Str | Carpeta actual |
| `Fcc_CHDIR(Str Caminho)` | Bool | Cambia la carpeta actual |
| `Fcc_SYSERR()` | Str | Motivo del último fallo |

## AKGEOMATH

Geometría. [Contrato y límites (portugués)](../libraries/AKGEOMATH.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_DEG2RAD(Double Graus)` | Double | Grados a radianes |
| `Fcc_RAD2DEG(Double Radianos)` | Double | Radianes a grados |
| `Fcc_WRAPANGLE(Double Angulo)` | Double | Mismo ángulo entre -PI y PI |
| `Fcc_POINT2(Double X, Double Y)` | Vector | Punto del plano |
| `Fcc_POINT3(Double X, Double Y, Double Z)` | Vector | Punto del espacio |
| `Fcc_DISTANCE(Vector A, Vector B)` | Double | Distancia entre puntos |
| `Fcc_MIDPOINT(Vector A, Vector B)` | Vector | Punto medio |
| `Fcc_ANGLEBETWEEN(Vector U, Vector V)` | Double | Ángulo entre dos vectores, de 0 a PI |
| `Fcc_LINEDIST(Vector Ponto, Vector A, Vector B)` | Double | Distancia a la recta por A y B |
| `Fcc_SEGMENTDIST(Vector Ponto, Vector A, Vector B)` | Double | Distancia al segmento de A a B |
| `Fcc_PLANE(Vector A, Vector B, Vector C)` | Vector | Plano por tres puntos: normal unitaria y desplazamiento |
| `Fcc_PLANEDIST(Vector Ponto, Vector Plano)` | Double | Distancia al plano |
| `Fcc_LINEPLANE(Vector A, Vector B, Vector Plano)` | Vector | Encuentro de la recta con el plano |
| `Fcc_PARALLEL(Vector U, Vector V)` | Bool | Indica si los vectores son paralelos |
| `Fcc_LINECROSS(Vector A, Vector B, Vector C, Vector D)` | Vector | Encuentro de las rectas AB y CD en el plano |
| `Fcc_SEGMENTCROSS(Vector A, Vector B, Vector C, Vector D)` | Bool | Indica si los segmentos AB y CD se tocan |
| `Fcc_CIRCLEHITS(Vector A, Vector B, Vector Centro, Double Raio)` | Int | Cantidad de encuentros de la recta con la circunferencia o esfera |
| `Fcc_LINECIRCLE(Vector A, Vector B, Vector Centro, Double Raio)` | Matrix | Encuentros de la recta con la circunferencia o esfera, uno por fila |
| `Fcc_CIRCLEAREA(Double Raio)` | Double | Área del círculo |
| `Fcc_CIRCLELENGTH(Double Raio)` | Double | Longitud de la circunferencia |
| `Fcc_SECTORAREA(Double Raio, Double Angulo)` | Double | Área del sector circular |
| `Fcc_ELLIPSEAREA(Double SemieixoA, Double SemieixoB)` | Double | Área de la elipse |
| `Fcc_TRAPAREA(Double BaseMaior, Double BaseMenor, Double Altura)` | Double | Área del trapecio |
| `Fcc_HERON(Double A, Double B, Double C)` | Double | Área del triángulo por los lados |
| `Fcc_TRIANGLEAREA(Vector A, Vector B, Vector C)` | Double | Área del triángulo por los vértices |
| `Fcc_POLYGONAREA(Matrix Vertices)` | Double | Área del polígono simple, con un vértice por fila |
| `Fcc_POLYGONLENGTH(Matrix Vertices)` | Double | Perímetro del polígono |
| `Fcc_POLYGONCENTER(Matrix Vertices)` | Vector | Centroide del polígono |
| `Fcc_INPOLYGON(Matrix Vertices, Vector Ponto)` | Bool | Indica si el punto está en el polígono o en el borde |
| `Fcc_SPHEREAREA(Double Raio)` | Double | Superficie de la esfera |
| `Fcc_SPHEREVOLUME(Double Raio)` | Double | Volumen de la esfera |
| `Fcc_CYLINDERAREA(Double Raio, Double Altura)` | Double | Superficie total del cilindro |
| `Fcc_CYLINDERVOLUME(Double Raio, Double Altura)` | Double | Volumen del cilindro |
| `Fcc_CONEAREA(Double Raio, Double Altura)` | Double | Superficie total del cono |
| `Fcc_CONEVOLUME(Double Raio, Double Altura)` | Double | Volumen del cono |
| `Fcc_BOXAREA(Double A, Double B, Double C)` | Double | Superficie del paralelepípedo |
| `Fcc_BOXVOLUME(Double A, Double B, Double C)` | Double | Volumen del paralelepípedo |
| `Fcc_PYRAMIDVOLUME(Double AreaBase, Double Altura)` | Double | Volumen de la pirámide |
| `Fcc_TETRAVOLUME(Vector A, Vector B, Vector C, Vector D)` | Double | Volumen del tetraedro |
| `Fcc_TORUSVOLUME(Double RaioMaior, Double RaioTubo)` | Double | Volumen del toro |
| `Fcc_POLAR2CART(Double R, Double Teta)` | Vector | Polares a cartesianas |
| `Fcc_CART2POLAR(Double X, Double Y)` | Vector | Cartesianas a polares |
| `Fcc_SPHERE2CART(Double R, Double Polar, Double Azimute)` | Vector | Esféricas a cartesianas. El ángulo polar parte del eje z |
| `Fcc_CART2SPHERE(Double X, Double Y, Double Z)` | Vector | Cartesianas a esféricas |
| `Fcc_CYL2CART(Double R, Double Teta, Double Z)` | Vector | Cilíndricas a cartesianas |
| `Fcc_CART2CYL(Double X, Double Y, Double Z)` | Vector | Cartesianas a cilíndricas |
| `Fcc_ROT2(Double Angulo)` | Matrix | Rotación del plano |
| `Fcc_ROTX(Double Angulo)` | Matrix | Rotación alrededor de x |
| `Fcc_ROTY(Double Angulo)` | Matrix | Rotación alrededor de y |
| `Fcc_ROTZ(Double Angulo)` | Matrix | Rotación alrededor de z |
| `Fcc_ROTAXIS(Vector Eixo, Double Angulo)` | Matrix | Rotación alrededor de un eje |
| `Fcc_ROTEULER(Double Guinada, Double Arfagem, Double Rolagem)` | Matrix | Rotación Rz Ry Rx |
| `Fcc_SCALEMATRIX(Double X, Double Y, Double Z)` | Matrix | Escala por eje |
| `Fcc_AFFINE(Matrix Matriz, Vector Translacao)` | Matrix | Transformación 4x4: matriz 3x3 y después traslación |
| `Fcc_TRANSFORM(Matrix Matriz, Vector Ponto)` | Vector | Aplica la transformación 2x2, 3x3 o 4x4 |
| `Fcc_QUATAXIS(Vector Eixo, Double Angulo)` | Vector | Cuaternión [w, x, y, z] de la rotación |
| `Fcc_QUATMUL(Vector P, Vector Q)` | Vector | Producto de cuaterniones: primero Q, después P |
| `Fcc_QUATROTATE(Vector Quaternion, Vector Ponto)` | Vector | Gira el punto |

## AKUNIT

Unidades de medida. [Contrato y límites (portugués)](../libraries/AKUNIT.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_UNITCONVERT(Double Valor, Str De, Str Para)` | Double | Convierte entre unidades de la misma magnitud |
| `Fcc_UNITCOMPATIBLE(Str A, Str B)` | Bool | Indica si las unidades miden la misma magnitud |
| `Fcc_UNITVALID(Str Unidade)` | Bool | Indica si se reconoce la unidad |
| `Fcc_UNITFACTOR(Str Unidade)` | Double | Valor de la unidad en el SI |
| `Fcc_UNITDIMENSION(Str Unidade)` | Str | Unidades de base del SI, como m*kg*s^-2 |
| `Fcc_UNITERR()` | Str | Motivo de la última unidad no válida |

## AKPHYS

Física. [Contrato y límites (portugués)](../libraries/AKPHYS.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_PHYSCONST(Str Nome)` | Double | Constante CODATA 2022: c, G, h, hbar, k, e, NA, R, F, eps0, mu0, sigma, wien, me, mp, mn, u, a0, Rinf, alpha, g o atm |
| `Fcc_POSITIONAT(Double X0, Double V0, Double A, Double T)` | Double | Posición en el movimiento uniformemente acelerado |
| `Fcc_VELOCITYAT(Double V0, Double A, Double T)` | Double | Velocidad en el movimiento uniformemente acelerado |
| `Fcc_TORRICELLI(Double V0, Double A, Double Deslocamento)` | Double | Velocidad después del desplazamiento |
| `Fcc_LAUNCHRANGE(Double V, Double Angulo, Double G)` | Double | Alcance del lanzamiento sin rozamiento |
| `Fcc_LAUNCHHEIGHT(Double V, Double Angulo, Double G)` | Double | Altura máxima del lanzamiento |
| `Fcc_LAUNCHTIME(Double V, Double Angulo, Double G)` | Double | Tiempo de vuelo del lanzamiento |
| `Fcc_LAUNCHAT(Double V, Double Angulo, Double G, Double T)` | Vector | Posición [x, y] del lanzamiento |
| `Fcc_FORCE(Double Massa, Double Aceleracao)` | Double | Fuerza resultante, o peso con la gravedad |
| `Fcc_FRICTION(Double Coeficiente, Double Normal)` | Double | Fuerza de rozamiento |
| `Fcc_INCLINE(Double Angulo, Double Atrito, Double G)` | Double | Aceleración en el plano inclinado |
| `Fcc_MOMENTUM(Double Massa, Double Velocidade)` | Double | Cantidad de movimiento |
| `Fcc_SPRINGFORCE(Double K, Double Deformacao)` | Double | Fuerza del muelle |
| `Fcc_DRAG(Double Densidade, Double Velocidade, Double Coeficiente, Double Area)` | Double | Resistencia cuadrática |
| `Fcc_TERMINALSPEED(Double Massa, Double G, Double Densidade, Double Coeficiente, Double Area)` | Double | Velocidad terminal |
| `Fcc_ELASTIC(Double M1, Double V1, Double M2, Double V2)` | Vector | Velocidades después del choque elástico |
| `Fcc_INELASTIC(Double M1, Double V1, Double M2, Double V2)` | Double | Velocidad después del choque totalmente inelástico |
| `Fcc_KINETIC(Double Massa, Double Velocidade)` | Double | Energía cinética |
| `Fcc_POTENTIAL(Double Massa, Double G, Double Altura)` | Double | Energía potencial gravitatoria |
| `Fcc_SPRINGENERGY(Double K, Double Deformacao)` | Double | Energía elástica |
| `Fcc_MASSENERGY(Double Massa)` | Double | Energía en reposo |
| `Fcc_WORK(Double Forca, Double Deslocamento, Double Angulo)` | Double | Trabajo |
| `Fcc_POWER(Double Trabalho, Double Tempo)` | Double | Potencia media |
| `Fcc_GRAVITY(Double M1, Double M2, Double Distancia)` | Double | Fuerza gravitatoria |
| `Fcc_GRAVFIELD(Double Massa, Double Distancia)` | Double | Campo gravitatorio |
| `Fcc_GRAVENERGY(Double M1, Double M2, Double Distancia)` | Double | Energía potencial entre dos masas |
| `Fcc_CENTRIPETAL(Double Velocidade, Double Raio)` | Double | Aceleración centrípeta |
| `Fcc_ANGULARSPEED(Double Periodo)` | Double | Velocidad angular |
| `Fcc_SPRINGPERIOD(Double Massa, Double K)` | Double | Período del oscilador |
| `Fcc_PENDULUMPERIOD(Double Comprimento, Double G)` | Double | Período del péndulo en oscilaciones pequeñas |
| `Fcc_HYDROSTATIC(Double P0, Double Densidade, Double G, Double Profundidade)` | Double | Presión en el líquido |
| `Fcc_BUOYANCY(Double Densidade, Double Volume, Double G)` | Double | Empuje |
| `Fcc_IDEALGAS(Double Mols, Double Temperatura, Double Volume)` | Double | Presión del gas ideal |
| `Fcc_HEAT(Double Massa, Double CalorEspecifico, Double Variacao)` | Double | Calor sensible |
| `Fcc_EXPANSION(Double Comprimento, Double Coeficiente, Double Variacao)` | Double | Longitud después de la dilatación |
| `Fcc_CARNOT(Double Quente, Double Fria)` | Double | Rendimiento máximo entre temperaturas absolutas |
| `Fcc_CONDUCTION(Double Condutividade, Double Area, Double Variacao, Double Espessura)` | Double | Flujo de calor |
| `Fcc_RADIATION(Double Emissividade, Double Area, Double Temperatura)` | Double | Potencia radiada |
| `Fcc_GASSPEED(Double Temperatura, Double MassaMolar)` | Double | Velocidad cuadrática media |
| `Fcc_ADIABATIC(Double P1, Double V1, Double V2, Double Gama)` | Double | Presión después de la transformación adiabática |
| `Fcc_ISOTHERMALWORK(Double Mols, Double Temperatura, Double V1, Double V2)` | Double | Trabajo del gas en la transformación isotérmica |
| `Fcc_ENTROPY(Double Calor, Double Temperatura)` | Double | Variación de entropía |
| `Fcc_COULOMB(Double Q1, Double Q2, Double Distancia)` | Double | Fuerza eléctrica. Positiva en la repulsión |
| `Fcc_ELECTRICFIELD(Double Carga, Double Distancia)` | Double | Campo eléctrico |
| `Fcc_ELECTRICPOTENTIAL(Double Carga, Double Distancia)` | Double | Potencial eléctrico |
| `Fcc_OHM(Double Resistencia, Double Corrente)` | Double | Tensión |
| `Fcc_JOULE(Double Resistencia, Double Corrente)` | Double | Potencia disipada |
| `Fcc_RSERIES(Vector Resistencias)` | Double | Resistencia en serie |
| `Fcc_RPARALLEL(Vector Resistencias)` | Double | Resistencia en paralelo |
| `Fcc_CAPENERGY(Double Capacitancia, Double Tensao)` | Double | Energía del condensador |
| `Fcc_PLATECAP(Double Permissividade, Double Area, Double Distancia)` | Double | Capacidad de placas paralelas |
| `Fcc_CAPCHARGE(Double R, Double C, Double Tensao, Double T)` | Double | Tensión del condensador en carga |
| `Fcc_WIREFIELD(Double Corrente, Double Distancia)` | Double | Campo magnético del hilo recto |
| `Fcc_SOLENOIDFIELD(Double EspirasPorMetro, Double Corrente)` | Double | Campo magnético del solenoide |
| `Fcc_FARADAY(Double Espiras, Double VariacaoFluxo, Double Tempo)` | Double | Fuerza electromotriz inducida |
| `Fcc_LORENTZ(Double Carga, Vector E, Vector V, Vector B)` | Vector | Fuerza sobre la carga |
| `Fcc_PHOTON(Double Frequencia)` | Double | Energía del fotón |
| `Fcc_WAVELENGTH(Double Velocidade, Double Frequencia)` | Double | Longitud de onda |
| `Fcc_LORENTZFACTOR(Double Velocidade)` | Double | Factor de Lorentz |

## AKASTRO

Astronomía. [Contrato y límites (portugués)](../libraries/AKASTRO.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_BODYGM(Str Corpo)` | Double | Parámetro gravitatorio: sol, mercurio, venus, terra, lua, marte, jupiter, saturno, urano o netuno |
| `Fcc_BODYMASS(Str Corpo)` | Double | Masa |
| `Fcc_BODYRADIUS(Str Corpo)` | Double | Radio medio |
| `Fcc_BODYAXIS(Str Corpo)` | Double | Semieje mayor de la órbita |
| `Fcc_PARALLAX(Double Segundos)` | Double | Distancia en pársecs por la paralaje en segundos de arco |
| `Fcc_MAGDIST(Double Aparente, Double Absoluta)` | Double | Distancia en pársecs por las magnitudes |
| `Fcc_ABSMAG(Double Aparente, Double Parsecs)` | Double | Magnitud absoluta |
| `Fcc_REDSHIFTSPEED(Double Z)` | Double | Velocidad radial relativista |
| `Fcc_ORBITPERIOD(Double Semieixo, Double GM)` | Double | Período orbital |
| `Fcc_ORBITSPEED(Double Raio, Double GM)` | Double | Velocidad de la órbita circular |
| `Fcc_ESCAPESPEED(Double Raio, Double GM)` | Double | Velocidad de escape |
| `Fcc_VISVIVA(Double Raio, Double Semieixo, Double GM)` | Double | Velocidad en un punto de la órbita |
| `Fcc_ORBITAXIS(Double Periodo, Double GM)` | Double | Semieje mayor por el período |
| `Fcc_PERIAPSIS(Double Semieixo, Double Excentricidade)` | Double | Distancia menor |
| `Fcc_APOAPSIS(Double Semieixo, Double Excentricidade)` | Double | Distancia mayor |
| `Fcc_SYNODIC(Double T1, Double T2)` | Double | Período sinódico |
| `Fcc_HILL(Double Semieixo, Double Excentricidade, Double Massa, Double MassaCentral)` | Double | Radio de la esfera de Hill |
| `Fcc_ROCHE(Double Raio, Double Densidade, Double DensidadeSatelite)` | Double | Límite de Roche del satélite rígido |
| `Fcc_SCHWARZSCHILD(Double Massa)` | Double | Radio de Schwarzschild |
| `Fcc_KEPLER(Double AnomaliaMedia, Double Excentricidade)` | Double | Anomalía excéntrica |
| `Fcc_TRUEANOMALY(Double AnomaliaExcentrica, Double Excentricidade)` | Double | Anomalía verdadera |
| `Fcc_MEANANOMALY(Double Tempo, Double Periodo)` | Double | Anomalía media desde el periastro |
| `Fcc_ORBITRADIUS(Double Semieixo, Double Excentricidade, Double AnomaliaVerdadeira)` | Double | Distancia al foco |
| `Fcc_HOHMANN(Double R1, Double R2, Double GM)` | Vector | Dos variaciones de velocidad y el tiempo de la transferencia |
| `Fcc_ORBITSTATE(Vector Elementos, Double GM)` | Vector | Posición y velocidad a partir de [a, e, i, nodo, argumento, anomalía] |
| `Fcc_ORBITELEMENTS(Vector Estado, Double GM)` | Vector | Elementos orbitales a partir de la posición y velocidad |
| `Fcc_JULIANDATE(Double SegundosUnix)` | Double | Fecha juliana |
| `Fcc_SIDEREAL(Double DataJuliana, Double Longitude)` | Double | Tiempo sidéreo medio local en radianes |
| `Fcc_EQ2ECL(Double Ascensao, Double Declinacao)` | Vector | Ecuatoriales a eclípticas J2000 |
| `Fcc_ECL2EQ(Double Longitude, Double Latitude)` | Vector | Eclípticas a ecuatoriales J2000 |
| `Fcc_EQ2GAL(Double Ascensao, Double Declinacao)` | Vector | Ecuatoriales a galácticas |
| `Fcc_GAL2EQ(Double Longitude, Double Latitude)` | Vector | Galácticas a ecuatoriales |
| `Fcc_EQ2HOR(Double Ascensao, Double Declinacao, Double Latitude, Double TempoSideral)` | Vector | Acimut, de norte a este, y altura |
| `Fcc_HOR2EQ(Double Azimute, Double Altura, Double Latitude, Double TempoSideral)` | Vector | Ascensión recta y declinación |
| `Fcc_SKYDIST(Double A1, Double D1, Double A2, Double D2)` | Double | Separación angular |
| `Fcc_HMS2RAD(Double Horas, Double Minutos, Double Segundos)` | Double | Ascensión recta en radianes |
| `Fcc_DMS2RAD(Double Graus, Double Minutos, Double Segundos)` | Double | Ángulo en radianes. El signo es el de los grados |

## AKOPT

Optimización. [Contrato y límites (portugués)](../libraries/AKOPT.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_MINIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Mínimo en el intervalo por el método de Brent |
| `Fcc_MAXIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Máximo en el intervalo por el método de Brent |
| `Fcc_GOLDEN(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Mínimo en el intervalo por la sección áurea |
| `Fcc_MINIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Mínimo sin derivadas por el método de Nelder-Mead |
| `Fcc_MAXIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Máximo sin derivadas por el método de Nelder-Mead |
| `Fcc_GRADMIN(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Mínimo por BFGS con gradiente numérico |
| `Fcc_GRADMINWITH(FBACK Double(Vector) Funcao, FBACK Vector(Vector) Gradiente, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Mínimo por BFGS con el gradiente del programa |
| `Fcc_GRADIENT(FBACK Double(Vector) Funcao, Vector Ponto)` | Vector | Gradiente numérico |
| `Fcc_OPTCONVERGED()` | Bool | Indica si la última búsqueda alcanzó la tolerancia |
| `Fcc_OPTITER()` | Int | Iteraciones de la última búsqueda |
| `Fcc_OPTVALUE()` | Double | Valor de la función en el punto encontrado |
| `Fcc_OPTSTATUS()` | Str | Motivo del fin de la última búsqueda |

## AKODE

Ecuaciones diferenciales. [Contrato y límites (portugués)](../libraries/AKODE.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_ODEEULER(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solución en T1 por el método de Euler |
| `Fcc_ODEHEUN(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solución en T1 por el método de Euler mejorado |
| `Fcc_ODERK4(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solución en T1 por Runge-Kutta de cuarto orden |
| `Fcc_ODEEULERSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | Sistema por el método de Euler |
| `Fcc_ODEHEUNSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | Sistema por el método de Euler mejorado |
| `Fcc_ODERK4SYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | Sistema por Runge-Kutta de cuarto orden |
| `Fcc_ODEPATH(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Matrix | Trayectoria por Runge-Kutta: t y estado en cada fila |
| `Fcc_ODEADAPT(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Double Tolerancia, Int Limite)` | Vector | Sistema con paso automático (Dormand-Prince 5(4)) |
| `Fcc_ODESTEPS()` | Int | Pasos aceptados en la última solución |
| `Fcc_ODEREFUSED()` | Int | Pasos repetidos por la última solución adaptativa |

## AKFFT

Transformada de Fourier. [Contrato y límites (portugués)](../libraries/AKFFT.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_FFT(Vector Sinal)` | Matrix | Espectro de una señal real de hasta 4096 muestras |
| `Fcc_FFTCOMPLEX(Matrix Sinal)` | Matrix | Espectro de una señal compleja de dos columnas |
| `Fcc_IFFT(Matrix Espectro)` | Matrix | Transformada inversa, con dos columnas |
| `Fcc_IFFTREAL(Matrix Espectro)` | Vector | Señal real del espectro |
| `Fcc_DFT(Vector Sinal)` | Matrix | Espectro por la definición |
| `Fcc_MAGNITUDE(Matrix Espectro)` | Vector | Magnitud de cada frecuencia |
| `Fcc_PHASE(Matrix Espectro)` | Vector | Fase de cada frecuencia en radianes |
| `Fcc_POWERSPECTRUM(Matrix Espectro)` | Vector | Cuadrado de la magnitud dividido por N |
| `Fcc_FFTFREQ(Int Amostras, Double Taxa)` | Vector | Frecuencia de cada fila del espectro |
| `Fcc_FFTSHIFT(Matrix Espectro)` | Matrix | Pone la frecuencia cero en el centro |
| `Fcc_FFTBIN(Matrix Espectro, Int Indice)` | Complex | Valor Complex de la frecuencia |
| `Fcc_FFTSETBIN(Matrix Espectro, Int Indice, Complex Valor)` | Void | Cambia el valor de la frecuencia |

## AKSIGNAL

Señales y filtros. [Contrato y límites (portugués)](../libraries/AKSIGNAL.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_SINEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Onda sinusoidal |
| `Fcc_SQUAREWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Onda cuadrada |
| `Fcc_SAWWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Onda de diente de sierra |
| `Fcc_TRIANGLEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Onda triangular |
| `Fcc_CHIRP(Int Amostras, Double F0, Double F1, Double Taxa)` | Vector | Senoidal con frecuencia creciente de F0 a F1 |
| `Fcc_SAMPLE(FBACK Double(Double) Funcao, Double T0, Double Taxa, Int Amostras)` | Vector | Muestras de una función del programa |
| `Fcc_PEAK(Vector Sinal)` | Double | Mayor valor absoluto |
| `Fcc_NORMALIZE(Vector Sinal)` | Vector | Señal con pico 1 |
| `Fcc_REMOVEMEAN(Vector Sinal)` | Vector | Señal con media cero |
| `Fcc_ENERGY(Vector Sinal)` | Double | Suma de los cuadrados |
| `Fcc_RMS(Vector Sinal)` | Double | Raíz de la media de los cuadrados |
| `Fcc_CONVOLVE(Vector X, Vector Y)` | Vector | Convolución completa |
| `Fcc_CORRELATE(Vector X, Vector Y)` | Vector | Correlación cruzada completa. El retardo 0 está en la posición N de Y menos 1 |
| `Fcc_WINDOW(Str Nome, Int Amostras)` | Vector | Ventana rect, hann, hamming o blackman |
| `Fcc_FIRLOW(Int Coeficientes, Double Corte, Double Taxa)` | Vector | Filtro FIR paso bajo |
| `Fcc_FIRHIGH(Int Coeficientes, Double Corte, Double Taxa)` | Vector | Filtro FIR paso alto |
| `Fcc_FIRBAND(Int Coeficientes, Double Inicio, Double Fim, Double Taxa)` | Vector | Filtro FIR paso banda |
| `Fcc_FILTERFIR(Vector B, Vector Sinal)` | Vector | Aplica el filtro FIR |
| `Fcc_FILTERIIR(Vector B, Vector A, Vector Sinal)` | Vector | Aplica el filtro IIR |
| `Fcc_BIQUADLOW(Double Corte, Double Taxa, Double Q)` | Matrix | Coeficientes de segundo orden paso bajo |
| `Fcc_BIQUADHIGH(Double Corte, Double Taxa, Double Q)` | Matrix | Coeficientes de segundo orden paso alto |
| `Fcc_FILTERBIQUAD(Matrix Coeficientes, Vector Sinal)` | Vector | Aplica el filtro de segundo orden |
| `Fcc_MOVINGAVG(Vector Sinal, Int Janela)` | Vector | Media móvil centrada |
| `Fcc_MEDIANFILTER(Vector Sinal, Int Janela)` | Vector | Mediana móvil centrada |
| `Fcc_RESAMPLE(Vector Sinal, Int Amostras)` | Vector | Nueva cantidad de muestras por interpolación lineal |
| `Fcc_DECIMATE(Vector Sinal, Int Fator)` | Vector | Conserva una muestra de cada Fator |

## AKPIXEL

Imágenes. [Contrato y límites (portugués)](../libraries/AKPIXEL.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_RGB(Int R, Int G, Int B)` | Int | Color opaco 0xRRGGBBAA |
| `Fcc_RGBA(Int R, Int G, Int B, Int A)` | Int | Color con transparencia |
| `Fcc_COLORCHANNEL(Int Cor, Int Canal)` | Int | Canal del color: 0 R, 1 G, 2 B, 3 A |
| `Fcc_IMGNEW(Int Largura, Int Altura, Int Cor)` | Image | Imagen rellena con un color |
| `Fcc_IMGCOPY(Image Imagem)` | Image | Copia independiente |
| `Fcc_IMGWIDTH(Image Imagem)` | Int | Ancho |
| `Fcc_IMGHEIGHT(Image Imagem)` | Int | Alto |
| `Fcc_IMGPIXEL(Image Imagem, Int X, Int Y)` | Int | Color del píxel |
| `Fcc_IMGSET(Image Imagem, Int X, Int Y, Int Cor)` | Void | Cambia el píxel |
| `Fcc_IMGGRAY(Image Imagem)` | Image | Tonos de gris (BT.601) |
| `Fcc_IMGINVERT(Image Imagem)` | Image | Negativo |
| `Fcc_IMGBRIGHT(Image Imagem, Double Soma)` | Image | Brillo |
| `Fcc_IMGCONTRAST(Image Imagem, Double Fator)` | Image | Contraste |
| `Fcc_IMGTHRESHOLD(Image Imagem, Int Limite)` | Image | Blanco y negro |
| `Fcc_IMGCROP(Image Imagem, Int X, Int Y, Int Largura, Int Altura)` | Image | Recorte |
| `Fcc_IMGRESIZE(Image Imagem, Int Largura, Int Altura)` | Image | Cambia el tamaño con interpolación o media de área |
| `Fcc_IMGNEAREST(Image Imagem, Int Largura, Int Altura)` | Image | Cambia el tamaño por el píxel más próximo |
| `Fcc_IMGROTATE(Image Imagem, Int Quartos)` | Image | Gira cuartos de vuelta en sentido horario |
| `Fcc_IMGTURN(Image Imagem, Double Angulo, Int Fundo)` | Image | Gira cualquier ángulo en radianes, en sentido horario |
| `Fcc_IMGFLIPH(Image Imagem)` | Image | Refleja en horizontal |
| `Fcc_IMGFLIPV(Image Imagem)` | Image | Refleja en vertical |
| `Fcc_IMGFILTER(Image Imagem, Matrix Nucleo)` | Image | Aplica un núcleo de dimensiones impares |
| `Fcc_IMGBLUR(Image Imagem, Double Desvio)` | Image | Desenfoque gaussiano |
| `Fcc_IMGSHARPEN(Image Imagem)` | Image | Nitidez |
| `Fcc_IMGEDGES(Image Imagem)` | Image | Bordes (Sobel) |
| `Fcc_IMGMATRIX(Image Imagem, Int Canal)` | Matrix | Canal como Matrix |
| `Fcc_IMGFROMMATRIX(Matrix Valores)` | Image | Imagen en tonos de gris |
| `Fcc_IMGERR()` | Str | Motivo del último fallo |
| `Fcc_IMGLOAD(Str Caminho)` | Image | Lee PNG, JPEG, BMP, PPM o PGM, o devuelve NULL |
| `Fcc_IMGSAVE(Image Imagem, Str Caminho)` | Bool | Guarda PNG, JPEG, BMP o PPM, según la extensión |

## AKQUALY

Pruebas e informes de calidad. [Contrato y límites (portugués)](../libraries/AKQUALY.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_SUITE(Str Nome)` | Qualy | Crea una suite independiente |
| `Fcc_CHECK(Qualy Suite, Str Nome, Bool Condicao, Str Mensagem)` | Bool | Registra un caso y devuelve la condición |
| `Fcc_TEST(Qualy Suite, Str Nome, FBACK Bool() Caso)` | Bool | Ejecuta un callback Bool y registra el resultado |
| `Fcc_TESTWITH(Qualy Suite, Str Nome, FBACK Bool() Antes, FBACK Bool() Caso, FBACK Bool() Depois)` | Bool | Ejecuta preparación, prueba y cierre |
| `Fcc_SKIP(Qualy Suite, Str Nome, Str Motivo)` | Void | Registra un caso omitido con motivo |
| `Fcc_TESTCOUNT(Qualy Suite)` | Int | Número de casos registrados |
| `Fcc_TESTPASSED(Qualy Suite)` | Int | Número de casos aprobados |
| `Fcc_TESTFAILED(Qualy Suite)` | Int | Número de casos fallidos |
| `Fcc_TESTSKIPPED(Qualy Suite)` | Int | Número de casos omitidos |
| `Fcc_TESTEXIT(Qualy Suite)` | Int | Cero con un aprobado y sin fallos; uno en otro caso |
| `Fcc_TESTDURATION(Qualy Suite)` | Int | Duración total en nanosegundos |
| `Fcc_ASSERTEQUALINT(Int Obtido, Int Esperado)` | Bool | Compara enteros exactamente |
| `Fcc_ASSERTNOTEQUALINT(Int Obtido, Int Esperado)` | Bool | Comprueba desigualdad de enteros |
| `Fcc_ASSERTEQUALSTR(Str Obtido, Str Esperado)` | Bool | Compara textos exactamente |
| `Fcc_ASSERTNOTEQUALSTR(Str Obtido, Str Esperado)` | Bool | Comprueba desigualdad de textos |
| `Fcc_ASSERTTRUE(Bool Condicao)` | Bool | Comprueba una condición verdadera |
| `Fcc_ASSERTFALSE(Bool Condicao)` | Bool | Comprueba una condición falsa |
| `Fcc_ASSERTNEAR(Double Obtido, Double Esperado, Double Tolerancia)` | Bool | Compara valores finitos con tolerancia absoluta |
| `Fcc_ASSERTCONTAINS(Str Texto, Str Procurado)` | Bool | Comprueba si un texto contiene una subcadena |
| `Fcc_REPORTJSON(Qualy Suite, Str Arquivo)` | Bool | Escribe el informe JSON de forma atómica |
| `Fcc_REPORTJUNIT(Qualy Suite, Str Arquivo)` | Bool | Escribe el informe JUnit XML de forma atómica |
| `Fcc_QUALYERR()` | Str | Motivo del último fallo de escritura |

## AKREGEX

Expresiones regulares. [Contrato y límites (portugués)](../libraries/AKREGEX.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_REGEXVALID(Str Expressao)` | Bool | Indica si la expresión es válida |
| `Fcc_REGEXERR()` | Str | Posición y motivo de la última expresión no válida |
| `Fcc_REGEXTEST(Str Expressao, Str Texto)` | Bool | Indica si la expresión aparece en el texto |
| `Fcc_REGEXMATCH(Str Expressao, Str Texto)` | Bool | Indica si la expresión describe todo el texto |
| `Fcc_REGEXFIND(Str Expressao, Str Texto, Int Inicio)` | Int | Posición de la primera aparición, o -1 |
| `Fcc_REGEXGROUPS(Str Expressao, Str Texto)` | StrList | Coincidencia completa y sus grupos, o NULL |
| `Fcc_REGEXALL(Str Expressao, Str Texto)` | StrList | Todas las apariciones |
| `Fcc_REGEXREPLACE(Str Expressao, Str Texto, Str Novo)` | Str | Sustituye las apariciones. $1 es el primer grupo y $$ un signo de dólar |

## AKCRYPTO

Criptografía. [Contrato y límites (portugués)](../libraries/AKCRYPTO.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_SHA256(Str Texto)` | Str | SHA-256 del texto, en hexadecimal |
| `Fcc_SHA512(Str Texto)` | Str | SHA-512 del texto, en hexadecimal |
| `Fcc_SHA256HEX(Str Hex)` | Str | SHA-256 de bytes en hexadecimal |
| `Fcc_SHA256FILE(Str Caminho)` | Str | SHA-256 de un archivo, o texto vacío si falla |
| `Fcc_HMACSHA256(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-256 |
| `Fcc_HMACSHA512(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-512 |
| `Fcc_RANDOMHEX(Int Bytes)` | Str | Bytes aleatorios seguros, en hexadecimal |
| `Fcc_PBKDF2(Str Senha, Str SalHex, Int Iteracoes, Int Bytes)` | Str | Clave derivada con PBKDF2-HMAC-SHA-256 |
| `Fcc_SCRYPT(Str Senha, Str SalHex, Int N, Int R, Int P, Int Bytes)` | Str | Clave derivada con scrypt |
| `Fcc_HKDF(Str ChaveHex, Str SalHex, Str Contexto, Int Bytes)` | Str | Clave derivada con HKDF-SHA-256 |
| `Fcc_AESENCRYPT(Str ChaveHex, Str Texto, Str Contexto)` | Str | AES-GCM con nonce aleatorio: nonce, datos y autenticación en hexadecimal |
| `Fcc_AESVERIFY(Str ChaveHex, Str Cifrado, Str Contexto)` | Bool | Indica si clave, datos y contexto coinciden |
| `Fcc_AESDECRYPT(Str ChaveHex, Str Cifrado, Str Contexto)` | Str | Texto original. Detiene el programa si falla la autenticación |
| `Fcc_HASHEQUAL(Str A, Str B)` | Bool | Compara resúmenes en tiempo constante |
| `Fcc_CRYPTOERR()` | Str | Motivo del último fallo |

## AKDB

Bases de datos. [Contrato y límites (portugués)](../libraries/AKDB.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_DBOPEN(Str Banco, Str Conexao, Int Milissegundos)` | Database | Abre sqlite, postgresql, mysql, mariadb, mongodb o redis. NULL si falla |
| `Fcc_DBCLOSE(Database Banco)` | Void | Cierra la conexión y deshace la transacción abierta |
| `Fcc_DBAVAILABLE(Str Banco)` | Bool | Indica si el cliente de la base de datos está instalado |
| `Fcc_DBERR()` | Str | Motivo del último fallo |
| `Fcc_DBEXEC(Database Banco, Str Sql, Json Parametros)` | Int | Ejecuta un comando SQL y devuelve las filas cambiadas, o -1 |
| `Fcc_DBQUERY(Database Banco, Str Sql, Json Parametros)` | DbResult | Ejecuta una consulta SQL, o devuelve NULL |
| `Fcc_DBCOMMAND(Database Banco, Json Comando)` | Json | Comando MongoDB en objeto o Redis en array, o NULL si falla |
| `Fcc_DBBEGIN(Database Banco)` | Bool | Inicia una transacción |
| `Fcc_DBCOMMIT(Database Banco)` | Bool | Confirma la transacción |
| `Fcc_DBROLLBACK(Database Banco)` | Bool | Deshace la transacción |
| `Fcc_DBROWS(DbResult Resultado)` | Int | Cantidad de filas |
| `Fcc_DBCOLS(DbResult Resultado)` | Int | Cantidad de columnas |
| `Fcc_DBCOLNAME(DbResult Resultado, Int Coluna)` | Str | Nombre de la columna |
| `Fcc_DBCOLUMN(DbResult Resultado, Str Nome)` | Int | Posición de la columna con el nombre, o -1 |
| `Fcc_DBISNULL(DbResult Resultado, Int Linha, Int Coluna)` | Bool | Indica si la celda es NULL |
| `Fcc_DBTEXT(DbResult Resultado, Int Linha, Int Coluna)` | Str | Celda como texto |
| `Fcc_DBINT(DbResult Resultado, Int Linha, Int Coluna)` | Int | Celda entera |
| `Fcc_DBDOUBLE(DbResult Resultado, Int Linha, Int Coluna)` | Double | Celda numérica |
| `Fcc_DBJSON(DbResult Resultado)` | Json | Array con un objeto por fila |

## AKNET

Red y HTTP. [Contrato y límites (portugués)](../libraries/AKNET.md).

| Función | Retorno | Descripción |
|---|---|---|
| `Fcc_NETERR()` | Str | Motivo del último fallo |
| `Fcc_TCPCONNECT(Str Servidor, Int Porta, Int Milissegundos)` | Socket | Conecta por IPv4 o IPv6, o devuelve NULL |
| `Fcc_TCPLISTEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | Abre un servidor. El puerto 0 elige uno libre |
| `Fcc_TCPACCEPT(Socket Servidor)` | Socket | Espera un cliente, o devuelve NULL |
| `Fcc_NETSEND(Socket Conexao, Str Texto)` | Bool | Envía el texto completo |
| `Fcc_NETRECV(Socket Conexao, Int Limite)` | Str | Recibe lo que llegó. Texto vacío al final o si falla |
| `Fcc_NETRECVLINE(Socket Conexao, Int Limite)` | Str | Recibe una línea sin el fin de línea |
| `Fcc_NETSENDBYTES(Socket Conexao, Int[] Bytes, Int Quantidade)` | Bool | Envía los primeros bytes del array Int |
| `Fcc_NETRECVBYTES(Socket Conexao, Int[] Bytes)` | Int | Recibe bytes en el array Int. Devuelve la cantidad, 0 al final o -1 |
| `Fcc_NETEOF(Socket Conexao)` | Bool | Indica si el otro lado terminó |
| `Fcc_NETTIMEOUT(Socket Socket, Int Milissegundos)` | Void | Cambia el tiempo límite |
| `Fcc_NETPORT(Socket Socket)` | Int | Puerto local |
| `Fcc_NETPEER(Socket Socket)` | Str | Dirección y puerto del otro lado |
| `Fcc_NETCLOSE(Socket Socket)` | Void | Cierra el socket |
| `Fcc_UDPOPEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | Abre un socket UDP. El puerto 0 elige uno libre |
| `Fcc_UDPSEND(Socket Socket, Str Servidor, Int Porta, Str Texto)` | Bool | Envía un datagrama |
| `Fcc_UDPRECV(Socket Socket)` | Str | Recibe un datagrama. Fcc_NETERR queda vacío si no hubo fallo y Fcc_NETPEER tiene el remitente |
| `Fcc_DNSLOOKUP(Str Nome)` | StrList | Direcciones del nombre, o NULL |
| `Fcc_ISIPV4(Str Texto)` | Bool | Indica si es una dirección IPv4 |
| `Fcc_ISIPV6(Str Texto)` | Bool | Indica si es una dirección IPv6 |
| `Fcc_HTTPREQUEST(Str Metodo, Str Url, Json Cabecalhos, Str Corpo, Int Milissegundos)` | HttpResponse | Petición HTTP o HTTPS, o NULL si falla |
| `Fcc_HTTPGET(Str Url, Int Milissegundos)` | HttpResponse | GET sin encabezados propios |
| `Fcc_HTTPSTATUS(HttpResponse Resposta)` | Int | Código de la respuesta |
| `Fcc_HTTPSIZE(HttpResponse Resposta)` | Int | Bytes del cuerpo |
| `Fcc_HTTPBODY(HttpResponse Resposta)` | Str | Cuerpo como texto |
| `Fcc_HTTPJSON(HttpResponse Resposta)` | Json | Cuerpo como Json, o NULL si no es válido |
| `Fcc_HTTPHEADER(HttpResponse Resposta, Str Nome)` | Str | Encabezado de la respuesta, o texto vacío |
| `Fcc_HTTPSAVE(HttpResponse Resposta, Str Caminho)` | Bool | Guarda el cuerpo, también binario |
| `Fcc_HTTPLIMIT(Int Bytes)` | Void | Tamaño máximo de las próximas respuestas. El inicial es 16 MiB |
| `Fcc_HTTPREDIRECTS(Int Quantidade)` | Void | Redirecciones seguidas en las próximas peticiones. El inicial es 0 |
| `Fcc_HTTPCA(Str Caminho)` | Void | Archivo PEM con las autoridades aceptadas, o vacío para las del sistema |
| `Fcc_URLENCODE(Str Texto)` | Str | Texto codificado para una URL |
