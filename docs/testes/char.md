# Validação de Char

Base `8d18a1a` com 6.053 verificações e 284 cenários. Os CT-6054…6229 acrescentam 174 programas, um caso do editor e um caso instrumentado. A execução de referência dos programas sobre Byte teve 157 falhas e 17 aprovações por rejeições já existentes. Em `cafdd7c` os 174 passaram. Os oráculos de entrada e saída usam hexadecimal para preservar NUL, bytes inválidos e espaços. Toda compilação negativa exige código 1, ausência do executável e diagnóstico do compilador. As fichas indicam os fragmentos adicionais exigidos. O hexadecimal preserva o conteúdo original, inclusive espaços finais omitidos na visualização.

A [matriz](char-matriz.tsv) reúne 468 combinações anteriores e 78 novas. Cada contexto ganha quatorze origens com destino Char e doze destinos anteriores com origem Char, contando NULL somente na origem. Apenas as três identidades Char são aceitas entre as novas combinações. [CEN-291](cenarios/CEN-291.md) exige diagnóstico para underflow propagado por retorno, condição ou Str e aceita sobrescrita limpa.

## Campanha complementar

Após `./build.sh`, executar `python3 qa/char-audit.py` e repetir com `AKADE_GC_STRESS=1`. A [captura](evidencias/char-audit.jsonl) registra 1.112.064 escalares por modo e 4.382.592 bytes por fluxo. O programa compara cada ordinal e o Python compara a saída UTF-8 inteira. Essas execuções não aumentam o total obrigatório.

Medianas locais em ms para um milhão de iterações, incluindo início do processo, módulo 256, conversão e soma, com três aquecimentos e quinze repetições em ordem rotativa.

| Modo | Int | Byte | Char |
|---|---:|---:|---:|
| Normal | 27,204 | 30,154 | 30,823 |
| GC forçado | 19,412 | 21,710 | 22,622 |

As campanhas ocorreram em momentos distintos sob carga variável. Os tempos não isolam o custo do GC. O caminho escalar dispensa alocação e o codec usa até quatro bytes por escalar. A conversão para Str aloca memória. O teste sanitizado percorre o domínio e verifica o saldo final do GC.

A medição do depurador acrescenta leitura de Char, visualização do escalar, dos bytes de Str e do ordinal em Vector. O arquivo `char_utf8.h` tem relatório gcov próprio, separado das métricas históricas de `akadec.cpp` e `runtime.c`.
