# POO-01 · Evidências

Compilação isolada de `2929b89`, com 8.978 verificações antes desta entrega. As [capturas](evidence/poo-01.jsonl) vão de CT-8979 a CT-9158. O [catálogo](README.md#poo-01) passa a 9.158 verificações em 453 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-448](scenarios/CEN-448.md) · CLASS | 17 | Declarações aceitas |
| [CEN-449](scenarios/CEN-449.md) · CLASS | 84 | Declarações recusadas, com arquivo e linha |
| [CEN-450](scenarios/CEN-450.md) · CLASS | 41 | Recursos de orientação a objetos fora da POO-01 |
| [CEN-451](scenarios/CEN-451.md) · CLASS | 23 | Nomes entre arquivos importados |
| [CEN-452](scenarios/CEN-452.md) · Editor | 14 | CLASS em diagnósticos, sugestões, realce e snippet |
| [CEN-453](scenarios/CEN-453.md) · Idiomas | 1 | Mensagens de CLASS nos sete idiomas |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 100,00% | 100,00% |
| akdlangc.cpp branches | 79,51% | 79,82% |
| runtime.c linhas | 99,38% | 99,38% |
| runtime.c branches | 97,09% | 97,09% |

Os valores esperados derivam das regras aprovadas, no [contrato](../POO-01.md), e estão em [qa/classes.py](../../qa/classes.py). Todo caso negativo próprio da `CLASS` confere o arquivo e a linha.

Nenhum teste ou valor esperado anterior mudou. O teste de snippets passou a posicionar `CLASS` antes da função principal, como já fazia com `STRUCT`. O gerador do catálogo passou a reconhecer os grupos desta entrega. O validador não foi alterado.

O teste que simula falta de memória no compilador passou a compilar também o exemplo de `CLASS` e 140 programas desta entrega, quase todos recusados. Na primeira versão desta entrega, sem isso, a cobertura bruta de branches do compilador caía para 79,46%, por causa das arestas de exceção geradas pelo GCC.

Os testes de idiomas somam 597 verificações. As 115 novas conferem cada uma das 16 mensagens nos sete idiomas, com arquivo e linha, e o [exemplo](../../examples/oop/pessoa.akdl).

No VS Code 1.151.1 real, [extension/tests/interface.js](../../extension/tests/interface.js) aprovou 13 de 13 verificações do editor, uma delas nova, com o realce de `CLASS`, e 8 de 8 de idiomas. Essa execução é local, fora da contagem do catálogo e do GitHub Actions.

Não se aplicam tolerância numérica e convergência, pois a entrega não acrescenta operações. A disposição dos objetos só poderá ser testada quando houver `NEW`.

A [revisão cruzada](https://github.com/thiagoalanjs/akdlang/pull/89) encontrou três defeitos, corrigidos com testes. Em programas sem `CLASS`, um texto literal `"CLASS"` e uma palavra livre declarada pelo programa, como `FINAL`, mudavam erros alheios. E um atributo de `LIVE STRUCT` declarada depois era recusado se o nome dela fosse uma palavra livre. Depois das correções, os 1.346 programas recusados da suíte que não usam `CLASS` nem outros arquivos deram a mesma saída na base e nesta entrega, com e sem esse texto acrescentado. As fichas foram geradas de novo no commit corrigido.
