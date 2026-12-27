# akdLang · POO-01: classes e atributos

Primeira parte da orientação a objetos. Esta entrega só **declara** classes com atributos públicos. Ainda não existem objetos.

```akdl
CLASS Pessoa ::
    PUBLIC Str $VR_NOME;
    PUBLIC Int $VR_IDADE;
::ECLASS
```

[Exemplo executável](../examples/poo/pessoa.akdl) · [Validação](testes/poo-01.md) · [Testes](../qa/classes.py)

> **Atualização:** a [POO-02](POO-02.md) implementou `NEW`, que passou a ser reservada, e aceitou a classe como tipo. O que este documento diz sobre esses dois pontos vale para a versão da POO-01. A [POO-03](POO-03.md) implementou métodos, `this` e construtores: os erros que os recusavam saíram, e a classe pode ter só métodos. A [POO-05](POO-05.md) implementou `EXTENDS`, e a [POO-06](POO-06.md), `VIRT`, `OVRD`, `ABSTRACT` e `FINAL`.

## Regras aprovadas

1. **Lugar.** A classe é declarada no topo, junto com `DEFINITION`, `ENUM`, `STRUCT` e `FBACK`, em qualquer ordem entre eles e antes das funções.
2. **Grafia.** `CLASS`, `PUBLIC` e `::ECLASS`, em maiúsculas. `Class`, `class` ou `Public` geram erro com a grafia correta.
3. **PUBLIC.** Todo atributo exige `PUBLIC`. O significado de um atributo sem modificador será decidido na POO-04.
4. **Tipos.** Os mesmos de um campo de `STRUCT`: `Int`, `Float`, `Double`, `Bool`, `Byte`, `Char`, `Str` (ou `String`), `ENUM`, `STRUCT` e `LIVE STRUCT`, além de alias deles. `ENUM`, `STRUCT` e alias precisam estar declarados antes. `LIVE STRUCT` pode vir depois.
5. **Nomes.** O nome da classe segue as regras dos outros tipos e não pode repetir outro tipo, um valor de `ENUM` ou uma palavra reservada. O nome do atributo não se repete na mesma classe, mas pode se repetir em outra.
6. **IMPORT.** Vale um nome por programa, como nos demais tipos. A repetição em arquivos importados é erro e informa os dois locais.

Como na `STRUCT`, a classe exige ao menos um atributo, cada atributo tem sua própria declaração, sem array e sem valor inicial, e o limite é de 8.192 valores por classe. Uma `STRUCT` usada como atributo conta os campos dela.

## Palavras reservadas

Só `CLASS`, `ECLASS` e `PUBLIC` passam a ser reservadas. **Incompatibilidade:** um programa que use uma delas como nome de `DEFINITION`, `ENUM`, valor de `ENUM`, `STRUCT`, `FBACK` ou `LIB` deixa de compilar. Nomes com prefixo, como `$VR_CLASS`, continuam válidos.

`NEW`, `PRIVATE`, `PROTECTED`, `STATIC`, `VIRTUAL`, `ABSTRACT`, `OVERRIDE`, `FINAL`, `EXTENDS`, `IMPLEMENTS`, `INTERFACE`, `CONSTRUCTOR` e `this` continuam livres. O compilador as reconhece só onde o programa já estaria errado, para explicar o motivo.

## Fora desta parte

Cada uso abaixo é recusado com arquivo e linha:

| Uso | Mensagem de referência |
|---|---|
| `NEW Pessoa()` em expressão ou instrução, `this`, `PRIVATE`, `PROTECTED`, `STATIC`, `VIRTUAL`, `ABSTRACT`, `OVERRIDE`, `FINAL`, `EXTENDS`, `IMPLEMENTS`, `INTERFACE` | `NEW ainda nao e aceito nesta versao` |
| Classe em expressão, em `CASE` ou como tipo de variável, atributo, parâmetro, retorno ou `DEFINITION` | `tipo CLASS ainda nao e aceito em variavel, atributo, parametro, retorno ou DEFINITION: Pessoa` |
| Função dentro da classe, com ou sem modificador | `metodo de CLASS ainda nao e aceito: Fcc_EXIBIR` |
| `Pessoa(...)` dentro da classe `Pessoa` | `construtor de CLASS ainda nao e aceito: Pessoa` |

Exemplo completo de saída:

```text
akdLang: erro: pessoa.akdl: linha 3: PRIVATE ainda nao e aceito nesta versao (encontrado: PRIVATE)
```

As outras declarações continuam a mostrar só a linha quando o erro está no arquivo principal. As 16 mensagens novas, C242 a C257, existem nos sete idiomas. No editor, os erros próprios da `CLASS` têm o código AKD318.

Uma classe sem `::ECLASS` é apontada na linha em que começa, mesmo que o arquivo acabe ou que venha outra declaração. Se o `::ECLASS` existe e há uma declaração dentro da classe, o erro aponta essa declaração. Um erro de sintaxe comum dentro da classe, como a falta de `;`, mantém a mensagem que já existia e ganha o arquivo.

## Disposição dos objetos

Aprovada para as próximas partes e **ainda não implementada**. O compilador calcula a posição de cada atributo, mas não gera código para a classe: um programa produz o mesmo binário com ou sem ela.

O objeto começa pelo endereço do descritor da classe. Depois vem um bloco por classe, da base para a derivada. Cada bloco tem os atributos, em palavras de 8 bytes, e uma marca de underflow de 1 byte por palavra, completada até um múltiplo de 8.

| Posição | `Pessoa` |
|---:|---|
| +0 | Descritor da classe |
| +8 | `$VR_NOME` |
| +16 | `$VR_IDADE` |
| +24 | Marcas dos dois atributos e 6 bytes de preenchimento |
| +32 | Início do bloco de uma classe derivada |

As marcas ficam em cada bloco porque, no fim do objeto, como na `LIVE STRUCT`, mudariam de lugar em uma classe derivada. O descritor guarda o tamanho, a quantidade e as posições das referências, onde o coletor de memória já as lê. Antes dele ficam a classe base, o nome e a tabela de métodos.

## Reproduzir

```bash
./build.sh
python3 qa/suite.py --seed 20261215   # grupos CLASS448 a CLASS451
./testar-ferramentas.sh               # editor
python3 idiomas/gerar.py --check
python3 qa/test-idiomas.py ./akdlangc
```
