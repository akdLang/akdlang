# POO-11 — Identificação e conversão segura

`$VR_A is B` produz Bool. O resultado é verdadeiro para uma instância
de B, uma classe derivada ou uma implementação do contrato B.
`$VR_A as B` preserva a referência e retorna NULL quando a instância não
é compatível. Com uma referência nula, is retorna FALSE e as retorna NULL.

A expressão à esquerda é avaliada uma vez. A comparação usa o descritor
da instância. A implementação gera uma comparação por classe concreta
compatível no programa. Não há cópia do objeto. Use parênteses para
explicitar a precedência, por exemplo `IF !($VR_A is B) ::`.
