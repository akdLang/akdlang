# POO-13 — Metadados

Execute `./akdlangc --metadata examples/oop/metadados.akdl` para validar
o [programa de exemplo](../examples/oop/metadados.akdl) e escrever um array
JSON em stdout. A compilação normal não adiciona dados ao objeto.

Antes de CLASS, INTF ou de um membro, use `%<ENTITY>`, `%<TABLE("ALUNO")>`
ou `%<COLUMN(NAME="NOME", SIZE=150, NULLABLE=FALSE)>`. Os nomes começam
em letra maiúscula e aceitam letras maiúsculas ASCII, dígitos e sublinhados.
Cada chave nomeada só pode aparecer uma vez por anotação. Os argumentos
aceitos são literais de texto, caractere, número sem sinal ou booleano.

A exportação contém target, name, line e args. Cada argumento contém key,
type e value. O valor é uma string, para conservar a precisão e a grafia.
A linha distingue declarações sobrecarregadas em linhas diferentes.
O compilador guarda anotações genéricas. O significado para persistência
será definido pelo AKORM. Não há acesso a bancos durante esta etapa.
