# AKMATH · Teoria dos números · Evidências

Compilação isolada de `2b0be73`, com 10.309 verificações antes desta entrega. As [capturas](evidence/akmath-numeros.jsonl) vão de CT-10310 a CT-10396. O [catálogo](README.md#akmath--teoria-dos-números) passa a 10.396 verificações em 527 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-526](scenarios/CEN-526.md) · AKMATH | 60 | Números primos, fatores, divisores e totiente |
| [CEN-527](scenarios/CEN-527.md) · AKMATH | 27 | Divisor e múltiplo comuns, paridade, raiz inteira e aritmética modular |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 99,96% | 99,96% |
| akdlangc.cpp branches | 79,28% | 79,31% |
| runtime.c linhas | 99,39% | 99,39% |
| runtime.c branches | 96,90% | 96,90% |

## Conferência independente

Os valores esperados na suíte vêm de definições em Python, de primos e pseudoprimos publicados e das sequências A014233 e A066150 da OEIS. Fora da suíte, 25.383 chamadas às funções em C, com ASan e UBSan e também com otimização, foram comparadas com o SymPy, sem divergência. Os argumentos incluem números aleatórios de até 63 bits, os extremos do Int e 180 produtos de dois primos entre 2^30 e 2^31,5.

## Tempo

Medidas locais, para referência. O intervalo mais caro aceito por `Fcc_PRIMES`, os últimos 10.000.000 de números do Int, levou 1,8 s. De 0 a 9.999.999, levou 0,04 s. Nas demais funções, nenhuma chamada da conferência passou de 0,02 s.

## Contrato

[AKMATH](../libraries/AKMATH.md#números-inteiros): erro nas funções que devolvem Int, e listas entregues em um array do programa. Decisões do responsável em 2026-12-28.
