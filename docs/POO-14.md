# POO-14 — Homologação

O [cadastro de contatos](../examples/oop/cadastro.akdl) cria um banco SQLite
em memória, grava duas instâncias por uma interface usando parâmetros e
consulta os nomes em ordem. A saída esperada é `Ana / D'Ávila`.
O exemplo fecha a conexão ao concluir a operação, inclusive nas saídas
antecipadas de Fcc_TESTAR. O SQL é explícito. As anotações não executam
comandos nem exigem AKORM.

- [Interfaces](POO-07.md)
- [Arrays de referências](POO-08.md)
- [Campos científicos](POO-09.md)
- [Membros da classe](POO-10.md)
- [Testes e conversões de tipos](POO-11.md)
- [Métodos](POO-12.md)
- [Metadados](POO-13.md)

Para reproduzir na raiz do repositório, execute

```sh
./build.sh
AKDLANG_GC_STRESS=1 ./akdlangc exec examples/oop/cadastro.akdl
python3 qa/metadata.py ./akdlangc
python3 qa/suite.py
./testar-ferramentas.sh
```

A suíte de idiomas compara a área do círculo unitário e a soma com a
área de um quadrado de lado 2 usando a representação Double de π e π + 4.
O exemplo anterior usava 3 como aproximação.

As verificações automatizadas da extensão não incluem homologação visual.
A sobrecarga por aridade não distingue métodos de mesma aridade por tipo.
Desde a [POO-15](POO-15-18.md), FBACK recebe métodos estáticos e de instância. Coleções são arrays de tamanho fixado
na criação. O custo de is e as cresce com o número de classes compatíveis.
