# POO-09 — Atributos científicos

[Exemplo](../examples/poo/ciencia.akdl) com retorno de um objeto que contém
Vector, Matrix, Complex, BigInt e BigRat. Vector e Matrix usam o prefixo
`$VT_`. Os demais usam `$VR_`. Os cinco casos de CLASS449 que antes
rejeitavam esses tipos agora conferem declarações válidas.

O coletor segue as referências armazenadas nos atributos, inclusive
nas classes ancestrais. A atribuição compartilha a referência. Inicialize
cada campo antes de usá-lo. Tipos opacos importados seguem a regra de
LIVE STRUCT. O programa continua responsável por fechar recursos externos.
