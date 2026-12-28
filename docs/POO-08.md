# POO-08 — Arrays de referências

O [exemplo de coleção](../examples/oop/colecao.akdl) soma 100 amostras e imprime 4950.
Classes e interfaces podem ser o tipo dos elementos de arrays locais de uma ou
duas dimensões e de parâmetros com dimensões abertas. O tamanho pode ser
definido na execução e fica fixo após a criação. Os elementos começam em NULL.

Atribuir um elemento compartilha a instância. O elemento aceita classes derivadas
e implementações de interface. Um parâmetro de array exige o mesmo tipo de
elemento e as mesmas dimensões, pois a função também pode gravar no array.
A indexação verifica limites antes de chamar métodos ou acessar atributos.

Os arrays locais de tamanho fixo usam as raízes da pilha. Nos arrays alocados
no heap, o coletor percorre os elementos e ignora as marcas numéricas.
Os casos CLASS459/array e CLASS459/parametro-array passam a testar valores
incompatíveis e dimensões indevidas. Arrays como campos e coleções
redimensionáveis ainda não estão incluídos.
