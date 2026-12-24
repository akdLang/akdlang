# akdLang · STRUCT

O [exemplo executável](../examples/struct.akdl) combina campos, cópia e funções. A [validação](testes/struct.md) lista os casos por regra. O responsável aprovou a sintaxe e as regras em 24/12/2026.

```akdl
STRUCT Aluno ::
    Str $VR_NOME;
    Int $VR_IDADE;
::ESTRUCT
```

## Declaração

- Vem depois de `CALL_LIB` e antes da primeira função. STRUCT, ENUM e DEFINITION podem se alternar, e uma DEFINITION pode dar outro nome a uma STRUCT já declarada.
- O nome segue a grafia de DEFINITION e não pode coincidir com outro tipo, alias, valor de ENUM ou palavra da linguagem.
- Cada campo tem a forma `Tipo $VR_NOME;`. Os nomes não se repetem na mesma STRUCT, mas podem coincidir com variáveis e com campos de outras.
- Os tipos aceitos são Int, Float, Double, Bool, Byte, Char, Str, ENUM e outra STRUCT já declarada, inclusive por alias. Um campo também pode ser [LIVE STRUCT](LIVE-STRUCT.md), e a cópia compartilha a instância.
- São rejeitados: STRUCT vazia, campo do próprio tipo, valor inicial, array, File, Complex, BigInt, BigRat, Matrix e Vector.
- O limite é de 8.192 campos por STRUCT, contados os das STRUCTs internas. Cada campo também conta no limite de memória local da função, de 16.384 posições.

## Cópia

Atribuir, passar como parâmetro e retornar copiam a estrutura inteira, com as STRUCTs internas. Alterar uma cópia não muda a outra. Os textos são imutáveis, portanto copiar um campo Str não duplica o conteúdo.

Uma variável sem inicialização começa com o padrão de cada campo: zero, FALSE, texto vazio ou o primeiro valor do ENUM. Uma declaração dentro de um laço volta ao padrão a cada passagem.

## Campos

`$VR_A.$VR_IDADE` acessa um campo, e `$VR_A.$VR_CASA.$VR_RUA` acessa o campo de uma STRUCT interna. O campo aceita as mesmas operações de uma variável do seu tipo, inclusive atribuição composta, `++`, `--`, `Scn`, `Psh`, `Fcc_READLINE`, comparação e SWITCH.

O acesso parte sempre de uma variável. `Fcc_F().$VR_IDADE` e `($VR_A).$VR_IDADE` são rejeitados. Guarde o retorno em uma variável antes.

## O que não vale para a estrutura inteira

- `==`, `!=`, `Psh`, `Scn`, operadores, conversões e SWITCH exigem um campo.
- Não há CONST nem array de STRUCT, nem construtor com valores, como `Aluno("Ana", 20)`.
- Cada STRUCT é um tipo próprio. Duas com os mesmos campos não são compatíveis.
- Uma função que retorna STRUCT exige `ret` em todos os caminhos, como ENUM.

## Compatibilidade e implementação

`STRUCT`, `ESTRUCT` e `LIVE` passam a ser reservadas em DEFINITION, ENUM e STRUCT. Um programa que usava uma delas como nome de tipo ou valor precisa renomeá-la. `LIVE` declara a [LIVE STRUCT](LIVE-STRUCT.md). O ponto fora de um número deixa de ser erro léxico e passa a ser erro de sintaxe quando não acessa um campo.

Os campos ocupam posições seguidas no quadro da função, sem alocação. O compilador resolve o deslocamento de cada campo. Quem chama reserva o espaço do retorno. As marcas de underflow dos callbacks numéricos acompanham cada campo em todas as cópias.

No depurador, uma STRUCT aparece como seus campos, com o caminho completo. Caminhos com mais de 255 bytes são omitidos. No editor, AKD313 indica erro de STRUCT, e o ponto sugere os campos.
