# Bibliotecas

[🇺🇸 English](../en/libraries.md) · [🇧🇷 Português (Brasil)](../pt-BR/libraries.md) · [🇪🇸 Español](../es-ES/libraries.md) · [🇫🇷 Français](../fr-FR/libraries.md) · [🇩🇪 Deutsch](../de-DE/libraries.md) · [🇯🇵 日本語](../ja-JP/libraries.md) · [🇨🇳 简体中文](../zh-CN/libraries.md)

31 bibliotecas, 700 funções. Escreva `CALL_LIB NAME;` no início do arquivo. Os nomes dos parâmetros seguem o compilador. Consulte os contratos para limites e hipóteses.

- [AKMATH](#akmath): Matemática
- [AKFILE](#akfile): Arquivos e pastas
- [AKTRIX](#aktrix): Matrizes e vetores
- [AKSOLVER](#aksolver): Sistemas lineares e raízes
- [AKSTAT](#akstat): Estatística
- [AKRAND](#akrand): Números aleatórios
- [AKPROB](#akprob): Probabilidade
- [AKCOMPLEX](#akcomplex): Números complexos
- [AKMAG](#akmag): Números exatos de precisão arbitrária
- [AKFLUX](#akflux): Interpolação, derivadas e integrais
- [AKSTR](#akstr): Textos e listas de textos
- [AKCONVERT](#akconvert): Conversões
- [AKFORMAT](#akformat): Formatação
- [AKTIME](#aktime): Datas e horários
- [AKJSON](#akjson): JSON
- [AKCSV](#akcsv): Tabelas CSV
- [AKSYS](#aksys): Sistema operacional
- [AKGEOMATH](#akgeomath): Geometria
- [AKUNIT](#akunit): Unidades de medida
- [AKPHYS](#akphys): Física
- [AKASTRO](#akastro): Astronomia
- [AKOPT](#akopt): Otimização
- [AKODE](#akode): Equações diferenciais
- [AKFFT](#akfft): Transformada de Fourier
- [AKSIGNAL](#aksignal): Sinais e filtros
- [AKPIXEL](#akpixel): Imagens
- [AKQUALY](#akqualy): Testes e relatórios de qualidade
- [AKREGEX](#akregex): Expressões regulares
- [AKCRYPTO](#akcrypto): Criptografia
- [AKDB](#akdb): Bancos de dados
- [AKNET](#aknet): Rede e HTTP

## AKMATH

Matemática. [Contrato e limites (português)](../libraries/AKMATH.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_SQRT(Number)` | Double | Raiz quadrada |
| `Fcc_SIN(Number)` | Double | Seno de um ângulo em radianos |
| `Fcc_COS(Number)` | Double | Cosseno de um ângulo em radianos |
| `Fcc_TAN(Number)` | Double | Tangente de um ângulo em radianos |
| `Fcc_LN(Number)` | Double | Logaritmo natural |
| `Fcc_LOG(Number)` | Double | Logaritmo base 10 |
| `Fcc_LOG10(Number)` | Double | Logaritmo base 10 |
| `Fcc_EXP(Number)` | Double | Exponencial natural |
| `Fcc_ABS(Number)` | Int/Double | Valor absoluto (Int preservado; outros retornam Double) |
| `Fcc_POW(Number, Number)` | Double | Potência Double |
| `Fcc_FLOOR(Number)` | Double | Arredonda para baixo (Double) |
| `Fcc_CEIL(Number)` | Double | Arredonda para cima (Double) |
| `Fcc_ISFINITE(Number)` | Int | Informa se o valor é finito |
| `Fcc_ISNAN(Number)` | Int | Informa se o valor é NaN |
| `Fcc_ROUND(Double Valor, Int Casas)` | Double | Double mais próximo do valor com Casas decimais, como em Fcc_FMTFIXED |
| `Fcc_ASIN(Double Valor)` | Double | Arco seno em radianos, de -PI/2 a PI/2 |
| `Fcc_ACOS(Double Valor)` | Double | Arco cosseno em radianos, de 0 a PI |
| `Fcc_ATAN(Double Valor)` | Double | Arco tangente em radianos, de -PI/2 a PI/2 |
| `Fcc_ATAN2(Double Y, Double X)` | Double | Ângulo do ponto (X, Y) em radianos, de -PI a PI |
| `Fcc_CBRT(Double Valor)` | Double | Raiz cúbica real, também de negativos |
| `Fcc_NROOT(Double Valor, Int Ordem)` | Double | Raiz real de ordem 1 ou maior. Negativos só com ordem ímpar |
| `Fcc_LOG2(Double Valor)` | Double | Logaritmo base 2 |
| `Fcc_LOGBASE(Double Valor, Double Base)` | Double | Logaritmo em uma base positiva diferente de 1 |
| `Fcc_LOG1P(Double Valor)` | Double | Logaritmo natural de 1 + Valor, preciso perto de zero |
| `Fcc_EXPM1(Double Valor)` | Double | Exponencial natural menos 1, precisa perto de zero |
| `Fcc_SIGN(Double Valor)` | Int | Sinal do valor: -1, 0 ou 1. NaN encerra o programa |
| `Fcc_TRUNC(Double Valor)` | Double | Remove a parte fracionária, em direção a zero (Double) |
| `Fcc_FRAC(Double Valor)` | Double | Parte fracionária, com o sinal do valor |
| `Fcc_HYPOT(Double A, Double B)` | Double | Hipotenusa, sem overflow nem underflow intermediário |
| `Fcc_ISINF(Double Valor)` | Bool | Informa se o valor é infinito, positivo ou negativo |
| `Fcc_SINH(Double Valor)` | Double | Seno hiperbólico |
| `Fcc_COSH(Double Valor)` | Double | Cosseno hiperbólico |
| `Fcc_TANH(Double Valor)` | Double | Tangente hiperbólica |
| `Fcc_ASINH(Double Valor)` | Double | Inversa do seno hiperbólico |
| `Fcc_ACOSH(Double Valor)` | Double | Inversa do cosseno hiperbólico, para valores a partir de 1 |
| `Fcc_ATANH(Double Valor)` | Double | Inversa da tangente hiperbólica, de -1 a 1 |
| `Fcc_ISPRIME(Int N)` | Bool | Informa se N é primo, com prova para todo Int |
| `Fcc_PRIMES(Int Inicio, Int Fim, Int[] Primos)` | Int | Preenche o array com os primos de Inicio a Fim, em ordem. Devolve a quantidade |
| `Fcc_NEXTPRIME(Int N)` | Int | Menor primo maior que N |
| `Fcc_GCD(Int A, Int B)` | Int | Máximo divisor comum |
| `Fcc_LCM(Int A, Int B)` | Int | Mínimo múltiplo comum. Com zero, dá zero |
| `Fcc_DIVISORS(Int N, Int[] Divisores)` | Int | Preenche o array com os divisores positivos, em ordem. Devolve a quantidade |
| `Fcc_PRIMEFACTORS(Int N, Int[] Fatores)` | Int | Preenche o array com os fatores primos, em ordem e com repetição. Devolve a quantidade |
| `Fcc_TOTIENT(Int N)` | Int | Quantidade de inteiros de 1 a N primos com N (Euler) |
| `Fcc_ISEVEN(Int N)` | Bool | Informa se N é par |
| `Fcc_ISODD(Int N)` | Bool | Informa se N é ímpar |
| `Fcc_ISPERFECT(Int N)` | Bool | Informa se N é igual à soma dos seus divisores próprios |
| `Fcc_ISPERFECTSQUARE(Int N)` | Bool | Informa se N é o quadrado de um inteiro |
| `Fcc_MODPOW(Int Base, Int Expoente, Int Modulo)` | Int | Resto de Base elevada a Expoente, sem overflow. O resultado vai de 0 a Modulo-1 |
| `Fcc_MODINV(Int N, Int Modulo)` | Int | Inverso de N no módulo, de 1 a Modulo-1. Exige números primos entre si |
| `Fcc_ISQRT(Int N)` | Int | Raiz quadrada inteira, arredondada para baixo |
| `Fcc_FIBONACCI(Int N)` | Int | Termo N da sequência de Fibonacci, com N de 0 a 92 |
| `Fcc_FIBONACCI_RANGE(Int Inicio, Int Fim, Int[] Termos)` | Int | Preenche o array com os termos de Fibonacci de valor entre Inicio e Fim. Devolve a quantidade |
| `Fcc_FIBONACCI_TERMS(Int Primeiro, Int Ultimo, Int[] Termos)` | Int | Preenche o array com os termos de Fibonacci do índice Primeiro ao Ultimo. Devolve a quantidade |
| `Fcc_ISFIBONACCI(Int N)` | Bool | Informa se N pertence à sequência de Fibonacci |
| `Fcc_LUCAS(Int N)` | Int | Termo N da sequência de Lucas (2, 1, 3, 4...), com N de 0 a 90 |
| `Fcc_TRIBONACCI(Int N)` | Int | Termo N da sequência de Tribonacci (0, 0, 1, 1, 2...), com N de 0 a 74 |
| `Fcc_CATALAN(Int N)` | Int | Número de Catalan de ordem N, de 0 a 35 |
| `Fcc_BELL(Int N)` | Int | Número de partições de um conjunto de N elementos, com N de 0 a 25 |
| `Fcc_PELL(Int N)` | Int | Termo N da sequência de Pell (0, 1, 2, 5...), com N de 0 a 50 |
| `Fcc_TRIANGULAR(Int N)` | Int | Soma dos inteiros de 1 a N, com N de 0 a 4294967295 |
| `Fcc_HARMONIC(Int N)` | Double | Soma de 1/K para K de 1 a N. Zero dá 0 e negativo dá NaN |
| `Fcc_GAMMA(Double X)` | Double | Função Gamma. Para inteiros, é o fatorial de X-1 |
| `Fcc_LGAMMA(Double X)` | Double | Logaritmo natural do módulo da função Gamma |
| `Fcc_BETA(Double X, Double Y)` | Double | Função Beta de números positivos |
| `Fcc_ERF(Double X)` | Double | Função erro |
| `Fcc_ERFC(Double X)` | Double | Função erro complementar, 1 - erf(X), precisa também para X grande |
| `Fcc_BESSELJ(Int Ordem, Double X)` | Double | Função de Bessel de primeira espécie, de ordem 0 a 1000000 |
| `Fcc_BESSELY(Int Ordem, Double X)` | Double | Função de Bessel de segunda espécie, de ordem 0 a 1000000, para X positivo |
| `Fcc_ZETA(Double X)` | Double | Função zeta de Riemann, para X a partir de 1 |
| `Fcc_LAMBERTW(Double X)` | Double | Ramo principal da função W de Lambert: W com W*exp(W) = X, para X a partir de -1/e |

## AKFILE

Arquivos e pastas. [Contrato e limites (português)](../libraries/AKFILE.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_OPEN(Str, Str)` | File | File; NULL se falhar; modos r (ler), w (truncar/escrever), a (acrescentar) |
| `Fcc_CLOSE(File)` | Int | Int 1 se fechou com sucesso, 0 se erro de fechamento |
| `Fcc_READ(File)` | Str | Str com texto restante, preserva quebras de linha |
| `Fcc_WRITE(File, Str)` | Int | Int número de bytes escritos, não acrescenta nova linha automaticamente |
| `Fcc_EOF(File)` | Int | Int 1 no fim, 0 caso contrário (consulta por leitura antecipada) |
| `Fcc_DELETE(Str)` | Int | Int 1 se removeu arquivo, 0 se falhou; não remove diretórios |
| `Fcc_EXISTS(Str)` | Int | Int 1 se arquivo regular existe, 0 caso contrário |
| `Fcc_READLINE(File, Str (variável))` | Int | Int 1 se leu uma linha (inclusive vazia), 0 no EOF; atualiza a variável Str; remove LF e CR final |
| `Fcc_FILEERR()` | Str | Motivo da última falha da AKFILE |
| `Fcc_FILESIZE(Str Caminho)` | Int | Tamanho em bytes, ou -1 |
| `Fcc_FILETIME(Str Caminho)` | Int | Instante da última alteração, ou -1 |
| `Fcc_FILEMODE(Str Caminho)` | Int | Bits de permissão, ou -1 |
| `Fcc_CHMOD(Str Caminho, Int Modo)` | Bool | Altera as permissões |
| `Fcc_CANREAD(Str Caminho)` | Bool | Informa se o caminho pode ser lido |
| `Fcc_CANWRITE(Str Caminho)` | Bool | Informa se o caminho pode ser alterado |
| `Fcc_FILECOPY(Str Origem, Str Destino)` | Bool | Copia um arquivo, substituindo o destino |
| `Fcc_FILEMOVE(Str Origem, Str Destino)` | Bool | Move um arquivo, também entre discos |
| `Fcc_RENAME(Str Antigo, Str Novo)` | Bool | Renomeia um arquivo ou uma pasta |
| `Fcc_ISDIR(Str Caminho)` | Bool | Informa se o caminho é uma pasta |
| `Fcc_MKDIR(Str Caminho)` | Bool | Cria uma pasta |
| `Fcc_RMDIR(Str Caminho)` | Bool | Remove uma pasta vazia |
| `Fcc_DIRLIST(Str Caminho)` | StrList | Nomes da pasta em ordem, ou NULL. O tipo StrList vem da AKSTR |
| `Fcc_FILEOPEN(Str Caminho, Str Modo)` | File | Abre com r, w, a, r+, w+ ou a+. NULL em caso de falha |
| `Fcc_READBYTES(File Arquivo, Int[] Bytes)` | Int | Lê até encher o array Int. Devolve a quantidade, 0 no fim ou -1 |
| `Fcc_WRITEBYTES(File Arquivo, Int[] Bytes, Int Quantidade)` | Int | Escreve os primeiros bytes do array Int, ou devolve -1 |
| `Fcc_SEEK(File Arquivo, Int Posicao)` | Bool | Vai para a posição em bytes |
| `Fcc_TELL(File Arquivo)` | Int | Posição atual em bytes, ou -1 |
| `Fcc_FLUSH(File Arquivo)` | Bool | Entrega ao sistema os dados pendentes |

## AKTRIX

Matrizes e vetores. [Contrato e limites (português)](../libraries/AKTRIX.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_MATMUL(Matrix, Matrix)` | Matrix | Produto matricial: Matrix |
| `Fcc_MATADD(Matrix, Matrix)` | Matrix | Soma: Matrix |
| `Fcc_MATSUB(Matrix, Matrix)` | Matrix | Subtração: Matrix |
| `Fcc_DET(Matrix)` | Double | Determinante de matriz quadrada: Double |
| `Fcc_INV(Matrix)` | Matrix | Inversa de matriz quadrada não singular: Matrix |
| `Fcc_TRANSPOSE(Matrix)` | Matrix | Transposta: Matrix |
| `Fcc_IDENTITY(Int)` | Matrix | Identidade n × n: Matrix |
| `Fcc_TRACE(Matrix)` | Double | Traço de matriz quadrada: Double |
| `Fcc_SOLVE(Matrix, Vector)` | Vector | Solução de Ax=b por Gauss com pivotamento parcial. Disponível em AKTRIX ou AKSOLVER. |
| `Fcc_DOT(Vector, Vector)` | Double | Produto escalar de vetores de mesmo tamanho: Double |
| `Fcc_CROSS(Vector, Vector)` | Vector | Produto vetorial de dois vetores de 3 elementos: Vector |
| `Fcc_NORM(Vector)` | Double | Norma euclidiana: Double |
| `Fcc_ROWS(Matrix)` | Int | Dimensões: Int |
| `Fcc_COLS(Matrix)` | Int | Dimensões: Int |
| `Fcc_LEN(Vector)` | Int | Tamanho: Int. Também aceita um array numérico, sem biblioteca, e devolve o total de elementos |

## AKSOLVER

Sistemas lineares e raízes. [Contrato e limites (português)](../libraries/AKSOLVER.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_LUDET(Matrix)` | Double | Calcula o determinante a partir de Fcc_LU, incluindo o sinal das permutações. |
| `Fcc_LUSOLVE(Matrix, Vector)` | Vector | Resolve Ax=b reutilizando a matriz de fatores retornada por Fcc_LU. |
| `Fcc_JACOBI(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | Resolve Ax=B por Jacobi a partir de X0. Exige tolerância positiva finita, MaxIter positivo e diagonal segura. Verifica o resíduo em Double. |
| `Fcc_GAUSSSEIDEL(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | Resolve Ax=B por Gauss-Seidel sequencial a partir de X0. Exige tolerância positiva finita, MaxIter positivo e diagonal segura. Verifica o resíduo em Double. |
| `Fcc_LU(Matrix)` | Matrix | Fatora PA=LU com pivotamento parcial. A última coluna guarda a permutação. |
| `Fcc_RANK(Matrix)` | Int | Posto numérico com corte relativo por coluna. |
| `Fcc_RREF(Matrix)` | Matrix | Forma escalonada reduzida de matriz quadrada ou retangular. |
| `Fcc_GAUSSJORDAN(Matrix, Vector)` | Vector | Resolve Ax=b por Gauss-Jordan com pivoteamento parcial e solução única. |
| `Fcc_NEWTONSYSTEM(Str Func, Vector X0, Double Tol, Int MaxIter)` | Vector | Newton multivariável com nome literal de função Vector(Vector), Jacobiana centrada e tolerância absoluta por equação. |
| `Fcc_NEWTON(Str, Number, Number, Int)` | Double | Newton-Raphson com função Double(Double), tolerância e limite de iterações |
| `Fcc_BISECTION(Str, Number, Number, Number, Int)` | Double | Bisseção com função Double(Double), tolerância e limite de iterações |
| `Fcc_SECANT(Str, Number, Number, Number, Int)` | Double | Secante com função Double(Double), duas estimativas, tolerância e limite de iterações |

## AKSTAT

Estatística. [Contrato e limites (português)](../libraries/AKSTAT.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_MEAN(Vector)` | Double | Média aritmética: Double |
| `Fcc_MEDIAN(Vector)` | Double | Mediana: Double |
| `Fcc_MODE(Vector)` | Double | Moda: Double; em empate, menor valor (mesmo se todos únicos) |
| `Fcc_VARIANCE(Vector)` | Double | Variância populacional (divisor n): Double |
| `Fcc_STDDEV(Vector)` | Double | Desvio padrão populacional: Double |
| `Fcc_MIN(Vector)` | Double | Extremos: Double |
| `Fcc_MAX(Vector)` | Double | Extremos: Double |
| `Fcc_SUM(Vector)` | Double | Soma compensada: Double |
| `Fcc_PERCENTILE(Vector, Double)` | Double | Percentil p entre 0 e 100; interpolação linear h=(n-1)p/100 |
| `Fcc_COVARIANCE(Vector, Vector)` | Double | Covariância populacional: Double |
| `Fcc_CORRELATION(Vector, Vector)` | Double | Correlação de Pearson: Double; ambos não constantes |
| `Fcc_REGRESSION(Vector, Vector)` | Vector | Regressão linear y=a*x+b; retorna Vector [a,b]; x não constante |
| `Fcc_GEOMEAN(Vector)` | Double | Médias geométrica e harmônica; valores estritamente positivos |
| `Fcc_HARMEAN(Vector)` | Double | Médias geométrica e harmônica; valores estritamente positivos |
| `Fcc_QUARTILE(Vector, Int)` | Double | Quartil 0 a 4, equivalente ao percentil 25q |
| `Fcc_SAMPLEVAR(Vector)` | Double | Variância amostral (n-1): Double; n>=2 |
| `Fcc_SAMPLESTD(Vector)` | Double | Desvio padrão amostral: Double; n>=2 |

## AKRAND

Números aleatórios. [Contrato e limites (português)](../libraries/AKRAND.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_SEED(Int)` | Int | Define semente; retorna Int 0 |
| `Fcc_RANDOM()` | Double | Double uniforme em [0,1) |
| `Fcc_RANDINT(Int, Int)` | Int | Int uniforme em [a,b], inclusivo, inclusive todo Int64 |
| `Fcc_UNIFORM(Double, Double)` | Double | Double em [a,b); se iguais, retorna a |
| `Fcc_NORMAL(Double, Double)` | Double | Amostra normal; desvio >=0, se zero retorna média |
| `Fcc_SHUFFLE(Vector)` | Vector | Novo vetor embaralhado, sem alterar original |

## AKPROB

Probabilidade. [Contrato e limites (português)](../libraries/AKPROB.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_FACTORIAL(Int)` | Int | Fatorial exato Int64; 0&lt;=n&lt;=20 |
| `Fcc_COMBINATION(Int, Int)` | Int | C(n,k) exato Int64, 0&lt;=k&lt;=n; overflow rejeitado |
| `Fcc_PERMUTATION(Int, Int)` | Int | P(n,k) exato Int64, 0&lt;=k&lt;=n; overflow rejeitado |
| `Fcc_BINOMIAL(Int, Int, Double)` | Double | P(X=k), 0&lt;=n&lt;=1000000, 0&lt;=k&lt;=n, 0&lt;=p&lt;=1 |
| `Fcc_POISSON(Double, Int)` | Double | P(X=k), lambda>=0, 0&lt;=k&lt;=1000000 |
| `Fcc_GAUSSIAN(Double, Double, Double)` | Double | Densidade normal (não CDF), desvio>0 |

## AKCOMPLEX

Números complexos. [Contrato e limites (português)](../libraries/AKCOMPLEX.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_COMPLEX(Double, Double)` | Complex | Cria numero complexo |
| `Fcc_REAL(Complex)` | Double | Parte real |
| `Fcc_IMAG(Complex)` | Double | Parte imaginaria |
| `Fcc_CABS(Complex)` | Double | Modulo complexo |
| `Fcc_CARG(Complex)` | Double | Argumento em radianos |
| `Fcc_CONJ(Complex)` | Complex | Conjugado |
| `Fcc_CADD(Complex, Complex)` | Complex | Soma complexa |
| `Fcc_CSUB(Complex, Complex)` | Complex | Subtracao complexa |
| `Fcc_CMUL(Complex, Complex)` | Complex | Multiplicacao complexa |
| `Fcc_CDIV(Complex, Complex)` | Complex | Divisao complexa |
| `Fcc_CSQRT(Complex)` | Complex | Raiz complexa principal |
| `Fcc_CEXP(Complex)` | Complex | Exponencial complexa |
| `Fcc_CLOG(Complex)` | Complex | Logaritmo complexo principal |
| `Fcc_CSIN(Complex)` | Complex | Seno complexo |
| `Fcc_CCOS(Complex)` | Complex | Cosseno complexo |
| `Fcc_CPOW(Complex, Complex)` | Complex | Potencia complexa |

## AKMAG

Números exatos de precisão arbitrária. [Contrato e limites (português)](../libraries/AKMAG.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_BIGINT(Str)` | BigInt | Inteiro exato a partir de texto |
| `Fcc_BIGADD(BigInt, BigInt)` | BigInt | Soma inteira exata |
| `Fcc_BIGSUB(BigInt, BigInt)` | BigInt | Subtracao inteira exata |
| `Fcc_BIGMUL(BigInt, BigInt)` | BigInt | Multiplicacao inteira exata |
| `Fcc_BIGQUOT(BigInt, BigInt)` | BigInt | Quociente inteiro truncado |
| `Fcc_BIGMOD(BigInt, BigInt)` | BigInt | Resto inteiro |
| `Fcc_BIGPOW(BigInt, Int)` | BigInt | Potencia inteira nao negativa |
| `Fcc_BIGGCD(BigInt, BigInt)` | BigInt | Maximo divisor comum |
| `Fcc_BIGCMP(BigInt, BigInt)` | Int | Comparacao inteira -1, 0, 1 |
| `Fcc_BIGFACT(Int)` | BigInt | Fatorial exato |
| `Fcc_BIGRAT(Str)` | BigRat | Racional exato a partir de decimal ou fracao textual |
| `Fcc_RATFROM(BigInt, BigInt)` | BigRat | Racional a partir de dois BigInt |
| `Fcc_RATADD(BigRat, BigRat)` | BigRat | Soma racional exata |
| `Fcc_RATSUB(BigRat, BigRat)` | BigRat | Subtracao racional exata |
| `Fcc_RATMUL(BigRat, BigRat)` | BigRat | Multiplicacao racional exata |
| `Fcc_RATDIV(BigRat, BigRat)` | BigRat | Divisao racional exata |
| `Fcc_RATCMP(BigRat, BigRat)` | Int | Comparacao racional -1, 0, 1 |
| `Fcc_BIGDECIMAL(BigRat, Int)` | Str | Decimal com casas explicitas, arredondamento meio para par |
| `Fcc_RATNUM(BigRat)` | BigInt | Numerador reduzido |
| `Fcc_RATDEN(BigRat)` | BigInt | Denominador positivo reduzido |
| `Fcc_BIGFIBONACCI(Int N)` | BigInt | Termo N da sequência de Fibonacci, exato, com N de 0 a 23601 |
| `Fcc_BIGLCM(BigInt A, BigInt B)` | BigInt | Mínimo múltiplo comum, nunca negativo. Com zero, dá zero |
| `Fcc_BIGISPRIME(BigInt N)` | Int | 0 se N é composto ou menor que 2, 1 se é provavelmente primo, 2 se é comprovadamente primo |
| `Fcc_BIGNEXTPRIME(BigInt N)` | BigInt | Próximo provável primo, maior que N |
| `Fcc_BIGMODPOW(BigInt Base, BigInt Expoente, BigInt Modulo)` | BigInt | Resto de Base elevada a Expoente, de 0 a Modulo-1. Não use com chaves secretas |
| `Fcc_BIGMODINV(BigInt N, BigInt Modulo)` | BigInt | Inverso de N no módulo, de 1 a Modulo-1. Exige números primos entre si |
| `Fcc_BIGSQRT(BigInt N)` | BigInt | Raiz quadrada inteira, arredondada para baixo |
| `Fcc_BIGCOMBINATION(Int N, Int K)` | BigInt | Combinações exatas de N elementos, K a K, com 0&lt;=K&lt;=N |
| `Fcc_BIGPERMUTATION(Int N, Int K)` | BigInt | Arranjos exatos de N elementos, K a K, com 0&lt;=K&lt;=N |
| `Fcc_BIGCATALAN(Int N)` | BigInt | Número de Catalan de ordem N, exato, com N de 0 a 8202 |

## AKFLUX

Interpolação, derivadas e integrais. [Contrato e limites (português)](../libraries/AKFLUX.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_LAGRANGE(Vector X, Vector Y, Double XQ)` | Double | Interpolação polinomial global com 2 a 256 nós, sem extrapolação |
| `Fcc_INTERPLIN(Vector X, Vector Y, Double XQ)` | Double | Interpolação linear em X estritamente crescente, sem extrapolação |
| `Fcc_DERIV(Str, Number, Number)` | Double | Derivada central com nome literal de função Double(Double) |
| `Fcc_SIMPSON(Str, Number, Number, Int)` | Double | Simpson composto com nome literal de função Double(Double) |
| `Fcc_TRAPEZOID(Str, Number, Number, Int)` | Double | Trapézios compostos com nome literal de função Double(Double) |

## AKSTR

Textos e listas de textos. [Contrato e limites (português)](../libraries/AKSTR.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_STRLEN(Str Texto)` | Int | Quantidade de caracteres Unicode |
| `Fcc_STRBYTES(Str Texto)` | Int | Quantidade de bytes em UTF-8 |
| `Fcc_STRVALID(Str Texto)` | Bool | Informa se o texto é UTF-8 válido |
| `Fcc_STRCAT(Str A, Str B)` | Str | Concatena dois textos |
| `Fcc_SUBSTR(Str Texto, Int Inicio, Int Quantidade)` | Str | Parte do texto, limitada ao fim |
| `Fcc_STRAT(Str Texto, Int Posicao)` | Char | Caractere na posição, a partir de 0 |
| `Fcc_STRFIND(Str Texto, Str Procurado, Int Inicio)` | Int | Posição da primeira ocorrência a partir de Inicio, ou -1 |
| `Fcc_STRRFIND(Str Texto, Str Procurado)` | Int | Posição da última ocorrência, ou -1 |
| `Fcc_STRCOUNT(Str Texto, Str Procurado)` | Int | Quantidade de ocorrências sem sobreposição |
| `Fcc_STRREPLACE(Str Texto, Str Antigo, Str Novo)` | Str | Substitui todas as ocorrências |
| `Fcc_UPPER(Str Texto)` | Str | Maiúsculas, inclusive com acentos |
| `Fcc_LOWER(Str Texto)` | Str | Minúsculas, inclusive com acentos |
| `Fcc_TRIM(Str Texto)` | Str | Remove espaços das duas pontas |
| `Fcc_LTRIM(Str Texto)` | Str | Remove espaços do início |
| `Fcc_RTRIM(Str Texto)` | Str | Remove espaços do fim |
| `Fcc_SPLIT(Str Texto, Str Separador)` | StrList | Divide o texto. Separador vazio divide por caractere |
| `Fcc_JOIN(StrList Lista, Str Separador)` | Str | Junta os itens da lista |
| `Fcc_LISTNEW()` | StrList | Lista de textos vazia |
| `Fcc_LISTLEN(StrList Lista)` | Int | Quantidade de itens |
| `Fcc_LISTGET(StrList Lista, Int Indice)` | Str | Item da lista, a partir de 0 |
| `Fcc_LISTSET(StrList Lista, Int Indice, Str Texto)` | Void | Troca um item da lista |
| `Fcc_LISTADD(StrList Lista, Str Texto)` | Void | Acrescenta um item ao fim |
| `Fcc_STRCMP(Str A, Str B)` | Int | -1, 0 ou 1 pela ordem dos códigos Unicode |
| `Fcc_STRICMP(Str A, Str B)` | Int | Comparação sem diferenciar maiúsculas |
| `Fcc_STARTSWITH(Str Texto, Str Prefixo)` | Bool | Informa se o texto começa com Prefixo |
| `Fcc_ENDSWITH(Str Texto, Str Sufixo)` | Bool | Informa se o texto termina com Sufixo |
| `Fcc_STRREPEAT(Str Texto, Int Vezes)` | Str | Repete o texto |
| `Fcc_STRREVERSE(Str Texto)` | Str | Inverte a ordem dos caracteres |

## AKCONVERT

Conversões. [Contrato e limites (português)](../libraries/AKCONVERT.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_CANINT(Str Texto, Int Base)` | Bool | Informa se o texto é um Int válido na base |
| `Fcc_PARSEINT(Str Texto, Int Base)` | Int | Texto para Int em base de 2 a 36, com prefixo 0x, 0b ou 0o opcional |
| `Fcc_CANDOUBLE(Str Texto)` | Bool | Informa se Double(Texto) é aceito |
| `Fcc_TOBASE(Int Valor, Int Base)` | Str | Int com sinal em base de 2 a 36 |
| `Fcc_TOHEX(Int Valor, Int Digitos)` | Str | Hexadecimal dos 64 bits, com zeros até Digitos |
| `Fcc_TOBIN(Int Valor, Int Digitos)` | Str | Binário dos 64 bits, com zeros até Digitos |
| `Fcc_TOOCT(Int Valor, Int Digitos)` | Str | Octal dos 64 bits, com zeros até Digitos |
| `Fcc_CANBOOL(Str Texto)` | Bool | Informa se o texto é TRUE, FALSE, true, false, 1 ou 0 |
| `Fcc_PARSEBOOL(Str Texto)` | Bool | Texto para Bool |
| `Fcc_BOOLSTR(Bool Valor)` | Str | TRUE ou FALSE |
| `Fcc_FITSINT(Double Valor)` | Bool | Informa se o Double é inteiro e cabe em Int |
| `Fcc_FITSBYTE(Int Valor)` | Bool | Informa se o Int cabe em Byte |
| `Fcc_FITSCHAR(Int Valor)` | Bool | Informa se o Int é um caractere Unicode |
| `Fcc_ISEXACT(Int Valor)` | Bool | Informa se o Int cabe em Double sem perda |
| `Fcc_ROUNDINT(Double Valor)` | Int | Int mais próximo. Metades se afastam de zero |
| `Fcc_CLAMP(Int Valor, Int Minimo, Int Maximo)` | Int | Limita o valor ao intervalo |
| `Fcc_DOUBLESTR(Double Valor, Int Digitos)` | Str | Texto com Digitos significativos. Com 0, o menor que recupera o valor |
| `Fcc_DOUBLEBITS(Double Valor)` | Int | Os 64 bits IEEE 754 do Double |
| `Fcc_BITSDOUBLE(Int Bits)` | Double | Double com os 64 bits indicados |

## AKFORMAT

Formatação. [Contrato e limites (português)](../libraries/AKFORMAT.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_FMTFIXED(Double Valor, Int Casas)` | Str | Número com casas decimais fixas |
| `Fcc_FMTSCI(Double Valor, Int Casas)` | Str | Notação científica |
| `Fcc_FMTINT(Int Valor, Str Milhar)` | Str | Int com separador de milhar |
| `Fcc_FMTNUM(Double Valor, Int Casas, Str Decimal, Str Milhar)` | Str | Número com os separadores indicados |
| `Fcc_FMTPERCENT(Double Fracao, Int Casas)` | Str | Percentual: 0.125 com 1 casa é 12.5% |
| `Fcc_FMTMONEY(Int Centavos, Str Simbolo, Str Decimal, Str Milhar)` | Str | Valor monetário exato, em centavos |
| `Fcc_PADLEFT(Str Texto, Int Largura, Str Caractere)` | Str | Alinha à direita, preenchendo o início |
| `Fcc_PADRIGHT(Str Texto, Int Largura, Str Caractere)` | Str | Alinha à esquerda, preenchendo o fim |
| `Fcc_CENTER(Str Texto, Int Largura, Str Caractere)` | Str | Centraliza o texto |
| `Fcc_ZEROFILL(Int Valor, Int Digitos)` | Str | Int com zeros à esquerda |

## AKTIME

Datas e horários. [Contrato e limites (português)](../libraries/AKTIME.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_NOW()` | Int | Instante atual em segundos Unix |
| `Fcc_NOWMS()` | Int | Instante atual em milissegundos Unix |
| `Fcc_MONOTONIC()` | Int | Relógio monotônico em nanossegundos, para medir intervalos |
| `Fcc_DATEUTC(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | Instante de uma data UTC |
| `Fcc_DATELOCAL(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | Instante de uma data no fuso local |
| `Fcc_TIMEPART(Int Instante, Str Parte, Bool Utc)` | Int | year, month, day, hour, minute, second, weekday (0 é domingo) ou yearday |
| `Fcc_TIMEFORMAT(Int Instante, Str Formato, Bool Utc)` | Str | Texto com %Y %m %d %H %M %S %j %w %z |
| `Fcc_TIMEISO(Int Instante)` | Str | Texto ISO 8601 em UTC |
| `Fcc_TIMEVALID(Str Texto, Str Formato)` | Bool | Informa se o texto é uma data válida no formato |
| `Fcc_TIMEPARSE(Str Texto, Str Formato, Bool Utc)` | Int | Instante de um texto com %Y %m %d %H %M %S %z |
| `Fcc_TIMEDIFF(Int Fim, Int Inicio)` | Int | Diferença em segundos |
| `Fcc_DAYDIFF(Int Fim, Int Inicio)` | Int | Diferença em dias de calendário UTC |
| `Fcc_ADDDAYS(Int Instante, Int Dias)` | Int | Soma dias de 24 horas |
| `Fcc_ADDMONTHS(Int Instante, Int Meses)` | Int | Soma meses em UTC, limitando o dia ao fim do mês |
| `Fcc_ISLEAP(Int Ano)` | Bool | Informa se o ano é bissexto |
| `Fcc_DAYSINMONTH(Int Ano, Int Mes)` | Int | Quantidade de dias do mês |
| `Fcc_UTCOFFSET(Int Instante)` | Int | Diferença do fuso local para UTC, em segundos |
| `Fcc_SLEEP(Int Milissegundos)` | Void | Suspende o programa |

## AKJSON

JSON. [Contrato e limites (português)](../libraries/AKJSON.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_JSONPARSE(Str Texto)` | Json | Documento do texto, ou NULL se for inválido |
| `Fcc_JSONVALID(Str Texto)` | Bool | Informa se o texto é JSON válido |
| `Fcc_JSONERR()` | Str | Linha, coluna e motivo da última falha |
| `Fcc_JSONSTR(Json Documento)` | Str | Texto JSON compacto |
| `Fcc_JSONPRETTY(Json Documento, Int Recuo)` | Str | Texto JSON com recuo |
| `Fcc_JSONOBJECT()` | Json | Objeto vazio |
| `Fcc_JSONARRAY()` | Json | Array vazio |
| `Fcc_JSONNULL()` | Json | Valor null |
| `Fcc_JSONFROMSTR(Str Texto)` | Json | Valor de texto |
| `Fcc_JSONFROMINT(Int Valor)` | Json | Valor inteiro |
| `Fcc_JSONFROMDOUBLE(Double Valor)` | Json | Valor real finito |
| `Fcc_JSONFROMBOOL(Bool Valor)` | Json | Valor booleano |
| `Fcc_JSONTYPE(Json Valor)` | Str | null, bool, int, double, string, array ou object |
| `Fcc_JSONISNULL(Json Valor)` | Bool | Informa se é null ou ausente |
| `Fcc_JSONTEXT(Json Valor)` | Str | Conteúdo de um texto |
| `Fcc_JSONINT(Json Valor)` | Int | Conteúdo de um inteiro |
| `Fcc_JSONDOUBLE(Json Valor)` | Double | Conteúdo de um número |
| `Fcc_JSONBOOL(Json Valor)` | Bool | Conteúdo de um booleano |
| `Fcc_JSONLEN(Json Valor)` | Int | Quantidade de itens ou propriedades |
| `Fcc_JSONHAS(Json Objeto, Str Nome)` | Bool | Informa se a propriedade existe |
| `Fcc_JSONGET(Json Objeto, Str Nome)` | Json | Cópia da propriedade, ou NULL se não existir |
| `Fcc_JSONAT(Json Array, Int Indice)` | Json | Cópia do item |
| `Fcc_JSONKEY(Json Objeto, Int Indice)` | Str | Nome da propriedade na posição |
| `Fcc_JSONFIND(Json Documento, Str Caminho)` | Json | Cópia da parte indicada por um caminho /nome/0 (RFC 6901), ou NULL |
| `Fcc_JSONSET(Json Objeto, Str Nome, Json Valor)` | Void | Cria ou altera uma propriedade |
| `Fcc_JSONDELETE(Json Objeto, Str Nome)` | Bool | Remove uma propriedade |
| `Fcc_JSONPUSH(Json Array, Json Valor)` | Void | Acrescenta um item ao fim |
| `Fcc_JSONPUT(Json Array, Int Indice, Json Valor)` | Void | Troca um item |
| `Fcc_JSONREMOVE(Json Array, Int Indice)` | Void | Remove um item |
| `Fcc_JSONEQUAL(Json A, Json B)` | Bool | Compara os valores. A ordem das propriedades não importa |
| `Fcc_JSONREAD(Str Caminho)` | Json | Lê um documento, ou NULL em caso de falha |
| `Fcc_JSONWRITE(Json Documento, Str Caminho)` | Bool | Grava o documento com recuo |

## AKCSV

Tabelas CSV. [Contrato e limites (português)](../libraries/AKCSV.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_CSVPARSE(Str Texto, Str Separador, Bool Cabecalho)` | Csv | Tabela do texto, ou NULL se for inválido |
| `Fcc_CSVREAD(Str Caminho, Str Separador, Bool Cabecalho)` | Csv | Lê uma tabela, ou NULL em caso de falha |
| `Fcc_CSVERR()` | Str | Linha e motivo da última falha |
| `Fcc_CSVNEW(Int Colunas)` | Csv | Tabela vazia |
| `Fcc_CSVSTR(Csv Tabela, Str Separador)` | Str | Texto CSV, com aspas onde necessário |
| `Fcc_CSVWRITE(Csv Tabela, Str Caminho, Str Separador)` | Bool | Grava a tabela |
| `Fcc_CSVROWS(Csv Tabela)` | Int | Quantidade de linhas, sem o cabeçalho |
| `Fcc_CSVCOLS(Csv Tabela)` | Int | Quantidade de colunas |
| `Fcc_CSVADDROW(Csv Tabela)` | Void | Acrescenta uma linha vazia |
| `Fcc_CSVCELL(Csv Tabela, Int Linha, Int Coluna)` | Str | Texto da célula |
| `Fcc_CSVSETCELL(Csv Tabela, Int Linha, Int Coluna, Str Texto)` | Void | Altera a célula |
| `Fcc_CSVHEADER(Csv Tabela, Int Coluna)` | Str | Nome da coluna |
| `Fcc_CSVSETHEADER(Csv Tabela, Int Coluna, Str Nome)` | Void | Altera o nome da coluna |
| `Fcc_CSVCOLUMN(Csv Tabela, Str Nome)` | Int | Posição da coluna com o nome, ou -1 |
| `Fcc_CSVINT(Csv Tabela, Int Linha, Int Coluna)` | Int | Célula como Int |
| `Fcc_CSVDOUBLE(Csv Tabela, Int Linha, Int Coluna)` | Double | Célula como Double |
| `Fcc_CSVVECTOR(Csv Tabela, Int Coluna)` | Vector | Coluna numérica como Vector, para a AKSTAT |

## AKSYS

Sistema operacional. [Contrato e limites (português)](../libraries/AKSYS.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_OSNAME()` | Str | Nome do sistema operacional |
| `Fcc_OSVERSION()` | Str | Versão do núcleo |
| `Fcc_OSARCH()` | Str | Arquitetura da máquina |
| `Fcc_HOSTNAME()` | Str | Nome da máquina |
| `Fcc_CPUCOUNT()` | Int | Processadores ativos |
| `Fcc_PAGESIZE()` | Int | Bytes de uma página de memória |
| `Fcc_MEMTOTAL()` | Int | Bytes de memória da máquina |
| `Fcc_MEMFREE()` | Int | Bytes de memória disponíveis |
| `Fcc_MEMUSED()` | Int | Bytes de memória do programa |
| `Fcc_DISKFREE(Str Caminho)` | Int | Bytes livres no disco do caminho, ou -1 |
| `Fcc_UPTIME()` | Int | Segundos desde o início da máquina |
| `Fcc_CPUTIME()` | Double | Segundos de processador usados pelo programa |
| `Fcc_PID()` | Int | Número do processo |
| `Fcc_PARENTPID()` | Int | Número do processo pai |
| `Fcc_USERID()` | Int | Número do usuário |
| `Fcc_PROGRAMPATH()` | Str | Caminho do programa |
| `Fcc_ARGCOUNT()` | Int | Quantidade de argumentos, sem o nome do programa |
| `Fcc_ARG(Int Indice)` | Str | Argumento na posição, a partir de 0 |
| `Fcc_HASENV(Str Nome)` | Bool | Informa se a variável de ambiente existe |
| `Fcc_ENV(Str Nome)` | Str | Variável de ambiente, ou texto vazio |
| `Fcc_SETENV(Str Nome, Str Valor)` | Bool | Altera a variável só neste programa |
| `Fcc_CWD()` | Str | Pasta atual |
| `Fcc_CHDIR(Str Caminho)` | Bool | Muda a pasta atual |
| `Fcc_SYSERR()` | Str | Motivo da última falha |

## AKGEOMATH

Geometria. [Contrato e limites (português)](../libraries/AKGEOMATH.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_DEG2RAD(Double Graus)` | Double | Graus para radianos |
| `Fcc_RAD2DEG(Double Radianos)` | Double | Radianos para graus |
| `Fcc_WRAPANGLE(Double Angulo)` | Double | Mesmo ângulo entre -PI e PI |
| `Fcc_POINT2(Double X, Double Y)` | Vector | Ponto do plano |
| `Fcc_POINT3(Double X, Double Y, Double Z)` | Vector | Ponto do espaço |
| `Fcc_DISTANCE(Vector A, Vector B)` | Double | Distância entre pontos |
| `Fcc_MIDPOINT(Vector A, Vector B)` | Vector | Ponto médio |
| `Fcc_ANGLEBETWEEN(Vector U, Vector V)` | Double | Ângulo entre dois vetores, de 0 a PI |
| `Fcc_LINEDIST(Vector Ponto, Vector A, Vector B)` | Double | Distância até a reta por A e B |
| `Fcc_SEGMENTDIST(Vector Ponto, Vector A, Vector B)` | Double | Distância até o segmento de A a B |
| `Fcc_PLANE(Vector A, Vector B, Vector C)` | Vector | Plano por três pontos: normal unitária e deslocamento |
| `Fcc_PLANEDIST(Vector Ponto, Vector Plano)` | Double | Distância até o plano |
| `Fcc_LINEPLANE(Vector A, Vector B, Vector Plano)` | Vector | Encontro da reta com o plano |
| `Fcc_PARALLEL(Vector U, Vector V)` | Bool | Informa se os vetores são paralelos |
| `Fcc_LINECROSS(Vector A, Vector B, Vector C, Vector D)` | Vector | Encontro das retas AB e CD no plano |
| `Fcc_SEGMENTCROSS(Vector A, Vector B, Vector C, Vector D)` | Bool | Informa se os segmentos AB e CD se tocam |
| `Fcc_CIRCLEHITS(Vector A, Vector B, Vector Centro, Double Raio)` | Int | Quantidade de encontros da reta com a circunferência ou esfera |
| `Fcc_LINECIRCLE(Vector A, Vector B, Vector Centro, Double Raio)` | Matrix | Encontros da reta com a circunferência ou esfera, um por linha |
| `Fcc_CIRCLEAREA(Double Raio)` | Double | Área do círculo |
| `Fcc_CIRCLELENGTH(Double Raio)` | Double | Comprimento da circunferência |
| `Fcc_SECTORAREA(Double Raio, Double Angulo)` | Double | Área do setor circular |
| `Fcc_ELLIPSEAREA(Double SemieixoA, Double SemieixoB)` | Double | Área da elipse |
| `Fcc_TRAPAREA(Double BaseMaior, Double BaseMenor, Double Altura)` | Double | Área do trapézio |
| `Fcc_HERON(Double A, Double B, Double C)` | Double | Área do triângulo pelos lados |
| `Fcc_TRIANGLEAREA(Vector A, Vector B, Vector C)` | Double | Área do triângulo pelos vértices |
| `Fcc_POLYGONAREA(Matrix Vertices)` | Double | Área do polígono simples, com um vértice por linha |
| `Fcc_POLYGONLENGTH(Matrix Vertices)` | Double | Perímetro do polígono |
| `Fcc_POLYGONCENTER(Matrix Vertices)` | Vector | Centroide do polígono |
| `Fcc_INPOLYGON(Matrix Vertices, Vector Ponto)` | Bool | Informa se o ponto está no polígono ou na borda |
| `Fcc_SPHEREAREA(Double Raio)` | Double | Superfície da esfera |
| `Fcc_SPHEREVOLUME(Double Raio)` | Double | Volume da esfera |
| `Fcc_CYLINDERAREA(Double Raio, Double Altura)` | Double | Superfície total do cilindro |
| `Fcc_CYLINDERVOLUME(Double Raio, Double Altura)` | Double | Volume do cilindro |
| `Fcc_CONEAREA(Double Raio, Double Altura)` | Double | Superfície total do cone |
| `Fcc_CONEVOLUME(Double Raio, Double Altura)` | Double | Volume do cone |
| `Fcc_BOXAREA(Double A, Double B, Double C)` | Double | Superfície do paralelepípedo |
| `Fcc_BOXVOLUME(Double A, Double B, Double C)` | Double | Volume do paralelepípedo |
| `Fcc_PYRAMIDVOLUME(Double AreaBase, Double Altura)` | Double | Volume da pirâmide |
| `Fcc_TETRAVOLUME(Vector A, Vector B, Vector C, Vector D)` | Double | Volume do tetraedro |
| `Fcc_TORUSVOLUME(Double RaioMaior, Double RaioTubo)` | Double | Volume do toro |
| `Fcc_POLAR2CART(Double R, Double Teta)` | Vector | Polares para cartesianas |
| `Fcc_CART2POLAR(Double X, Double Y)` | Vector | Cartesianas para polares |
| `Fcc_SPHERE2CART(Double R, Double Polar, Double Azimute)` | Vector | Esféricas para cartesianas. O ângulo polar parte do eixo z |
| `Fcc_CART2SPHERE(Double X, Double Y, Double Z)` | Vector | Cartesianas para esféricas |
| `Fcc_CYL2CART(Double R, Double Teta, Double Z)` | Vector | Cilíndricas para cartesianas |
| `Fcc_CART2CYL(Double X, Double Y, Double Z)` | Vector | Cartesianas para cilíndricas |
| `Fcc_ROT2(Double Angulo)` | Matrix | Rotação do plano |
| `Fcc_ROTX(Double Angulo)` | Matrix | Rotação em torno de x |
| `Fcc_ROTY(Double Angulo)` | Matrix | Rotação em torno de y |
| `Fcc_ROTZ(Double Angulo)` | Matrix | Rotação em torno de z |
| `Fcc_ROTAXIS(Vector Eixo, Double Angulo)` | Matrix | Rotação em torno de um eixo |
| `Fcc_ROTEULER(Double Guinada, Double Arfagem, Double Rolagem)` | Matrix | Rotação Rz Ry Rx |
| `Fcc_SCALEMATRIX(Double X, Double Y, Double Z)` | Matrix | Escala por eixo |
| `Fcc_AFFINE(Matrix Matriz, Vector Translacao)` | Matrix | Transformação 4x4: matriz 3x3 e depois translação |
| `Fcc_TRANSFORM(Matrix Matriz, Vector Ponto)` | Vector | Aplica a transformação 2x2, 3x3 ou 4x4 |
| `Fcc_QUATAXIS(Vector Eixo, Double Angulo)` | Vector | Quaternion [w, x, y, z] da rotação |
| `Fcc_QUATMUL(Vector P, Vector Q)` | Vector | Produto de quaternions: primeiro Q, depois P |
| `Fcc_QUATROTATE(Vector Quaternion, Vector Ponto)` | Vector | Gira o ponto |

## AKUNIT

Unidades de medida. [Contrato e limites (português)](../libraries/AKUNIT.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_UNITCONVERT(Double Valor, Str De, Str Para)` | Double | Converte entre unidades da mesma grandeza |
| `Fcc_UNITCOMPATIBLE(Str A, Str B)` | Bool | Informa se as unidades medem a mesma grandeza |
| `Fcc_UNITVALID(Str Unidade)` | Bool | Informa se a unidade é reconhecida |
| `Fcc_UNITFACTOR(Str Unidade)` | Double | Valor da unidade no SI |
| `Fcc_UNITDIMENSION(Str Unidade)` | Str | Unidades de base do SI, como m*kg*s^-2 |
| `Fcc_UNITERR()` | Str | Motivo da última unidade inválida |

## AKPHYS

Física. [Contrato e limites (português)](../libraries/AKPHYS.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_PHYSCONST(Str Nome)` | Double | Constante CODATA 2022: c, G, h, hbar, k, e, NA, R, F, eps0, mu0, sigma, wien, me, mp, mn, u, a0, Rinf, alpha, g ou atm |
| `Fcc_POSITIONAT(Double X0, Double V0, Double A, Double T)` | Double | Posição no movimento uniformemente variado |
| `Fcc_VELOCITYAT(Double V0, Double A, Double T)` | Double | Velocidade no movimento uniformemente variado |
| `Fcc_TORRICELLI(Double V0, Double A, Double Deslocamento)` | Double | Velocidade depois do deslocamento |
| `Fcc_LAUNCHRANGE(Double V, Double Angulo, Double G)` | Double | Alcance do lançamento sem arrasto |
| `Fcc_LAUNCHHEIGHT(Double V, Double Angulo, Double G)` | Double | Altura máxima do lançamento |
| `Fcc_LAUNCHTIME(Double V, Double Angulo, Double G)` | Double | Tempo de voo do lançamento |
| `Fcc_LAUNCHAT(Double V, Double Angulo, Double G, Double T)` | Vector | Posição [x, y] do lançamento |
| `Fcc_FORCE(Double Massa, Double Aceleracao)` | Double | Força resultante, ou peso com a gravidade |
| `Fcc_FRICTION(Double Coeficiente, Double Normal)` | Double | Força de atrito |
| `Fcc_INCLINE(Double Angulo, Double Atrito, Double G)` | Double | Aceleração no plano inclinado |
| `Fcc_MOMENTUM(Double Massa, Double Velocidade)` | Double | Quantidade de movimento |
| `Fcc_SPRINGFORCE(Double K, Double Deformacao)` | Double | Força da mola |
| `Fcc_DRAG(Double Densidade, Double Velocidade, Double Coeficiente, Double Area)` | Double | Arrasto quadrático |
| `Fcc_TERMINALSPEED(Double Massa, Double G, Double Densidade, Double Coeficiente, Double Area)` | Double | Velocidade terminal |
| `Fcc_ELASTIC(Double M1, Double V1, Double M2, Double V2)` | Vector | Velocidades depois do choque elástico |
| `Fcc_INELASTIC(Double M1, Double V1, Double M2, Double V2)` | Double | Velocidade depois do choque totalmente inelástico |
| `Fcc_KINETIC(Double Massa, Double Velocidade)` | Double | Energia cinética |
| `Fcc_POTENTIAL(Double Massa, Double G, Double Altura)` | Double | Energia potencial gravitacional |
| `Fcc_SPRINGENERGY(Double K, Double Deformacao)` | Double | Energia elástica |
| `Fcc_MASSENERGY(Double Massa)` | Double | Energia de repouso |
| `Fcc_WORK(Double Forca, Double Deslocamento, Double Angulo)` | Double | Trabalho |
| `Fcc_POWER(Double Trabalho, Double Tempo)` | Double | Potência média |
| `Fcc_GRAVITY(Double M1, Double M2, Double Distancia)` | Double | Força gravitacional |
| `Fcc_GRAVFIELD(Double Massa, Double Distancia)` | Double | Campo gravitacional |
| `Fcc_GRAVENERGY(Double M1, Double M2, Double Distancia)` | Double | Energia potencial entre duas massas |
| `Fcc_CENTRIPETAL(Double Velocidade, Double Raio)` | Double | Aceleração centrípeta |
| `Fcc_ANGULARSPEED(Double Periodo)` | Double | Velocidade angular |
| `Fcc_SPRINGPERIOD(Double Massa, Double K)` | Double | Período do oscilador |
| `Fcc_PENDULUMPERIOD(Double Comprimento, Double G)` | Double | Período do pêndulo em pequenas oscilações |
| `Fcc_HYDROSTATIC(Double P0, Double Densidade, Double G, Double Profundidade)` | Double | Pressão no líquido |
| `Fcc_BUOYANCY(Double Densidade, Double Volume, Double G)` | Double | Empuxo |
| `Fcc_IDEALGAS(Double Mols, Double Temperatura, Double Volume)` | Double | Pressão do gás ideal |
| `Fcc_HEAT(Double Massa, Double CalorEspecifico, Double Variacao)` | Double | Calor sensível |
| `Fcc_EXPANSION(Double Comprimento, Double Coeficiente, Double Variacao)` | Double | Comprimento depois da dilatação |
| `Fcc_CARNOT(Double Quente, Double Fria)` | Double | Rendimento máximo entre temperaturas absolutas |
| `Fcc_CONDUCTION(Double Condutividade, Double Area, Double Variacao, Double Espessura)` | Double | Fluxo de calor |
| `Fcc_RADIATION(Double Emissividade, Double Area, Double Temperatura)` | Double | Potência irradiada |
| `Fcc_GASSPEED(Double Temperatura, Double MassaMolar)` | Double | Velocidade média quadrática |
| `Fcc_ADIABATIC(Double P1, Double V1, Double V2, Double Gama)` | Double | Pressão depois da transformação adiabática |
| `Fcc_ISOTHERMALWORK(Double Mols, Double Temperatura, Double V1, Double V2)` | Double | Trabalho do gás na transformação isotérmica |
| `Fcc_ENTROPY(Double Calor, Double Temperatura)` | Double | Variação de entropia |
| `Fcc_COULOMB(Double Q1, Double Q2, Double Distancia)` | Double | Força elétrica. Positiva na repulsão |
| `Fcc_ELECTRICFIELD(Double Carga, Double Distancia)` | Double | Campo elétrico |
| `Fcc_ELECTRICPOTENTIAL(Double Carga, Double Distancia)` | Double | Potencial elétrico |
| `Fcc_OHM(Double Resistencia, Double Corrente)` | Double | Tensão |
| `Fcc_JOULE(Double Resistencia, Double Corrente)` | Double | Potência dissipada |
| `Fcc_RSERIES(Vector Resistencias)` | Double | Resistência em série |
| `Fcc_RPARALLEL(Vector Resistencias)` | Double | Resistência em paralelo |
| `Fcc_CAPENERGY(Double Capacitancia, Double Tensao)` | Double | Energia do capacitor |
| `Fcc_PLATECAP(Double Permissividade, Double Area, Double Distancia)` | Double | Capacitância de placas paralelas |
| `Fcc_CAPCHARGE(Double R, Double C, Double Tensao, Double T)` | Double | Tensão do capacitor em carga |
| `Fcc_WIREFIELD(Double Corrente, Double Distancia)` | Double | Campo magnético do fio reto |
| `Fcc_SOLENOIDFIELD(Double EspirasPorMetro, Double Corrente)` | Double | Campo magnético do solenoide |
| `Fcc_FARADAY(Double Espiras, Double VariacaoFluxo, Double Tempo)` | Double | Força eletromotriz induzida |
| `Fcc_LORENTZ(Double Carga, Vector E, Vector V, Vector B)` | Vector | Força sobre a carga |
| `Fcc_PHOTON(Double Frequencia)` | Double | Energia do fóton |
| `Fcc_WAVELENGTH(Double Velocidade, Double Frequencia)` | Double | Comprimento de onda |
| `Fcc_LORENTZFACTOR(Double Velocidade)` | Double | Fator de Lorentz |

## AKASTRO

Astronomia. [Contrato e limites (português)](../libraries/AKASTRO.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_BODYGM(Str Corpo)` | Double | Parâmetro gravitacional: sol, mercurio, venus, terra, lua, marte, jupiter, saturno, urano ou netuno |
| `Fcc_BODYMASS(Str Corpo)` | Double | Massa |
| `Fcc_BODYRADIUS(Str Corpo)` | Double | Raio médio |
| `Fcc_BODYAXIS(Str Corpo)` | Double | Semieixo maior da órbita |
| `Fcc_PARALLAX(Double Segundos)` | Double | Distância em parsecs pela paralaxe em segundos de arco |
| `Fcc_MAGDIST(Double Aparente, Double Absoluta)` | Double | Distância em parsecs pelas magnitudes |
| `Fcc_ABSMAG(Double Aparente, Double Parsecs)` | Double | Magnitude absoluta |
| `Fcc_REDSHIFTSPEED(Double Z)` | Double | Velocidade radial relativística |
| `Fcc_ORBITPERIOD(Double Semieixo, Double GM)` | Double | Período orbital |
| `Fcc_ORBITSPEED(Double Raio, Double GM)` | Double | Velocidade da órbita circular |
| `Fcc_ESCAPESPEED(Double Raio, Double GM)` | Double | Velocidade de escape |
| `Fcc_VISVIVA(Double Raio, Double Semieixo, Double GM)` | Double | Velocidade em um ponto da órbita |
| `Fcc_ORBITAXIS(Double Periodo, Double GM)` | Double | Semieixo maior pelo período |
| `Fcc_PERIAPSIS(Double Semieixo, Double Excentricidade)` | Double | Menor distância |
| `Fcc_APOAPSIS(Double Semieixo, Double Excentricidade)` | Double | Maior distância |
| `Fcc_SYNODIC(Double T1, Double T2)` | Double | Período sinódico |
| `Fcc_HILL(Double Semieixo, Double Excentricidade, Double Massa, Double MassaCentral)` | Double | Raio da esfera de Hill |
| `Fcc_ROCHE(Double Raio, Double Densidade, Double DensidadeSatelite)` | Double | Limite de Roche do satélite rígido |
| `Fcc_SCHWARZSCHILD(Double Massa)` | Double | Raio de Schwarzschild |
| `Fcc_KEPLER(Double AnomaliaMedia, Double Excentricidade)` | Double | Anomalia excêntrica |
| `Fcc_TRUEANOMALY(Double AnomaliaExcentrica, Double Excentricidade)` | Double | Anomalia verdadeira |
| `Fcc_MEANANOMALY(Double Tempo, Double Periodo)` | Double | Anomalia média desde o periastro |
| `Fcc_ORBITRADIUS(Double Semieixo, Double Excentricidade, Double AnomaliaVerdadeira)` | Double | Distância ao foco |
| `Fcc_HOHMANN(Double R1, Double R2, Double GM)` | Vector | Duas variações de velocidade e o tempo da transferência |
| `Fcc_ORBITSTATE(Vector Elementos, Double GM)` | Vector | Posição e velocidade a partir de [a, e, i, nodo, argumento, anomalia] |
| `Fcc_ORBITELEMENTS(Vector Estado, Double GM)` | Vector | Elementos orbitais a partir da posição e velocidade |
| `Fcc_JULIANDATE(Double SegundosUnix)` | Double | Data juliana |
| `Fcc_SIDEREAL(Double DataJuliana, Double Longitude)` | Double | Tempo sideral médio local em radianos |
| `Fcc_EQ2ECL(Double Ascensao, Double Declinacao)` | Vector | Equatoriais para eclípticas J2000 |
| `Fcc_ECL2EQ(Double Longitude, Double Latitude)` | Vector | Eclípticas para equatoriais J2000 |
| `Fcc_EQ2GAL(Double Ascensao, Double Declinacao)` | Vector | Equatoriais para galácticas |
| `Fcc_GAL2EQ(Double Longitude, Double Latitude)` | Vector | Galácticas para equatoriais |
| `Fcc_EQ2HOR(Double Ascensao, Double Declinacao, Double Latitude, Double TempoSideral)` | Vector | Azimute, do norte para leste, e altura |
| `Fcc_HOR2EQ(Double Azimute, Double Altura, Double Latitude, Double TempoSideral)` | Vector | Ascensão reta e declinação |
| `Fcc_SKYDIST(Double A1, Double D1, Double A2, Double D2)` | Double | Separação angular |
| `Fcc_HMS2RAD(Double Horas, Double Minutos, Double Segundos)` | Double | Ascensão reta em radianos |
| `Fcc_DMS2RAD(Double Graus, Double Minutos, Double Segundos)` | Double | Ângulo em radianos. O sinal é o dos graus |

## AKOPT

Otimização. [Contrato e limites (português)](../libraries/AKOPT.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_MINIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Mínimo no intervalo pelo método de Brent |
| `Fcc_MAXIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Máximo no intervalo pelo método de Brent |
| `Fcc_GOLDEN(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Mínimo no intervalo pela seção áurea |
| `Fcc_MINIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Mínimo sem derivadas pelo método de Nelder-Mead |
| `Fcc_MAXIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Máximo sem derivadas pelo método de Nelder-Mead |
| `Fcc_GRADMIN(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Mínimo por BFGS com gradiente numérico |
| `Fcc_GRADMINWITH(FBACK Double(Vector) Funcao, FBACK Vector(Vector) Gradiente, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Mínimo por BFGS com o gradiente do programa |
| `Fcc_GRADIENT(FBACK Double(Vector) Funcao, Vector Ponto)` | Vector | Gradiente numérico |
| `Fcc_OPTCONVERGED()` | Bool | Informa se a última busca atingiu a tolerância |
| `Fcc_OPTITER()` | Int | Iterações da última busca |
| `Fcc_OPTVALUE()` | Double | Valor da função no ponto encontrado |
| `Fcc_OPTSTATUS()` | Str | Motivo do fim da última busca |

## AKODE

Equações diferenciais. [Contrato e limites (português)](../libraries/AKODE.md).

| Função | Retorno | Descrição |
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

## AKFFT

Transformada de Fourier. [Contrato e limites (português)](../libraries/AKFFT.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_FFT(Vector Sinal)` | Matrix | Espectro de um sinal real de até 4096 amostras |
| `Fcc_FFTCOMPLEX(Matrix Sinal)` | Matrix | Espectro de um sinal complexo de duas colunas |
| `Fcc_IFFT(Matrix Espectro)` | Matrix | Transformada inversa, com duas colunas |
| `Fcc_IFFTREAL(Matrix Espectro)` | Vector | Sinal real do espectro |
| `Fcc_DFT(Vector Sinal)` | Matrix | Espectro pela definição |
| `Fcc_MAGNITUDE(Matrix Espectro)` | Vector | Magnitude de cada frequência |
| `Fcc_PHASE(Matrix Espectro)` | Vector | Fase de cada frequência em radianos |
| `Fcc_POWERSPECTRUM(Matrix Espectro)` | Vector | Quadrado da magnitude dividido por N |
| `Fcc_FFTFREQ(Int Amostras, Double Taxa)` | Vector | Frequência de cada linha do espectro |
| `Fcc_FFTSHIFT(Matrix Espectro)` | Matrix | Põe a frequência zero no centro |
| `Fcc_FFTBIN(Matrix Espectro, Int Indice)` | Complex | Valor Complex da frequência |
| `Fcc_FFTSETBIN(Matrix Espectro, Int Indice, Complex Valor)` | Void | Altera o valor da frequência |

## AKSIGNAL

Sinais e filtros. [Contrato e limites (português)](../libraries/AKSIGNAL.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_SINEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Onda senoidal |
| `Fcc_SQUAREWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Onda quadrada |
| `Fcc_SAWWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Onda dente de serra |
| `Fcc_TRIANGLEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Onda triangular |
| `Fcc_CHIRP(Int Amostras, Double F0, Double F1, Double Taxa)` | Vector | Senoide com frequência crescente de F0 a F1 |
| `Fcc_SAMPLE(FBACK Double(Double) Funcao, Double T0, Double Taxa, Int Amostras)` | Vector | Amostras de uma função do programa |
| `Fcc_PEAK(Vector Sinal)` | Double | Maior valor absoluto |
| `Fcc_NORMALIZE(Vector Sinal)` | Vector | Sinal com pico 1 |
| `Fcc_REMOVEMEAN(Vector Sinal)` | Vector | Sinal com média zero |
| `Fcc_ENERGY(Vector Sinal)` | Double | Soma dos quadrados |
| `Fcc_RMS(Vector Sinal)` | Double | Raiz da média dos quadrados |
| `Fcc_CONVOLVE(Vector X, Vector Y)` | Vector | Convolução completa |
| `Fcc_CORRELATE(Vector X, Vector Y)` | Vector | Correlação cruzada completa. O atraso 0 fica na posição N de Y menos 1 |
| `Fcc_WINDOW(Str Nome, Int Amostras)` | Vector | Janela rect, hann, hamming ou blackman |
| `Fcc_FIRLOW(Int Coeficientes, Double Corte, Double Taxa)` | Vector | Filtro FIR passa-baixas |
| `Fcc_FIRHIGH(Int Coeficientes, Double Corte, Double Taxa)` | Vector | Filtro FIR passa-altas |
| `Fcc_FIRBAND(Int Coeficientes, Double Inicio, Double Fim, Double Taxa)` | Vector | Filtro FIR passa-faixa |
| `Fcc_FILTERFIR(Vector B, Vector Sinal)` | Vector | Aplica o filtro FIR |
| `Fcc_FILTERIIR(Vector B, Vector A, Vector Sinal)` | Vector | Aplica o filtro IIR |
| `Fcc_BIQUADLOW(Double Corte, Double Taxa, Double Q)` | Matrix | Coeficientes de segunda ordem passa-baixas |
| `Fcc_BIQUADHIGH(Double Corte, Double Taxa, Double Q)` | Matrix | Coeficientes de segunda ordem passa-altas |
| `Fcc_FILTERBIQUAD(Matrix Coeficientes, Vector Sinal)` | Vector | Aplica o filtro de segunda ordem |
| `Fcc_MOVINGAVG(Vector Sinal, Int Janela)` | Vector | Média móvel centrada |
| `Fcc_MEDIANFILTER(Vector Sinal, Int Janela)` | Vector | Mediana móvel centrada |
| `Fcc_RESAMPLE(Vector Sinal, Int Amostras)` | Vector | Nova quantidade de amostras por interpolação linear |
| `Fcc_DECIMATE(Vector Sinal, Int Fator)` | Vector | Mantém uma amostra a cada Fator |

## AKPIXEL

Imagens. [Contrato e limites (português)](../libraries/AKPIXEL.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_RGB(Int R, Int G, Int B)` | Int | Cor opaca 0xRRGGBBAA |
| `Fcc_RGBA(Int R, Int G, Int B, Int A)` | Int | Cor com transparência |
| `Fcc_COLORCHANNEL(Int Cor, Int Canal)` | Int | Canal da cor: 0 R, 1 G, 2 B, 3 A |
| `Fcc_IMGNEW(Int Largura, Int Altura, Int Cor)` | Image | Imagem preenchida com uma cor |
| `Fcc_IMGCOPY(Image Imagem)` | Image | Cópia independente |
| `Fcc_IMGWIDTH(Image Imagem)` | Int | Largura |
| `Fcc_IMGHEIGHT(Image Imagem)` | Int | Altura |
| `Fcc_IMGPIXEL(Image Imagem, Int X, Int Y)` | Int | Cor do pixel |
| `Fcc_IMGSET(Image Imagem, Int X, Int Y, Int Cor)` | Void | Altera o pixel |
| `Fcc_IMGGRAY(Image Imagem)` | Image | Tons de cinza (BT.601) |
| `Fcc_IMGINVERT(Image Imagem)` | Image | Negativo |
| `Fcc_IMGBRIGHT(Image Imagem, Double Soma)` | Image | Brilho |
| `Fcc_IMGCONTRAST(Image Imagem, Double Fator)` | Image | Contraste |
| `Fcc_IMGTHRESHOLD(Image Imagem, Int Limite)` | Image | Preto e branco |
| `Fcc_IMGCROP(Image Imagem, Int X, Int Y, Int Largura, Int Altura)` | Image | Recorte |
| `Fcc_IMGRESIZE(Image Imagem, Int Largura, Int Altura)` | Image | Redimensiona com interpolação ou média de área |
| `Fcc_IMGNEAREST(Image Imagem, Int Largura, Int Altura)` | Image | Redimensiona pelo pixel mais próximo |
| `Fcc_IMGROTATE(Image Imagem, Int Quartos)` | Image | Gira quartos de volta no sentido horário |
| `Fcc_IMGTURN(Image Imagem, Double Angulo, Int Fundo)` | Image | Gira qualquer ângulo em radianos, no sentido horário |
| `Fcc_IMGFLIPH(Image Imagem)` | Image | Espelha na horizontal |
| `Fcc_IMGFLIPV(Image Imagem)` | Image | Espelha na vertical |
| `Fcc_IMGFILTER(Image Imagem, Matrix Nucleo)` | Image | Aplica um núcleo de dimensões ímpares |
| `Fcc_IMGBLUR(Image Imagem, Double Desvio)` | Image | Desfoque gaussiano |
| `Fcc_IMGSHARPEN(Image Imagem)` | Image | Nitidez |
| `Fcc_IMGEDGES(Image Imagem)` | Image | Bordas (Sobel) |
| `Fcc_IMGMATRIX(Image Imagem, Int Canal)` | Matrix | Canal como Matrix |
| `Fcc_IMGFROMMATRIX(Matrix Valores)` | Image | Imagem em tons de cinza |
| `Fcc_IMGERR()` | Str | Motivo da última falha |
| `Fcc_IMGLOAD(Str Caminho)` | Image | Lê PNG, JPEG, BMP, PPM ou PGM, ou devolve NULL |
| `Fcc_IMGSAVE(Image Imagem, Str Caminho)` | Bool | Grava PNG, JPEG, BMP ou PPM, conforme a extensão |

## AKQUALY

Testes e relatórios de qualidade. [Contrato e limites (português)](../libraries/AKQUALY.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_SUITE(Str Nome)` | Qualy | Cria uma suíte independente |
| `Fcc_CHECK(Qualy Suite, Str Nome, Bool Condicao, Str Mensagem)` | Bool | Registra um caso e devolve a condição |
| `Fcc_TEST(Qualy Suite, Str Nome, FBACK Bool() Caso)` | Bool | Executa um callback Bool e registra o resultado |
| `Fcc_TESTWITH(Qualy Suite, Str Nome, FBACK Bool() Antes, FBACK Bool() Caso, FBACK Bool() Depois)` | Bool | Executa preparação, teste e encerramento |
| `Fcc_SKIP(Qualy Suite, Str Nome, Str Motivo)` | Void | Registra um caso ignorado com justificativa |
| `Fcc_TESTCOUNT(Qualy Suite)` | Int | Quantidade de casos registrados |
| `Fcc_TESTPASSED(Qualy Suite)` | Int | Quantidade de casos aprovados |
| `Fcc_TESTFAILED(Qualy Suite)` | Int | Quantidade de casos reprovados |
| `Fcc_TESTSKIPPED(Qualy Suite)` | Int | Quantidade de casos ignorados |
| `Fcc_TESTEXIT(Qualy Suite)` | Int | Zero se há aprovação e nenhuma falha; um nos demais casos |
| `Fcc_TESTDURATION(Qualy Suite)` | Int | Duração acumulada em nanossegundos |
| `Fcc_ASSERTEQUALINT(Int Obtido, Int Esperado)` | Bool | Compara inteiros exatamente |
| `Fcc_ASSERTNOTEQUALINT(Int Obtido, Int Esperado)` | Bool | Compara inteiros por desigualdade |
| `Fcc_ASSERTEQUALSTR(Str Obtido, Str Esperado)` | Bool | Compara textos exatamente |
| `Fcc_ASSERTNOTEQUALSTR(Str Obtido, Str Esperado)` | Bool | Compara textos por desigualdade |
| `Fcc_ASSERTTRUE(Bool Condicao)` | Bool | Verifica condição verdadeira |
| `Fcc_ASSERTFALSE(Bool Condicao)` | Bool | Verifica condição falsa |
| `Fcc_ASSERTNEAR(Double Obtido, Double Esperado, Double Tolerancia)` | Bool | Compara valores finitos por tolerância absoluta |
| `Fcc_ASSERTCONTAINS(Str Texto, Str Procurado)` | Bool | Verifica ocorrência de texto |
| `Fcc_REPORTJSON(Qualy Suite, Str Arquivo)` | Bool | Grava relatório JSON de forma atômica |
| `Fcc_REPORTJUNIT(Qualy Suite, Str Arquivo)` | Bool | Grava relatório JUnit XML de forma atômica |
| `Fcc_QUALYERR()` | Str | Motivo da última falha de gravação |

## AKREGEX

Expressões regulares. [Contrato e limites (português)](../libraries/AKREGEX.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_REGEXVALID(Str Expressao)` | Bool | Informa se a expressão é válida |
| `Fcc_REGEXERR()` | Str | Posição e motivo da última expressão inválida |
| `Fcc_REGEXTEST(Str Expressao, Str Texto)` | Bool | Informa se a expressão ocorre no texto |
| `Fcc_REGEXMATCH(Str Expressao, Str Texto)` | Bool | Informa se a expressão descreve o texto inteiro |
| `Fcc_REGEXFIND(Str Expressao, Str Texto, Int Inicio)` | Int | Posição da primeira ocorrência, ou -1 |
| `Fcc_REGEXGROUPS(Str Expressao, Str Texto)` | StrList | Ocorrência inteira e seus grupos, ou NULL |
| `Fcc_REGEXALL(Str Expressao, Str Texto)` | StrList | Todas as ocorrências |
| `Fcc_REGEXREPLACE(Str Expressao, Str Texto, Str Novo)` | Str | Substitui as ocorrências. $1 é o primeiro grupo e $$ um cifrão |

## AKCRYPTO

Criptografia. [Contrato e limites (português)](../libraries/AKCRYPTO.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_SHA256(Str Texto)` | Str | SHA-256 do texto, em hexadecimal |
| `Fcc_SHA512(Str Texto)` | Str | SHA-512 do texto, em hexadecimal |
| `Fcc_SHA256HEX(Str Hex)` | Str | SHA-256 de bytes em hexadecimal |
| `Fcc_SHA256FILE(Str Caminho)` | Str | SHA-256 de um arquivo, ou texto vazio em caso de falha |
| `Fcc_HMACSHA256(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-256 |
| `Fcc_HMACSHA512(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-512 |
| `Fcc_RANDOMHEX(Int Bytes)` | Str | Bytes aleatórios seguros, em hexadecimal |
| `Fcc_PBKDF2(Str Senha, Str SalHex, Int Iteracoes, Int Bytes)` | Str | Chave derivada com PBKDF2-HMAC-SHA-256 |
| `Fcc_SCRYPT(Str Senha, Str SalHex, Int N, Int R, Int P, Int Bytes)` | Str | Chave derivada com scrypt |
| `Fcc_HKDF(Str ChaveHex, Str SalHex, Str Contexto, Int Bytes)` | Str | Chave derivada com HKDF-SHA-256 |
| `Fcc_AESENCRYPT(Str ChaveHex, Str Texto, Str Contexto)` | Str | AES-GCM com nonce aleatório: nonce, dados e autenticação em hexadecimal |
| `Fcc_AESVERIFY(Str ChaveHex, Str Cifrado, Str Contexto)` | Bool | Informa se chave, dados e contexto conferem |
| `Fcc_AESDECRYPT(Str ChaveHex, Str Cifrado, Str Contexto)` | Str | Texto original. Para o programa se a autenticação falhar |
| `Fcc_HASHEQUAL(Str A, Str B)` | Bool | Compara resumos em tempo constante |
| `Fcc_CRYPTOERR()` | Str | Motivo da última falha |

## AKDB

Bancos de dados. [Contrato e limites (português)](../libraries/AKDB.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_DBOPEN(Str Banco, Str Conexao, Int Milissegundos)` | Database | Abre sqlite, postgresql, mysql, mariadb, mongodb ou redis. NULL em caso de falha |
| `Fcc_DBCLOSE(Database Banco)` | Void | Fecha a conexão e desfaz a transação aberta |
| `Fcc_DBAVAILABLE(Str Banco)` | Bool | Informa se o cliente do banco está instalado |
| `Fcc_DBERR()` | Str | Motivo da última falha |
| `Fcc_DBEXEC(Database Banco, Str Sql, Json Parametros)` | Int | Executa um comando SQL e devolve as linhas alteradas, ou -1 |
| `Fcc_DBQUERY(Database Banco, Str Sql, Json Parametros)` | DbResult | Executa uma consulta SQL, ou devolve NULL |
| `Fcc_DBCOMMAND(Database Banco, Json Comando)` | Json | Comando MongoDB em objeto ou Redis em array, ou NULL em caso de falha |
| `Fcc_DBBEGIN(Database Banco)` | Bool | Inicia uma transação |
| `Fcc_DBCOMMIT(Database Banco)` | Bool | Confirma a transação |
| `Fcc_DBROLLBACK(Database Banco)` | Bool | Desfaz a transação |
| `Fcc_DBROWS(DbResult Resultado)` | Int | Quantidade de linhas |
| `Fcc_DBCOLS(DbResult Resultado)` | Int | Quantidade de colunas |
| `Fcc_DBCOLNAME(DbResult Resultado, Int Coluna)` | Str | Nome da coluna |
| `Fcc_DBCOLUMN(DbResult Resultado, Str Nome)` | Int | Posição da coluna com o nome, ou -1 |
| `Fcc_DBISNULL(DbResult Resultado, Int Linha, Int Coluna)` | Bool | Informa se a célula é NULL |
| `Fcc_DBTEXT(DbResult Resultado, Int Linha, Int Coluna)` | Str | Célula como texto |
| `Fcc_DBINT(DbResult Resultado, Int Linha, Int Coluna)` | Int | Célula inteira |
| `Fcc_DBDOUBLE(DbResult Resultado, Int Linha, Int Coluna)` | Double | Célula numérica |
| `Fcc_DBJSON(DbResult Resultado)` | Json | Array com um objeto por linha |

## AKNET

Rede e HTTP. [Contrato e limites (português)](../libraries/AKNET.md).

| Função | Retorno | Descrição |
|---|---|---|
| `Fcc_NETERR()` | Str | Motivo da última falha |
| `Fcc_TCPCONNECT(Str Servidor, Int Porta, Int Milissegundos)` | Socket | Conecta por IPv4 ou IPv6, ou devolve NULL |
| `Fcc_TCPLISTEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | Abre um servidor. A porta 0 escolhe uma livre |
| `Fcc_TCPACCEPT(Socket Servidor)` | Socket | Espera um cliente, ou devolve NULL |
| `Fcc_NETSEND(Socket Conexao, Str Texto)` | Bool | Envia o texto inteiro |
| `Fcc_NETRECV(Socket Conexao, Int Limite)` | Str | Recebe o que chegou. Texto vazio no fim ou em caso de falha |
| `Fcc_NETRECVLINE(Socket Conexao, Int Limite)` | Str | Recebe uma linha sem o fim de linha |
| `Fcc_NETSENDBYTES(Socket Conexao, Int[] Bytes, Int Quantidade)` | Bool | Envia os primeiros bytes do array Int |
| `Fcc_NETRECVBYTES(Socket Conexao, Int[] Bytes)` | Int | Recebe bytes no array Int. Devolve a quantidade, 0 no fim ou -1 |
| `Fcc_NETEOF(Socket Conexao)` | Bool | Informa se o outro lado encerrou |
| `Fcc_NETTIMEOUT(Socket Socket, Int Milissegundos)` | Void | Altera o tempo limite |
| `Fcc_NETPORT(Socket Socket)` | Int | Porta local |
| `Fcc_NETPEER(Socket Socket)` | Str | Endereço e porta do outro lado |
| `Fcc_NETCLOSE(Socket Socket)` | Void | Fecha o socket |
| `Fcc_UDPOPEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | Abre um socket UDP. A porta 0 escolhe uma livre |
| `Fcc_UDPSEND(Socket Socket, Str Servidor, Int Porta, Str Texto)` | Bool | Envia um datagrama |
| `Fcc_UDPRECV(Socket Socket)` | Str | Recebe um datagrama. Fcc_NETERR fica vazio se não houve falha e Fcc_NETPEER tem o remetente |
| `Fcc_DNSLOOKUP(Str Nome)` | StrList | Endereços do nome, ou NULL |
| `Fcc_ISIPV4(Str Texto)` | Bool | Informa se é um endereço IPv4 |
| `Fcc_ISIPV6(Str Texto)` | Bool | Informa se é um endereço IPv6 |
| `Fcc_HTTPREQUEST(Str Metodo, Str Url, Json Cabecalhos, Str Corpo, Int Milissegundos)` | HttpResponse | Requisição HTTP ou HTTPS, ou NULL em caso de falha |
| `Fcc_HTTPGET(Str Url, Int Milissegundos)` | HttpResponse | GET sem cabeçalhos próprios |
| `Fcc_HTTPSTATUS(HttpResponse Resposta)` | Int | Código da resposta |
| `Fcc_HTTPSIZE(HttpResponse Resposta)` | Int | Bytes do corpo |
| `Fcc_HTTPBODY(HttpResponse Resposta)` | Str | Corpo como texto |
| `Fcc_HTTPJSON(HttpResponse Resposta)` | Json | Corpo como Json, ou NULL se for inválido |
| `Fcc_HTTPHEADER(HttpResponse Resposta, Str Nome)` | Str | Cabeçalho da resposta, ou texto vazio |
| `Fcc_HTTPSAVE(HttpResponse Resposta, Str Caminho)` | Bool | Grava o corpo, também binário |
| `Fcc_HTTPLIMIT(Int Bytes)` | Void | Tamanho máximo das próximas respostas. O inicial é 16 MiB |
| `Fcc_HTTPREDIRECTS(Int Quantidade)` | Void | Redirecionamentos seguidos nas próximas requisições. O inicial é 0 |
| `Fcc_HTTPCA(Str Caminho)` | Void | Arquivo PEM com as autoridades aceitas, ou vazio para as do sistema |
| `Fcc_URLENCODE(Str Texto)` | Str | Texto codificado para uma URL |
