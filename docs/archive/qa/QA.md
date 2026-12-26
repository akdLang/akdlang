> Relatório da alpha.6.1, mantido como registro. Os resultados atuais estão no [catálogo de testes](../../testes/README.md).

# QA — Akade SE 0.1-alpha.6.1

Resultados desta execução em Linux x86-64, não no computador do usuário. A extensão VS Code 0.1.13 permanece inalterada.

| Suíte | Aprovados | Falhas |
|---|---:|---:|
| Regressão original | 40 | 0 |
| Suíte ampliada | 2167 | 0 |
| Diagnósticos | 25 | 0 |
| Integração de ferramentas (inclui DAP simulado) | 24 | 0 |
| Snippets e arquivos vazios | 20 | 0 |
| Novas verificações de memória (normal e stress) | 30 | 0 |
| Grupos de verificações do runtime com ASan/UBSan | 5 | 0 |
| Total de verificações agrupadas | 2311 | 0 |

Sete comparações adicionais confirmaram que o compilador alpha.6 anterior falhava por limites cumulativos nos mesmos programas que a alpha.6.1 executa com limite de espaço de endereçamento de 32 MiB. Dois testes anteriores que esperavam falha por limite cumulativo passaram a exigir sucesso; novos testes de recursão verificam que os limites para objetos realmente mantidos continuam ativos. A contagem não inclui repetições da suíte ampliada (2167/2167) e da suíte do editor (69/69) com `AKADE_GC_STRESS=1`, nem as sete comparações, nem a medição instrumentada de cobertura. Os cinco grupos sanitizados incluem 20 mil iterações de alocação e coleta de GMP, sem alertas de ASan/UBSan/LeakSanitizer. O harness sanitizado é C direto com raízes simuladas e não executa os ELFs gerados; os testes nativos verificam a integração com a pilha real. GMP/libc não foram reconstruídos com sanitizers.

## Resultados exemplares

- 100 mil somas BigInt: resultado 100000, 100002 alocações, 99838 coletadas durante a execução, pico de 4128 bytes de payload dos objetos rastreados.
- 10 mil matrizes 90×90: resultado 1 na diagonal, 9995 objetos recolhidos, pico de 1166688 bytes de payload.
- 10 mil vetores de 8192 elementos, 25 mil operações BigRat, 25 mil complexos, 100 mil concatenações, 70 mil linhas de arquivo: sucesso sob 32 MiB de espaço de endereçamento.
- 50 mil operações com BigInt de 8193 bits e 50 mil com BigRat de denominador de 8193 bits: sucesso sob 32 MiB de espaço de endereçamento.

Payload não é RAM total e exclui armazenamento interno GMP, metadados, buffers, pilha e alocador. O limite de espaço de endereçamento é uma restrição de teste, não uma medição de RSS.

## Cobertura GCOV — suíte normal, regressão e memória

| Arquivo | Linhas | Branches executados | Branches percorridos pelo menos uma vez | Chamadas |
|---|---:|---:|---:|---:|
| akadec.cpp | 94,74% | 82,90% | 53,12% | 72,29% |
| runtime.c | 90,36% | 90,67% | 78,27% | 82,33% |

A meta de 80% de branches efetivos do compilador permanece pendente. A cobertura mede o código C/C++ do compilador e runtime, não o código gerado, GMP, libm, nem todos os caminhos de debug/Node. Comparação entre versões não é estritamente equivalente (código e suítes mudaram). Relatórios atuais em qa-results/cobertura e históricos com sufixo -anterior. Limitações: coleta conservadora experimental, memória temporária da GMP não contabilizada no payload, sem proteção geral contra estouro de pilha, sem auditoria independente e sem validação da GUI VS Code. Não é versão de produção. Ver README.

## Reproduzir

```sh
./testar-completo.sh
./testar-ferramentas.sh
./testar-memoria.sh
./testar-memoria-sanitizada.sh
./medir-cobertura.sh
# Opcional, requer binário anterior:
./testar-memoria.sh --baseline /caminho/alpha6/akadec
```

Os logs TESTES-alpha6.1-* correspondem a esta execução. Os anteriores são históricos. Python, Node, GCC, GMP-dev e sanitizers são necessários apenas para os respectivos testes/rebuild, não para compilar/executar Akade com o binário distribuído.
