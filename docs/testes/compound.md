# CORE-004 · Validação de O3

Base `c05521a36c2127210049749c6f237accebe043d4` com 6.435 verificações em 310 cenários. A revisão `2c8a093174a6eb56d920b78cc33d56504411063a` foi compilada de uma exportação Git para produzir as [156 capturas](evidencias/compound.jsonl). O [catálogo](README.md#o3) soma 6.591 verificações em 317 cenários. CT-6436 a CT-6591 estão ligados ao [código automatizado](../../qa/compound.py) e ao [mapa de evidências](evidencias/rastreabilidade.tsv).

- CEN-311 cobre 6 operadores × 3 destinos × 5 origens, com respostas fixas para 6 e 2 ou 6 e TRUE. Há 12 rejeições de resto envolvendo Float ou Double e 78 operações válidas.
- CEN-312 a 315 cobrem conversões, índices, aliases, FOR, erros estáticos, exceções e efeitos observáveis. Em snapshot, a impressão R ocorre uma vez e a célula termina em 6.
- CEN-316 e 317 distinguem a política conservadora de underflow direto e a propagação seletiva no retorno da AKFLUX.

## Histórico do oráculo

Os primeiros 146 testes de `fbaa07d` contra o compilador da base produziram 145 falhas. O único controle aprovado foi a rejeição do operador separado. No primeiro protótipo, 143 passaram. Os três casos novos uf-discard, uf-overwrite e uf-other-cell esperavam incorretamente sucesso para um zero após underflow direto na mesma amostra. Na base, os três programas com atribuição simples produziram código 2 e diagnóstico de underflow. A [política de AKSOLVER](../../AKSOLVER.md) prevê esse comportamento. O oráculo desses três testes foi corrigido com essa referência. Os dez controles adicionais de CEN-317 isolam a marca de uma operação aninhada, incluindo os descartes e as sobrescritas válidas. Nenhuma expectativa histórica foi modificada.

Para reproduzir, use `./build.sh` e `python3 qa/suite.py --seed 20261215`. Localize os registros CMP311 a CMP317. Para o gate completo em um checkout que inclua o catálogo, execute `bash .github/qa/executar.sh c05521a /tmp/gate-o3` com destino inexistente.
