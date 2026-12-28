# POO-02 · Evidências

Compilação isolada de `a76890d`, com 9.158 verificações antes desta entrega. As [capturas](evidence/poo-02.jsonl) vão de CT-9159 a CT-9366. O [catálogo](README.md#poo-02) passa a 9.366 verificações em 465 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-454](scenarios/CEN-454.md) · Objetos | 15 | Criação com NEW |
| [CEN-455](scenarios/CEN-455.md) · Objetos | 25 | Leitura e escrita de atributos, com marcas de underflow |
| [CEN-456](scenarios/CEN-456.md) · Objetos | 6 | Isolamento entre instâncias |
| [CEN-457](scenarios/CEN-457.md) · Objetos | 13 | Identidade e referências compartilhadas |
| [CEN-458](scenarios/CEN-458.md) · Objetos | 19 | Referências nulas |
| [CEN-459](scenarios/CEN-459.md) · Objetos | 73 | Tipos incompatíveis e usos recusados |
| [CEN-460](scenarios/CEN-460.md) · Objetos | 11 | Coletor de memória |
| [CEN-461](scenarios/CEN-461.md) · Objetos | 8 | Classes de arquivos importados |
| [CEN-462](scenarios/CEN-462.md) · Editor | 17 | Objetos em diagnósticos, sugestões, realce, snippet e depurador |
| [CEN-463](scenarios/CEN-463.md) · Objetos | 2 | Tamanho, marcas, ciclos e limite no runtime |
| [CEN-464](scenarios/CEN-464.md) · Idiomas | 1 | Mensagens de objetos nos sete idiomas |
| [CEN-465](scenarios/CEN-465.md) · Objetos | 18 | Contadores do coletor, ciclos abandonados e limites de memória |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 100,00% | 100,00% |
| akdlangc.cpp branches | 79,82% | 80,30% |
| runtime.c linhas | 99,38% | 99,38% |
| runtime.c branches | 97,09% | 97,09% |

Os valores esperados derivam das regras aprovadas, no [contrato](../POO-02.md), e estão em [qa/objects.py](../../qa/objects.py). A suíte também roda inteira com `AKDLANG_GC_STRESS=1`.

## Expectativas da POO-01 que mudaram

Todas em [qa/classes.py](../../qa/classes.py), com o nome e o ID preservados. As fichas antigas registram o resultado da campanha da POO-01 e não mudaram. Nenhum teste foi retirado, e nenhum valor esperado fora da `CLASS` mudou.

| Casos | Antes | Agora | Motivo |
|---|---|---|---|
| CLASS448 `palavras-livres-em-enum`, CLASS449 `alias-declarado-em-case` | Usavam `NEW` como nome livre | Usam `PRIVATE`, com o mesmo resultado | D2: `NEW` é reservada |
| CLASS448 `live-posterior-de-nome-livre-NEW` | Aceito | `nome de STRUCT invalido ou reservado: NEW` | D2, incompatibilidade aprovada |
| CLASS449 `tipo-File`, `-Complex`, `-BigInt`, `-BigRat`, `-Matrix`, `-Vector` | Lista de tipos até `LIVE STRUCT` | A lista termina em `ou CLASS` | D3 |
| CLASS450 `variavel`, `variavel-com-new`, `parametro`, `parametro-ref`, `fback`, `definition`, `atributo`, `atributo-do-proprio-tipo`, `atributo-de-classe-posterior`; CLASS451 `variavel-de-classe-importada` | `tipo CLASS ainda nao e aceito` | Aceitos | D1, D3 e D4 |
| CLASS450 `retorno`, `campo-de-struct` | `tipo CLASS ainda nao e aceito` | Recusados pela regra comum: falta `ret`, e `STRUCT` não aceita classe | D4 e limites do contrato |
| CLASS450 `new-em-expressao`, `new-em-instrucao`, `new-sem-classe` | `NEW ainda nao e aceito` | Recusados pelo motivo próprio: `Psh` de objeto, objeto não guardado, `NEW` sem classe | `NEW` existe |
| CLASS450 `nome-em-expressao`, `nome-em-case`, `nome-em-case-char`, `nome-em-case-enum`, `definition-antes-da-classe` | `tipo CLASS ainda nao e aceito` | `nome de CLASS nao e um valor` e `CLASS precisa ser declarada antes deste uso` | O texto antigo ficou falso |
| CLASS450 `nome-em-instrucao` | `tipo CLASS ainda nao e aceito` | `identificador esperado: $VR_` | O nome inicia uma declaração |

São 30 casos. No editor, `CLASS variable` deixou de ser erro. Em qa/test-idiomas.py, um dos 16 textos do grupo da `CLASS` foi trocado, porque a mensagem C242 saiu.

## Outras verificações

- **Preservação.** 8.453 programas da suíte que não são dos grupos `CLASS`, 1.478 deles recusados, deram o mesmo código e as mesmas mensagens no compilador da base e no desta entrega.
- **Memória.** [qa/test-memory.py](../../qa/test-memory.py) ganhou 10 cenários `objeto_*`, com os contadores do coletor: abandono, ciclos, anel de 300 objetos, lista de 200 mil e limite de 64 MiB. As fichas estão no CEN-465.
- **Falta de memória no compilador.** O teste passou a compilar também os programas dos grupos 454 a 460.
- **Gerador do catálogo.** Passou a reconhecer os grupos desta entrega e os testes de memória. O validador não foi alterado.
- **VS Code real.** [interface.js](../../extension/tests/interface.js) passou a conferir o realce de `NEW`, mas **não foi executado nesta entrega**: a rede do ambiente não permite baixar o VS Code. O realce foi conferido em qa/test-tools.js.

Não se aplicam tolerância numérica e convergência, pois a entrega não acrescenta operações. As marcas de underflow dos atributos foram testadas em callbacks numéricos, com 1, 8 e 9 atributos.
