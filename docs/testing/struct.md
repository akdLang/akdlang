# STRUCT · Evidências

Base `7ecf09c`, com 7.160 verificações em 346 cenários. A compilação isolada de `e56a992301a1f68dbeff913d7959095f4d14f284` produziu as [capturas](evidencias/struct.jsonl) de CT-7161 a CT-7293. O [catálogo](README.md#struct) passa a 7.293 verificações em 354 cenários. Consulte a [rastreabilidade](evidencias/rastreabilidade.tsv) e o [contrato](../STRUCT.md).

| Cenário | Casos | Objetivo |
|---|---:|---|
| CEN-347 | 13 | Campos de cada tipo, valores padrão, cópia na declaração e na atribuição, troca e laço |
| CEN-348 | 10 | STRUCT interna, alias, ordem de declaração, limite de 8.192 campos e memória local |
| CEN-349 | 15 | Parâmetro e retorno por cópia, chamadas aninhadas, recursão, laço, coletor e estrutura grande |
| CEN-350 | 9 | Atribuição composta, `++`, `Scn`, `Fcc_READLINE`, comparação, FOR, SWITCH e overflow em campos |
| CEN-351 | 11 | Marca de underflow em callbacks numéricos, por campo e por forma de cópia |
| CEN-352 | 28 | Declaração vazia, tipos de campo, nomes repetidos ou reservados, delimitadores e ordem |
| CEN-353 | 37 | Campo inexistente, tipos incompatíveis, operações na estrutura inteira e retorno obrigatório |
| CEN-354 | 10 | Diagnósticos, correções, sugestão e navegação de campos, depurador e snippet |

Os valores esperados derivam das regras aprovadas, em [qa/structs.py](../../qa/structs.py). Nos casos de underflow, a perda vem de `Fcc_DERIV`, como nos casos de [conversões](conversions.md), e cada caso com a marca tem um par que lê o campo sem ela.

Nenhum teste ou valor esperado anterior mudou. O teste de snippets passou a posicionar `STRUCT` antes da função principal, como já fazia com `ENUM`.

| Cobertura | Base | STRUCT |
|---|---:|---:|
| akdlangc.cpp, linhas | 100,00% | 100,00% |
| akdlangc.cpp, branches | 63,00% | 63,45% |
| runtime.c, linhas | 98,78% | 98,78% |
| runtime.c, branches | 88,20% | 88,34% |

A medição de cobertura ganhou uma verificação fora da contagem do catálogo, que confere os campos no depurador nativo e a omissão de caminhos com mais de 255 bytes.

Não se aplicam tolerância numérica e convergência, pois a entrega não acrescenta operações matemáticas. Conforme a estratégia da Alpha, não houve campanha combinatória. Ficam para a Beta fuzzing das novas construções e desempenho da cópia de estruturas grandes.
