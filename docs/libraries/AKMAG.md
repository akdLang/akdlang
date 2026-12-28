# AKMAG

Inteiros e frações exatos, de tamanho arbitrário, pela GMP. Consulte também o [README](../../README.md#akmag--números-exatos).

[Exemplo executável](../../examples/precisao.akdl) · [Todas as bibliotecas](README.md)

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
<!-- fim -->
