# Coleções · Map e FOREACH · Evidências

Compilação isolada de `7976d2c`, com 11.100 verificações antes desta entrega. As [capturas](evidence/mapas.jsonl) vão de CT-11101 a CT-11305. O [catálogo](README.md#coleções--map-e-foreach) passa a 11.305 verificações em 560 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-554](scenarios/CEN-554.md) · Map | 19 | Criar, trocar, retirar, copiar e percorrer na ordem de inserção |
| [CEN-555](scenarios/CEN-555.md) · Map | 17 | Tipos de chave e valor, onde cabe e nomes já usados pelos programas |
| [CEN-556](scenarios/CEN-556.md) · FOREACH | 23 | Itens, chaves, saídas, conversão e troca de valores durante o laço |
| [CEN-557](scenarios/CEN-557.md) · Map | 94 | Erros em execução e de compilação, também de FOREACH |
| [CEN-558](scenarios/CEN-558.md) · Map | 18 | Memória, coletor e hash comparado com o do Python |
| [CEN-559](scenarios/CEN-559.md) · Map | 20 | Operações sorteadas, comparadas com o dict do Python |
| [CEN-560](scenarios/CEN-560.md) · Map | 14 | Diagnósticos, autocompletar e depurador no editor, também de FOREACH |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 99,97% | 100,00% |
| akdlangc.cpp branches | 79,76% | 79,85% |
| runtime.c linhas | 99,78% | 99,78% |
| runtime.c branches | 97,06% | 97,10% |

## O que mudou

`Map` e `FOREACH` são a terceira etapa da [proposta de coleções e erros](../PROPOSTA-COLECOES-E-ERROS.md). O [contrato](../COLECOES.md#etapa-3-map-e-foreach) traz as regras e o [capítulo de mapas](../pt-BR/language.md#mapas), o uso.

As palavras novas não são reservadas. Os testes incluem programas que já as usavam como nome de `CLASS`, `ENUM` e `NAMESPACE`.

## Conferência independente

Os programas sorteados do CEN-559 inserem, trocam, retiram, copiam e percorrem, e a saída esperada vem do `dict` do Python. A função de hash é comparada com valores gerados pelo CPython, que usa o mesmo algoritmo.

## Testes que faltavam

Foram feitas 28 alterações propositais no compilador e no runtime, uma por vez, e 24 são detectadas. Duas delas passavam no começo, as duas sobre a coleta perto do limite de memória, e os testes que faltavam entraram.

As quatro que passam:

- **Hash zero:** só daria erro se uma chave tivesse hash zero, o que não é viável provocar.
- **Rebuild só com o bloco cheio:** muda o tempo, não o resultado.
- **Parada do depurador na linha do `FOREACH` a cada volta:** não muda a execução.
- **Proteção contra underflow na expressão da coleção:** parece redundante, pois nenhum programa tentado a distingue. Ela foi mantida.

## Tempo

Uma medição: inserir, ler e percorrer 1 milhão de chaves `Int` leva 0,77 s e ocupa 40 MB. O mesmo programa em Python leva 0,57 s.

## Limites

- `Map` e `List` não contêm coleções, `STRUCT` nem `Matrix`. É a etapa 5.
- `FOREACH` não percorre arrays.
- Se um erro sai do `FOREACH` para um `CATCH` da mesma função, a coleção pode ocupar memória até a função terminar.
- Com o mapa quase cheio no limite de memória, cada troca de chave pode refazer a tabela. Com 1.048.576 chaves em 64 MiB, o revisor mediu cerca de 50 ms por troca.

## Correções da revisão cruzada

Nenhum achado alto ou médio. Os baixos:

- **Limite de memória:** o mapa parava o programa mesmo com lugares livres de chaves retiradas. Agora é refeito no mesmo tamanho.
- **Memória do `FOREACH`:** a coleção e o último item continuavam ocupando memória depois do laço. Agora são soltos no fim.
- **Editor:** a dica para item de `Map` falava só de `List`.
- **Teste:** a leitura do item depois de uma perda numérica não era conferida.

## Cobertura

Nenhum arquivo perdeu cobertura. O `mapa.c` e o arquivo do compilador que cuida das coleções têm 100% das linhas.
