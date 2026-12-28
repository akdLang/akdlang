# POO-04 — decisões de acesso

A [campanha 52159212226](https://github.com/thiagoalanjs/akdlang/actions/runs/52159212226)
comparou a base a1728e0 com 28126cd. A métrica **akdlangc.cpp branches**
passou de 80,77% para 80,74% (queda de 0,03 ponto percentual).
As linhas do compilador ficaram em 100%. O runtime permaneceu com
99,38% de linhas e 97,09% de branches.

Os caminhos novos incluem os testes de curto-circuito na leitura dos três
modificadores, a busca da classe declarante em checkAccess, o acesso por
uma derivada e a validação de OVRD. O risco mais importante é conceder
acesso privado indevido por uma referência, SUPER ou um módulo.
CEN-513 exercita o bloqueio dessas operações, a passagem por REF,
a leitura autorizada e o despacho virtual protegido. CLASS451 cobre
a fronteira entre módulos. O relatório agregado não atribui a diferença
a uma condição individual.

A primeira execução também identificou um teste do editor que ainda
esperava recusa da declaração PRIVATE. O caso agora exige a recusa
no uso externo e verifica a posição do atributo. Não foi reduzido
nenhum limite de validação. O risco residual inclui combinações de
erros de sintaxe e modificadores. A aceitação depende da revisão cruzada
e de nova execução completa.
