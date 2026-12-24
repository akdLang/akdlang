# akdLang · Sprint 02 · Comentários de bloco, CONST, ENUM e conversões

O [exemplo executável](../examples/const-enum.akdl) combina as três construções. A [validação](testes/constenum.md) lista os casos por regra. As [conversões](#conversões) têm [exemplo](../examples/conversoes.akdl) e [validação](testes/conversions.md) próprios.

As regras marcadas com **(confirmada)** não constavam do contrato inicial. O responsável as confirmou em 23/12/2026, durante a revisão do [PR 32](https://github.com/thiagoalanjs/akade-lang/pull/32).

## Comentário de bloco

`/* ... */` pode ocupar várias linhas e aparecer entre quaisquer dois tokens. O primeiro `*/` encerra o comentário, portanto ele não aninha. Sem fechamento, a compilação falha na linha da abertura. Dentro de um texto entre aspas ou depois de `//`, `/*` não abre comentário. `/*/` não abre e fecha ao mesmo tempo.

## CONST

```akdl
CONST Int $VR_MAX = 10;
```

- O valor é obrigatório e deve ser um literal do tipo declarado, com sinal opcional para números. Um literal Int também inicializa Float e Double. Expressões, parênteses, chamadas, variáveis e outras CONST são rejeitados.
- A constante não aceita atribuição, atribuição composta, `++`, `--`, `Scn` nem `Fcc_READLINE`, mesmo que o valor não mude. Passar a constante a uma função copia o valor.
- Pode ser usada em CASE quando tem exatamente o tipo do SWITCH. A repetição continua verificada pelo valor. `CASE -$VR_MAX` é uma expressão e não é aceito.
- O valor vale em todo o restante da função, mesmo se a declaração estiver em um ramo que não executou.
- **(confirmada)** A declaração fica dentro de uma função e segue o escopo de variáveis. Antes das funções ela é rejeitada.
- **(confirmada)** Os tipos aceitos são os que têm literal: Int, Float, Double, Bool, Char, Str e ENUM, inclusive por alias.
- **(confirmada)** `CONST Int $VR_N = 2.5;` é rejeitado, sem o truncamento da atribuição comum.

Uma CONST Int serve como tamanho de array desde a [Sprint 06](SPRINT-06.md). Matrix e Vector continuam exigindo um número literal.

## ENUM

```akdl
ENUM Cor ::
    VERMELHO, VERDE, AZUL
::EENUM
```

- A declaração vem depois de `CALL_LIB` e antes da primeira função. ENUM e DEFINITION podem se alternar, e uma DEFINITION pode dar outro nome a um ENUM já declarado.
- O nome do tipo e os valores seguem a grafia de DEFINITION: inicial A a Z, depois letras ASCII, dígitos ou sublinhados. É preciso ao menos um valor.
- Os valores não se repetem no arquivo, nem entre ENUMs. Também não podem coincidir com tipos, aliases, palavras da linguagem ou bibliotecas em uso. Com AKMATH, PI e E são protegidos.
- Cada ENUM é um tipo próprio. Não há conversão automática de ou para Int, nem entre ENUMs. As formas explícitas estão em [Conversões](#conversões). O tipo pode ser usado em variáveis, parâmetros, retornos e CONST.
- SWITCH aceita ENUM. Cada CASE recebe valores do mesmo ENUM ou CONST desse tipo.
- **(confirmada)** `==` e `!=` comparam valores do mesmo ENUM e produzem Bool. Ordem, aritmética, condição direta e índice são rejeitados.
- **(confirmada)** `Psh` e `Scn` rejeitam ENUM, pois imprimir ou ler o valor seria uma conversão implícita. Use `Str` para o nome ou `Int` para a posição.
- **(confirmada)** Uma variável sem inicialização começa no primeiro valor declarado, como os demais tipos começam em zero.
- **(confirmada)** Uma função que retorna ENUM exige retorno em todos os caminhos, como Bool, Byte e Char. Um SWITCH só atende à regra com DEFAULT, mesmo que os CASE cubram todos os valores.

Não há valores explícitos, como `VERDE = 2`, nem arrays de ENUM.

## Conversões

O responsável aprovou este contrato em 24/12/2026. Escreva `Tipo(valor)`. O operando é avaliado uma vez.

| Forma | Origens aceitas | Resultado |
|---|---|---|
| `Int(x)` | Float, Double, Bool, Byte, Char, Str, ENUM | Trunca em direção a zero. Bool dá 0 ou 1, Char dá o código Unicode e ENUM dá a posição a partir de zero |
| `Float(x)`, `Double(x)` | Int, Float, Double, Bool, Byte, Str | Valor no tipo de destino, com o arredondamento da conversão automática |
| `Bool(x)` | Int, Float, Double, Byte | Zero e −0 dão FALSE. Os demais valores, inclusive NaN, dão TRUE |
| `Str(x)` | Int, Float, Double, Bool, Byte, Char, ENUM | O texto que `Psh` imprime. ENUM dá o nome declarado |
| `Byte(x)`, `Char(x)` | Int | Sem mudança |

- Um texto numérico deve estar inteiro no formato, sem espaços. O sinal é opcional. Int aceita só dígitos decimais. Float e Double aceitam a grafia dos literais decimais, como `2.5`, `.5` e `1e3`. Prefixos `0x` e `0b`, `nan` e `inf` são inválidos.
- Texto inválido, número fora do intervalo e `Int` de NaN ou infinito encerram o programa com código 2, como em `Scn`. Um decimal pequeno demais para o tipo também é erro, como nos literais.
- `Str(TRUE)` dá `"1"`, pois `Psh` imprime 1. `Str` de um Float ou Double finito e normal pode ser convertido de volta sem perda.
- Outras origens falham na compilação. `Int(5)`, `Bool(TRUE)` e `Str("a")` também, pois o valor já tem o tipo.
- `Cor(1)` e construtores por alias continuam inválidos.
- A posição de um ENUM depende da ordem da declaração. Reordenar os valores muda o resultado de `Int`.
- As conversões automáticas não mudaram. CONST e CASE continuam exigindo literais, sem conversão.

Este contrato amplia as quatro formas explícitas de [CORE-003](CORE-003.md). `Int(1.5)` e `Str(1)`, antes rejeitados, passam a ser válidos.

## Compatibilidade e implementação

`CONST`, `ENUM` e `EENUM` passam a ser reservadas em DEFINITION. Um programa que usava uma delas como alias precisa renomeá-la. As sequências `/*` e `*/` não formavam programas válidos fora de textos e comentários.

O ENUM ocupa uma palavra com a posição do valor. O compilador guarda o tipo e gera as mesmas instruções de Int para cópia, comparação e SWITCH. A leitura de uma CONST repete o literal no ponto de uso. No runtime, o depurador mostra o ENUM pela posição, a partir de zero, e três funções convertem número em texto, texto em número e posição em nome.

No editor, AKD107 indica comentário sem fechamento, AKD311 indica erro de CONST e AKD312 indica erro de ENUM. A sugestão, a navegação e os snippets incluem as novas construções.
