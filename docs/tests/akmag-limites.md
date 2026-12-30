# AKMAG · Limite antes da conta · Evidências

Compilação isolada de `c4c7b05`, com 10.629 verificações antes desta entrega. As [capturas](evidence/akmag-limites.jsonl) vão de CT-10630 a CT-10630. O [catálogo](README.md#akmag--limite-antes-da-conta) passa a 10.630 verificações em 536 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-536](scenarios/CEN-536.md) · AKMAG | 1 | Tamanho recusado antes dos produtos ou a cada fator, com ASan e UBSan |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 99,96% | 99,96% |
| akdlangc.cpp branches | 79,47% | 79,47% |
| runtime.c linhas | 99,39% | 99,39% |
| runtime.c branches | 96,94% | 96,94% |

## Motivo

A revisão cruzada do PR 123 mostrou que a suíte não percebia a falta da conferência prévia de tamanho: o resultado era recusado depois da conta, com a mesma mensagem.

O grupo `LIBS AKMAG`, em `qa/test-libraries-sanitized.c`, conta as chamadas à GMP e o maior valor calculado. Com um tamanho recusado, Fibonacci, Catalan e o múltiplo comum não podem chegar ao cálculo do resultado. Combinações e arranjos passam do limite em 64 bits, no máximo.

| Alteração proposital em `libraries/akbig.c` | Resultado |
|---|---|
| Limite de Fibonacci em 23602 | Detectada |
| `big_lcm` sem a conferência prévia | Detectada |

## Campanha

Compilador, runtime e testes foram executados por inteiro antes da integração do PR 122, que só acrescentou documentação e mudou `qa/test-docs.py`. Depois dela, a verificação de documentação foi repetida.
