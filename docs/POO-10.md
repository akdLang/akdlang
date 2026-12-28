# POO-10 — Membros da classe

[Sequência compartilhada](../examples/poo/estaticos.akdl) imprime 24.
Acesse métodos STATIC, campos STATIC e constantes CONST pelo nome da classe
declarante. A visibilidade continua obrigatória. Os métodos estáticos
não recebem this ou SUPER e não participam do despacho virtual.

O programa inicializa uma única vez os campos com zero ou o literal declarado.
CONST exige literal. Atribua a campos mutáveis com `Classe.$VR_CAMPO = valor;`.
A tabela comporta até 8192 campos e constantes no programa e o coletor
preserva referências guardadas nela. Não há inicializadores arbitrários.
Campos estáticos STRUCT, File e FBACK ficam fora desta versão.
