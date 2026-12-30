# AKMAG

[🇺🇸 English](../en/libraries/AKMAG.md) · [🇧🇷 Português (Brasil)](AKMAG.md) · [🇪🇸 Español](../es-ES/libraries/AKMAG.md) · [🇫🇷 Français](../fr-FR/libraries/AKMAG.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKMAG.md) · [🇯🇵 日本語](../ja-JP/libraries/AKMAG.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKMAG.md)

Inteiros e frações exatos, com até 16384 bits, pela GMP. Consulte também o [README](../pt-BR/libraries.md#akmag).

[Exemplo executável](../../examples/precisao.akdl) · [Todas as bibliotecas](README.md)

## Limite de tamanho

Um BigInt tem até 16384 bits, no máximo 4933 algarismos. Um resultado maior encerra o programa com `limite de precisao AKMAG excedido`. As funções de teoria dos números e de combinatória conferem o tamanho antes de calcular ou, quando o resultado é um produto de muitos fatores, a cada fator. Assim, um argumento enorme não gasta memória: `Fcc_BIGPERMUTATION(9223372036854775807, 9223372036854775807)` para em cerca de um milissegundo.

As dez funções de `BIGFIBONACCI` em diante não reservam o nome. Um programa que já tem uma `Fcc_BIGSQRT` continua usando a dele.

## Teoria dos números e combinatória

Um argumento fora do domínio encerra o programa com erro.

| Função | Domínio | Nos limites |
|---|---|---|
| `Fcc_BIGFIBONACCI` | N de 0 a 23601 | O termo 23602 não cabe |
| `Fcc_BIGCATALAN` | N de 0 a 8202 | O número 8203 não cabe |
| `Fcc_BIGCOMBINATION`, `Fcc_BIGPERMUTATION` | 0 <= K <= N | Com K = 0, dá 1. O maior resultado depende de N e de K |
| `Fcc_BIGLCM` | Todos | Sinal ignorado. Com zero, dá 0 |
| `Fcc_BIGSQRT` | N a partir de 0 | Arredonda para baixo: a raiz de 10 é 3 |
| `Fcc_BIGMODPOW` | Expoente a partir de 0 e módulo maior que zero | Base negativa aceita. Módulo 1 dá 0. Base 0 com expoente 0 dá 1 se o módulo for maior que 1 |
| `Fcc_BIGMODINV` | Módulo maior que 1, sem fator comum com N | N negativo aceito |
| `Fcc_BIGISPRIME` | Todos | Negativos, 0 e 1 dão 0 |
| `Fcc_BIGNEXTPRIME` | Todos | Para N menor que 2, dá 2 |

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

`Fcc_BIGISPRIME` devolve um Int com o grau de certeza:

| Resultado | Significado |
|---|---|
| 0 | Composto, ou menor que 2. É sempre certo |
| 1 | Provavelmente primo. Não é uma prova |
| 2 | Primo, com prova. Vale para todo N menor que 2^64 |

A partir de 2^64, o teste é o Baillie-PSW, seguido de uma rodada de Miller-Rabin com base pseudoaleatória, que se repete para o mesmo N. Não se conhece um composto que passe no Baillie-PSW, mas também não há prova de que não exista. Por isso a resposta é 1. Para saber apenas se é primo, compare com `> 0`, e não com `== 1`.

`Fcc_BIGNEXTPRIME` usa o mesmo tipo de teste: o resultado menor que 2^64 é primo com certeza, e acima disso é um provável primo. Todo inteiro pulado maior que 1 é composto.

O tempo cresce depressa com o tamanho. `Fcc_BIGNEXTPRIME` testa vários candidatos: uma medição histórica registrou frações de segundo com 2048 bits, e uma busca a partir de um número de 16384 bits levou quase 15 minutos; os tempos dependem da entrada e do ambiente. Ali a busca também pode terminar no erro de limite, se não houver outro primo que caiba.

## Criptografia

**Não use `Fcc_BIGMODPOW` com chaves secretas.** O tempo da conta depende do expoente e dos outros números, e quem mede esse tempo pode descobrir a chave. A mesma cautela vale para `Fcc_BIGMODINV` e para as demais funções da AKMAG, que também não têm tempo constante. Além disso, os valores continuam na memória até a coleta e não são apagados.

As funções servem para estudo, para dados públicos e para cálculos em que o tempo não revela nada. Para proteger dados, use a [AKCRYPTO](AKCRYPTO.md).

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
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
| `Fcc_BIGCOMBINATION(Int N, Int K)` | BigInt | Combinações exatas de N elementos, K a K, com 0<=K<=N |
| `Fcc_BIGPERMUTATION(Int N, Int K)` | BigInt | Arranjos exatos de N elementos, K a K, com 0<=K<=N |
| `Fcc_BIGCATALAN(Int N)` | BigInt | Número de Catalan de ordem N, exato, com N de 0 a 8202 |
<!-- fim -->

## Exemplos resolvidos

Estes exemplos abrangem as 30 funções da AKMAG. Cada programa é independente e usa aritmética inteira ou racional exata, sem unidades. A magnitude de BigInt e o numerador reduzido e o denominador positivo de BigRat estão limitados a 16.384 bits cada. Valores não inicializados, entradas inválidas, divisão por zero e resultados acima do tamanho suportado provocam erro de execução. Fcc_BIGDECIMAL devolve texto arredondado à quantidade de casas decimais solicitada, e não uma fração exata quando há arredondamento. Os testes de primalidade têm os graus de certeza descritos acima. A aritmética modular aqui usa apenas valores públicos, não chaves secretas. As saídas esperadas decorrem dos cálculos apresentados.

### Fcc_BIGINT

$$
2^{63}=9223372036854775808
$$

- **Cálculo:** 2⁶³ = 9223372036854775808.
- **Domínio e limites:** Texto de inteiro decimal com sinal opcional, sem espaços ou notação exponencial.

Saída esperada:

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
- **Domínio e limites:** a,b ∈ ℤ.

Saída esperada:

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
- **Domínio e limites:** a,b ∈ ℤ.

Saída esperada:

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
- **Domínio e limites:** a,b ∈ ℤ.

Saída esperada:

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
- **Domínio e limites:** a,b ∈ ℤ; b ≠ 0. Quociente truncado em direção a zero.

Saída esperada:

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
- **Domínio e limites:** a,b ∈ ℤ; b ≠ 0. Resto da divisão truncada, com o sinal do dividendo quando não nulo.

Saída esperada:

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
- **Domínio e limites:** a ∈ ℤ; e ∈ ℤ; 0 ≤ e ≤ 16384.

Saída esperada:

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
- **Domínio e limites:** a,b ∈ ℤ.

Saída esperada:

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
- **Domínio e limites:** a,b ∈ ℤ. Resultado −1, 0 ou 1 conforme a ordem dos valores.

Saída esperada:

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
- **Domínio e limites:** 0 ≤ n ≤ 1754 cabe; 1755! excede o limite de bits. A validação da entrada rejeita n fora de 0…2000.

Saída esperada:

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
- **Domínio e limites:** Texto de inteiro decimal, decimal finito ou fração, com sinal opcional e ponto decimal '.'; denominador não nulo.

Saída esperada:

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
- **Domínio e limites:** a,b ∈ ℤ; b ≠ 0.

Saída esperada:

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
- **Domínio e limites:** a,b ∈ ℚ.

Saída esperada:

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
- **Domínio e limites:** a,b ∈ ℚ.

Saída esperada:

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
- **Domínio e limites:** a,b ∈ ℚ.

Saída esperada:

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
- **Domínio e limites:** a,b ∈ ℚ; b ≠ 0.

Saída esperada:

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
- **Domínio e limites:** a,b ∈ ℚ. Resultado −1, 0 ou 1 conforme a ordem dos valores.

Saída esperada:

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
- **Domínio e limites:** x ∈ ℚ; d ∈ ℤ. 0 ≤ d ≤ 4096 casas decimais; em caso de empate, arredonda para o último algarismo par mais próximo, aqui 2.

Saída esperada:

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
- **Domínio e limites:** x ∈ ℚ.

Saída esperada:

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
- **Domínio e limites:** x ∈ ℚ.

Saída esperada:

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
- **Domínio e limites:** n ∈ ℤ; 0 ≤ n ≤ 23601.

Saída esperada:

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
- **Domínio e limites:** a,b ∈ ℤ. Se qualquer argumento for zero, o resultado é 0; caso contrário, o mínimo múltiplo comum é não negativo.

Saída esperada:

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
- **Domínio e limites:** n ∈ ℤ. Para n ≤ 1, o resultado é 0; 2 indica primo comprovado e 1, provavelmente primo.

Saída esperada:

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
- **Domínio e limites:** n ∈ ℤ. O próximo candidato a primo é estritamente maior que n; para n < 2, o resultado é 2. Para valores grandes, consulte a ressalva sobre a certeza acima.

Saída esperada:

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
- **Domínio e limites:** a,e,m ∈ ℤ; e ≥ 0; m > 0.

Saída esperada:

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
- **Domínio e limites:** a,m ∈ ℤ; m > 1; gcd(a,m)=1.

Saída esperada:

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
- **Domínio e limites:** n ∈ ℤ; n ≥ 0.

Saída esperada:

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
- **Domínio e limites:** n,k ∈ ℤ; 0 ≤ k ≤ n ≤ 2⁶³−1.

Saída esperada:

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
- **Domínio e limites:** n,k ∈ ℤ; 0 ≤ k ≤ n ≤ 2⁶³−1.

Saída esperada:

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
- **Domínio e limites:** n ∈ ℤ; 0 ≤ n ≤ 8202.

Saída esperada:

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
