# CORE-004 · O4 · Evidências

Base `550314eee250b5ad216556ed614bb8d46d1f505b`, com 6.591 verificações em 317 cenários. A compilação isolada de `9bd03290ca31f1de6ced9899d88ddf58e80cf4b7` produziu as [capturas](evidencias/literals.jsonl) de CT-6592 a CT-6741. O [catálogo](README.md#o4) passa a 6.741 verificações em 322 cenários. Consulte a [rastreabilidade](evidencias/rastreabilidade.tsv).

O primeiro ensaio de `b842b74` no compilador anterior teve 139 falhas em 145 casos de linguagem. As seis rejeições já aceitas pelo teste protegiam as dimensões e as conversões implícitas. Os cinco novos controles de editor também falharam. A implementação passou nos 150 casos.

| Cenário | Casos | Objetivo |
|---|---:|---|
| CEN-318 | 80 | Comparar 19 inteiros por prefixo mais quatro controles de zeros à esquerda com o valor decimal de referência |
| CEN-319 | 35 | Conferir magnitude máxima, primeiro excesso e grafias inválidas |
| CEN-320 | 20 | Combinar com aritmética, tipos, aliases, chamadas, índices, laços, comentários e texto |
| CEN-321 | 10 | Preservar as restrições de tipos e dimensões e a fase dos erros de execução |
| CEN-322 | 5 | Conferir diagnósticos, posição após caracteres Unicode e extensão do token no editor |

Como controle adicional, 512 pares confrontaram os literais da entrega com programas decimais no compilador anterior. A referência usou inteiros Python de precisão arbitrária e o mesmo caminho e linha de origem. Saída e SHA-256 do executável local coincidiram em cada par. Outros 128 valores acima do limite foram rejeitados na verificação estruturada. Os 640 controles não aumentam a contagem oficial e não estabelecem reprodutibilidade entre ambientes. TECH-006 segue aberta.

Execute `./build.sh`, `python3 qa/suite.py --seed 20261215` e `node qa/test-diagnostics.js ./akadec`. Para o gate completo use `bash .github/qa/executar.sh 550314e /tmp/gate-o4` em um checkout com o catálogo e com destino inexistente.
