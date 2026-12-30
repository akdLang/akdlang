# Memória · Limites configuráveis · Evidências

Compilação isolada de `eef9e603e3abeacbd09388ea771f01fc4cedb11f`, com 10.630 verificações antes desta entrega. As [capturas](evidence/memoria-limites.jsonl) vão de CT-10631 a CT-10662. O [catálogo](README.md#memória--limites-configuráveis) passa a 10.662 verificações em 537 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-537](scenarios/CEN-537.md) · Memória | 32 | Limites padrão, AKDLANG_MEMORY e lixo perto do limite |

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

O coletor era chamado a cada 1 MiB alocado. Agora espera metade do que sobreviveu à última coleta, sem passar de um quarto do espaço livre no grupo mais cheio, entre textos, matrizes e objetos. Uma medição de cada programa, na mesma máquina:

| Programa | Antes | Agora |
|---|---:|---:|
| 1 milhão de objetos ligados | 1,58 s | 0,26 s |
| 300 mil objetos com texto | 0,61 s | 0,29 s |
| 2 milhões de textos descartados | 0,23 s | 0,24 s |
| 400 textos de 10 MB descartados | 1,31 s | 1,34 s |

Um texto ou objeto muito grande ainda pode ser recusado enquanto houver lixo não coletado, de até um quarto do espaço livre. Só os arrays coletam antes de recusar.

## Testes alterados

Os testes dos limites antigos fixam `AKDLANG_MEMORY=64` e conferem a mesma mensagem. O dos números passou de 8.200 para 262.145.

## Correções da revisão cruzada

A [revisão do PR 140](https://github.com/akdLang/akdlang/pull/140#issuecomment-8225459749) pediu mudanças.

- **Ritmo do coletor:** a soma de todos os grupos era comparada com o limite de um. Um array de 458 MiB com 700 mil objetos e textos de 1 KB levava 35 s e agora leva 1,5 s.
- **SQLite:** um texto acima de 1.000.000.000 bytes era gravado como NULL, sem erro. Agora `Fcc_DBEXEC` devolve -1, e `Fcc_DBERR`, o motivo. O teste informa só o tamanho, sem alocar 1 GB.
- **Testes:** as condições do ritmo são conferidas uma a uma, com ASan e UBSan. Nove alterações propositais em `runtime.c` são detectadas, entre elas seis das sete que antes passavam. A sétima retirava uma proteção que o código novo dispensa. Há casos novos para vetores acima de 64 MiB e para as quatro vezes das bibliotecas.
- **Json:** um array recusa crescer além de 2^31 itens. O teste altera a contagem do documento, sem alocar os itens.
- **Documentação:** aviso sobre lixo perto do limite nos sete idiomas e três páginas com o limite antigo.
