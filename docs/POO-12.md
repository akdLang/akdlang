# POO-12 — Chamadas de métodos

Métodos comuns e construtores aceitam alternativas com quantidades de
argumentos diferentes na mesma classe. A chamada seleciona uma alternativa
pela quantidade e verifica os tipos normalmente. Não há seleção por tipo
com a mesma quantidade, nem sobrecarga de métodos virtuais ou de contratos.

A chamada `NEW A(9).Fcc_SELF().Fcc_VALOR()` mantém cada resultado em
uma referência temporária e verifica NULL antes da próxima chamada.
Acesso direto a campos de temporários continua exigindo uma variável.

Métodos STATIC com assinatura compatível podem ser argumentos FBACK
pela forma `Fcc_APLICAR(A.Fcc_DUPLO)`. Métodos ligados a uma instância
ainda não são suportados como FBACK.
