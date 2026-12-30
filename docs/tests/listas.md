# Listas · List com índice e ordenação · Evidências

Compilação isolada de `3c92835eb838dc4d46cf4b7d1082de16b234e9d0`, com 10.655 verificações antes desta entrega. As [capturas](evidence/listas.jsonl) vão de CT-10656 a CT-10791. O [catálogo](README.md#listas--list-com-índice-e-ordenação) passa a 10.791 verificações em 544 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-538](scenarios/CEN-538.md) · Listas | 15 | Operações, índice e atribuição |
| [CEN-539](scenarios/CEN-539.md) · Listas | 23 | Tipos dos itens, lugares aceitos e nomes já usados |
| [CEN-540](scenarios/CEN-540.md) · Listas | 14 | Ordenação estável e função de comparação |
| [CEN-541](scenarios/CEN-541.md) · Listas | 56 | Erros de compilação e de execução |
| [CEN-542](scenarios/CEN-542.md) · Listas | 7 | Coletor e limite de memória |
| [CEN-543](scenarios/CEN-543.md) · Listas | 12 | Operações sorteadas, comparadas com o Python |
| [CEN-544](scenarios/CEN-544.md) · Listas | 9 | Diagnósticos, autocompletar e depurador no editor |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 99,96% | 99,97% |
| akdlangc.cpp branches | 79,47% | 78,85% |
| runtime.c linhas | 99,40% | 99,41% |
| runtime.c branches | 96,97% | 97,03% |

## O que mudou

`List<Tipo>` é a primeira etapa da [proposta de coleções e erros](../PROPOSTA-COLECOES-E-ERROS.md). O [contrato](../COLECOES.md) traz as regras e o [capítulo de listas](../pt-BR/language.md#listas), o uso.

A palavra `List` só vale antes de `<`. Os testes incluem programas que já usavam `List` como nome de classe e de valor de `ENUM`.

## Coletor

O coletor esperava, antes de percorrer tudo de novo, tantas alocações quantas instâncias de `LIVE STRUCT` tivessem sobrevivido. Uma lista com muitos textos seria percorrida a cada 256 alocações. Agora a espera conta todos os objetos.

## Tempo

Uma medição de cada programa:

| Programa | Tempo |
|---|---:|
| Acrescentar 10 milhões de `Int` e somá-los por índice | 0,12 s |
| Criar e ordenar 1 milhão de `Str` | 0,45 s |
| Ordenar 1 milhão de `Int` com função de comparação | 0,32 s |

## Limites

Uma lista ainda não contém `STRUCT`, `Matrix`, objetos das bibliotecas nem outras listas. O item não pode ser passado por `REF`, e o resultado de uma função não aceita índice direto: guarde a lista em uma variável. Esses itens estão nas etapas seguintes ou fora do contrato.

A revisão foi feita pelo próprio autor. A revisão cruzada fica para o PR.

## Cobertura

Os desvios do compilador caíram de 79,47% para 78,85%. A [investigação](coverage/listas.md) mostra a origem.
