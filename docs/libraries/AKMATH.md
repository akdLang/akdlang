# AKMATH

[🇺🇸 English](../en/libraries/AKMATH.md) · [🇧🇷 Português (Brasil)](AKMATH.md) · [🇪🇸 Español](../es-ES/libraries/AKMATH.md) · [🇫🇷 Français](../fr-FR/libraries/AKMATH.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKMATH.md) · [🇯🇵 日本語](../ja-JP/libraries/AKMATH.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKMATH.md)

Funções matemáticas elementares sobre Int e Double. Os ângulos são em radianos, e `PI` é uma constante da linguagem.

[Exemplo executável](../../examples/calculo.akdl) · [Todas as bibliotecas](README.md)

## Arredondar e truncar

| Preciso de | Use |
|---|---|
| Número com N casas, para continuar a conta | `Fcc_ROUND(Valor, N)` |
| Texto com N casas, para mostrar | `Fcc_FMTFIXED(Valor, N)`, da AKFORMAT |
| Inteiro mais próximo | `Fcc_ROUNDINT(Valor)`, da AKCONVERT |
| Cortar a parte decimal | `Int(Valor)` |
| Cortar a parte decimal sem sair de Double, inclusive fora do intervalo de Int | `Fcc_TRUNC(Valor)` |
| Só a parte decimal | `Fcc_FRAC(Valor)` |
| Dinheiro exato | Centavos em Int e `Fcc_FMTMONEY`, ou BigRat |

`Fcc_ROUND` decide pelo valor binário exato, como `Fcc_FMTFIXED`. Por isso 2.675 vira 2.67: o Double mais próximo de 2.675 fica um pouco abaixo dele.

As funções acrescentadas depois das 14 primeiras, de `ROUND` em diante, não reservam o nome. Um programa que já tem uma `Fcc_ROUND` continua usando a dele.

## Domínios e valores especiais

Uma função que devolve Double não encerra o programa por causa do valor: fora do domínio o resultado é NaN, e um resultado grande demais é infinito. `Fcc_SIGN` devolve Int, que não representa NaN, e por isso encerra com erro quando recebe um. Dentro de um método do AKSOLVER ou do AKFLUX, valem também as regras de underflow e de valores finitos do método.

| Função | NaN quando | Nos limites |
|---|---|---|
| `Fcc_CBRT` | Nunca, exceto se receber NaN | Aceita negativos: -8 dá -2 |
| `Fcc_NROOT` | Ordem menor que 1, ou valor negativo com ordem par | Ordem ímpar aceita negativos: a raiz quinta de -32 é -2 |
| `Fcc_LOG2` | Valor negativo | Zero dá -infinito, como em `Fcc_LN` |
| `Fcc_LOGBASE` | Valor negativo, ou base menor ou igual a 0, igual a 1 ou infinita | Zero dá -infinito com base maior que 1 e +infinito com base menor |
| `Fcc_LOG1P` | Valor menor que -1 | -1 dá -infinito |
| `Fcc_FRAC` | Valor infinito | Mantém o sinal: -2.75 dá -0.75 |
| `Fcc_HYPOT` | Um lado é NaN e o outro não é infinito | Um lado infinito dá infinito |
| `Fcc_SINH`, `Fcc_COSH`, `Fcc_EXPM1` | Nunca, exceto se receber NaN | Infinito quando o resultado não cabe em Double |
| `Fcc_ACOSH` | Valor menor que 1 | 1 dá 0 |
| `Fcc_ATANH` | Valor fora de -1 a 1 | -1 e 1 dão -infinito e +infinito |
| `Fcc_HARMONIC` | N negativo | 0 dá 0 |

**Precisão:** perto de zero, prefira `Fcc_LOG1P(X)` a `Fcc_LN(1+X)`, `Fcc_EXPM1(X)` a `Fcc_EXP(X)-1` e as funções hiperbólicas às fórmulas com `Fcc_EXP`. As fórmulas perdem dígitos no cancelamento. Os testes conferem as funções com margem relativa de 1e-15 contra valores calculados com 60 dígitos.

## Números inteiros

As funções de teoria dos números trabalham com Int e são exatas. Um Int não tem um valor que signifique "fora do domínio", e por isso um argumento inválido ou um resultado que não cabe encerra o programa com erro. As que devolvem Bool respondem FALSE.

`Fcc_PRIMES`, `Fcc_DIVISORS` e `Fcc_PRIMEFACTORS` preenchem um array Int do programa e devolvem a quantidade. As demais posições não mudam. Se os resultados não cabem, o programa encerra com erro, que informa quantos são. Nunca há uma lista parcial.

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

| Função | Tamanho que sempre basta |
|---|---|
| `Fcc_PRIMEFACTORS` | 62 |
| `Fcc_DIVISORS` | 103680, para qualquer Int; 1344, para números até 1 bilhão |
| `Fcc_PRIMES` | A quantidade de números do intervalo. De 1 a 1.000.000, há 78.498 primos |

| Função | Limites |
|---|---|
| `Fcc_ISPRIME` | Miller-Rabin com bases que provam o resultado em todo o Int. Não é probabilístico |
| `Fcc_PRIMES` | Até 10.000.000 de números por chamada, com Inicio menor ou igual a Fim. Divida um intervalo maior em partes |
| `Fcc_PRIMEFACTORS`, `Fcc_DIVISORS`, `Fcc_TOTIENT` | Número maior que zero |
| `Fcc_GCD`, `Fcc_LCM` | O resultado nunca é negativo. `Fcc_GCD(0, 0)` é 0 |
| `Fcc_MODPOW` | Expoente a partir de 0 e módulo maior que 0. Aceita base negativa |
| `Fcc_MODINV` | Módulo maior que 1 e números primos entre si |

**Segurança:** `Fcc_MODPOW` e `Fcc_MODINV` não servem para criptografia. O tempo de execução depende dos valores e pode revelar uma chave, e 63 bits são poucos. Use a [AKCRYPTO](AKCRYPTO.md).

## Sequências

As sequências começam no índice 0. As que devolvem Int são exatas. Um índice negativo ou um termo que não cabe em Int encerra o programa com erro.

| Função | Primeiros termos | Maior índice |
|---|---|---:|
| `Fcc_FIBONACCI` | 0, 1, 1, 2, 3, 5 | 92 |
| `Fcc_LUCAS` | 2, 1, 3, 4, 7, 11 | 90 |
| `Fcc_TRIBONACCI` | 0, 0, 1, 1, 2, 4 | 74 |
| `Fcc_PELL` | 0, 1, 2, 5, 12, 29 | 50 |
| `Fcc_CATALAN` | 1, 1, 2, 5, 14, 42 | 35 |
| `Fcc_BELL` | 1, 1, 2, 5, 15, 52 | 25 |
| `Fcc_TRIANGULAR` | 0, 1, 3, 6, 10, 15 | 4294967295 |

`Fcc_FIBONACCI_RANGE` escolhe os termos pelo **valor** e `Fcc_FIBONACCI_TERMS`, pelo **índice**. As duas incluem os extremos, preenchem um array Int do programa e devolvem a quantidade, como `Fcc_PRIMES`. Um array de 93 posições sempre basta. Se for menor que o necessário, o programa encerra com erro, que informa quantos termos são. O primeiro limite precisa ser menor ou igual ao segundo: um intervalo invertido também encerra com erro.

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

O termo 1 aparece duas vezes, nos índices 1 e 2, e `Fcc_FIBONACCI_RANGE` mantém os dois. O intervalo de valores pode começar em um negativo e pode não conter termo algum: nesse caso, a quantidade é 0. `Fcc_ISFIBONACCI` responde FALSE para negativos.

`Fcc_HARMONIC` devolve Double e aceita qualquer N a partir de 0, em tempo constante. Até 64, soma os termos. Acima, usa a série de Euler-Maclaurin.

## Funções especiais

Seguem a regra das funções que devolvem Double: NaN fora do domínio e infinito quando a função tende a infinito ou o resultado não cabe. NaN como argumento dá NaN.

| Função | NaN quando | Nos limites |
|---|---|---|
| `Fcc_GAMMA` | Zero, inteiro negativo ou -infinito | A partir de 171,63 dá infinito. Use `Fcc_LGAMMA` |
| `Fcc_LGAMMA` | Nunca, exceto se receber NaN | Zero, inteiro negativo e infinito dão infinito. O sinal de Gamma se perde |
| `Fcc_BETA` | Um argumento negativo, ou zero com infinito | Zero dá infinito e infinito dá 0 |
| `Fcc_ERF`, `Fcc_ERFC` | Nunca, exceto se receber NaN | `Fcc_ERFC` dá 0 a partir de 27,3 |
| `Fcc_BESSELJ` | Ordem negativa ou maior que 1000000 | Aceita X negativo. Infinito dá 0 |
| `Fcc_BESSELY` | A mesma ordem, ou X negativo | Zero dá -infinito. Infinito dá 0 |
| `Fcc_ZETA` | X menor que 1 | 1 dá infinito e infinito dá 1 |
| `Fcc_LAMBERTW` | X menor que -1/e | -1/e dá -1 |

O Double mais próximo de -1/e fica um pouco abaixo do valor exato. `Fcc_LAMBERTW` aceita esse Double como -1/e, para que `Fcc_LAMBERTW(-1.0/Fcc_EXP(1.0))` dê -1.

**Precisão:** para X grande, prefira `Fcc_ERFC(X)` a `1-Fcc_ERF(X)`, e `Fcc_BETA(X, Y)` à fórmula com `Fcc_GAMMA`, que não cabe em Double, ou com `Fcc_LGAMMA`, que perde dígitos. O cálculo usa precisão estendida e o erro fica em torno de uma unidade no último dígito. A exceção é `Fcc_BESSELJ` e `Fcc_BESSELY` muito perto de um zero: ali o erro relativo cresce, mas o absoluto continua abaixo de 1e-16 para resultados de até 1.

**Tempo:** em `Fcc_BESSELJ` e `Fcc_BESSELY`, cresce com a ordem. Na ordem 1000000, uma chamada leva alguns milissegundos.

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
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
| `Fcc_GAMMA(Double X)` | Double | Função Gamma. Para inteiros positivos, é o fatorial de X-1 |
| `Fcc_LGAMMA(Double X)` | Double | Logaritmo natural do módulo da função Gamma |
| `Fcc_BETA(Double X, Double Y)` | Double | Função Beta de números positivos |
| `Fcc_ERF(Double X)` | Double | Função erro |
| `Fcc_ERFC(Double X)` | Double | Função erro complementar, 1 - erf(X), precisa também para X grande |
| `Fcc_BESSELJ(Int Ordem, Double X)` | Double | Função de Bessel de primeira espécie, de ordem 0 a 1000000 |
| `Fcc_BESSELY(Int Ordem, Double X)` | Double | Função de Bessel de segunda espécie, de ordem 0 a 1000000, para X positivo |
| `Fcc_ZETA(Double X)` | Double | Função zeta de Riemann, para X a partir de 1 |
| `Fcc_LAMBERTW(Double X)` | Double | Ramo principal da função W de Lambert: W com W*exp(W) = X, para X a partir de -1/e |
<!-- fim -->

## Exemplos resolvidos

Os exemplos a seguir abrangem todas as funções da AKMATH, inclusive os aliases. Cada programa é independente. O domínio apresentado é o domínio matemático usual ou o subconjunto usado no exemplo; o contrato acima especifica os limites de implementação e o tratamento de valores especiais. Os argumentos trigonométricos e os resultados das funções trigonométricas inversas são expressos em radianos. Os demais exemplos são adimensionais; em HYPOT, o resultado tem a mesma unidade das duas entradas. Resultados Double são exibidos com seis casas decimais; isso é formatação, não garantia de precisão numérica. As saídas esperadas foram obtidas de forma independente a partir da matemática apresentada e são verificadas pelos testes de documentação.

### Fcc_SQRT

- **Cálculo:** √16 = 4.
- **Domínio:** x ≥ 0.

Saída esperada:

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
- **Domínio:** x ∈ ℝ.

Saída esperada:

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
- **Domínio:** x ∈ ℝ.

Saída esperada:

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
- **Domínio:** x ∉ {π/2 + kπ}.

Saída esperada:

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
- **Domínio:** x > 0.

Saída esperada:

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
- **Domínio:** x > 0.

Saída esperada:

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
- **Domínio:** x > 0.

Saída esperada:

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
- **Domínio:** x ∈ ℝ.

Saída esperada:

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
- **Domínio:** x ∈ ℝ.

Saída esperada:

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
- **Domínio:** x > 0; y ∈ ℝ.

Saída esperada:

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
- **Domínio:** x ∈ ℝ.

Saída esperada:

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
- **Domínio:** x ∈ ℝ.

Saída esperada:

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
- **Domínio:** x ∈ Double.

Saída esperada:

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
- **Domínio:** x ∈ Double.

Saída esperada:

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
- **Domínio:** x ∈ ℝ.

Saída esperada:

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
- **Domínio:** −1 ≤ x ≤ 1.

Saída esperada:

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
- **Domínio:** −1 ≤ x ≤ 1.

Saída esperada:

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
- **Domínio:** x ∈ ℝ.

Saída esperada:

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
- **Domínio:** (x,y) ≠ (0,0).

Saída esperada:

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
- **Domínio:** x ∈ ℝ.

Saída esperada:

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
- **Domínio:** n ≥ 1; x ≥ 0 ∨ n ≡ 1 (mod 2).

Saída esperada:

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
- **Domínio:** x > 0.

Saída esperada:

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
- **Domínio:** x > 0; b > 0; b ≠ 1.

Saída esperada:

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
- **Domínio:** x > −1.

Saída esperada:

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
- **Domínio:** x ∈ ℝ.

Saída esperada:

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
- **Domínio:** x ∈ ℝ.

Saída esperada:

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
- **Domínio:** x ∈ ℝ.

Saída esperada:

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
- **Domínio:** x ∈ ℝ.

Saída esperada:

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
- **Domínio:** a,b ∈ ℝ.

Saída esperada:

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
- **Domínio:** x ∈ Double.

Saída esperada:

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
- **Domínio:** x ∈ ℝ.

Saída esperada:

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
- **Domínio:** x ∈ ℝ.

Saída esperada:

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
- **Domínio:** x ∈ ℝ.

Saída esperada:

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
- **Domínio:** x ∈ ℝ.

Saída esperada:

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
- **Domínio:** x ≥ 1.

Saída esperada:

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
- **Domínio:** −1 &lt; x &lt; 1.

Saída esperada:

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
- **Domínio:** n ∈ Int.

Saída esperada:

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
- **Domínio:** a ≤ b; b−a+1 ≤ 10⁷.

Saída esperada:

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
- **Domínio:** n ∈ Int.

Saída esperada:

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
- **Domínio:** a,b ∈ Int.

Saída esperada:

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
- **Domínio:** a,b ∈ Int.

Saída esperada:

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
- **Domínio:** n > 0.

Saída esperada:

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
- **Domínio:** n > 0.

Saída esperada:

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
- **Domínio:** n > 0.

Saída esperada:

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
- **Domínio:** n ∈ Int.

Saída esperada:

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
- **Domínio:** n ∈ Int.

Saída esperada:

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
- **Domínio:** n ∈ Int.

Saída esperada:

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
- **Domínio:** n ∈ Int.

Saída esperada:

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
- **Domínio:** e ≥ 0; m > 0.

Saída esperada:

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
- **Domínio:** m > 1; gcd(n,m) = 1.

Saída esperada:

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
- **Domínio:** n ≥ 0.

Saída esperada:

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
- **Domínio:** 0 ≤ n ≤ 92.

Saída esperada:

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
- **Domínio:** a ≤ b.

Saída esperada:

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
- **Domínio:** 0 ≤ a ≤ b ≤ 92.

Saída esperada:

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
- **Domínio:** n ∈ Int.

Saída esperada:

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
- **Domínio:** 0 ≤ n ≤ 90.

Saída esperada:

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
- **Domínio:** 0 ≤ n ≤ 74.

Saída esperada:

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
- **Domínio:** 0 ≤ n ≤ 35.

Saída esperada:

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
- **Domínio:** 0 ≤ n ≤ 25.

Saída esperada:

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
- **Domínio:** 0 ≤ n ≤ 50.

Saída esperada:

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
- **Domínio:** 0 ≤ n ≤ 4294967295.

Saída esperada:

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
- **Domínio:** n ≥ 0.

Saída esperada:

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
- **Domínio:** x ∉ {0,−1,−2,…}.

Saída esperada:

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
- **Domínio:** x ∉ {0,−1,−2,…}.

Saída esperada:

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
- **Domínio:** x,y > 0.

Saída esperada:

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
- **Domínio:** x ∈ ℝ.

Saída esperada:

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
- **Domínio:** x ∈ ℝ.

Saída esperada:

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
- **Domínio:** 0 ≤ n ≤ 10⁶; x ∈ ℝ.

Saída esperada:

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
- **Domínio:** 0 ≤ n ≤ 10⁶; x > 0.

Saída esperada:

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
- **Domínio:** x > 1.

Saída esperada:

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
- **Domínio:** x ≥ −1/e.

Saída esperada:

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
