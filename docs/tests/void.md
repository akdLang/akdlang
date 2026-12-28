# CORE-003 · Validação de VOID

A base `3996323` contém 6.229 verificações em 294 cenários. Os [68 casos adicionais](README.md#void) incluem 67 programas e um teste do editor, com fichas de CT-6230 a CT-6297. As [capturas](evidence/void.jsonl) usam a implementação `11227c6`. A matriz continua com 546 combinações de valores.

Na execução isolada dos novos programas, a base falhou nos 67 casos. Isso inclui diagnósticos antigos que rejeitavam a sintaxe sem identificar a regra de retorno. No compilador com VOID, os 67 passaram em modo normal e com `AKADE_GC_STRESS=1`. A suíte ampliada completa aprovou 6.103 programas na captura. Códigos de saída, diagnósticos, stdout e stderr estão registrados por caso. Uma cadeia vazia indica fluxo sem bytes.

| Cenário | Casos | Critério |
|---|---:|---|
| [CEN-295](scenarios/CEN-295.md) | 15 | Efeitos, ordem dos argumentos, recursão, saída antecipada e epílogos legados |
| [CEN-296](scenarios/CEN-296.md) | 5 | 200.000 chamadas com seis argumentos, temporários Str e mutações em Vector e Matrix |
| [CEN-297](scenarios/CEN-297.md) | 14 | Rejeição da chamada em posição de valor, inclusive sob curto-circuito |
| [CEN-298](scenarios/CEN-298.md) | 25 | Declaração, aridade, entrada do programa e retornos inválidos |
| [CEN-299](scenarios/CEN-299.md) | 8 | Assinaturas de callbacks, marcas em células, descarte, sobrescrita e controle |
| [CEN-300](scenarios/CEN-300.md) | 1 | Símbolos, tipo do parâmetro e conclusão no editor |

## Medição de cobertura

A primeira medição de linhas do compilador foi de 97,69% frente a 97,73% na base. A separação do diagnóstico de instrução inválida em uma linha própria revelou um caminho sem execução direta. O script `medir-cobertura.sh` agora verifica a recuperação de quatro erros no mesmo arquivo via `--check-all`, com linha e mensagem exatas. Também confere no depurador que a saída é `AB!`, que o procedimento é chamado duas vezes e que as três paradas em Fcc_MAIN têm o mesmo quadro. Essas sondagens não aumentam o total de casos.

Para reproduzir o gate na revisão consolidada, executar `bash .github/qa/executar.sh 3996323 /tmp/gate-void` com um diretório de saída novo. Comparar os relatórios `cobertura-base` e `cobertura-pr`. Os sanitizers cobrem o harness histórico do runtime. Os programas VOID são exercitados pelo compilador AOT e pela campanha de GC forçado.
