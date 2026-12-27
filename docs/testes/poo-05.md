# POO-05 · Evidências

Compilação isolada de `69e83174fdbad42116641aecb5f5ae2ea35bb386`, com 9.605 verificações antes desta entrega. As [capturas](evidencias/poo-05.jsonl) vão de CT-9606 a CT-9874. O [catálogo](README.md#poo-05) passa a 9.874 verificações em 493 cenários. Consulte a [rastreabilidade](evidencias/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-480](cenarios/CEN-480.md) · Herança | 36 | Atributos herdados |
| [CEN-481](cenarios/CEN-481.md) · Herança | 18 | Métodos herdados |
| [CEN-482](cenarios/CEN-482.md) · Herança | 16 | Compatibilidade entre ancestral e derivada, e identidade |
| [CEN-483](cenarios/CEN-483.md) · Herança | 20 | Construção com SUPER |
| [CEN-484](cenarios/CEN-484.md) · Herança | 5 | Nomes iguais em classes irmãs, funções e bibliotecas |
| [CEN-485](cenarios/CEN-485.md) · Herança | 3 | Isolamento entre objetos |
| [CEN-486](cenarios/CEN-486.md) · Herança | 6 | Coletor de memória |
| [CEN-487](cenarios/CEN-487.md) · Herança | 26 | Marcas de underflow nos blocos da base e da derivada |
| [CEN-488](cenarios/CEN-488.md) · Herança | 11 | Classes de arquivos importados |
| [CEN-489](cenarios/CEN-489.md) · Herança | 78 | Usos recusados |
| [CEN-490](cenarios/CEN-490.md) · Herança | 19 | Palavras novas como nomes do programa |
| [CEN-491](cenarios/CEN-491.md) · Editor | 20 | Herança em diagnósticos, sugestões, realce, snippet e depurador |
| [CEN-492](cenarios/CEN-492.md) · Idiomas | 1 | Mensagens de herança nos sete idiomas |
| [CEN-493](cenarios/CEN-493.md) · Herança | 10 | Contadores do coletor e limite de memória |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 100,00% | 100,00% |
| akdlangc.cpp branches | 80,50% | 80,76% |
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
- **Revisão cruzada.** Ainda não foi feita quando estas evidências foram geradas.

Não se aplicam tolerância numérica e convergência, pois a entrega não acrescenta operações. As marcas de underflow dos blocos da base e da derivada foram testadas em callbacks numéricos.
