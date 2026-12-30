# Libraries

[🇺🇸 English](../en/libraries.md) · [🇧🇷 Português (Brasil)](../pt-BR/libraries.md) · [🇪🇸 Español](../es-ES/libraries.md) · [🇫🇷 Français](../fr-FR/libraries.md) · [🇩🇪 Deutsch](../de-DE/libraries.md) · [🇯🇵 日本語](../ja-JP/libraries.md) · [🇨🇳 简体中文](../zh-CN/libraries.md)

31 libraries, 700 functions. Write `CALL_LIB NAME;` at the top of the file. Names of parameters are in Portuguese, as in the compiler. Consult each linked contract for limits and assumptions; untranslated contracts remain labelled in Portuguese.

- [AKMATH](#akmath): Mathematics
- [AKFILE](#akfile): Files and folders
- [AKTRIX](#aktrix): Matrices and vectors
- [AKSOLVER](#aksolver): Linear systems and roots
- [AKSTAT](#akstat): Statistics
- [AKRAND](#akrand): Random numbers
- [AKPROB](#akprob): Probability
- [AKCOMPLEX](#akcomplex): Complex numbers
- [AKMAG](#akmag): Exact numbers with arbitrary precision (runtime limits apply)
- [AKFLUX](#akflux): Interpolation, derivatives and integrals
- [AKSTR](#akstr): Texts and lists of texts
- [AKCONVERT](#akconvert): Conversions
- [AKFORMAT](#akformat): Formatting
- [AKTIME](#aktime): Dates and time
- [AKJSON](#akjson): JSON
- [AKCSV](#akcsv): CSV tables
- [AKSYS](#aksys): Operating system
- [AKGEOMATH](#akgeomath): Geometry
- [AKUNIT](#akunit): Units of measurement
- [AKPHYS](#akphys): Physics
- [AKASTRO](#akastro): Astronomy
- [AKOPT](#akopt): Optimization
- [AKODE](#akode): Differential equations
- [AKFFT](#akfft): Fourier transform
- [AKSIGNAL](#aksignal): Signals and filters
- [AKPIXEL](#akpixel): Images
- [AKQUALY](#akqualy): Testing and quality reports
- [AKREGEX](#akregex): Regular expressions
- [AKCRYPTO](#akcrypto): Cryptography
- [AKDB](#akdb): Databases
- [AKNET](#aknet): Network and HTTP

## AKMATH

Mathematics. [Contract and limits (Portuguese)](../libraries/AKMATH.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_SQRT(Number)` | Double | Square root |
| `Fcc_SIN(Number)` | Double | Sine of an angle in radians |
| `Fcc_COS(Number)` | Double | Cosine of an angle in radians |
| `Fcc_TAN(Number)` | Double | Tangent of an angle in radians |
| `Fcc_LN(Number)` | Double | Natural logarithm |
| `Fcc_LOG(Number)` | Double | Base-10 logarithm |
| `Fcc_LOG10(Number)` | Double | Base-10 logarithm |
| `Fcc_EXP(Number)` | Double | Natural exponential |
| `Fcc_ABS(Number)` | Int/Double | Absolute value (Int is preserved; other types return Double) |
| `Fcc_POW(Number, Number)` | Double | Double power |
| `Fcc_FLOOR(Number)` | Double | Rounds down (Double) |
| `Fcc_CEIL(Number)` | Double | Rounds up (Double) |
| `Fcc_ISFINITE(Number)` | Int | Tells whether the value is finite |
| `Fcc_ISNAN(Number)` | Int | Tells whether the value is NaN |
| `Fcc_ROUND(Double Valor, Int Casas)` | Double | Double nearest to the value with the given decimal places, as in Fcc_FMTFIXED |
| `Fcc_ASIN(Double Valor)` | Double | Arc sine in radians, from -PI/2 to PI/2 |
| `Fcc_ACOS(Double Valor)` | Double | Arc cosine in radians, from 0 to PI |
| `Fcc_ATAN(Double Valor)` | Double | Arc tangent in radians, from -PI/2 to PI/2 |
| `Fcc_ATAN2(Double Y, Double X)` | Double | Angle of the point (X, Y) in radians, from -PI to PI |
| `Fcc_CBRT(Double Valor)` | Double | Real cube root, also of negative numbers |
| `Fcc_NROOT(Double Valor, Int Ordem)` | Double | Real root of order 1 or greater. Negative numbers only with an odd order |
| `Fcc_LOG2(Double Valor)` | Double | Base-2 logarithm |
| `Fcc_LOGBASE(Double Valor, Double Base)` | Double | Logarithm in a positive base other than 1 |
| `Fcc_LOG1P(Double Valor)` | Double | Natural logarithm of 1 + Valor, accurate near zero |
| `Fcc_EXPM1(Double Valor)` | Double | Natural exponential minus 1, accurate near zero |
| `Fcc_SIGN(Double Valor)` | Int | Sign of the value: -1, 0 or 1. NaN stops the program |
| `Fcc_TRUNC(Double Valor)` | Double | Removes the fractional part, towards zero (Double) |
| `Fcc_FRAC(Double Valor)` | Double | Fractional part, with the sign of the value |
| `Fcc_HYPOT(Double A, Double B)` | Double | Hypotenuse, without intermediate overflow or underflow |
| `Fcc_ISINF(Double Valor)` | Bool | Tells whether the value is infinite, positive or negative |
| `Fcc_SINH(Double Valor)` | Double | Hyperbolic sine |
| `Fcc_COSH(Double Valor)` | Double | Hyperbolic cosine |
| `Fcc_TANH(Double Valor)` | Double | Hyperbolic tangent |
| `Fcc_ASINH(Double Valor)` | Double | Inverse hyperbolic sine |
| `Fcc_ACOSH(Double Valor)` | Double | Inverse hyperbolic cosine, for values from 1 |
| `Fcc_ATANH(Double Valor)` | Double | Inverse hyperbolic tangent, from -1 to 1 |
| `Fcc_ISPRIME(Int N)` | Bool | Tells whether N is prime, with proof for every Int |
| `Fcc_PRIMES(Int Inicio, Int Fim, Int[] Primos)` | Int | Fills the array with the primes from Inicio to Fim, in order. Returns the count |
| `Fcc_NEXTPRIME(Int N)` | Int | Smallest prime greater than N |
| `Fcc_GCD(Int A, Int B)` | Int | Greatest common divisor |
| `Fcc_LCM(Int A, Int B)` | Int | Least common multiple. With zero, the result is zero |
| `Fcc_DIVISORS(Int N, Int[] Divisores)` | Int | Fills the array with the positive divisors, in order. Returns the count |
| `Fcc_PRIMEFACTORS(Int N, Int[] Fatores)` | Int | Fills the array with the prime factors, in order and with repetition. Returns the count |
| `Fcc_TOTIENT(Int N)` | Int | Count of integers from 1 to N coprime with N (Euler) |
| `Fcc_ISEVEN(Int N)` | Bool | Tells whether N is even |
| `Fcc_ISODD(Int N)` | Bool | Tells whether N is odd |
| `Fcc_ISPERFECT(Int N)` | Bool | Tells whether N equals the sum of its proper divisors |
| `Fcc_ISPERFECTSQUARE(Int N)` | Bool | Tells whether N is the square of an integer |
| `Fcc_MODPOW(Int Base, Int Expoente, Int Modulo)` | Int | Remainder of Base raised to Expoente, without overflow. The result goes from 0 to Modulo-1 |
| `Fcc_MODINV(Int N, Int Modulo)` | Int | Inverse of N in the modulus, from 1 to Modulo-1. Requires coprime numbers |
| `Fcc_ISQRT(Int N)` | Int | Integer square root, rounded down |
| `Fcc_FIBONACCI(Int N)` | Int | Term N of the Fibonacci sequence, with N from 0 to 92 |
| `Fcc_FIBONACCI_RANGE(Int Inicio, Int Fim, Int[] Termos)` | Int | Fills the array with the Fibonacci terms whose value is from Inicio to Fim. Returns the count |
| `Fcc_FIBONACCI_TERMS(Int Primeiro, Int Ultimo, Int[] Termos)` | Int | Fills the array with the Fibonacci terms from index Primeiro to Ultimo. Returns the count |
| `Fcc_ISFIBONACCI(Int N)` | Bool | Tells whether N belongs to the Fibonacci sequence |
| `Fcc_LUCAS(Int N)` | Int | Term N of the Lucas sequence (2, 1, 3, 4...), with N from 0 to 90 |
| `Fcc_TRIBONACCI(Int N)` | Int | Term N of the Tribonacci sequence (0, 0, 1, 1, 2...), with N from 0 to 74 |
| `Fcc_CATALAN(Int N)` | Int | Catalan number of order N, from 0 to 35 |
| `Fcc_BELL(Int N)` | Int | Number of partitions of a set of N elements, with N from 0 to 25 |
| `Fcc_PELL(Int N)` | Int | Term N of the Pell sequence (0, 1, 2, 5...), with N from 0 to 50 |
| `Fcc_TRIANGULAR(Int N)` | Int | Sum of the integers from 1 to N, with N from 0 to 4294967295 |
| `Fcc_HARMONIC(Int N)` | Double | Sum of 1/K for K from 1 to N. Zero gives 0 and a negative gives NaN |
| `Fcc_GAMMA(Double X)` | Double | Gamma function. For integers, the factorial of X-1 |
| `Fcc_LGAMMA(Double X)` | Double | Natural logarithm of the absolute value of the Gamma function |
| `Fcc_BETA(Double X, Double Y)` | Double | Beta function of positive numbers |
| `Fcc_ERF(Double X)` | Double | Error function |
| `Fcc_ERFC(Double X)` | Double | Complementary error function, 1 - erf(X), also accurate for large X |
| `Fcc_BESSELJ(Int Ordem, Double X)` | Double | Bessel function of the first kind, of order 0 to 1000000 |
| `Fcc_BESSELY(Int Ordem, Double X)` | Double | Bessel function of the second kind, of order 0 to 1000000, for positive X |
| `Fcc_ZETA(Double X)` | Double | Riemann zeta function, for X from 1 |
| `Fcc_LAMBERTW(Double X)` | Double | Principal branch of the Lambert W function: W with W*exp(W) = X, for X from -1/e |

## AKFILE

Files and folders. [Contract and limits (Portuguese)](../libraries/AKFILE.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_OPEN(Str, Str)` | File | File; NULL on failure; modes r (read), w (truncate and write), a (append) |
| `Fcc_CLOSE(File)` | Int | Int 1 if it closed successfully, 0 on a closing error |
| `Fcc_READ(File)` | Str | Str with the remaining text, keeping line breaks |
| `Fcc_WRITE(File, Str)` | Int | Int number of bytes written; adds no line break |
| `Fcc_EOF(File)` | Int | Int 1 at the end, 0 otherwise (looks ahead) |
| `Fcc_DELETE(Str)` | Int | Int 1 if it removed the file, 0 on failure; does not remove folders |
| `Fcc_EXISTS(Str)` | Int | Int 1 if the regular file exists, 0 otherwise |
| `Fcc_READLINE(File, Str (variável))` | Int | Int 1 if it read a line (even empty), 0 at EOF; updates the Str variable; removes the final LF and CR |
| `Fcc_FILEERR()` | Str | Reason of the last AKFILE failure |
| `Fcc_FILESIZE(Str Caminho)` | Int | Size in bytes, or -1 |
| `Fcc_FILETIME(Str Caminho)` | Int | Time of the last change, or -1 |
| `Fcc_FILEMODE(Str Caminho)` | Int | Permission bits, or -1 |
| `Fcc_CHMOD(Str Caminho, Int Modo)` | Bool | Changes the permissions |
| `Fcc_CANREAD(Str Caminho)` | Bool | Tells whether the path can be read |
| `Fcc_CANWRITE(Str Caminho)` | Bool | Tells whether the path can be changed |
| `Fcc_FILECOPY(Str Origem, Str Destino)` | Bool | Copies a file, replacing the destination |
| `Fcc_FILEMOVE(Str Origem, Str Destino)` | Bool | Moves a file, also between disks |
| `Fcc_RENAME(Str Antigo, Str Novo)` | Bool | Renames a file or a folder |
| `Fcc_ISDIR(Str Caminho)` | Bool | Tells whether the path is a folder |
| `Fcc_MKDIR(Str Caminho)` | Bool | Creates a folder |
| `Fcc_RMDIR(Str Caminho)` | Bool | Removes an empty folder |
| `Fcc_DIRLIST(Str Caminho)` | StrList | Names in the folder, sorted, or NULL. The type StrList comes from AKSTR |
| `Fcc_FILEOPEN(Str Caminho, Str Modo)` | File | Opens with r, w, a, r+, w+ or a+. NULL on failure |
| `Fcc_READBYTES(File Arquivo, Int[] Bytes)` | Int | Reads until the Int array is full. Returns the count, 0 at the end or -1 |
| `Fcc_WRITEBYTES(File Arquivo, Int[] Bytes, Int Quantidade)` | Int | Writes the first bytes of the Int array, or returns -1 |
| `Fcc_SEEK(File Arquivo, Int Posicao)` | Bool | Goes to the position in bytes |
| `Fcc_TELL(File Arquivo)` | Int | Current position in bytes, or -1 |
| `Fcc_FLUSH(File Arquivo)` | Bool | Hands the pending data to the system |

## AKTRIX

Matrices and vectors. [Contract and limits (Portuguese)](../libraries/AKTRIX.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_MATMUL(Matrix, Matrix)` | Matrix | Matrix product: Matrix |
| `Fcc_MATADD(Matrix, Matrix)` | Matrix | Sum: Matrix |
| `Fcc_MATSUB(Matrix, Matrix)` | Matrix | Difference: Matrix |
| `Fcc_DET(Matrix)` | Double | Determinant of a square matrix: Double |
| `Fcc_INV(Matrix)` | Matrix | Inverse of a non-singular square matrix: Matrix |
| `Fcc_TRANSPOSE(Matrix)` | Matrix | Transpose: Matrix |
| `Fcc_IDENTITY(Int)` | Matrix | n × n identity: Matrix |
| `Fcc_TRACE(Matrix)` | Double | Trace of a square matrix: Double |
| `Fcc_SOLVE(Matrix, Vector)` | Vector | Solution of Ax=b by Gauss with partial pivoting. Available in AKTRIX or AKSOLVER. |
| `Fcc_DOT(Vector, Vector)` | Double | Dot product of vectors of the same size: Double |
| `Fcc_CROSS(Vector, Vector)` | Vector | Cross product of two vectors of 3 elements: Vector |
| `Fcc_NORM(Vector)` | Double | Euclidean norm: Double |
| `Fcc_ROWS(Matrix)` | Int | Number of rows: Int |
| `Fcc_COLS(Matrix)` | Int | Number of columns: Int |
| `Fcc_LEN(Vector)` | Int | Size: Int. Also accepts a numeric array, without a library, and returns the total of elements |

## AKSOLVER

Linear systems and roots. [Contract and limits (Portuguese)](../libraries/AKSOLVER.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_LUDET(Matrix)` | Double | Computes the determinant from Fcc_LU, including the sign of the permutations. |
| `Fcc_LUSOLVE(Matrix, Vector)` | Vector | Solves Ax=b reusing the matrix of factors returned by Fcc_LU. |
| `Fcc_JACOBI(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | Solves Ax=B by Jacobi from X0. Requires a positive finite tolerance, a positive MaxIter and a safe diagonal. Checks the residual in Double. |
| `Fcc_GAUSSSEIDEL(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | Solves Ax=B by sequential Gauss-Seidel from X0. Requires a positive finite tolerance, a positive MaxIter and a safe diagonal. Checks the residual in Double. |
| `Fcc_LU(Matrix)` | Matrix | Factors PA=LU with partial pivoting. The last column holds the permutation. |
| `Fcc_RANK(Matrix)` | Int | Numerical rank with a relative cut per column. |
| `Fcc_RREF(Matrix)` | Matrix | Reduced row echelon form of a square or rectangular matrix. |
| `Fcc_GAUSSJORDAN(Matrix, Vector)` | Vector | Solves Ax=b by Gauss-Jordan with partial pivoting and a unique solution. |
| `Fcc_NEWTONSYSTEM(Str Func, Vector X0, Double Tol, Int MaxIter)` | Vector | Multivariable Newton with the literal name of a Vector(Vector) function, centered Jacobian and absolute tolerance per equation. |
| `Fcc_NEWTON(Str, Number, Number, Int)` | Double | Newton-Raphson with a Double(Double) function, tolerance and iteration limit |
| `Fcc_BISECTION(Str, Number, Number, Number, Int)` | Double | Bisection with a Double(Double) function, tolerance and iteration limit |
| `Fcc_SECANT(Str, Number, Number, Number, Int)` | Double | Secant with a Double(Double) function, two estimates, tolerance and iteration limit |

## AKSTAT

Statistics. [Contract and limits (Portuguese)](../libraries/AKSTAT.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_MEAN(Vector)` | Double | Arithmetic mean: Double |
| `Fcc_MEDIAN(Vector)` | Double | Median: Double |
| `Fcc_MODE(Vector)` | Double | Mode: Double; on a tie, the lowest value (even if all are unique) |
| `Fcc_VARIANCE(Vector)` | Double | Population variance (divisor n): Double |
| `Fcc_STDDEV(Vector)` | Double | Population standard deviation: Double |
| `Fcc_MIN(Vector)` | Double | Lowest value: Double |
| `Fcc_MAX(Vector)` | Double | Highest value: Double |
| `Fcc_SUM(Vector)` | Double | Compensated sum: Double |
| `Fcc_PERCENTILE(Vector, Double)` | Double | Percentile p between 0 and 100; linear interpolation h=(n-1)p/100 |
| `Fcc_COVARIANCE(Vector, Vector)` | Double | Population covariance: Double |
| `Fcc_CORRELATION(Vector, Vector)` | Double | Pearson correlation: Double; neither may be constant |
| `Fcc_REGRESSION(Vector, Vector)` | Vector | Linear regression y=a*x+b; returns Vector [a,b]; x not constant |
| `Fcc_GEOMEAN(Vector)` | Double | Geometric mean; strictly positive values |
| `Fcc_HARMEAN(Vector)` | Double | Harmonic mean; strictly positive values |
| `Fcc_QUARTILE(Vector, Int)` | Double | Quartile 0 to 4, equal to percentile 25q |
| `Fcc_SAMPLEVAR(Vector)` | Double | Sample variance (n-1): Double; n>=2 |
| `Fcc_SAMPLESTD(Vector)` | Double | Sample standard deviation: Double; n>=2 |

## AKRAND

Random numbers. [Contract and limits (Portuguese)](../libraries/AKRAND.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_SEED(Int)` | Int | Sets the seed; returns Int 0 |
| `Fcc_RANDOM()` | Double | Uniform Double in [0,1) |
| `Fcc_RANDINT(Int, Int)` | Int | Uniform Int in [a,b], inclusive, even for the whole Int64 |
| `Fcc_UNIFORM(Double, Double)` | Double | Double in [a,b); if they are equal, returns a |
| `Fcc_NORMAL(Double, Double)` | Double | Normal sample; deviation >=0, if zero returns the mean |
| `Fcc_SHUFFLE(Vector)` | Vector | New shuffled vector; the original does not change |

## AKPROB

Probability. [Contract and limits (Portuguese)](../libraries/AKPROB.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_FACTORIAL(Int)` | Int | Exact Int64 factorial; 0&lt;=n&lt;=20 |
| `Fcc_COMBINATION(Int, Int)` | Int | Exact Int64 C(n,k), 0&lt;=k&lt;=n; overflow is rejected |
| `Fcc_PERMUTATION(Int, Int)` | Int | Exact Int64 P(n,k), 0&lt;=k&lt;=n; overflow is rejected |
| `Fcc_BINOMIAL(Int, Int, Double)` | Double | P(X=k) of the binomial, 0&lt;=n&lt;=1000000, 0&lt;=k&lt;=n, 0&lt;=p&lt;=1 |
| `Fcc_POISSON(Double, Int)` | Double | P(X=k) of the Poisson, lambda>=0, 0&lt;=k&lt;=1000000 |
| `Fcc_GAUSSIAN(Double, Double, Double)` | Double | Normal density (not the CDF), deviation>0 |

## AKCOMPLEX

Complex numbers. [Contract and limits (Portuguese)](../libraries/AKCOMPLEX.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_COMPLEX(Double, Double)` | Complex | Creates a complex number |
| `Fcc_REAL(Complex)` | Double | Real part |
| `Fcc_IMAG(Complex)` | Double | Imaginary part |
| `Fcc_CABS(Complex)` | Double | Modulus of a complex number |
| `Fcc_CARG(Complex)` | Double | Argument in radians |
| `Fcc_CONJ(Complex)` | Complex | Conjugate |
| `Fcc_CADD(Complex, Complex)` | Complex | Complex sum |
| `Fcc_CSUB(Complex, Complex)` | Complex | Complex difference |
| `Fcc_CMUL(Complex, Complex)` | Complex | Complex product |
| `Fcc_CDIV(Complex, Complex)` | Complex | Complex division |
| `Fcc_CSQRT(Complex)` | Complex | Principal complex root |
| `Fcc_CEXP(Complex)` | Complex | Complex exponential |
| `Fcc_CLOG(Complex)` | Complex | Principal complex logarithm |
| `Fcc_CSIN(Complex)` | Complex | Complex sine |
| `Fcc_CCOS(Complex)` | Complex | Complex cosine |
| `Fcc_CPOW(Complex, Complex)` | Complex | Complex power |

## AKMAG

Exact numbers with arbitrary precision (runtime limits apply). [Contract and limits (Portuguese)](../libraries/AKMAG.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_BIGINT(Str)` | BigInt | Exact integer from a text |
| `Fcc_BIGADD(BigInt, BigInt)` | BigInt | Exact integer sum |
| `Fcc_BIGSUB(BigInt, BigInt)` | BigInt | Exact integer difference |
| `Fcc_BIGMUL(BigInt, BigInt)` | BigInt | Exact integer product |
| `Fcc_BIGQUOT(BigInt, BigInt)` | BigInt | Truncated integer quotient |
| `Fcc_BIGMOD(BigInt, BigInt)` | BigInt | Integer remainder |
| `Fcc_BIGPOW(BigInt, Int)` | BigInt | Non-negative integer power |
| `Fcc_BIGGCD(BigInt, BigInt)` | BigInt | Greatest common divisor |
| `Fcc_BIGCMP(BigInt, BigInt)` | Int | Integer comparison -1, 0, 1 |
| `Fcc_BIGFACT(Int)` | BigInt | Exact factorial |
| `Fcc_BIGRAT(Str)` | BigRat | Exact rational from a decimal or fraction in text |
| `Fcc_RATFROM(BigInt, BigInt)` | BigRat | Rational from two BigInt |
| `Fcc_RATADD(BigRat, BigRat)` | BigRat | Exact rational sum |
| `Fcc_RATSUB(BigRat, BigRat)` | BigRat | Exact rational difference |
| `Fcc_RATMUL(BigRat, BigRat)` | BigRat | Exact rational product |
| `Fcc_RATDIV(BigRat, BigRat)` | BigRat | Exact rational division |
| `Fcc_RATCMP(BigRat, BigRat)` | Int | Rational comparison -1, 0, 1 |
| `Fcc_BIGDECIMAL(BigRat, Int)` | Str | Decimal with explicit places, rounding half to even |
| `Fcc_RATNUM(BigRat)` | BigInt | Reduced numerator |
| `Fcc_RATDEN(BigRat)` | BigInt | Reduced positive denominator |
| `Fcc_BIGFIBONACCI(Int N)` | BigInt | Exact term N of the Fibonacci sequence, with N from 0 to 23601 |
| `Fcc_BIGLCM(BigInt A, BigInt B)` | BigInt | Least common multiple, never negative. With zero, the result is zero |
| `Fcc_BIGISPRIME(BigInt N)` | Int | 0 if N is composite or less than 2, 1 if probably prime, 2 if proven prime |
| `Fcc_BIGNEXTPRIME(BigInt N)` | BigInt | Next probable prime, greater than N |
| `Fcc_BIGMODPOW(BigInt Base, BigInt Expoente, BigInt Modulo)` | BigInt | Remainder of Base raised to Expoente, from 0 to Modulo-1. Do not use with secret keys |
| `Fcc_BIGMODINV(BigInt N, BigInt Modulo)` | BigInt | Inverse of N in the modulus, from 1 to Modulo-1. Requires coprime numbers |
| `Fcc_BIGSQRT(BigInt N)` | BigInt | Integer square root, rounded down |
| `Fcc_BIGCOMBINATION(Int N, Int K)` | BigInt | Exact combinations of N elements taken K at a time, with 0&lt;=K&lt;=N |
| `Fcc_BIGPERMUTATION(Int N, Int K)` | BigInt | Exact permutations of N elements taken K at a time, with 0&lt;=K&lt;=N |
| `Fcc_BIGCATALAN(Int N)` | BigInt | Exact Catalan number of order N, with N from 0 to 8202 |

## AKFLUX

Interpolation, derivatives and integrals. [Contract and limits (Portuguese)](../libraries/AKFLUX.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_LAGRANGE(Vector X, Vector Y, Double XQ)` | Double | Global polynomial interpolation with 2 to 256 nodes, no extrapolation |
| `Fcc_INTERPLIN(Vector X, Vector Y, Double XQ)` | Double | Linear interpolation in strictly increasing X, no extrapolation |
| `Fcc_DERIV(Str, Number, Number)` | Double | Central derivative with the literal name of a Double(Double) function |
| `Fcc_SIMPSON(Str, Number, Number, Int)` | Double | Composite Simpson with the literal name of a Double(Double) function |
| `Fcc_TRAPEZOID(Str, Number, Number, Int)` | Double | Composite trapezoids with the literal name of a Double(Double) function |

## AKSTR

Texts and lists of texts. [Contract and limits (Portuguese)](../libraries/AKSTR.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_STRLEN(Str Texto)` | Int | Number of Unicode characters |
| `Fcc_STRBYTES(Str Texto)` | Int | Number of bytes in UTF-8 |
| `Fcc_STRVALID(Str Texto)` | Bool | Tells whether the text is valid UTF-8 |
| `Fcc_STRCAT(Str A, Str B)` | Str | Joins two texts |
| `Fcc_SUBSTR(Str Texto, Int Inicio, Int Quantidade)` | Str | Part of the text, limited to its end |
| `Fcc_STRAT(Str Texto, Int Posicao)` | Char | Character at the position, from 0 |
| `Fcc_STRFIND(Str Texto, Str Procurado, Int Inicio)` | Int | Position of the first match from Inicio on, or -1 |
| `Fcc_STRRFIND(Str Texto, Str Procurado)` | Int | Position of the last match, or -1 |
| `Fcc_STRCOUNT(Str Texto, Str Procurado)` | Int | Number of matches without overlap |
| `Fcc_STRREPLACE(Str Texto, Str Antigo, Str Novo)` | Str | Replaces all matches |
| `Fcc_UPPER(Str Texto)` | Str | Upper case, accents included |
| `Fcc_LOWER(Str Texto)` | Str | Lower case, accents included |
| `Fcc_TRIM(Str Texto)` | Str | Removes spaces from both ends |
| `Fcc_LTRIM(Str Texto)` | Str | Removes spaces from the start |
| `Fcc_RTRIM(Str Texto)` | Str | Removes spaces from the end |
| `Fcc_SPLIT(Str Texto, Str Separador)` | StrList | Splits the text. An empty separator splits by character |
| `Fcc_JOIN(StrList Lista, Str Separador)` | Str | Joins the items of the list |
| `Fcc_LISTNEW()` | StrList | Empty list of texts |
| `Fcc_LISTLEN(StrList Lista)` | Int | Number of items |
| `Fcc_LISTGET(StrList Lista, Int Indice)` | Str | Item of the list, from 0 |
| `Fcc_LISTSET(StrList Lista, Int Indice, Str Texto)` | Void | Replaces an item of the list |
| `Fcc_LISTADD(StrList Lista, Str Texto)` | Void | Adds an item at the end |
| `Fcc_STRCMP(Str A, Str B)` | Int | -1, 0 or 1 by the order of the Unicode codes |
| `Fcc_STRICMP(Str A, Str B)` | Int | Comparison that ignores case |
| `Fcc_STARTSWITH(Str Texto, Str Prefixo)` | Bool | Tells whether the text starts with Prefixo |
| `Fcc_ENDSWITH(Str Texto, Str Sufixo)` | Bool | Tells whether the text ends with Sufixo |
| `Fcc_STRREPEAT(Str Texto, Int Vezes)` | Str | Repeats the text |
| `Fcc_STRREVERSE(Str Texto)` | Str | Reverses the order of the characters |

## AKCONVERT

Conversions. [Contract and limits (Portuguese)](../libraries/AKCONVERT.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_CANINT(Str Texto, Int Base)` | Bool | Tells whether the text is a valid Int in the base |
| `Fcc_PARSEINT(Str Texto, Int Base)` | Int | Text to Int in base 2 to 36, with an optional 0x, 0b or 0o prefix |
| `Fcc_CANDOUBLE(Str Texto)` | Bool | Tells whether Double(Text) is accepted |
| `Fcc_TOBASE(Int Valor, Int Base)` | Str | Signed Int in base 2 to 36 |
| `Fcc_TOHEX(Int Valor, Int Digitos)` | Str | Hexadecimal of the 64 bits, zero-padded to Digitos |
| `Fcc_TOBIN(Int Valor, Int Digitos)` | Str | Binary of the 64 bits, zero-padded to Digitos |
| `Fcc_TOOCT(Int Valor, Int Digitos)` | Str | Octal of the 64 bits, zero-padded to Digitos |
| `Fcc_CANBOOL(Str Texto)` | Bool | Tells whether the text is TRUE, FALSE, true, false, 1 or 0 |
| `Fcc_PARSEBOOL(Str Texto)` | Bool | Text to Bool |
| `Fcc_BOOLSTR(Bool Valor)` | Str | TRUE or FALSE |
| `Fcc_FITSINT(Double Valor)` | Bool | Tells whether the Double is whole and fits in Int |
| `Fcc_FITSBYTE(Int Valor)` | Bool | Tells whether the Int fits in Byte |
| `Fcc_FITSCHAR(Int Valor)` | Bool | Tells whether the Int is a Unicode character |
| `Fcc_ISEXACT(Int Valor)` | Bool | Tells whether the Int fits in Double without loss |
| `Fcc_ROUNDINT(Double Valor)` | Int | Nearest Int. Halves go away from zero |
| `Fcc_CLAMP(Int Valor, Int Minimo, Int Maximo)` | Int | Limits the value to the range |
| `Fcc_DOUBLESTR(Double Valor, Int Digitos)` | Str | Text with Digitos significant digits. With 0, the shortest that recovers the value |
| `Fcc_DOUBLEBITS(Double Valor)` | Int | The 64 IEEE 754 bits of the Double |
| `Fcc_BITSDOUBLE(Int Bits)` | Double | Double with the given 64 bits |

## AKFORMAT

Formatting. [Contract and limits (Portuguese)](../libraries/AKFORMAT.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_FMTFIXED(Double Valor, Int Casas)` | Str | Number with fixed decimal places |
| `Fcc_FMTSCI(Double Valor, Int Casas)` | Str | Scientific notation |
| `Fcc_FMTINT(Int Valor, Str Milhar)` | Str | Int with a thousands separator |
| `Fcc_FMTNUM(Double Valor, Int Casas, Str Decimal, Str Milhar)` | Str | Number with the given separators |
| `Fcc_FMTPERCENT(Double Fracao, Int Casas)` | Str | Percentage: 0.125 with 1 place is 12.5% |
| `Fcc_FMTMONEY(Int Centavos, Str Simbolo, Str Decimal, Str Milhar)` | Str | Exact amount of money, in cents |
| `Fcc_PADLEFT(Str Texto, Int Largura, Str Caractere)` | Str | Aligns to the right, filling the start |
| `Fcc_PADRIGHT(Str Texto, Int Largura, Str Caractere)` | Str | Aligns to the left, filling the end |
| `Fcc_CENTER(Str Texto, Int Largura, Str Caractere)` | Str | Centers the text |
| `Fcc_ZEROFILL(Int Valor, Int Digitos)` | Str | Int with leading zeros |

## AKTIME

Dates and time. [Contract and limits (Portuguese)](../libraries/AKTIME.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_NOW()` | Int | Current time in Unix seconds |
| `Fcc_NOWMS()` | Int | Current time in Unix milliseconds |
| `Fcc_MONOTONIC()` | Int | Monotonic clock in nanoseconds, to measure intervals |
| `Fcc_DATEUTC(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | Time of a UTC date |
| `Fcc_DATELOCAL(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | Time of a date in the local zone |
| `Fcc_TIMEPART(Int Instante, Str Parte, Bool Utc)` | Int | year, month, day, hour, minute, second, weekday (0 is Sunday) or yearday |
| `Fcc_TIMEFORMAT(Int Instante, Str Formato, Bool Utc)` | Str | Text with %Y %m %d %H %M %S %j %w %z |
| `Fcc_TIMEISO(Int Instante)` | Str | ISO 8601 text in UTC |
| `Fcc_TIMEVALID(Str Texto, Str Formato)` | Bool | Tells whether the text is a valid date in the format |
| `Fcc_TIMEPARSE(Str Texto, Str Formato, Bool Utc)` | Int | Time of a text with %Y %m %d %H %M %S %z |
| `Fcc_TIMEDIFF(Int Fim, Int Inicio)` | Int | Difference in seconds |
| `Fcc_DAYDIFF(Int Fim, Int Inicio)` | Int | Difference in UTC calendar days |
| `Fcc_ADDDAYS(Int Instante, Int Dias)` | Int | Adds days of 24 hours |
| `Fcc_ADDMONTHS(Int Instante, Int Meses)` | Int | Adds months in UTC, limiting the day to the end of the month |
| `Fcc_ISLEAP(Int Ano)` | Bool | Tells whether the year is a leap year |
| `Fcc_DAYSINMONTH(Int Ano, Int Mes)` | Int | Number of days in the month |
| `Fcc_UTCOFFSET(Int Instante)` | Int | Difference from the local zone to UTC, in seconds |
| `Fcc_SLEEP(Int Milissegundos)` | Void | Suspends the program |

## AKJSON

JSON. [Contract and limits (Portuguese)](../libraries/AKJSON.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_JSONPARSE(Str Texto)` | Json | Document of the text, or NULL if it is invalid |
| `Fcc_JSONVALID(Str Texto)` | Bool | Tells whether the text is valid JSON |
| `Fcc_JSONERR()` | Str | Line, column and reason of the last failure |
| `Fcc_JSONSTR(Json Documento)` | Str | Compact JSON text |
| `Fcc_JSONPRETTY(Json Documento, Int Recuo)` | Str | Indented JSON text |
| `Fcc_JSONOBJECT()` | Json | Empty object |
| `Fcc_JSONARRAY()` | Json | Empty array |
| `Fcc_JSONNULL()` | Json | Value null |
| `Fcc_JSONFROMSTR(Str Texto)` | Json | Text value |
| `Fcc_JSONFROMINT(Int Valor)` | Json | Integer value |
| `Fcc_JSONFROMDOUBLE(Double Valor)` | Json | Finite real value |
| `Fcc_JSONFROMBOOL(Bool Valor)` | Json | Boolean value |
| `Fcc_JSONTYPE(Json Valor)` | Str | null, bool, int, double, string, array or object |
| `Fcc_JSONISNULL(Json Valor)` | Bool | Tells whether it is null or absent |
| `Fcc_JSONTEXT(Json Valor)` | Str | Content of a text |
| `Fcc_JSONINT(Json Valor)` | Int | Content of an integer |
| `Fcc_JSONDOUBLE(Json Valor)` | Double | Content of a number |
| `Fcc_JSONBOOL(Json Valor)` | Bool | Content of a boolean |
| `Fcc_JSONLEN(Json Valor)` | Int | Number of items or properties |
| `Fcc_JSONHAS(Json Objeto, Str Nome)` | Bool | Tells whether the property exists |
| `Fcc_JSONGET(Json Objeto, Str Nome)` | Json | Copy of the property, or NULL if it does not exist |
| `Fcc_JSONAT(Json Array, Int Indice)` | Json | Copy of the item |
| `Fcc_JSONKEY(Json Objeto, Int Indice)` | Str | Name of the property at the position |
| `Fcc_JSONFIND(Json Documento, Str Caminho)` | Json | Copy of the part given by a path /name/0 (RFC 6901), or NULL |
| `Fcc_JSONSET(Json Objeto, Str Nome, Json Valor)` | Void | Creates or changes a property |
| `Fcc_JSONDELETE(Json Objeto, Str Nome)` | Bool | Removes a property |
| `Fcc_JSONPUSH(Json Array, Json Valor)` | Void | Adds an item at the end |
| `Fcc_JSONPUT(Json Array, Int Indice, Json Valor)` | Void | Replaces an item |
| `Fcc_JSONREMOVE(Json Array, Int Indice)` | Void | Removes an item |
| `Fcc_JSONEQUAL(Json A, Json B)` | Bool | Compares the values. The order of the properties does not matter |
| `Fcc_JSONREAD(Str Caminho)` | Json | Reads a document, or NULL on failure |
| `Fcc_JSONWRITE(Json Documento, Str Caminho)` | Bool | Writes the document with indentation |

## AKCSV

CSV tables. [Contract and limits (Portuguese)](../libraries/AKCSV.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_CSVPARSE(Str Texto, Str Separador, Bool Cabecalho)` | Csv | Table of the text, or NULL if it is invalid |
| `Fcc_CSVREAD(Str Caminho, Str Separador, Bool Cabecalho)` | Csv | Reads a table, or NULL on failure |
| `Fcc_CSVERR()` | Str | Line and reason of the last failure |
| `Fcc_CSVNEW(Int Colunas)` | Csv | Empty table |
| `Fcc_CSVSTR(Csv Tabela, Str Separador)` | Str | CSV text, with quotes where needed |
| `Fcc_CSVWRITE(Csv Tabela, Str Caminho, Str Separador)` | Bool | Writes the table |
| `Fcc_CSVROWS(Csv Tabela)` | Int | Number of rows, without the header |
| `Fcc_CSVCOLS(Csv Tabela)` | Int | Number of columns |
| `Fcc_CSVADDROW(Csv Tabela)` | Void | Adds an empty row |
| `Fcc_CSVCELL(Csv Tabela, Int Linha, Int Coluna)` | Str | Text of the cell |
| `Fcc_CSVSETCELL(Csv Tabela, Int Linha, Int Coluna, Str Texto)` | Void | Changes the cell |
| `Fcc_CSVHEADER(Csv Tabela, Int Coluna)` | Str | Name of the column |
| `Fcc_CSVSETHEADER(Csv Tabela, Int Coluna, Str Nome)` | Void | Changes the name of the column |
| `Fcc_CSVCOLUMN(Csv Tabela, Str Nome)` | Int | Position of the column with the name, or -1 |
| `Fcc_CSVINT(Csv Tabela, Int Linha, Int Coluna)` | Int | Cell as Int |
| `Fcc_CSVDOUBLE(Csv Tabela, Int Linha, Int Coluna)` | Double | Cell as Double |
| `Fcc_CSVVECTOR(Csv Tabela, Int Coluna)` | Vector | Numeric column as Vector, for AKSTAT |

## AKSYS

Operating system. [Contract and limits (Portuguese)](../libraries/AKSYS.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_OSNAME()` | Str | Name of the operating system |
| `Fcc_OSVERSION()` | Str | Version of the kernel |
| `Fcc_OSARCH()` | Str | Architecture of the machine |
| `Fcc_HOSTNAME()` | Str | Name of the machine |
| `Fcc_CPUCOUNT()` | Int | Active processors |
| `Fcc_PAGESIZE()` | Int | Bytes of a memory page |
| `Fcc_MEMTOTAL()` | Int | Bytes of memory of the machine |
| `Fcc_MEMFREE()` | Int | Bytes of memory available |
| `Fcc_MEMUSED()` | Int | Bytes of memory of the program |
| `Fcc_DISKFREE(Str Caminho)` | Int | Free bytes on the disk of the path, or -1 |
| `Fcc_UPTIME()` | Int | Seconds since the machine started |
| `Fcc_CPUTIME()` | Double | Processor seconds used by the program |
| `Fcc_PID()` | Int | Number of the process |
| `Fcc_PARENTPID()` | Int | Number of the parent process |
| `Fcc_USERID()` | Int | Number of the user |
| `Fcc_PROGRAMPATH()` | Str | Path of the program |
| `Fcc_ARGCOUNT()` | Int | Number of arguments, without the program name |
| `Fcc_ARG(Int Indice)` | Str | Argument at the position, from 0 |
| `Fcc_HASENV(Str Nome)` | Bool | Tells whether the environment variable exists |
| `Fcc_ENV(Str Nome)` | Str | Environment variable, or empty text |
| `Fcc_SETENV(Str Nome, Str Valor)` | Bool | Changes the variable only in this program |
| `Fcc_CWD()` | Str | Current folder |
| `Fcc_CHDIR(Str Caminho)` | Bool | Changes the current folder |
| `Fcc_SYSERR()` | Str | Reason of the last failure |

## AKGEOMATH

Geometry. [Contract and limits (Portuguese)](../libraries/AKGEOMATH.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_DEG2RAD(Double Graus)` | Double | Degrees to radians |
| `Fcc_RAD2DEG(Double Radianos)` | Double | Radians to degrees |
| `Fcc_WRAPANGLE(Double Angulo)` | Double | Same angle between -PI and PI |
| `Fcc_POINT2(Double X, Double Y)` | Vector | Point of the plane |
| `Fcc_POINT3(Double X, Double Y, Double Z)` | Vector | Point of space |
| `Fcc_DISTANCE(Vector A, Vector B)` | Double | Distance between points |
| `Fcc_MIDPOINT(Vector A, Vector B)` | Vector | Midpoint |
| `Fcc_ANGLEBETWEEN(Vector U, Vector V)` | Double | Angle between two vectors, from 0 to PI |
| `Fcc_LINEDIST(Vector Ponto, Vector A, Vector B)` | Double | Distance to the line through A and B |
| `Fcc_SEGMENTDIST(Vector Ponto, Vector A, Vector B)` | Double | Distance to the segment from A to B |
| `Fcc_PLANE(Vector A, Vector B, Vector C)` | Vector | Plane through three points: unit normal and offset |
| `Fcc_PLANEDIST(Vector Ponto, Vector Plano)` | Double | Distance to the plane |
| `Fcc_LINEPLANE(Vector A, Vector B, Vector Plano)` | Vector | Meeting point of the line and the plane |
| `Fcc_PARALLEL(Vector U, Vector V)` | Bool | Tells whether the vectors are parallel |
| `Fcc_LINECROSS(Vector A, Vector B, Vector C, Vector D)` | Vector | Meeting point of the lines AB and CD in the plane |
| `Fcc_SEGMENTCROSS(Vector A, Vector B, Vector C, Vector D)` | Bool | Tells whether the segments AB and CD touch |
| `Fcc_CIRCLEHITS(Vector A, Vector B, Vector Centro, Double Raio)` | Int | Number of meeting points of the line and the circle or sphere |
| `Fcc_LINECIRCLE(Vector A, Vector B, Vector Centro, Double Raio)` | Matrix | Meeting points of the line and the circle or sphere, one per row |
| `Fcc_CIRCLEAREA(Double Raio)` | Double | Area of the circle |
| `Fcc_CIRCLELENGTH(Double Raio)` | Double | Length of the circumference |
| `Fcc_SECTORAREA(Double Raio, Double Angulo)` | Double | Area of the circular sector |
| `Fcc_ELLIPSEAREA(Double SemieixoA, Double SemieixoB)` | Double | Area of the ellipse |
| `Fcc_TRAPAREA(Double BaseMaior, Double BaseMenor, Double Altura)` | Double | Area of the trapezoid |
| `Fcc_HERON(Double A, Double B, Double C)` | Double | Area of the triangle from its sides |
| `Fcc_TRIANGLEAREA(Vector A, Vector B, Vector C)` | Double | Area of the triangle from its vertices |
| `Fcc_POLYGONAREA(Matrix Vertices)` | Double | Area of the simple polygon, one vertex per row |
| `Fcc_POLYGONLENGTH(Matrix Vertices)` | Double | Perimeter of the polygon |
| `Fcc_POLYGONCENTER(Matrix Vertices)` | Vector | Centroid of the polygon |
| `Fcc_INPOLYGON(Matrix Vertices, Vector Ponto)` | Bool | Tells whether the point is in the polygon or on its edge |
| `Fcc_SPHEREAREA(Double Raio)` | Double | Surface of the sphere |
| `Fcc_SPHEREVOLUME(Double Raio)` | Double | Volume of the sphere |
| `Fcc_CYLINDERAREA(Double Raio, Double Altura)` | Double | Total surface of the cylinder |
| `Fcc_CYLINDERVOLUME(Double Raio, Double Altura)` | Double | Volume of the cylinder |
| `Fcc_CONEAREA(Double Raio, Double Altura)` | Double | Total surface of the cone |
| `Fcc_CONEVOLUME(Double Raio, Double Altura)` | Double | Volume of the cone |
| `Fcc_BOXAREA(Double A, Double B, Double C)` | Double | Surface of the box |
| `Fcc_BOXVOLUME(Double A, Double B, Double C)` | Double | Volume of the box |
| `Fcc_PYRAMIDVOLUME(Double AreaBase, Double Altura)` | Double | Volume of the pyramid |
| `Fcc_TETRAVOLUME(Vector A, Vector B, Vector C, Vector D)` | Double | Volume of the tetrahedron |
| `Fcc_TORUSVOLUME(Double RaioMaior, Double RaioTubo)` | Double | Volume of the torus |
| `Fcc_POLAR2CART(Double R, Double Teta)` | Vector | Polar to Cartesian |
| `Fcc_CART2POLAR(Double X, Double Y)` | Vector | Cartesian to polar |
| `Fcc_SPHERE2CART(Double R, Double Polar, Double Azimute)` | Vector | Spherical to Cartesian. The polar angle starts at the z axis |
| `Fcc_CART2SPHERE(Double X, Double Y, Double Z)` | Vector | Cartesian to spherical |
| `Fcc_CYL2CART(Double R, Double Teta, Double Z)` | Vector | Cylindrical to Cartesian |
| `Fcc_CART2CYL(Double X, Double Y, Double Z)` | Vector | Cartesian to cylindrical |
| `Fcc_ROT2(Double Angulo)` | Matrix | Rotation of the plane |
| `Fcc_ROTX(Double Angulo)` | Matrix | Rotation around x |
| `Fcc_ROTY(Double Angulo)` | Matrix | Rotation around y |
| `Fcc_ROTZ(Double Angulo)` | Matrix | Rotation around z |
| `Fcc_ROTAXIS(Vector Eixo, Double Angulo)` | Matrix | Rotation around an axis |
| `Fcc_ROTEULER(Double Guinada, Double Arfagem, Double Rolagem)` | Matrix | Rotation Rz Ry Rx |
| `Fcc_SCALEMATRIX(Double X, Double Y, Double Z)` | Matrix | Scale per axis |
| `Fcc_AFFINE(Matrix Matriz, Vector Translacao)` | Matrix | 4x4 transform: 3x3 matrix and then translation |
| `Fcc_TRANSFORM(Matrix Matriz, Vector Ponto)` | Vector | Applies the 2x2, 3x3 or 4x4 transform |
| `Fcc_QUATAXIS(Vector Eixo, Double Angulo)` | Vector | Quaternion [w, x, y, z] of the rotation |
| `Fcc_QUATMUL(Vector P, Vector Q)` | Vector | Product of quaternions: first Q, then P |
| `Fcc_QUATROTATE(Vector Quaternion, Vector Ponto)` | Vector | Rotates the point |

## AKUNIT

Units of measurement. [Contract and limits (Portuguese)](../libraries/AKUNIT.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_UNITCONVERT(Double Valor, Str De, Str Para)` | Double | Converts between units of the same quantity |
| `Fcc_UNITCOMPATIBLE(Str A, Str B)` | Bool | Tells whether the units measure the same quantity |
| `Fcc_UNITVALID(Str Unidade)` | Bool | Tells whether the unit is recognized |
| `Fcc_UNITFACTOR(Str Unidade)` | Double | Value of the unit in the SI |
| `Fcc_UNITDIMENSION(Str Unidade)` | Str | SI base units, such as m*kg*s^-2 |
| `Fcc_UNITERR()` | Str | Reason of the last invalid unit |

## AKPHYS

Physics. [Contract and limits (Portuguese)](../libraries/AKPHYS.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_PHYSCONST(Str Nome)` | Double | CODATA 2022 constant: c, G, h, hbar, k, e, NA, R, F, eps0, mu0, sigma, wien, me, mp, mn, u, a0, Rinf, alpha, g or atm |
| `Fcc_POSITIONAT(Double X0, Double V0, Double A, Double T)` | Double | Position in uniformly accelerated motion |
| `Fcc_VELOCITYAT(Double V0, Double A, Double T)` | Double | Velocity in uniformly accelerated motion |
| `Fcc_TORRICELLI(Double V0, Double A, Double Deslocamento)` | Double | Speed after the displacement |
| `Fcc_LAUNCHRANGE(Double V, Double Angulo, Double G)` | Double | Range of the launch without drag |
| `Fcc_LAUNCHHEIGHT(Double V, Double Angulo, Double G)` | Double | Maximum height of the launch |
| `Fcc_LAUNCHTIME(Double V, Double Angulo, Double G)` | Double | Flight time of the launch |
| `Fcc_LAUNCHAT(Double V, Double Angulo, Double G, Double T)` | Vector | Position [x, y] of the launch |
| `Fcc_FORCE(Double Massa, Double Aceleracao)` | Double | Net force, or weight with gravity |
| `Fcc_FRICTION(Double Coeficiente, Double Normal)` | Double | Friction force |
| `Fcc_INCLINE(Double Angulo, Double Atrito, Double G)` | Double | Acceleration on the inclined plane |
| `Fcc_MOMENTUM(Double Massa, Double Velocidade)` | Double | Momentum |
| `Fcc_SPRINGFORCE(Double K, Double Deformacao)` | Double | Force of the spring |
| `Fcc_DRAG(Double Densidade, Double Velocidade, Double Coeficiente, Double Area)` | Double | Quadratic drag |
| `Fcc_TERMINALSPEED(Double Massa, Double G, Double Densidade, Double Coeficiente, Double Area)` | Double | Terminal speed |
| `Fcc_ELASTIC(Double M1, Double V1, Double M2, Double V2)` | Vector | Velocities after the elastic collision |
| `Fcc_INELASTIC(Double M1, Double V1, Double M2, Double V2)` | Double | Velocity after the perfectly inelastic collision |
| `Fcc_KINETIC(Double Massa, Double Velocidade)` | Double | Kinetic energy |
| `Fcc_POTENTIAL(Double Massa, Double G, Double Altura)` | Double | Gravitational potential energy |
| `Fcc_SPRINGENERGY(Double K, Double Deformacao)` | Double | Elastic energy |
| `Fcc_MASSENERGY(Double Massa)` | Double | Rest energy |
| `Fcc_WORK(Double Forca, Double Deslocamento, Double Angulo)` | Double | Work |
| `Fcc_POWER(Double Trabalho, Double Tempo)` | Double | Average power |
| `Fcc_GRAVITY(Double M1, Double M2, Double Distancia)` | Double | Gravitational force |
| `Fcc_GRAVFIELD(Double Massa, Double Distancia)` | Double | Gravitational field |
| `Fcc_GRAVENERGY(Double M1, Double M2, Double Distancia)` | Double | Potential energy between two masses |
| `Fcc_CENTRIPETAL(Double Velocidade, Double Raio)` | Double | Centripetal acceleration |
| `Fcc_ANGULARSPEED(Double Periodo)` | Double | Angular speed |
| `Fcc_SPRINGPERIOD(Double Massa, Double K)` | Double | Period of the oscillator |
| `Fcc_PENDULUMPERIOD(Double Comprimento, Double G)` | Double | Period of the pendulum in small oscillations |
| `Fcc_HYDROSTATIC(Double P0, Double Densidade, Double G, Double Profundidade)` | Double | Pressure in the liquid |
| `Fcc_BUOYANCY(Double Densidade, Double Volume, Double G)` | Double | Buoyancy |
| `Fcc_IDEALGAS(Double Mols, Double Temperatura, Double Volume)` | Double | Pressure of the ideal gas |
| `Fcc_HEAT(Double Massa, Double CalorEspecifico, Double Variacao)` | Double | Sensible heat |
| `Fcc_EXPANSION(Double Comprimento, Double Coeficiente, Double Variacao)` | Double | Length after the expansion |
| `Fcc_CARNOT(Double Quente, Double Fria)` | Double | Maximum efficiency between absolute temperatures |
| `Fcc_CONDUCTION(Double Condutividade, Double Area, Double Variacao, Double Espessura)` | Double | Heat flow |
| `Fcc_RADIATION(Double Emissividade, Double Area, Double Temperatura)` | Double | Radiated power |
| `Fcc_GASSPEED(Double Temperatura, Double MassaMolar)` | Double | Root mean square speed |
| `Fcc_ADIABATIC(Double P1, Double V1, Double V2, Double Gama)` | Double | Pressure after the adiabatic process |
| `Fcc_ISOTHERMALWORK(Double Mols, Double Temperatura, Double V1, Double V2)` | Double | Work of the gas in the isothermal process |
| `Fcc_ENTROPY(Double Calor, Double Temperatura)` | Double | Change of entropy |
| `Fcc_COULOMB(Double Q1, Double Q2, Double Distancia)` | Double | Electric force. Positive in repulsion |
| `Fcc_ELECTRICFIELD(Double Carga, Double Distancia)` | Double | Electric field |
| `Fcc_ELECTRICPOTENTIAL(Double Carga, Double Distancia)` | Double | Electric potential |
| `Fcc_OHM(Double Resistencia, Double Corrente)` | Double | Voltage |
| `Fcc_JOULE(Double Resistencia, Double Corrente)` | Double | Dissipated power |
| `Fcc_RSERIES(Vector Resistencias)` | Double | Resistance in series |
| `Fcc_RPARALLEL(Vector Resistencias)` | Double | Resistance in parallel |
| `Fcc_CAPENERGY(Double Capacitancia, Double Tensao)` | Double | Energy of the capacitor |
| `Fcc_PLATECAP(Double Permissividade, Double Area, Double Distancia)` | Double | Capacitance of parallel plates |
| `Fcc_CAPCHARGE(Double R, Double C, Double Tensao, Double T)` | Double | Voltage of the charging capacitor |
| `Fcc_WIREFIELD(Double Corrente, Double Distancia)` | Double | Magnetic field of the straight wire |
| `Fcc_SOLENOIDFIELD(Double EspirasPorMetro, Double Corrente)` | Double | Magnetic field of the solenoid |
| `Fcc_FARADAY(Double Espiras, Double VariacaoFluxo, Double Tempo)` | Double | Induced electromotive force |
| `Fcc_LORENTZ(Double Carga, Vector E, Vector V, Vector B)` | Vector | Force on the charge |
| `Fcc_PHOTON(Double Frequencia)` | Double | Energy of the photon |
| `Fcc_WAVELENGTH(Double Velocidade, Double Frequencia)` | Double | Wavelength |
| `Fcc_LORENTZFACTOR(Double Velocidade)` | Double | Lorentz factor |

## AKASTRO

Astronomy. [Contract and limits (Portuguese)](../libraries/AKASTRO.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_BODYGM(Str Corpo)` | Double | Gravitational parameter: sol, mercurio, venus, terra, lua, marte, jupiter, saturno, urano or netuno |
| `Fcc_BODYMASS(Str Corpo)` | Double | Mass |
| `Fcc_BODYRADIUS(Str Corpo)` | Double | Mean radius |
| `Fcc_BODYAXIS(Str Corpo)` | Double | Semi-major axis of the orbit |
| `Fcc_PARALLAX(Double Segundos)` | Double | Distance in parsecs from the parallax in arcseconds |
| `Fcc_MAGDIST(Double Aparente, Double Absoluta)` | Double | Distance in parsecs from the magnitudes |
| `Fcc_ABSMAG(Double Aparente, Double Parsecs)` | Double | Absolute magnitude |
| `Fcc_REDSHIFTSPEED(Double Z)` | Double | Relativistic radial velocity |
| `Fcc_ORBITPERIOD(Double Semieixo, Double GM)` | Double | Orbital period |
| `Fcc_ORBITSPEED(Double Raio, Double GM)` | Double | Speed of the circular orbit |
| `Fcc_ESCAPESPEED(Double Raio, Double GM)` | Double | Escape speed |
| `Fcc_VISVIVA(Double Raio, Double Semieixo, Double GM)` | Double | Speed at a point of the orbit |
| `Fcc_ORBITAXIS(Double Periodo, Double GM)` | Double | Semi-major axis from the period |
| `Fcc_PERIAPSIS(Double Semieixo, Double Excentricidade)` | Double | Shortest distance |
| `Fcc_APOAPSIS(Double Semieixo, Double Excentricidade)` | Double | Longest distance |
| `Fcc_SYNODIC(Double T1, Double T2)` | Double | Synodic period |
| `Fcc_HILL(Double Semieixo, Double Excentricidade, Double Massa, Double MassaCentral)` | Double | Radius of the Hill sphere |
| `Fcc_ROCHE(Double Raio, Double Densidade, Double DensidadeSatelite)` | Double | Roche limit of the rigid satellite |
| `Fcc_SCHWARZSCHILD(Double Massa)` | Double | Schwarzschild radius |
| `Fcc_KEPLER(Double AnomaliaMedia, Double Excentricidade)` | Double | Eccentric anomaly |
| `Fcc_TRUEANOMALY(Double AnomaliaExcentrica, Double Excentricidade)` | Double | True anomaly |
| `Fcc_MEANANOMALY(Double Tempo, Double Periodo)` | Double | Mean anomaly since periapsis |
| `Fcc_ORBITRADIUS(Double Semieixo, Double Excentricidade, Double AnomaliaVerdadeira)` | Double | Distance to the focus |
| `Fcc_HOHMANN(Double R1, Double R2, Double GM)` | Vector | Two changes of speed and the time of the transfer |
| `Fcc_ORBITSTATE(Vector Elementos, Double GM)` | Vector | Position and velocity from [a, e, i, node, argument, anomaly] |
| `Fcc_ORBITELEMENTS(Vector Estado, Double GM)` | Vector | Orbital elements from the position and velocity |
| `Fcc_JULIANDATE(Double SegundosUnix)` | Double | Julian date |
| `Fcc_SIDEREAL(Double DataJuliana, Double Longitude)` | Double | Local mean sidereal time in radians |
| `Fcc_EQ2ECL(Double Ascensao, Double Declinacao)` | Vector | Equatorial to ecliptic J2000 |
| `Fcc_ECL2EQ(Double Longitude, Double Latitude)` | Vector | Ecliptic to equatorial J2000 |
| `Fcc_EQ2GAL(Double Ascensao, Double Declinacao)` | Vector | Equatorial to galactic |
| `Fcc_GAL2EQ(Double Longitude, Double Latitude)` | Vector | Galactic to equatorial |
| `Fcc_EQ2HOR(Double Ascensao, Double Declinacao, Double Latitude, Double TempoSideral)` | Vector | Azimuth, from north to east, and altitude |
| `Fcc_HOR2EQ(Double Azimute, Double Altura, Double Latitude, Double TempoSideral)` | Vector | Right ascension and declination |
| `Fcc_SKYDIST(Double A1, Double D1, Double A2, Double D2)` | Double | Angular separation |
| `Fcc_HMS2RAD(Double Horas, Double Minutos, Double Segundos)` | Double | Right ascension in radians |
| `Fcc_DMS2RAD(Double Graus, Double Minutos, Double Segundos)` | Double | Angle in radians. The sign is that of the degrees |

## AKOPT

Optimization. [Contract and limits (Portuguese)](../libraries/AKOPT.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_MINIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Minimum in the interval by Brent's method |
| `Fcc_MAXIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Maximum in the interval by Brent's method |
| `Fcc_GOLDEN(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Minimum in the interval by the golden section |
| `Fcc_MINIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Minimum without derivatives by the Nelder-Mead method |
| `Fcc_MAXIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Maximum without derivatives by the Nelder-Mead method |
| `Fcc_GRADMIN(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Minimum by BFGS with a numerical gradient |
| `Fcc_GRADMINWITH(FBACK Double(Vector) Funcao, FBACK Vector(Vector) Gradiente, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Minimum by BFGS with the gradient of the program |
| `Fcc_GRADIENT(FBACK Double(Vector) Funcao, Vector Ponto)` | Vector | Numerical gradient |
| `Fcc_OPTCONVERGED()` | Bool | Tells whether the last search reached the tolerance |
| `Fcc_OPTITER()` | Int | Iterations of the last search |
| `Fcc_OPTVALUE()` | Double | Value of the function at the point found |
| `Fcc_OPTSTATUS()` | Str | Reason why the last search ended |

## AKODE

Differential equations. [Contract and limits (Portuguese)](../libraries/AKODE.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_ODEEULER(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solution at T1 by Euler's method |
| `Fcc_ODEHEUN(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solution at T1 by the improved Euler method |
| `Fcc_ODERK4(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solution at T1 by fourth-order Runge-Kutta |
| `Fcc_ODEEULERSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | System by Euler's method |
| `Fcc_ODEHEUNSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | System by the improved Euler method |
| `Fcc_ODERK4SYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | System by fourth-order Runge-Kutta |
| `Fcc_ODEPATH(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Matrix | Trajectory by Runge-Kutta: t and state in each row |
| `Fcc_ODEADAPT(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Double Tolerancia, Int Limite)` | Vector | System with automatic step (Dormand-Prince 5(4)) |
| `Fcc_ODESTEPS()` | Int | Steps accepted in the last solution |
| `Fcc_ODEREFUSED()` | Int | Steps repeated by the last adaptive solution |

## AKFFT

Fourier transform. [Contract and limits (Portuguese)](../libraries/AKFFT.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_FFT(Vector Sinal)` | Matrix | Spectrum of a real signal of up to 4096 samples |
| `Fcc_FFTCOMPLEX(Matrix Sinal)` | Matrix | Spectrum of a complex signal of two columns |
| `Fcc_IFFT(Matrix Espectro)` | Matrix | Inverse transform, with two columns |
| `Fcc_IFFTREAL(Matrix Espectro)` | Vector | Real signal of the spectrum |
| `Fcc_DFT(Vector Sinal)` | Matrix | Spectrum by the definition |
| `Fcc_MAGNITUDE(Matrix Espectro)` | Vector | Magnitude of each frequency |
| `Fcc_PHASE(Matrix Espectro)` | Vector | Phase of each frequency in radians |
| `Fcc_POWERSPECTRUM(Matrix Espectro)` | Vector | Square of the magnitude divided by N |
| `Fcc_FFTFREQ(Int Amostras, Double Taxa)` | Vector | Frequency of each row of the spectrum |
| `Fcc_FFTSHIFT(Matrix Espectro)` | Matrix | Puts the zero frequency in the center |
| `Fcc_FFTBIN(Matrix Espectro, Int Indice)` | Complex | Complex value of the frequency |
| `Fcc_FFTSETBIN(Matrix Espectro, Int Indice, Complex Valor)` | Void | Changes the value of the frequency |

## AKSIGNAL

Signals and filters. [Contract and limits (Portuguese)](../libraries/AKSIGNAL.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_SINEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Sine wave |
| `Fcc_SQUAREWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Square wave |
| `Fcc_SAWWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Sawtooth wave |
| `Fcc_TRIANGLEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Triangle wave |
| `Fcc_CHIRP(Int Amostras, Double F0, Double F1, Double Taxa)` | Vector | Sine wave with a frequency that rises from F0 to F1 |
| `Fcc_SAMPLE(FBACK Double(Double) Funcao, Double T0, Double Taxa, Int Amostras)` | Vector | Samples of a function of the program |
| `Fcc_PEAK(Vector Sinal)` | Double | Highest absolute value |
| `Fcc_NORMALIZE(Vector Sinal)` | Vector | Signal with peak 1 |
| `Fcc_REMOVEMEAN(Vector Sinal)` | Vector | Signal with zero mean |
| `Fcc_ENERGY(Vector Sinal)` | Double | Sum of the squares |
| `Fcc_RMS(Vector Sinal)` | Double | Root of the mean of the squares |
| `Fcc_CONVOLVE(Vector X, Vector Y)` | Vector | Full convolution |
| `Fcc_CORRELATE(Vector X, Vector Y)` | Vector | Full cross-correlation. Lag 0 is at the position N of Y minus 1 |
| `Fcc_WINDOW(Str Nome, Int Amostras)` | Vector | Window rect, hann, hamming or blackman |
| `Fcc_FIRLOW(Int Coeficientes, Double Corte, Double Taxa)` | Vector | Low-pass FIR filter |
| `Fcc_FIRHIGH(Int Coeficientes, Double Corte, Double Taxa)` | Vector | High-pass FIR filter |
| `Fcc_FIRBAND(Int Coeficientes, Double Inicio, Double Fim, Double Taxa)` | Vector | Band-pass FIR filter |
| `Fcc_FILTERFIR(Vector B, Vector Sinal)` | Vector | Applies the FIR filter |
| `Fcc_FILTERIIR(Vector B, Vector A, Vector Sinal)` | Vector | Applies the IIR filter |
| `Fcc_BIQUADLOW(Double Corte, Double Taxa, Double Q)` | Matrix | Second-order low-pass coefficients |
| `Fcc_BIQUADHIGH(Double Corte, Double Taxa, Double Q)` | Matrix | Second-order high-pass coefficients |
| `Fcc_FILTERBIQUAD(Matrix Coeficientes, Vector Sinal)` | Vector | Applies the second-order filter |
| `Fcc_MOVINGAVG(Vector Sinal, Int Janela)` | Vector | Centered moving average |
| `Fcc_MEDIANFILTER(Vector Sinal, Int Janela)` | Vector | Centered moving median |
| `Fcc_RESAMPLE(Vector Sinal, Int Amostras)` | Vector | New number of samples by linear interpolation |
| `Fcc_DECIMATE(Vector Sinal, Int Fator)` | Vector | Keeps one sample in every Fator |

## AKPIXEL

Images. [Contract and limits (Portuguese)](../libraries/AKPIXEL.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_RGB(Int R, Int G, Int B)` | Int | Opaque color 0xRRGGBBAA |
| `Fcc_RGBA(Int R, Int G, Int B, Int A)` | Int | Color with transparency |
| `Fcc_COLORCHANNEL(Int Cor, Int Canal)` | Int | Channel of the color: 0 R, 1 G, 2 B, 3 A |
| `Fcc_IMGNEW(Int Largura, Int Altura, Int Cor)` | Image | Image filled with one color |
| `Fcc_IMGCOPY(Image Imagem)` | Image | Independent copy |
| `Fcc_IMGWIDTH(Image Imagem)` | Int | Width |
| `Fcc_IMGHEIGHT(Image Imagem)` | Int | Height |
| `Fcc_IMGPIXEL(Image Imagem, Int X, Int Y)` | Int | Color of the pixel |
| `Fcc_IMGSET(Image Imagem, Int X, Int Y, Int Cor)` | Void | Changes the pixel |
| `Fcc_IMGGRAY(Image Imagem)` | Image | Shades of gray (BT.601) |
| `Fcc_IMGINVERT(Image Imagem)` | Image | Negative |
| `Fcc_IMGBRIGHT(Image Imagem, Double Soma)` | Image | Brightness |
| `Fcc_IMGCONTRAST(Image Imagem, Double Fator)` | Image | Contrast |
| `Fcc_IMGTHRESHOLD(Image Imagem, Int Limite)` | Image | Black and white |
| `Fcc_IMGCROP(Image Imagem, Int X, Int Y, Int Largura, Int Altura)` | Image | Crop |
| `Fcc_IMGRESIZE(Image Imagem, Int Largura, Int Altura)` | Image | Resizes with interpolation or area average |
| `Fcc_IMGNEAREST(Image Imagem, Int Largura, Int Altura)` | Image | Resizes by the nearest pixel |
| `Fcc_IMGROTATE(Image Imagem, Int Quartos)` | Image | Turns by quarters, clockwise |
| `Fcc_IMGTURN(Image Imagem, Double Angulo, Int Fundo)` | Image | Turns by any angle in radians, clockwise |
| `Fcc_IMGFLIPH(Image Imagem)` | Image | Mirrors horizontally |
| `Fcc_IMGFLIPV(Image Imagem)` | Image | Mirrors vertically |
| `Fcc_IMGFILTER(Image Imagem, Matrix Nucleo)` | Image | Applies a kernel of odd dimensions |
| `Fcc_IMGBLUR(Image Imagem, Double Desvio)` | Image | Gaussian blur |
| `Fcc_IMGSHARPEN(Image Imagem)` | Image | Sharpness |
| `Fcc_IMGEDGES(Image Imagem)` | Image | Edges (Sobel) |
| `Fcc_IMGMATRIX(Image Imagem, Int Canal)` | Matrix | Channel as Matrix |
| `Fcc_IMGFROMMATRIX(Matrix Valores)` | Image | Image in shades of gray |
| `Fcc_IMGERR()` | Str | Reason of the last failure |
| `Fcc_IMGLOAD(Str Caminho)` | Image | Reads PNG, JPEG, BMP, PPM or PGM, or returns NULL |
| `Fcc_IMGSAVE(Image Imagem, Str Caminho)` | Bool | Writes PNG, JPEG, BMP or PPM, by the extension |

## AKQUALY

Testing and quality reports. [Contract and limits (Portuguese)](../libraries/AKQUALY.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_SUITE(Str Nome)` | Qualy | Creates an independent suite |
| `Fcc_CHECK(Qualy Suite, Str Nome, Bool Condicao, Str Mensagem)` | Bool | Records a case and returns the condition |
| `Fcc_TEST(Qualy Suite, Str Nome, FBACK Bool() Caso)` | Bool | Runs a Bool callback and records its result |
| `Fcc_TESTWITH(Qualy Suite, Str Nome, FBACK Bool() Antes, FBACK Bool() Caso, FBACK Bool() Depois)` | Bool | Runs setup, test and teardown |
| `Fcc_SKIP(Qualy Suite, Str Nome, Str Motivo)` | Void | Records a skipped case with a reason |
| `Fcc_TESTCOUNT(Qualy Suite)` | Int | Number of recorded cases |
| `Fcc_TESTPASSED(Qualy Suite)` | Int | Number of passed cases |
| `Fcc_TESTFAILED(Qualy Suite)` | Int | Number of failed cases |
| `Fcc_TESTSKIPPED(Qualy Suite)` | Int | Number of skipped cases |
| `Fcc_TESTEXIT(Qualy Suite)` | Int | Zero with a pass and no failures; one otherwise |
| `Fcc_TESTDURATION(Qualy Suite)` | Int | Total duration in nanoseconds |
| `Fcc_ASSERTEQUALINT(Int Obtido, Int Esperado)` | Bool | Compares integers exactly |
| `Fcc_ASSERTNOTEQUALINT(Int Obtido, Int Esperado)` | Bool | Checks integer inequality |
| `Fcc_ASSERTEQUALSTR(Str Obtido, Str Esperado)` | Bool | Compares texts exactly |
| `Fcc_ASSERTNOTEQUALSTR(Str Obtido, Str Esperado)` | Bool | Checks text inequality |
| `Fcc_ASSERTTRUE(Bool Condicao)` | Bool | Checks a true condition |
| `Fcc_ASSERTFALSE(Bool Condicao)` | Bool | Checks a false condition |
| `Fcc_ASSERTNEAR(Double Obtido, Double Esperado, Double Tolerancia)` | Bool | Compares finite values by absolute tolerance |
| `Fcc_ASSERTCONTAINS(Str Texto, Str Procurado)` | Bool | Checks whether text contains a substring |
| `Fcc_REPORTJSON(Qualy Suite, Str Arquivo)` | Bool | Writes the JSON report atomically |
| `Fcc_REPORTJUNIT(Qualy Suite, Str Arquivo)` | Bool | Writes the JUnit XML report atomically |
| `Fcc_QUALYERR()` | Str | Reason of the last write failure |

## AKREGEX

Regular expressions. [Contract and limits (Portuguese)](../libraries/AKREGEX.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_REGEXVALID(Str Expressao)` | Bool | Tells whether the expression is valid |
| `Fcc_REGEXERR()` | Str | Position and reason of the last invalid expression |
| `Fcc_REGEXTEST(Str Expressao, Str Texto)` | Bool | Tells whether the expression occurs in the text |
| `Fcc_REGEXMATCH(Str Expressao, Str Texto)` | Bool | Tells whether the expression describes the whole text |
| `Fcc_REGEXFIND(Str Expressao, Str Texto, Int Inicio)` | Int | Position of the first match, or -1 |
| `Fcc_REGEXGROUPS(Str Expressao, Str Texto)` | StrList | Whole match and its groups, or NULL |
| `Fcc_REGEXALL(Str Expressao, Str Texto)` | StrList | All the matches |
| `Fcc_REGEXREPLACE(Str Expressao, Str Texto, Str Novo)` | Str | Replaces the matches. $1 is the first group and $$ a dollar sign |

## AKCRYPTO

Cryptography. [Contract and limits (Portuguese)](../libraries/AKCRYPTO.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_SHA256(Str Texto)` | Str | SHA-256 of the text, in hexadecimal |
| `Fcc_SHA512(Str Texto)` | Str | SHA-512 of the text, in hexadecimal |
| `Fcc_SHA256HEX(Str Hex)` | Str | SHA-256 of bytes in hexadecimal |
| `Fcc_SHA256FILE(Str Caminho)` | Str | SHA-256 of a file, or empty text on failure |
| `Fcc_HMACSHA256(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-256 |
| `Fcc_HMACSHA512(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-512 |
| `Fcc_RANDOMHEX(Int Bytes)` | Str | Secure random bytes, in hexadecimal |
| `Fcc_PBKDF2(Str Senha, Str SalHex, Int Iteracoes, Int Bytes)` | Str | Key derived with PBKDF2-HMAC-SHA-256 |
| `Fcc_SCRYPT(Str Senha, Str SalHex, Int N, Int R, Int P, Int Bytes)` | Str | Key derived with scrypt |
| `Fcc_HKDF(Str ChaveHex, Str SalHex, Str Contexto, Int Bytes)` | Str | Key derived with HKDF-SHA-256 |
| `Fcc_AESENCRYPT(Str ChaveHex, Str Texto, Str Contexto)` | Str | AES-GCM with a random nonce: nonce, data and authentication in hexadecimal |
| `Fcc_AESVERIFY(Str ChaveHex, Str Cifrado, Str Contexto)` | Bool | Tells whether key, data and context match |
| `Fcc_AESDECRYPT(Str ChaveHex, Str Cifrado, Str Contexto)` | Str | Original text. Stops the program if the authentication fails |
| `Fcc_HASHEQUAL(Str A, Str B)` | Bool | Compares digests in constant time |
| `Fcc_CRYPTOERR()` | Str | Reason of the last failure |

## AKDB

Databases. [Contract and limits (Portuguese)](../libraries/AKDB.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_DBOPEN(Str Banco, Str Conexao, Int Milissegundos)` | Database | Opens sqlite, postgresql, mysql, mariadb, mongodb or redis. NULL on failure |
| `Fcc_DBCLOSE(Database Banco)` | Void | Closes the connection and undoes the open transaction |
| `Fcc_DBAVAILABLE(Str Banco)` | Bool | Tells whether the client of the database is installed |
| `Fcc_DBERR()` | Str | Reason of the last failure |
| `Fcc_DBEXEC(Database Banco, Str Sql, Json Parametros)` | Int | Runs an SQL command and returns the changed rows, or -1 |
| `Fcc_DBQUERY(Database Banco, Str Sql, Json Parametros)` | DbResult | Runs an SQL query, or returns NULL |
| `Fcc_DBCOMMAND(Database Banco, Json Comando)` | Json | MongoDB command as an object or Redis command as an array, or NULL on failure |
| `Fcc_DBBEGIN(Database Banco)` | Bool | Starts a transaction |
| `Fcc_DBCOMMIT(Database Banco)` | Bool | Confirms the transaction |
| `Fcc_DBROLLBACK(Database Banco)` | Bool | Undoes the transaction |
| `Fcc_DBROWS(DbResult Resultado)` | Int | Number of rows |
| `Fcc_DBCOLS(DbResult Resultado)` | Int | Number of columns |
| `Fcc_DBCOLNAME(DbResult Resultado, Int Coluna)` | Str | Name of the column |
| `Fcc_DBCOLUMN(DbResult Resultado, Str Nome)` | Int | Position of the column with the name, or -1 |
| `Fcc_DBISNULL(DbResult Resultado, Int Linha, Int Coluna)` | Bool | Tells whether the cell is NULL |
| `Fcc_DBTEXT(DbResult Resultado, Int Linha, Int Coluna)` | Str | Cell as text |
| `Fcc_DBINT(DbResult Resultado, Int Linha, Int Coluna)` | Int | Integer cell |
| `Fcc_DBDOUBLE(DbResult Resultado, Int Linha, Int Coluna)` | Double | Numeric cell |
| `Fcc_DBJSON(DbResult Resultado)` | Json | Array with one object per row |

## AKNET

Network and HTTP. [Contract and limits (Portuguese)](../libraries/AKNET.md).

| Function | Returns | Description |
|---|---|---|
| `Fcc_NETERR()` | Str | Reason of the last failure |
| `Fcc_TCPCONNECT(Str Servidor, Int Porta, Int Milissegundos)` | Socket | Connects by IPv4 or IPv6, or returns NULL |
| `Fcc_TCPLISTEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | Opens a server. Port 0 picks a free one |
| `Fcc_TCPACCEPT(Socket Servidor)` | Socket | Waits for a client, or returns NULL |
| `Fcc_NETSEND(Socket Conexao, Str Texto)` | Bool | Sends the whole text |
| `Fcc_NETRECV(Socket Conexao, Int Limite)` | Str | Receives what has arrived. Empty text at the end or on failure |
| `Fcc_NETRECVLINE(Socket Conexao, Int Limite)` | Str | Receives a line without its line break |
| `Fcc_NETSENDBYTES(Socket Conexao, Int[] Bytes, Int Quantidade)` | Bool | Sends the first bytes of the Int array |
| `Fcc_NETRECVBYTES(Socket Conexao, Int[] Bytes)` | Int | Receives bytes into the Int array. Returns the count, 0 at the end or -1 |
| `Fcc_NETEOF(Socket Conexao)` | Bool | Tells whether the other side finished |
| `Fcc_NETTIMEOUT(Socket Socket, Int Milissegundos)` | Void | Changes the time limit |
| `Fcc_NETPORT(Socket Socket)` | Int | Local port |
| `Fcc_NETPEER(Socket Socket)` | Str | Address and port of the other side |
| `Fcc_NETCLOSE(Socket Socket)` | Void | Closes the socket |
| `Fcc_UDPOPEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | Opens a UDP socket. Port 0 picks a free one |
| `Fcc_UDPSEND(Socket Socket, Str Servidor, Int Porta, Str Texto)` | Bool | Sends a datagram |
| `Fcc_UDPRECV(Socket Socket)` | Str | Receives a datagram. Fcc_NETERR is empty if there was no failure and Fcc_NETPEER has the sender |
| `Fcc_DNSLOOKUP(Str Nome)` | StrList | Addresses of the name, or NULL |
| `Fcc_ISIPV4(Str Texto)` | Bool | Tells whether it is an IPv4 address |
| `Fcc_ISIPV6(Str Texto)` | Bool | Tells whether it is an IPv6 address |
| `Fcc_HTTPREQUEST(Str Metodo, Str Url, Json Cabecalhos, Str Corpo, Int Milissegundos)` | HttpResponse | HTTP or HTTPS request, or NULL on failure |
| `Fcc_HTTPGET(Str Url, Int Milissegundos)` | HttpResponse | GET without headers of its own |
| `Fcc_HTTPSTATUS(HttpResponse Resposta)` | Int | Code of the response |
| `Fcc_HTTPSIZE(HttpResponse Resposta)` | Int | Bytes of the body |
| `Fcc_HTTPBODY(HttpResponse Resposta)` | Str | Body as text |
| `Fcc_HTTPJSON(HttpResponse Resposta)` | Json | Body as Json, or NULL if it is invalid |
| `Fcc_HTTPHEADER(HttpResponse Resposta, Str Nome)` | Str | Header of the response, or empty text |
| `Fcc_HTTPSAVE(HttpResponse Resposta, Str Caminho)` | Bool | Writes the body, binary included |
| `Fcc_HTTPLIMIT(Int Bytes)` | Void | Maximum size of the next responses. It starts at 16 MiB |
| `Fcc_HTTPREDIRECTS(Int Quantidade)` | Void | Redirects followed in the next requests. It starts at 0 |
| `Fcc_HTTPCA(Str Caminho)` | Void | PEM file with the accepted authorities, or empty for those of the system |
| `Fcc_URLENCODE(Str Texto)` | Str | Text encoded for a URL |
