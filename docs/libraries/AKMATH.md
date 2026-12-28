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
| Dinheiro exato | Centavos em Int e `Fcc_FMTMONEY`, ou BigRat |

`Fcc_ROUND` decide pelo valor binário exato, como `Fcc_FMTFIXED`. Por isso 2.675 vira 2.67: o Double mais próximo de 2.675 fica um pouco abaixo dele.

As funções novas (`ROUND`, `ASIN`, `ACOS`, `ATAN`, `ATAN2`) não reservam o nome. Um programa que já tem uma `Fcc_ROUND` continua usando a dele.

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
<!-- fim -->
