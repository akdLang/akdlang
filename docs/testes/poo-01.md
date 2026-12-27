# POO-01 · Evidências

Compilação isolada de `4e97752`, com 8.978 verificações antes desta entrega. As [capturas](evidencias/poo-01.jsonl) vão de CT-8979 a CT-9126. O [catálogo](README.md#poo-01) passa a 9.126 verificações em 453 cenários. Consulte a [rastreabilidade](evidencias/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-448](cenarios/CEN-448.md) · CLASS | 13 | Declarações aceitas |
| [CEN-449](cenarios/CEN-449.md) · CLASS | 65 | Declarações recusadas, com arquivo e linha |
| [CEN-450](cenarios/CEN-450.md) · CLASS | 35 | Recursos de orientação a objetos fora da POO-01 |
| [CEN-451](cenarios/CEN-451.md) · CLASS | 22 | Nomes entre arquivos importados |
| [CEN-452](cenarios/CEN-452.md) · Editor | 12 | CLASS em diagnósticos, sugestões, realce e snippet |
| [CEN-453](cenarios/CEN-453.md) · Idiomas | 1 | Mensagens de CLASS nos sete idiomas |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 100,00% | 100,00% |
| akdlangc.cpp branches | 79,51% | 79,69% |
| runtime.c linhas | 99,38% | 99,38% |
| runtime.c branches | 97,09% | 97,09% |

Os valores esperados derivam das regras aprovadas, no [contrato](../POO-01.md), e estão em [qa/classes.py](../../qa/classes.py). Todo caso negativo próprio da `CLASS` confere o arquivo e a linha.

Nenhum teste ou valor esperado anterior mudou. O teste de snippets passou a posicionar `CLASS` antes da função principal, como já fazia com `STRUCT`. O gerador do catálogo passou a reconhecer os grupos desta entrega. O validador não foi alterado.

O teste que simula falta de memória no compilador passou a compilar também o exemplo de `CLASS` e 111 programas desta entrega, quase todos recusados. Sem isso, a cobertura bruta de branches do compilador cairia para 79,46%, por causa das arestas de exceção geradas pelo GCC.

Os testes de idiomas somam 590 verificações. As 108 novas conferem cada uma das 15 mensagens nos sete idiomas, com arquivo e linha, e o [exemplo](../../examples/poo/pessoa.akdl).

No VS Code 1.151.1 real, [extensao/teste/interface.js](../../extensao/teste/interface.js) aprovou 13 de 13 verificações do editor, uma delas nova, com o realce de `CLASS`, e 8 de 8 de idiomas. Essa execução é local, fora da contagem do catálogo e do GitHub Actions.

Não se aplicam tolerância numérica e convergência, pois a entrega não acrescenta operações. A disposição dos objetos só poderá ser testada quando houver `NEW`.
