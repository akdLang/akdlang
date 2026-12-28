# AKMATH · Funções elementares e hiperbólicas · Evidências

Compilação isolada de `62ad188`, com 10.262 verificações antes desta entrega. As [capturas](evidence/akmath-elementar.jsonl) vão de CT-10263 a CT-10309. O [catálogo](README.md#akmath--funções-elementares-e-hiperbólicas) passa a 10.309 verificações em 525 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-524](scenarios/CEN-524.md) · AKMATH | 31 | Raízes, logaritmos, sinal, partes do número, hipotenusa e infinito |
| [CEN-525](scenarios/CEN-525.md) · AKMATH | 16 | Funções hiperbólicas e inversas |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 99,96% | 99,96% |
| akdlangc.cpp branches | 79,28% | 79,31% |
| runtime.c linhas | 99,39% | 99,39% |
| runtime.c branches | 96,90% | 96,90% |

## Precisão

Os valores de `qa/libraries/akmath.tsv` foram calculados com mpmath, com 60 dígitos, independente da glibc que o runtime usa. A margem é relativa, de 1e-15, com piso absoluto de 2,3e-308.

Fora da suíte, 15.600 pontos aleatórios (400 por função e por semente, sementes 1 a 3) tiveram erro máximo de 1,61 ulp, em `Fcc_TANH`. `Fcc_CBRT`, `Fcc_NROOT`, `Fcc_LOGBASE`, `Fcc_LOG2` e `Fcc_HYPOT` ficaram em até 0,50 ulp. Uma varredura de valores extremos das funções em C, com ASan e UBSan, não acusou erro.

## Contrato

[AKMATH](../libraries/AKMATH.md#domínios-e-valores-especiais): NaN fora do domínio nas funções que devolvem Double e erro em `Fcc_SIGN`, que devolve Int. Decisão do responsável em 2026-12-28.
