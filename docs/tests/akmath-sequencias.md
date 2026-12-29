# AKMATH · Sequências · Evidências

Compilação isolada de `7f7ca34`, com 10.448 verificações antes desta entrega. As [capturas](evidence/akmath-sequencias.jsonl) vão de CT-10449 a CT-10526. O [catálogo](README.md#akmath--sequências) passa a 10.526 verificações em 531 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-530](scenarios/CEN-530.md) · AKMATH | 35 | Sequências de Fibonacci, por índice e por valor |
| [CEN-531](scenarios/CEN-531.md) · AKMATH | 43 | Sequências de Lucas, Tribonacci, Pell, Catalan e Bell, números triangulares e harmônicos |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 99,96% | 99,96% |
| akdlangc.cpp branches | 79,47% | 79,47% |
| runtime.c linhas | 99,39% | 99,39% |
| runtime.c branches | 96,94% | 96,94% |

## Conferência independente

Os valores esperados na suíte vêm do Python, com inteiros sem limite de tamanho: as recorrências, o binomial para Catalan e a soma dos números de Stirling para Bell. Todos os termos que cabem em Int são conferidos, e o primeiro que não cabe precisa parar com erro. Os valores de `Fcc_HARMONIC` vêm de frações exatas até 130 e do mpmath, com 60 dígitos, nos pontos de `qa/libraries/akmath.tsv`.

Fora da suíte, 27.571 chamadas às funções em C, com ASan e UBSan e também com otimização, foram comparadas com o Python e o mpmath, sem divergência: 16.000 intervalos de valores e testes de pertinência, todos os 4.371 intervalos de índices e 7.200 valores de `Fcc_HARMONIC`, de 0 a 2^63-1. O erro máximo de `Fcc_HARMONIC` foi de 0,50 ulp.

## Contrato

[AKMATH](../libraries/AKMATH.md#sequências): erro nas funções que devolvem Int, listas entregues em um array do programa e NaN em `Fcc_HARMONIC` com N negativo. Listas em array do programa autorizadas pelo responsável em 2026-12-29; as demais regras são as de 2026-12-28.
