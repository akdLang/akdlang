# AKMATH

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

**Precisão:** perto de zero, prefira `Fcc_LOG1P(X)` a `Fcc_LN(1+X)`, `Fcc_EXPM1(X)` a `Fcc_EXP(X)-1` e as funções hiperbólicas às fórmulas com `Fcc_EXP`. As fórmulas perdem dígitos no cancelamento. Os testes conferem as funções com margem relativa de 1e-15 contra valores calculados com 60 dígitos.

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
<!-- fim -->
