# POO-05 · Evidências

Compilação isolada de `6e3b9e268dc8623f723e51811cfa8fb2e5f42d59`, com 9.605 verificações antes desta entrega. As [capturas](evidence/poo-05.jsonl) vão de CT-9606 a CT-9897. O [catálogo](README.md#poo-05) passa a 9.897 verificações em 494 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-480](scenarios/CEN-480.md) · Herança | 36 | Atributos herdados |
| [CEN-481](scenarios/CEN-481.md) · Herança | 18 | Métodos herdados |
| [CEN-482](scenarios/CEN-482.md) · Herança | 16 | Compatibilidade entre ancestral e derivada, e identidade |
| [CEN-483](scenarios/CEN-483.md) · Herança | 20 | Construção com SUPER |
| [CEN-484](scenarios/CEN-484.md) · Herança | 5 | Nomes iguais em classes irmãs, funções e bibliotecas |
| [CEN-485](scenarios/CEN-485.md) · Herança | 3 | Isolamento entre objetos |
| [CEN-486](scenarios/CEN-486.md) · Herança | 6 | Coletor de memória |
| [CEN-487](scenarios/CEN-487.md) · Herança | 27 | Marcas de underflow nos blocos da base e da derivada |
| [CEN-488](scenarios/CEN-488.md) · Herança | 11 | Classes de arquivos importados |
| [CEN-489](scenarios/CEN-489.md) · Herança | 99 | Usos recusados |
| [CEN-490](scenarios/CEN-490.md) · Herança | 19 | Palavras novas como nomes do programa |
| [CEN-491](scenarios/CEN-491.md) · Editor | 20 | Herança em diagnósticos, sugestões, realce, snippet e depurador |
| [CEN-492](scenarios/CEN-492.md) · Idiomas | 1 | Mensagens de herança nos sete idiomas |
| [CEN-493](scenarios/CEN-493.md) · Herança | 10 | Contadores do coletor e limite de memória |
| [CEN-494](scenarios/CEN-494.md) · Herança | 1 | Falta ou atraso de SUPER junto de outros erros |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 100,00% | 100,00% |
| akdlangc.cpp branches | 80,50% | 80,73% |
| runtime.c linhas | 99,38% | 99,38% |
| runtime.c branches | 97,09% | 97,09% |

Os valores esperados derivam das regras aprovadas, no [contrato](../POO-05.md), e estão em [qa/inheritance.py](../../qa/inheritance.py). A suíte também roda inteira com `AKDLANG_GC_STRESS=1`.

## Expectativa da POO-01 que mudou

Em [qa/classes.py](../../qa/classes.py), com o nome, o ID e o programa preservados. A ficha antiga registra o resultado das campanhas anteriores e não mudou. Nenhum teste foi retirado, e nenhum valor esperado fora da `CLASS` mudou.

| Caso | Antes | Agora | Motivo |
|---|---|---|---|
| CLASS450 `heranca` | `EXTENDS ainda nao e aceito nesta versao` | Aceito | O contrato implementa `EXTENDS` |

## Outras verificações

- **Preservação.** Os 9.117 programas da campanha da POO-03, 1.886 deles recusados, foram compilados com o compilador da base e com o desta entrega. Só o caso da tabela acima mudou: os outros deram o mesmo binário, byte a byte, e as mesmas mensagens. O runtime não foi alterado.
- **Hierarquias aleatórias.** 1.500 programas gerados, 1.310 deles com `EXTENDS`, foram comparados com um modelo em Python, no modo normal e com `AKDLANG_GC_STRESS=1`. Nenhum divergiu. É uma verificação adicional: o gerador não faz parte da suíte.
- **Memória.** [qa/test-memory.py](../../qa/test-memory.py) ganhou 6 cenários `heranca_*`, com os contadores do coletor. As fichas estão no CEN-493.
- **Falta de memória no compilador.** O teste passou a compilar também os programas de qa/inheritance.py.
- **Gerador do catálogo.** Passou a reconhecer os grupos desta entrega. O validador não foi alterado.
- **MongoDB.** O servidor dos testes foi o `mongod` 8.0.40 da mesma imagem fixada no workflow, com os digests conferidos.
- **Pendências da POO-03 resolvidas.** Uma classe chamada `This` ou `THIS`, usada antes de ser declarada, não dá mais `grafia invalida`: a mensagem fala da `CLASS`. A frase de [poo-03.md](poo-03.md) sobre a numeração das fichas foi corrigida.
- **VS Code real.** O teste **não foi executado nesta entrega**: a rede do ambiente não permite baixar o VS Code. O realce de `EXTENDS` e `SUPER` foi conferido em qa/test-tools.js.
- **Revisão cruzada por IA.** Um agente diferente do autor revisou `b9cf701662dc2d42b9f60b0ec647cc0c93c2da1d` e não achou bloqueantes. Os achados I1 a I3 e M1 a M6 foram corrigidos, com 23 verificações novas, e a campanha foi refeita. Na segunda rodada, o agente aprovou `51c60783b12bec27aa021d34a21e03540da63815`. Depois disso, o compilador, o runtime e o editor não mudaram: só um teste passou para um grupo próprio. Não é uma revisão humana.
- **Expectativas corrigidas na revisão.** Três casos novos desta entrega, `em-struct`, `super-em-expressao` e `super-sem-parenteses`, esperavam uma mensagem diferente da tabela do contrato ou falsa. Nenhum deles existe na base.
- **Pendências menores, só de mensagem em programas inválidos.** Com `--check-all`, o erro de um `SUPER(...)` tardio pode aparecer duas vezes quando a lista chega ao limite de 20. Em programa com uma classe chamada `SUPER`, um `SUPER(...)` tardio dentro de expressão dá `nome de CLASS nao e um valor: SUPER`.

Não se aplicam tolerância numérica e convergência, pois a entrega não acrescenta operações. As marcas de underflow dos blocos da base e da derivada foram testadas em callbacks numéricos.
