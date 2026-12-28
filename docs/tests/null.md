# NULL · T05 · Cobertura do contrato de File

[Mapa das 79 sondagens e dos oito casos adicionais](null-mapa.tsv) · [Capturas individuais](evidence/null.jsonl) · [Contrato](../CORE-003-NULL.md)

Base `14aeb66` com 6.297 verificações e 300 cenários. O mesmo compilador de VOID foi reutilizado porque os fontes do compilador e do runtime não mudaram. As 46 verificações adicionais são CT-6298 a CT-6343. O catálogo passa a 6.343 verificações e 304 cenários. As execuções com GC forçado não aumentam a contagem.

## Como foram eliminadas duplicidades

As 39 combinações de origem NULL continuam nas suítes originais. São 13 destinos em três contextos, com apenas as três aceitações para File. Entre as 40 sondagens complementares, [CT-5834](scenarios/CEN-267.md#ct-5834) já verifica File padrão igual a NULL e [CT-0363](scenarios/CEN-014.md#ct-0363) já verifica leitura por cópia após fechamento. Restaram 38 incorporações. Os oito casos adicionais exercitam reinicialização em laço, parâmetro File de procedimento VOID, fechamento de NULL literal, cópia obsoleta após reabertura, File como condição, tentativa de declarar NULL como tipo e duas formas proibidas de EMPTY.

| Cenário | Novos casos | Critério |
|---|---:|---|
| [CEN-301](scenarios/CEN-301.md) | 15 | Igualdade e desigualdade produzem Bool e distinguem duas aberturas |
| [CEN-302](scenarios/CEN-302.md) | 8 | Identidade, passagem por valor, retorno, nova declaração, reabertura |
| [CEN-303](scenarios/CEN-303.md) | 11 | Diagnóstico de recurso inválido sem alteração do arquivo |
| [CEN-304](scenarios/CEN-304.md) | 12 | Rejeição estática de conversões e contextos proibidos |

Cada caso usa um diretório temporário novo com `fixture` contendo os bytes `61 62 63`. O executor confere o conteúdo após as execuções. Entradas de compilação negativa exigem código 1, ausência de executável e o diagnóstico especificado. Os oráculos de stdout, status e diagnóstico são definidos no [teste](../../qa/null.py). A captura inicial foi feita no commit de testes e é comparável à revisão documentada pela invariância das entradas e dos fontes de execução.

Para reproduzir o gate da revisão consolidada, execute `bash .github/qa/executar.sh 14aeb66 /tmp/gate-null` com diretório de saída novo. Os testes tratam recursos locais e erros especificados em T05. Não há novos contratos para outros tipos ou novas APIs de arquivo.
