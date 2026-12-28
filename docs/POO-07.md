# POO-07 — Interfaces

[Exemplo com duas interfaces](../examples/oop/interfaces.akdl). Execute
`./akdlangc exec examples/oop/interfaces.akdl` para obter `7.5 metros`.

Declare `INTF Nome :: ... ::EINTF` antes das classes que usam o contrato.
Cada método termina em ponto e vírgula e é público por definição.
Uma interface exige ao menos uma assinatura. Não tem campos, corpo,
construtor ou instâncias próprias.

Use `CLASS Nome EXTENDS Base IMPL A, B ::` para implementar duas interfaces.
A base é opcional. Os métodos públicos próprios ou herdados precisam ter
o mesmo nome, retorno e tipos de parâmetros do contrato. Os nomes dos
parâmetros podem mudar. A subclasse herda os contratos e pode sobrescrever
métodos virtuais. A declaração explícita de implementação é obrigatória.

Uma referência de interface aceita NULL ou uma instância compatível.
A conversão preserva identidade e usa uma palavra. A tabela de despacho
de cada classe inclui as entradas necessárias para suas interfaces.
Uma assinatura comum pode atender mais de um contrato. Uma classe
abstrata também precisa declarar os métodos, que podem ser abstratos.

Nesta versão não há herança entre interfaces ou métodos com corpo padrão.
