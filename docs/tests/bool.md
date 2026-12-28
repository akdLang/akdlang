# CORE-003 · Primeira entrega · Bool

Os cenários [263 a 271](README.md#bool) abrangem 20 controles legados, 396 transferências de tipo, 17 usos e operadores, 18 condições numéricas, 13 diagnósticos, 14 avaliações de underflow e um teste de integração do editor. Os 479 casos se somam às 5.412 verificações de referência. O [contrato](../CORE-003-BOOL.md) contém um exemplo completo.

A reprodução direta de underflow com retorno zero na mesma amostra exige diagnóstico conservador mesmo ao descartar a variável. A versão Int de referência devolveu código 2 nos três controles de descarte, sobrescrita e curto-circuito locais. A versão com derivação aninhada isola as flags. Nela, o resultado independente pode continuar limpo. O [cenário 270](scenarios/CEN-270.md) separa os dois contextos.

## Cobertura do depurador

Em `7c68cb3` as 5.891 verificações passaram, mas o gate bloqueou a redução de 97,79% para 97,71% de linhas e de 86,02% para 85,98% de branches no runtime. O gcov registrou zero chamadas de `ak_debug_point` em ambas as revisões. O tratamento de Bool no depurador acrescentou uma linha e dois branches fora da medição original. O teste do adaptador usava um binário sem instrumentação.

A medição complementar em [medir-cobertura.sh](../../medir-cobertura.sh) compila com `--debug`, envia cinco comandos pelo descritor 3 e captura o descritor 4 até saída normal. Exige os eventos de `$VR_B` com etiqueta 11 e valores 0 e 1, além de saída 1. O arquivo `debug.events` preserva as paradas. Esta sondagem integra a medição de cobertura, sem duplicar o CT de editor no total obrigatório. A comparação com a base deve considerar a ampliação do conjunto instrumentado.
