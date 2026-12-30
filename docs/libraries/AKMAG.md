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
