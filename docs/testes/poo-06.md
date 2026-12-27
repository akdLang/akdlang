# POO-06 · Evidências

Compilação isolada de `04d93317a9ed09e0ae33879eb2194213579221ab`, com 9.897 verificações antes desta entrega. As [capturas](evidencias/poo-06.jsonl) vão de CT-9898 a CT-10161. O [catálogo](README.md#poo-06) passa a 10.161 verificações em 510 cenários. Consulte a [rastreabilidade](evidencias/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-495](cenarios/CEN-495.md) · Polimorfismo | 19 | Versão escolhida pelo objeto |
| [CEN-496](cenarios/CEN-496.md) · Polimorfismo | 18 | Tipos de parâmetros e retornos |
| [CEN-497](cenarios/CEN-497.md) · Polimorfismo | 40 | Posições na tabela de métodos e hierarquias aleatórias |
| [CEN-498](cenarios/CEN-498.md) · Polimorfismo | 7 | Chamada da base com SUPER |
| [CEN-499](cenarios/CEN-499.md) · Polimorfismo | 6 | Métodos virtuais nos construtores |
| [CEN-500](cenarios/CEN-500.md) · Polimorfismo | 9 | Classes e métodos abstratos e finais |
| [CEN-501](cenarios/CEN-501.md) · Polimorfismo | 5 | Ordem de avaliação e objeto NULL |
| [CEN-502](cenarios/CEN-502.md) · Polimorfismo | 4 | Coletor de memória |
| [CEN-503](cenarios/CEN-503.md) · Polimorfismo | 19 | Marcas de underflow na versão executada |
| [CEN-504](cenarios/CEN-504.md) · Polimorfismo | 7 | Classes de arquivos importados |
| [CEN-505](cenarios/CEN-505.md) · Polimorfismo | 76 | Usos recusados |
| [CEN-506](cenarios/CEN-506.md) · Polimorfismo | 19 | Palavras novas como nomes do programa |
| [CEN-507](cenarios/CEN-507.md) · Editor | 24 | Polimorfismo em diagnósticos, sugestões, realce, snippet e depurador |
| [CEN-508](cenarios/CEN-508.md) · Idiomas | 1 | Mensagens de polimorfismo nos sete idiomas |
| [CEN-509](cenarios/CEN-509.md) · Polimorfismo | 9 | Contadores do coletor |
| [CEN-510](cenarios/CEN-510.md) · Polimorfismo | 1 | Métodos recusados junto de outros erros |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 100,00% | 100,00% |
| akdlangc.cpp branches | 80,73% | 80,73% |
| runtime.c linhas | 99,38% | 99,38% |
| runtime.c branches | 97,09% | 97,09% |

Os valores esperados derivam das regras aprovadas, no [contrato](../POO-06.md), e estão em [qa/polymorphism.py](../../qa/polymorphism.py). A suíte também roda inteira com `AKDLANG_GC_STRESS=1`.

## Expectativas das partes anteriores que mudaram

São 13 casos, em [qa/classes.py](../../qa/classes.py) e [qa/inheritance.py](../../qa/inheritance.py), todos com o nome, o ID e o programa preservados. As fichas antigas registram o resultado das campanhas anteriores e não mudaram. Antes, cada um esperava `... ainda nao e aceito nesta versao`. O contrato implementa essas palavras. Nenhum teste foi retirado.

| Caso | Agora |
|---|---|
| CLASS450 `classe-abstrata`, CLASS489 `futura-virt` e `super-com-metodo` | Aceito |
| CLASS450 `public-virtual`, CLASS489 `futura-virtual` | `grafia invalida: VIRTUAL; use VIRT` |
| CLASS450 `public-override`, CLASS489 `futura-override` | `grafia invalida: OVERRIDE; use OVRD` |
| CLASS450 `public-abstract`, CLASS489 `futura-abstract` | `metodo ABSTRACT exige ABSTRACT CLASS` |
| CLASS450 `public-final`, CLASS489 `futura-final` | `FINAL em metodo exige OVRD` |
| CLASS489 `futura-ovrd` | `OVRD sem metodo VIRT ou ABSTRACT na base` |
| CLASS489 `super-com-metodo-em-expressao` | `chamada VOID sem valor: use como instrucao`, pois o método da base é `VOID` |

## Outras verificações

- **Preservação.** Os 9.377 programas da campanha da POO-05, 1.989 deles recusados, foram compilados com o compilador da base e com o desta entrega. Só os 13 casos acima mudaram: os outros deram o mesmo binário, byte a byte, e as mesmas mensagens. O runtime não foi alterado.
- **Hierarquias aleatórias.** 30 programas gerados fazem parte da suíte, no CEN-497. Outros 1.500 foram comparados com o mesmo modelo em Python, cada um em código comum e dentro de um callback numérico, no modo normal e com `AKDLANG_GC_STRESS=1`. Nenhum divergiu.
- **Defeitos injetados.** O compilador recebeu 14 defeitos, um por vez, como posição errada na tabela, versão comum no lugar da que acompanha a perda de precisão, `SUPER.` pela tabela e sete recusas desligadas ou enfraquecidas. Os casos de qa/polymorphism.py acusaram todos. Não faz parte da suíte.
- **Fontes corrompidas.** 5.000 programas com uma palavra retirada, repetida ou acrescentada passaram por `--check`, `--check-all` e `--check-editor`. O compilador aceitou ou apontou um erro em todos, sem falha interna. Não faz parte da suíte.
- **Memória.** [qa/test-memory.py](../../qa/test-memory.py) ganhou 5 cenários `polimorfismo_*`, com os contadores do coletor. As fichas estão no CEN-509.
- **Falta de memória no compilador.** O teste passou a compilar também os programas de qa/polymorphism.py.
- **Mensagem fora da proposta.** `ABSTRACT` ou `FINAL` em função comum dá `FINAL apenas em CLASS ou metodo de CLASS` (C299). A tabela do contrato aprovada não tinha essa linha, que foi acrescentada.
- **Gerador do catálogo.** Passou a reconhecer os grupos desta entrega. O validador não foi alterado.
- **MongoDB.** O servidor dos testes foi o `mongod` 8.0.40 da mesma imagem fixada no workflow, com os digests conferidos.
- **VS Code real.** O teste **não foi executado nesta entrega**: a rede do ambiente não permite baixar o VS Code. O realce das palavras novas foi conferido em qa/test-tools.js.
- **Revisão.** Esta entrega ainda não passou por revisão cruzada nem por revisão humana.
- **Pendências menores da POO-05, só de mensagem em programas inválidos.** Continuam: com `--check-all`, o erro de um `SUPER(...)` tardio pode aparecer duas vezes quando a lista chega ao limite de 20, e em programa com uma classe chamada `SUPER`, um `SUPER(...)` tardio dentro de expressão dá `nome de CLASS nao e um valor: SUPER`.

Não se aplicam tolerância numérica e convergência, pois a entrega não acrescenta operações. As marcas de underflow foram testadas em callbacks numéricos, com a perda em versões diferentes do mesmo método.
