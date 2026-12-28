# Void e migração de diretórios

A [campanha anterior](https://github.com/thiagoalanjs/akdlang/actions/runs/52220602451)
registrou akdlangc.cpp linhas em 99,96%, akdlangc.cpp branches em 79,29%,
runtime.c linhas em 99,39% e runtime.c branches em 96,90%. Os números
da nova versão serão comparados pelo gate em cada integração.

O compilador verifica a grafia antiga antes de resolver tipos. A validação
de nomes continua reservando VOID para impedir que um alias mascare uma
declaração antiga. Os quatro casos uppercase-void em qa/test-declarations.py
exercitam a rejeição em função, método, interface e FBACK pelos modos de
compilação e diagnóstico. Os testes existentes de Void verificam retorno,
argumentos, rejeição de uso como valor e literal intacto. A emissão do
retorno e o GC não mudaram. A combinação de erros na mesma declaração
ainda pode antecipar outro diagnóstico.

Os IDs de QA VOID e os rótulos de resultados históricos foram mantidos.
O índice e a matriz usam os novos caminhos. A comparação de identidades e
a coleta de cobertura também consultam os diretórios antigos na revisão
base durante a transição. Os arquivos de capturas de versões anteriores
preservam a grafia das execuções originais.
