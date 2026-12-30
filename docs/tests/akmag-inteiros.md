# AKMAG · Teoria dos números e combinatória · Evidências

Compilação isolada de `167167f`, com 10.565 verificações antes desta entrega. As [capturas](evidence/akmag-inteiros.jsonl) vão de CT-10566 a CT-10629. O [catálogo](README.md#akmag--teoria-dos-números-e-combinatória) passa a 10.629 verificações em 535 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-534](scenarios/CEN-534.md) · AKMAG | 31 | Primos, múltiplo comum, aritmética modular e raiz inteira com BigInt |
| [CEN-535](scenarios/CEN-535.md) · AKMAG | 33 | Fibonacci, Catalan, combinações e permutações exatas, com limite de tamanho |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 99,96% | 99,96% |
| akdlangc.cpp branches | 79,46% | 79,47% |
| runtime.c linhas | 99,39% | 99,39% |
| runtime.c branches | 96,94% | 96,94% |

## Correção

Os valores esperados de `qa/libraries/exatos.py` vêm dos inteiros exatos do Python, que não usa a GMP, por outra fórmula quando existe uma: a recorrência de Fibonacci, a diferença de duas combinações para Catalan. A suíte confere ainda a recorrência de Fibonacci e o triângulo de Pascal com as contas do próprio programa, primos publicados (Mersenne e os seguintes a 2^64 e 10^100) e compostos difíceis (números de Carmichael e pseudoprimos fortes).

Fora da suíte, as dez funções foram comparadas com o Python em 19.182 contas aleatórias, com ASan e UBSan. Nenhuma diferença, erro de memória ou vazamento.

## Limite de tamanho

O maior resultado que cabe em 16384 bits e o primeiro que não cabe são testados para Fibonacci (23601 e 23602), Catalan (8202 e 8203), a combinação central, o arranjo completo e o múltiplo comum. Com os maiores argumentos possíveis, `Fcc_BIGPERMUTATION(9223372036854775807, 9223372036854775807)` encerra com o erro de limite em 1,3 ms, com pico de 14 MB para o processo.

Combinações e arranjos conferem o tamanho a cada fator, e não por estimativa: cada passo ao menos dobra o valor, exceto a multiplicação final por 1. São no máximo 16384 passos, e o valor intermediário passa do limite em um fator de 64 bits, no máximo.

## Tempo

Medida local, para referência, com a GMP 6.3.0:

| Conta | Tempo |
|---|---:|
| `Fcc_BIGISPRIME` de um primo de 2048 bits | 10 ms |
| `Fcc_BIGISPRIME` de um primo de 11213 bits | 0,64 s |
| `Fcc_BIGNEXTPRIME` com 2048 bits | 0,25 s |
| `Fcc_BIGMODPOW` com três números de 16384 bits | 0,43 s |

Na revisão cruzada, `Fcc_BIGNEXTPRIME` a partir de um número aleatório de 16384 bits levou 876 s, com outros testes em paralelo. A partir de 2^16384-1, levou 43,8 s até o erro de limite.

## Contrato

[AKMAG](../libraries/AKMAG.md): resposta 0, 1 ou 2 em `Fcc_BIGISPRIME`, limite de 16384 bits conferido antes ou durante a conta e aviso de que `Fcc_BIGMODPOW` não serve para chaves secretas, conforme o pedido do responsável para a entrega AKMAG-01. `K > N` encerra com erro, como nas funções da AKPROB.
