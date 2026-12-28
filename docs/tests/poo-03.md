# POO-03 · Evidências

Compilação isolada de `cdb7cb2`, com 9.366 verificações antes desta entrega. As [capturas](evidence/poo-03.jsonl) vão de CT-9367 a CT-9605. O [catálogo](README.md#poo-03) passa a 9.605 verificações em 479 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-466](scenarios/CEN-466.md) · Métodos | 40 | Parâmetros, retornos, recursão e chamadas |
| [CEN-467](scenarios/CEN-467.md) · Métodos | 14 | `this` e isolamento entre objetos |
| [CEN-468](scenarios/CEN-468.md) · Métodos | 16 | Construtor |
| [CEN-469](scenarios/CEN-469.md) · Métodos | 8 | Nomes iguais em classes, funções e bibliotecas |
| [CEN-470](scenarios/CEN-470.md) · Métodos | 9 | Chamada em objeto NULL |
| [CEN-471](scenarios/CEN-471.md) · Métodos | 5 | Ordem de avaliação |
| [CEN-472](scenarios/CEN-472.md) · Métodos | 84 | Usos recusados |
| [CEN-473](scenarios/CEN-473.md) · Métodos | 7 | Coletor de memória |
| [CEN-474](scenarios/CEN-474.md) · Métodos | 13 | Marcas de underflow em callbacks |
| [CEN-475](scenarios/CEN-475.md) · Métodos | 10 | Classes de arquivos importados |
| [CEN-476](scenarios/CEN-476.md) · Editor | 20 | Métodos em diagnósticos, sugestões, realce, snippet e depurador |
| [CEN-477](scenarios/CEN-477.md) · Idiomas | 1 | Mensagens de métodos nos sete idiomas |
| [CEN-478](scenarios/CEN-478.md) · Métodos | 11 | Contadores do coletor, com this e construtor |
| [CEN-479](scenarios/CEN-479.md) · Métodos | 1 | Chamada em objeto NULL no runtime |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 100,00% | 100,00% |
| akdlangc.cpp branches | 80,30% | 80,50% |
| runtime.c linhas | 99,38% | 99,38% |
| runtime.c branches | 97,09% | 97,09% |

Os valores esperados derivam das regras aprovadas, no [contrato](../POO-03.md), e estão em [qa/methods.py](../../qa/methods.py). A suíte também roda inteira com `AKDLANG_GC_STRESS=1`.

## Expectativas da POO-01 e da POO-02 que mudaram

Em [qa/classes.py](../../qa/classes.py) e [qa/objects.py](../../qa/objects.py), com o nome, o ID e o programa preservados. As fichas antigas registram o resultado das campanhas anteriores e não mudaram. Nenhum teste foi retirado, e nenhum valor esperado fora da `CLASS` mudou.

| Casos | Antes | Agora | Motivo |
|---|---|---|---|
| CLASS450 `metodo`, `metodo-com-tipo`, `construtor` | `ainda nao e aceito` | Aceitos | D1 e D2 |
| CLASS450 `metodo-sem-modificador` | `metodo de CLASS ainda nao e aceito` | `metodo de CLASS exige PUBLIC` | Todo membro exige `PUBLIC` |
| CLASS450 `this-em-instrucao`, `this-em-scn`, `this-em-ref`, `this-em-expressao` | `this ainda nao e aceito` | `this apenas em metodo ou construtor de CLASS` | D3 |
| CLASS459 `new-com-argumento` | `argumentos de NEW ainda nao sao aceitos` | `esperado ')'` | Sem construtor, `NEW` não recebe argumentos |
| CLASS449 `public-repetido`, `sem-abertura`, `public-fora-de-classe` | `PUBLIC apenas no inicio de um atributo de CLASS` | `PUBLIC apenas no inicio de um membro de CLASS` | O texto antigo ficou incompleto |
| CLASS449 `vazia` | `CLASS exige ao menos um atributo` | `CLASS exige ao menos um atributo, metodo ou construtor` | D6 |

São 13 casos. No editor, `OBJECT with arguments` passou de AKD318 para AKD201, pelo mesmo motivo de `new-com-argumento`. Em qa/test-idiomas.py, cinco textos dos grupos de `CLASS` e de objetos foram trocados, porque as mensagens C244, C253, C254, C256 e C264 saíram.

## Outras verificações

- **Preservação.** 8.576 programas da suíte que não são dos grupos `CLASS`, 1.590 deles recusados, deram o mesmo binário, byte a byte, e as mesmas mensagens no compilador da base e no desta entrega. Para a comparação, o compilador da base foi ligado ao runtime novo, pois a função acrescentada muda os endereços.
- **Memória.** [qa/test-memory.py](../../qa/test-memory.py) ganhou 6 cenários `metodo_*`, com os contadores do coletor. As fichas estão no CEN-478.
- **Falta de memória no compilador.** O teste passou a compilar também os programas de qa/methods.py.
- **Snippets.** O teste passou a trocar todas as repetições de um campo, e não só as do primeiro, porque o snippet novo repete três.
- **Gerador do catálogo.** Passou a reconhecer os grupos desta entrega. O validador não foi alterado.
- **MongoDB.** O servidor dos testes foi o `mongod` 8.0.40 da mesma imagem fixada no workflow, com os digests conferidos.
- **Revisão cruzada.** O revisor achou dois erros recusados com mensagem diferente da do contrato: `Conta(...)` como instrução e `THIS` em `Scn` e `Fcc_READLINE`. Na segunda rodada, achou os mesmos dois no início e no passo do `FOR`. Na terceira, achou uma regressão da correção do `FOR`: variáveis de uma classe chamada `This` ou `THIS` eram recusadas. Todos foram corrigidos, com oito casos novos no CLASS472 e dois no CLASS469, e a campanha foi refeita. As fichas desta entrega foram geradas de novo, e as de depois do CEN-469 mudaram de CT.
- **Pendência menor.** Usar uma classe chamada `This` ou `THIS` antes de declará-la dá `grafia invalida` em vez de `CLASS precisa ser declarada antes deste uso`. O programa já era inválido, e o contrato permite apontar a grafia nesse caso.
- **VS Code real.** [interface.js](../../extension/tests/interface.js) passou a conferir o realce de `this`, mas **não foi executado nesta entrega**: a rede do ambiente não permite baixar o VS Code. O realce foi conferido em qa/test-tools.js.

Não se aplicam tolerância numérica e convergência, pois a entrega não acrescenta operações. As marcas de underflow de parâmetros, retornos e atributos foram testadas em callbacks numéricos.
