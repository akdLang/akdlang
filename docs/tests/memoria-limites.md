# Memória · Limites configuráveis · Evidências

Compilação isolada de `7dd39fc697a9088dc372dd83917ed669486b2054`, com 10.630 verificações antes desta entrega. As [capturas](evidence/memoria-limites.jsonl) vão de CT-10631 a CT-10655. O [catálogo](README.md#memória--limites-configuráveis) passa a 10.655 verificações em 537 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-537](scenarios/CEN-537.md) · Memória | 25 | Limites padrão, AKDLANG_MEMORY e lixo perto do limite |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 99,96% | 99,96% |
| akdlangc.cpp branches | 79,47% | 79,47% |
| runtime.c linhas | 99,39% | 99,40% |
| runtime.c branches | 96,94% | 96,97% |

## Motivo

O responsável pediu limites de memória configuráveis e bem maiores. Dois textos de 40 MB já encerravam um programa.

| Grupo | Antes | Agora |
|---|---:|---:|
| Textos | 64 MiB | 1 GiB |
| Matrizes e vetores, no total | 64 MiB | 1 GiB |
| Arrays com tamanho calculado | 64 MiB | 1 GiB |
| Objetos e `LIVE STRUCT` | 64 MiB | 1 GiB |
| Objetos das bibliotecas | 256 MiB | 4 GiB |
| `BigInt`, `BigRat` e `Complex` | 8.192 | 262.144 |

`AKDLANG_MEMORY`, em MiB, muda os grupos no programa compilado. As bibliotecas têm quatro vezes o valor. O limite de `BigInt`, `BigRat` e `Complex` é fixo.

Uma `Matrix` ou um `Vector` continua com até 8.192 elementos. Alguns algoritmos guardam linhas na pilha, e a ampliação depende de revisá-los.

## Coletor

O coletor era chamado a cada 1 MiB alocado. Agora espera metade do que sobreviveu à última coleta, sem passar de um quarto do espaço livre. Uma medição de cada programa, na mesma máquina:

| Programa | Antes | Agora |
|---|---:|---:|
| 1 milhão de objetos ligados | 1,58 s | 0,26 s |
| 300 mil objetos com texto | 0,61 s | 0,29 s |
| 2 milhões de textos descartados | 0,23 s | 0,24 s |
| 400 textos de 10 MB descartados | 1,31 s | 1,34 s |

Um texto ou objeto muito grande ainda pode ser recusado enquanto houver lixo não coletado, de até um quarto do espaço livre. Só os arrays coletam antes de recusar.

## Testes alterados

Os testes dos limites antigos fixam `AKDLANG_MEMORY=64` e conferem a mesma mensagem. O dos números passou de 8.200 para 262.145.
