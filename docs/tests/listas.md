# Listas · List com índice e ordenação · Evidências

Compilação isolada de `1828929b30c5d7edac3d7026dbf499299d133b8b`, com 10.662 verificações antes desta entrega. As [capturas](evidence/listas.jsonl) vão de CT-10663 a CT-10810. O [catálogo](README.md#listas--list-com-índice-e-ordenação) passa a 10.810 verificações em 544 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-538](scenarios/CEN-538.md) · Listas | 15 | Operações, índice e atribuição |
| [CEN-539](scenarios/CEN-539.md) · Listas | 23 | Tipos dos itens, lugares aceitos e nomes já usados |
| [CEN-540](scenarios/CEN-540.md) · Listas | 15 | Ordenação estável e função de comparação |
| [CEN-541](scenarios/CEN-541.md) · Listas | 66 | Erros de compilação e de execução |
| [CEN-542](scenarios/CEN-542.md) · Listas | 8 | Coletor e limite de memória |
| [CEN-543](scenarios/CEN-543.md) · Listas | 12 | Operações sorteadas, comparadas com o Python |
| [CEN-544](scenarios/CEN-544.md) · Listas | 9 | Diagnósticos, autocompletar e depurador no editor |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 99,96% | 99,97% |
| akdlangc.cpp branches | 79,47% | 79,59% |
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

## Cobertura

Os desvios do compilador passaram de 79,47% para 79,59%. A campanha que simula falta de memória em cada alocação do compilador inclui agora o exemplo e os programas das listas.

## Correções da revisão cruzada

A [revisão do PR 141](https://github.com/akdLang/akdlang/pull/141#issuecomment-8225460082) pediu mudanças.

- **Underflow:** a leitura direta de uma célula de `Vector` ou `Matrix` por uma lista `STATIC`, como `X.$VR_G[0].$VT_V[0]`, perdia a marca de underflow dentro de AKSOLVER. O resultado saía sem erro. Agora encerra com `AKSOLVER: underflow na amostra`, como pela lista local.
- **Testes:** ordenação que coleta enquanto compara textos calculados, `LIVE STRUCT` alcançadas só pela lista e a marca de underflow na gravação de um item. Cinco alterações propositais no compilador e no runtime são detectadas. A segunda revisão mostrou que a queda de cobertura da primeira versão era recuperável, e os testes que faltavam entraram.
- **Editor:** `List <Int>` com espaço, índices aninhados e campos depois de uma lista `STATIC`. A segunda revisão achou uma lentidão com comentários longos, criada por esta correção: 1.000 linhas levavam 4 s a cada sugestão. Um teste limita esse tempo.
- **Documentação:** os 16 bytes por item que `Fcc_SORT` usa fora do limite, nos sete idiomas.
