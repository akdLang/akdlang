# AKMATH · Funções especiais · Evidências

Compilação isolada de `e15b500`, com 10.526 verificações antes desta entrega. As [capturas](evidence/akmath-especiais.jsonl) vão de CT-10527 a CT-10565. O [catálogo](README.md#akmath--funções-especiais) passa a 10.565 verificações em 533 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-532](scenarios/CEN-532.md) · AKMATH | 20 | Funções Gamma, Beta e erro |
| [CEN-533](scenarios/CEN-533.md) · AKMATH | 19 | Funções de Bessel, zeta de Riemann e W de Lambert |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 99,96% | 99,96% |
| akdlangc.cpp branches | 79,47% | 79,47% |
| runtime.c linhas | 99,39% | 99,39% |
| runtime.c branches | 96,94% | 96,94% |

## Precisão

Os valores de `qa/libraries/akmath.tsv` foram calculados com mpmath, com 60 dígitos, independente da glibc que o runtime usa. A margem na suíte é relativa, de 1e-15. A suíte também confere fatoriais, frações exatas para `Fcc_BETA`, potências de PI para `Fcc_ZETA`, zeros publicados e o wronskiano das funções de Bessel e a inversa de `Fcc_LAMBERTW`.

Fora da suíte, as funções em C foram comparadas com o mpmath em pontos aleatórios, inclusive argumentos minúsculos e enormes:

| Função | Pior erro observado, em ulp |
|---|---:|
| `Fcc_GAMMA`, `Fcc_LGAMMA`, `Fcc_ERF`, `Fcc_ERFC` | 0,50 |
| `Fcc_BETA` | 0,86 |
| `Fcc_ZETA` | 0,50 |
| `Fcc_LAMBERTW` | 0,54 |

Em `Fcc_BESSELJ` e `Fcc_BESSELY`, o erro em ulp não tem limite junto a um zero da função: `Fcc_BESSELJ(1, 3.8317059702075125)` erra cerca de 3,5e11 ulp, com erro absoluto de 4e-21. Ali vale o erro absoluto, que ficou em até 6e-17 para resultados de até 1. Longe dos zeros, o erro fica em torno de 1 ulp, também em ordens altas: a revisão cruzada mediu até 1,13 ulp em ordens próximas de 1000000. Nessa ordem, a suíte confere os dois valores com a fórmula assintótica, com margem de 1e-7. Uma amostra menor e os casos especiais rodaram com ASan e UBSan, sem erro.

## Tempo

Medida local, para referência: a chamada mais lenta de Bessel, na ordem 1000000, levou 7,4 ms.

## Contrato

[AKMATH](../libraries/AKMATH.md#funções-especiais): NaN fora do domínio e infinito quando a função tende a infinito ou o resultado não cabe, a regra do responsável de 2026-12-28. Ordem de Bessel limitada, autorizada em 2026-12-29.
