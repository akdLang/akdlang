# akdLang · Byte · Verificação e desempenho

A revisão `a3a4cdc` adicionou os testes antes da implementação. Com o compilador reconstruído de `8d018e2`, 158 de 160 casos de linguagem falharam. Só passaram duas rejeições sintáticas já existentes (dimensão não literal e expressão ausente). Com o código de `2791824` passaram os mesmos 160, o teste do editor e o caso sanitizado. Os CTs 5892 a 6053 correspondem aos cenários 272 a 284. Consulte a [matriz](byte-matriz.tsv), as [capturas](evidencias/byte.jsonl) e o [contrato](../CORE-003-BYTE.md).

## Cobertura e causa da variação

Medições locais com GCC 13.3, Linux x86-64. A coluna intermediária usa o código de Byte com o script de cobertura anterior. A última inclui uma segunda execução do depurador instrumentado, mantendo a execução de Bool.

| Métrica | Base 8d018e2 | Byte sem sondagem própria | Byte com sondagem |
|---|---:|---:|---:|
| Compilador · linhas | 97,40% | 97,44% | 97,44% |
| Compilador · branches tomados | 56,82% | 56,97% | 56,97% |
| Runtime · linhas | 98,73% | 98,73% | 98,73% |
| Runtime · branches tomados | 86,83% | 86,81% | 86,86% |

Antes da alteração em [medir-cobertura.sh](../../medir-cobertura.sh), o gcov registrou 169 aceitações e nove rejeições em `ak_byte`. No despacho `ty==11 || ty==12`, a comparação com 12 nunca era verdadeira no executável instrumentado. O teste do editor usava o build comum. Essa lacuna diminuiu o percentual em 0,02 ponto. A nova execução envia cinco comandos ao depurador, exige os eventos de etiqueta 12 com zero na variável, 255 no parâmetro e 255 após o retorno, e valida stdout 255. O caminho antes ausente passou a ser tomado quatro vezes. Os quatro ramos da condição têm contadores positivos. Nenhum critério foi relaxado. A sondagem não é somada ao catálogo.

## Campanha complementar

Para reproduzir, compile a base e a revisão em cópias separadas, preservando os dois compiladores. Na revisão, execute `python3 qa/byte-audit.py ./akadec --base /caminho/do/akadec-base`. Sem `--base`, executa somente o domínio e os pares. [Código do oráculo](../../qa/byte-audit.py) · [Tempos brutos, tamanhos e hashes das saídas](evidencias/byte-bench.jsonl).

Os 256 inteiros válidos foram comparados linha a linha após construção, impressão e promoção para Int, Float e Double. Um programa AOT percorreu os 65.536 pares ordenados de 0 a 255. Python verificou soma, diferença, produto, seis relações e dois operadores lógicos em todos os pares. Nos 65.280 pares com divisor não nulo verificou também quociente e resto. Os casos de divisor zero, potência e falhas de domínio têm testes dirigidos. O escopo exaustivo não inclui potência em todos os pares. Nenhum desses percursos adicionais infla o total obrigatório.

## Benchmark comparativo

Medianas em milissegundos de processo completo, três aquecimentos e 15 medições por configuração com ordem rotativa. Cada repetição exige o total analítico indicado. A carga Int em ambas as revisões usa `i%256`. Byte usa `Byte(i%256)` em cada iteração e inclui o custo da validação. As três configurações usam o mesmo caminho de fonte. Não há garantia de ganho ou piora em outra máquina.

| Carga | Iterações | Soma esperada | Int base | Int atual | Byte atual | Byte vs. Int atual |
|---|---:|---:|---:|---:|---:|---:|
| Soma de valor + 1 | 2.000.000 | 256.991.808 | 20,786 | 20,910 | 22,187 | +6,10% |
| Função identidade | 1.000.000 | 127.493.856 | 15,236 | 15,158 | 16,554 | +9,21% |
| Comparação com 127 | 2.000.000 | 999.936 | 17,758 | 17,649 | 19,558 | +10,82% |

Nas cargas Int a variação observada entre as revisões foi +0,60%, −0,52% e −0,61%, respectivamente. Nas três cargas os executáveis Byte tiveram 52 bytes adicionais em relação à variante Int da mesma revisão. O slot permanece com oito bytes. O custo medido inclui construção em laço e não mede isoladamente o acesso a um Byte já validado. TECH-006 segue em aberto.
