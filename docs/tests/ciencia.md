# Ciência, otimização e equações diferenciais · Evidências

Compilação isolada de `d950c4fa8edb71930da80c849253cbe629aa1771`, com 8.551 verificações antes desta entrega. As [capturas](evidence/ciencia.jsonl) vão de CT-8552 a CT-8697. O [catálogo](README.md#ciência-otimização-e-equações-diferenciais) passa a 8.697 verificações em 433 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-427](scenarios/CEN-427.md) · AKGEOMATH | 47 | Geometria, coordenadas e rotações |
| [CEN-428](scenarios/CEN-428.md) · AKUNIT | 11 | Unidades e dimensões |
| [CEN-429](scenarios/CEN-429.md) · AKPHYS | 18 | Fórmulas e constantes físicas |
| [CEN-430](scenarios/CEN-430.md) · AKASTRO | 31 | Órbitas, coordenadas e distâncias |
| [CEN-431](scenarios/CEN-431.md) · AKOPT | 19 | Otimização e convergência |
| [CEN-432](scenarios/CEN-432.md) · AKODE | 20 | Equações diferenciais |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 100,00% | 100,00% |
| akdlangc.cpp branches | 65,58% | 65,13% |
| runtime.c linhas | 98,82% | 98,82% |
| runtime.c branches | 88,87% | 88,92% |

Os valores esperados são analíticos, calculados à parte em Python ou publicados: exemplos de Meeus para a AKASTRO, CODATA 2022 para a AKPHYS e SI para a AKUNIT. A tolerância de cada um está na ficha. Há casos de não convergência, NaN, infinito e domínio inválido.

**Queda de cobertura.** [Análise](coverage/sprint-09.md).
