# Aritmética no código gerado · Evidências

Compilação isolada de `b9f1642`, com 10.396 verificações antes desta entrega. As [capturas](evidence/codigo-gerado.jsonl) vão de CT-10397 a CT-10448. O [catálogo](README.md#aritmética-no-código-gerado) passa a 10.448 verificações em 529 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-528](scenarios/CEN-528.md) · Código gerado | 32 | Aritmética Int, índices, coletor e linha do erro |
| [CEN-529](scenarios/CEN-529.md) · Código gerado | 20 | Aritmética e comparações Double e Float |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 99,96% | 99,96% |
| akdlangc.cpp branches | 79,28% | 79,46% |
| runtime.c linhas | 99,39% | 99,39% |
| runtime.c branches | 96,90% | 96,94% |

## Desempenho

Medidas locais, menor tempo de CPU de 5 execuções, contra o compilador do commit anterior a esta mudança. Servem de referência, não de garantia.

| Programa | Antes | Depois |
|---|---:|---:|
| Soma de Int em um FOR, 50 milhões de voltas | 0,412 s | 0,219 s |
| Produto, soma e resto de Int, 30 milhões de voltas | 0,438 s | 0,384 s |
| Mapa logístico em Double, 15 milhões de voltas | 0,316 s | 0,129 s |
| Chamadas recursivas, Fibonacci de 33 | 0,179 s | 0,149 s |
| Crivo em array fixo, 300 repetições até 8.000 | 0,077 s | 0,045 s |

Nos programas em que o resto domina, o tempo é o da divisão do processador. O código gerado por um programa de 4.000 linhas de contas ficou cerca de 1 MB menor. `--check-all` em 1.500 linhas passou de 0,13 s para 0,07 s.

## Comparação entre os dois geradores

Cerca de 16 mil programas aleatórios, com valores extremos de Int, Double e Float, foram compilados pelos dois ao longo do desenvolvimento, os últimos 4 mil com o código final. Saída, erro, linha e código de retorno foram iguais em todos. Parte deles é recusada na compilação ou termina em erro, e isso também foi comparado. Os 104 exemplos e testes que executam sem argumentos também deram o mesmo resultado.

## O que não mudou

`^`, a conversão de Double para Int, as matrizes, os arrays recebidos por parâmetro e as contas Double dentro de callbacks de AKSOLVER e AKFLUX, que precisam das marcas de underflow, continuam no runtime.
