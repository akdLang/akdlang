# Referência da linguagem

[🇺🇸 English](../en/language.md) · [🇧🇷 Português (Brasil)](../pt-BR/language.md) · [🇪🇸 Español](../es-ES/language.md) · [🇫🇷 Français](../fr-FR/language.md) · [🇩🇪 Deutsch](../de-DE/language.md) · [🇯🇵 日本語](../ja-JP/language.md) · [🇨🇳 简体中文](../zh-CN/language.md)

A akdLang é uma linguagem procedural, compilada e de tipagem estática. Distingue maiúsculas de minúsculas. Os arquivos-fonte são UTF-8, somente com extensão `.akdl`. Renomeie os arquivos-fonte antigos e atualize as importações antes de recompilar.

## Estrutura de um arquivo

Nesta ordem: `CALL_LIB`, `IMPORT` e `IMPORT_LIB`; depois, `DEFINITION`, `ENUM`, `STRUCT`, `CLASS` e `FBACK`; em seguida, as funções. `Int Fcc_MAIN()` não recebe parâmetros e é o ponto de entrada do programa.

Os comentários são `// to the end of the line` (até o final da linha) e `/* in a block */` (em um bloco). Não é possível aninhar blocos de comentários.

## Tipos

| Tipo | Conteúdo |
|---|---|
| `Int` | Inteiro com sinal de 64 bits. Um overflow interrompe o programa |
| `Double`, `Float` | IEEE 754, com 64 e 32 bits |
| `Bool` | `TRUE` ou `FALSE`. `Psh` exibe 1 ou 0 |
| `Byte` | 0 a 255 |
| `Char` | Um caractere Unicode, como `'ç'` |
| `Str`, `String` | Texto UTF-8. Ambas as grafias representam o mesmo tipo e admitem as mesmas conversões. |
| `List<Tipo>` | Lista que cresce, com itens do mesmo tipo. Veja [Listas](#listas) |
| `Map<Chave, Valor>` | Mapa: um valor para cada chave. Veja [Mapas](#mapas) |
| `Vector`, `Matrix` | Elementos `Double`, até 8192 |
| `File`, `Complex`, `BigInt`, `BigRat` e outros | Criados pelas bibliotecas |

Literais: `42`, `0xFF`, `0b1010`, `3.14`, `1.2e-3`, `"text"`, `'c'`, `TRUE`, `FALSE`, `NULL`, `PI` e `E`. Nos textos, utilize `\n`, `\t`, `\"` e `\\`; `\L` após `Psh` encerra a linha.

Converta com o nome do tipo: `Int(3.0)`, `Double("2.5")`, `Str(7)`, `Byte(255)`. Uma conversão que não cabe no tipo de destino interrompe o programa. **Armazenar um `Double` em um `Int` descarta a parte decimal sem aviso**: `Int $VR_X = 2.7;` armazena 2.

`CONST` atribui um nome a um literal, dentro de uma função. `DEFINITION` atribui outro nome a um tipo.

## Declarações locais

Uma declaração escalar local dentro de uma função pode introduzir vários nomes
do mesmo tipo. Cada nome pode ter seu próprio inicializador; os nomes são
declarados e inicializados da esquerda para a direita. A ausência de um
inicializador produz exatamente o mesmo valor padrão de uma declaração individual.

```akdlang
Int Fcc_MAIN() ::
    Int $VR_A, $VR_B, $VR_C;
    Int $VR_X = 1, $VR_Y, $VR_Z = $VR_X + 1;
    Psh >> $VR_X >> "," >> $VR_Y >> "," >> $VR_Z \L;
    ret 0;
::EFcc
```
```output
1,0,2
```

A gramática de uma declaração escalar local é
`Type Name [= expression] {, Name [= expression]} ;`.
O tipo é escrito uma vez. Uma referência a um nome posterior é recusada, a menos
que ele já tenha sido declarado de forma independente; um nome duplicado ou uma
vírgula ao final é um erro. Vírgulas em chamadas de função, textos ou outras
expressões não são separadores de declarações.

Essa forma aceita `Int`, `Float`, `Double`, `Bool`, `Byte`, `Char`,
`Str`, `Complex`, `BigInt`, `BigRat`, enumerações e aliases desses tipos.
Arrays, `Vector`, `Matrix`, `CONST`, campos e instâncias de `STRUCT` e `LIVE STRUCT`,
identificadores de recursos de arquivo ou biblioteca e cabeçalhos de `FOR`
mantêm a sintaxe de declaração individual. Os parâmetros de funções não mudam.

## Nomes

| Prefixo | Uso |
|---|---|
| `Fcc_` | Funções |
| `$VR_` | Variáveis, arrays e campos |
| `$VT_` | `Matrix` e `Vector`, em maiúsculas |

## Operadores

Do primeiro aplicado ao último:

| Operadores | Significado |
|---|---|
| `!` `-` | Negação lógica, sinal negativo |
| `*` `/` `%` | Produto, divisão, resto |
| `+` `-` | Soma, diferença. `+` também concatena dois `Str` |
| `<` `<=` `>` `>=` | Comparação de ordem |
| `==` `!=` | Igualdade e desigualdade |
| `&&` | E lógico |
| <code>&#124;&#124;</code> | Ou lógico |

`=`, `+=`, `-=`, `*=`, `/=`, `%=`, `++` e `--` são instruções, não expressões. **A divisão entre dois `Int` resulta em um `Int`**: `7/2` resulta em 3 e `7/2.0` resulta em 3,5. Uma divisão de `Int` por zero interrompe o programa.

```akdlang
Int Fcc_MAIN() ::
    CONST Int $VR_LIMIT = 10;
    Int $VR_A = 0x0F;
    $VR_A -= $VR_LIMIT;
    Psh >> 7/2 >> " " >> 7/2.0 >> " " >> 7 % 2 >> " " >> $VR_A >> " " >> "ab" + "cd" >> " " >> Int(3.0) \L;
    ret 0;
::EFcc
```
```output
3 3.5 1 5 abcd 3
```

## Decisões e repetições

```akdlang
ENUM Color ::
    RED,
    GREEN,
    BLUE
::EENUM

Int Fcc_MAIN() ::
    Color $VR_C = GREEN;
    SWITCH $VR_C ::
        CASE RED, GREEN ::
            Psh >> "warm or green" \L;
        ::ECASE
        DEFAULT ::
            Psh >> "other" \L;
        ::ECASE
    ::ESWITCH

    Int $VR_N = 3;
    WHILE TRUE ::
        $VR_N--;
        IF $VR_N == 1 ::
            CONTINUE;
        ::EIF
        IF $VR_N < 0 ::
            BREAK;
        ::EIF
        Psh >> $VR_N >> " ";
    ::EWHILE

    DO ::
        $VR_N++;
    ::EDO WHILE $VR_N < 5;
    Psh >> $VR_N \L;
    ret 0;
::EFcc
```
```output
warm or green
2 0 5
```

`SWITCH` aceita `Int`, `Char` e `ENUM`. Um caso nunca prossegue automaticamente para o seguinte.

## Funções

**Alteração incompatível.** Substitua a antiga palavra-chave de retorno `VOID` por `Void` em funções, métodos, interfaces e assinaturas de `FBACK`. Literais de texto e comentários existentes não precisam ser alterados.

Uma função retorna um valor com `ret`. `Void` é usado em uma função sem valor de retorno. Os argumentos são cópias; `REF`, na declaração e na chamada, permite que a função altere a variável. Um array inteiro é sempre compartilhado.

```akdlang
Void Fcc_SWAP(REF Int $VR_A, REF Int $VR_B) ::
    Int $VR_T = $VR_A;
    $VR_A = $VR_B;
    $VR_B = $VR_T;
::EFcc

Int Fcc_TOTAL(Int $VR_LIST[]) ::
    Int $VR_S = 0;
    Int $VR_I;
    FOR $VR_I = 0; $VR_I < Fcc_LEN($VR_LIST); $VR_I++ ::
        $VR_S += $VR_LIST[$VR_I];
    ::EFOR
    ret $VR_S;
::EFcc

Int Fcc_MAIN() ::
    Int $VR_X = 1;
    Int $VR_Y = 2;
    Fcc_SWAP(REF $VR_X, REF $VR_Y);
    Int $VR_L[3] = {10, 20, 30};
    Psh >> $VR_X >> $VR_Y >> " " >> Fcc_TOTAL($VR_L) \L;
    ret 0;
::EFcc
```
```output
21 60
```

`FBACK` declara a assinatura de uma função que outra função recebe:

```akdlang
FBACK Double Rule(Double $VR_X);

Double Fcc_HALF(Double $VR_X) ::
    ret $VR_X/2;
::EFcc

Double Fcc_TWICE(Rule $VR_F, Double $VR_X) ::
    ret $VR_F($VR_F($VR_X));
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_TWICE(Fcc_HALF, 10) \L;
    ret 0;
::EFcc
```
```output
2.5
```

## Arrays

`Int $VR_A[10];` e `Double $VR_T[3][4];` armazenam números em uma ou duas dimensões, com índices iniciados em 0. O tamanho pode ser uma expressão `Int`. Um índice fora dos limites do array interrompe o programa.

## Listas

`List<Tipo>` guarda itens de um mesmo tipo e cresce conforme o uso. O tipo pode ser `Int`, `Float`, `Double`, `Bool`, `Byte`, `Char`, `Str`, um `ENUM`, uma `CLASS`, uma interface ou uma `LIVE STRUCT`. A declaração sem valor cria uma lista vazia.

| Uso | Efeito |
|---|---|
| `$VR_L[i]` | O item, a partir de 0. Um índice fora da lista interrompe o programa |
| `$VR_L.Fcc_ADD(x)` | Acrescenta ao fim |
| `$VR_L.Fcc_INSERT(i, x)` | Insere antes da posição `i`. `i` pode ser o tamanho da lista |
| `$VR_L.Fcc_REMOVE(i)` | Retira o item e o devolve |
| `$VR_L.Fcc_CLEAR()` | Esvazia a lista |
| `$VR_L.Fcc_LEN()` | Quantidade de itens |
| `$VR_L.Fcc_FIND(x)` | Posição do primeiro item igual a `x`, ou -1 |
| `$VR_L.Fcc_SORT()` | Ordena números, `Byte`, `Char` e `Str` em ordem crescente |
| `$VR_L.Fcc_SORT(Fcc_F)` | Ordena com uma função `Int(Tipo, Tipo)`: negativo se o primeiro argumento vem antes, 0 se tanto faz |
| `$VR_L.Fcc_COPY()` | Outra lista com os mesmos itens |

```akdlang
CLASS Aluno ::
    PUBLIC Str $VR_NOME;
    PUBLIC Double $VR_NOTA;
    PUBLIC Aluno(Str $VR_N, Double $VR_X) ::
        this.$VR_NOME = $VR_N;
        this.$VR_NOTA = $VR_X;
    ::EFcc
::ECLASS

Int Fcc_NOTA(Aluno $VR_A, Aluno $VR_B) ::
    IF $VR_A.$VR_NOTA > $VR_B.$VR_NOTA :: ret -1; ::EIF
    IF $VR_A.$VR_NOTA < $VR_B.$VR_NOTA :: ret 1; ::EIF
    ret 0;
::EFcc

Int Fcc_MAIN() ::
    List<Str> $VR_L;
    $VR_L.Fcc_ADD("Caio");
    $VR_L.Fcc_ADD("Ana");
    $VR_L.Fcc_INSERT(0, "Bia");
    $VR_L.Fcc_SORT();
    $VR_L[2] = $VR_L[2] + "!";
    Psh >> $VR_L[0] >> " " >> $VR_L[2] >> " " >> $VR_L.Fcc_FIND("Bia") \L;

    List<Aluno> $VR_T;
    $VR_T.Fcc_ADD(NEW Aluno("Ana", 7.5));
    $VR_T.Fcc_ADD(NEW Aluno("Bia", 9.0));
    $VR_T.Fcc_SORT(Fcc_NOTA);
    Psh >> $VR_T[0].$VR_NOME >> " " >> $VR_T.Fcc_LEN() \L;
    ret 0;
::EFcc
```
```output
Ana Caio! 1
Bia 2
```

Uma atribuição compartilha a lista, como em objetos. `Fcc_COPY` cria outra; os objetos dentro dela continuam compartilhados.

A ordenação é estável: itens iguais mantêm a ordem anterior. `Str` segue os códigos Unicode, não o alfabeto do idioma, e `NaN` fica no fim. Durante `Fcc_SORT`, a função de comparação não pode usar a mesma lista.

Uma lista pode ser variável, parâmetro, retorno, atributo de `CLASS` e campo de `STRUCT`. Listas não podem ser comparadas, impressas inteiras nem conter outras listas, `STRUCT`, `Matrix` ou objetos das bibliotecas. `REF` aceita a lista, mas não um item.

`List` só é uma palavra da linguagem antes de `<`. Um programa que já tem um tipo com esse nome continua compilando.

## Mapas

`Map<Chave, Valor>` guarda um valor para cada chave. A chave pode ser `Str`, `Int`, `Char`, `Byte`, `Bool` ou um `ENUM`. O valor aceita os mesmos tipos que os itens de uma [lista](#listas). A declaração sem valor cria um mapa vazio.

| Uso | Efeito |
|---|---|
| `$VR_M[k]` | O valor da chave. Uma chave ausente interrompe o programa, também em `+=` e `++` |
| `$VR_M[k] = x` | Troca o valor ou, se a chave não existe, acrescenta a chave |
| `$VR_M.Fcc_HAS(k)` | Se a chave existe |
| `$VR_M.Fcc_REMOVE(k)` | Retira a chave e devolve o valor. Uma chave ausente interrompe o programa |
| `$VR_M.Fcc_CLEAR()` | Esvazia o mapa |
| `$VR_M.Fcc_LEN()` | Quantidade de chaves |
| `$VR_M.Fcc_KEYS()` | `List` com as chaves |
| `$VR_M.Fcc_COPY()` | Outro mapa com as mesmas chaves e valores |

```akdlang
Int Fcc_MAIN() ::
    Map<Str, Int> $VR_M;
    $VR_M["caneta"] = 10;
    $VR_M["lapis"] = 4;
    $VR_M["caneta"] -= 1;
    IF $VR_M.Fcc_HAS("lapis") :: $VR_M["lapis"]++; ::EIF

    FOREACH Str $VR_K IN $VR_M ::
        Psh >> $VR_K >> ": " >> $VR_M[$VR_K] \L;
    ::EFOREACH

    List<Str> $VR_L = $VR_M.Fcc_KEYS();
    $VR_L.Fcc_ADD("borracha");
    $VR_L.Fcc_SORT();
    FOREACH Str $VR_N IN $VR_L ::
        Psh >> $VR_N >> " ";
    ::EFOREACH
    Psh >> $VR_L.Fcc_LEN() \L;
    ret 0;
::EFcc
```
```output
caneta: 9
lapis: 5
borracha caneta lapis 3
```

As chaves ficam na ordem em que foram inseridas. Trocar um valor não muda a ordem; retirar uma chave e inseri-la de novo a leva para o fim.

Como nas listas, uma atribuição compartilha o mapa, `REF` aceita o mapa, mas não um item, e um mapa pode ser variável, parâmetro, retorno, atributo de `CLASS` e campo de `STRUCT`. Mapas não podem ser comparados, impressos inteiros nem conter listas ou outros mapas.

## Percorrer com FOREACH

`FOREACH Tipo $VR_X IN colecao :: ... ::EFOREACH` passa por cada item de uma `List` ou por cada chave de um `Map`, em ordem. A coleção é calculada uma vez. `BREAK` e `CONTINUE` funcionam como nos outros laços.

A variável recebe uma cópia do item, com as conversões de uma atribuição, e vale na função inteira. Outro `FOREACH` com o mesmo tipo pode reusar o nome, se não estiver dentro do primeiro.

Acrescentar ou retirar itens da coleção durante o laço interrompe o programa na volta seguinte. Trocar valores é permitido. Para retirar chaves enquanto percorre, use `FOREACH Str $VR_K IN $VR_M.Fcc_KEYS()`.

Arrays não são aceitos em `FOREACH`. `Map`, `FOREACH` e `IN` não são reservadas: um programa que já usa esses nomes continua compilando.

## Estruturas

Uma variável do tipo `STRUCT` tem semântica de valor: uma atribuição faz uma cópia. Uma variável do tipo `LIVE STRUCT` tem semântica de referência: uma atribuição compartilha o mesmo objeto. Declarar a variável cria o objeto; para iniciar sem objeto, escreva `= NULL`.

```akdlang
STRUCT Point ::
    Int $VR_X;
::ESTRUCT

LIVE STRUCT Node ::
    Int $VR_VALUE;
    Node $VR_NEXT;
::ESTRUCT

Int Fcc_MAIN() ::
    Point $VR_P;
    $VR_P.$VR_X = 1;
    Point $VR_Q = $VR_P;
    $VR_Q.$VR_X = 9;

    Node $VR_FIRST;
    $VR_FIRST.$VR_VALUE = 1;
    Node $VR_SAME = $VR_FIRST;
    $VR_SAME.$VR_VALUE = 9;
    Psh >> $VR_P.$VR_X >> $VR_FIRST.$VR_VALUE >> " " >> ($VR_FIRST.$VR_NEXT == NULL) \L;
    ret 0;
::EFcc
```
```output
19 1
```

## Classes

A orientação a objetos inclui classes, atributos e métodos com visibilidade explícita, construtores públicos, herança simples, sobrescrita de métodos virtuais, interfaces e objetos criados com `NEW`. Os exemplos a seguir demonstram os contratos públicos. Consulte [classes e callbacks de instância](objects.md) para callbacks e os contratos da POO para detalhes.

```akdlang
CLASS Person ::
    PUBLIC Str $VR_NAME;
    PUBLIC Int $VR_AGE;
    PUBLIC Person $VR_FRIEND;
::ECLASS

Int Fcc_MAIN() ::
    Person $VR_A = NEW Person();
    Person $VR_B = $VR_A;
    $VR_B.$VR_AGE = 30;
    $VR_A.$VR_FRIEND = NEW Person();
    $VR_A.$VR_FRIEND.$VR_NAME = "Bia";

    Person $VR_NONE;
    Psh >> $VR_A.$VR_AGE >> " " >> ($VR_A == $VR_B) >> " " >> ($VR_NONE == NULL) \L;
    Psh >> $VR_B.$VR_FRIEND.$VR_NAME \L;
    ret 0;
::EFcc
```
```output
30 1 1
Bia
```

- **Criação.** Somente `NEW Person()` cria um objeto. `Person $VR_P;` começa como `NULL`, ao contrário de uma `LIVE STRUCT`. Os atributos começam com o valor padrão do tipo, e os que armazenam referências começam como `NULL`.
- **Referências.** Atribuições, argumentos e valores devolvidos com `ret` compartilham a referência ao objeto. `==` e `!=` comparam identidade, não os atributos.
- **`NULL`.** Ler ou escrever um atributo de `NULL` interrompe o programa com código de saída 2 e indicação da linha.
- **Memória.** Um objeto que o programa não consegue mais alcançar é coletado, inclusive ciclos. Objetos e instâncias de `LIVE STRUCT` compartilham o limite de 1 GiB.

Uma classe também pode ter métodos, que são funções escritas dentro dela, e construtores públicos, que têm o nome da classe e nenhum tipo de retorno:

```akdl
CLASS Account ::
    PUBLIC Str $VR_OWNER;
    PUBLIC Double $VR_BALANCE;

    PUBLIC Account(Str $VR_NAME, Double $VR_START) ::
        this.$VR_OWNER = $VR_NAME;
        this.$VR_BALANCE = $VR_START;
    ::EFcc

    PUBLIC Void Fcc_DEPOSIT(Double $VR_VALUE) ::
        this.$VR_BALANCE += $VR_VALUE;
    ::EFcc
::ECLASS

Int Fcc_MAIN() ::
    Account $VR_A = NEW Account("Ana", 100);
    $VR_A.Fcc_DEPOSIT(50);
    Psh >> $VR_A.$VR_OWNER >> " " >> $VR_A.$VR_BALANCE \L;
    ret 0;
::EFcc
```
```output
Ana 150
```

- **`this`** é o objeto da chamada, apenas dentro de um método ou construtor. Um atributo é sempre escrito `this.$VR_X`, e outro método `this.Fcc_X()`. Não é possível atribuir um valor a `this`.
- **Chamadas** podem partir de uma variável, de `this` ou de uma referência temporária. Chamadas como `NEW Account("Ana", 0).Fcc_X()` e `$VR_A.Fcc_X().Fcc_Y()` são válidas quando as assinaturas e os retornos são compatíveis. O acesso direto a campos de temporários exige uma variável. Chamar um método de `NULL` interrompe o programa com código de saída 2 e indicação da linha.
- **Construtor.** `NEW` cria o objeto com os valores padrão e depois executa o construtor. Uma classe sem construtor não aceita argumentos.

`EXTENDS` identifica a base de uma classe. A classe derivada tem os atributos e métodos da base e adiciona os próprios:

```akdlang
CLASS Person ::
    PUBLIC Str $VR_NAME;

    PUBLIC Person(Str $VR_N) ::
        this.$VR_NAME = $VR_N;
    ::EFcc

    PUBLIC Void Fcc_GREET() ::
        Psh >> "Hi, " >> this.$VR_NAME \L;
    ::EFcc
::ECLASS

CLASS Student EXTENDS Person ::
    PUBLIC Str $VR_COURSE;

    PUBLIC Student(Str $VR_N, Str $VR_C) ::
        SUPER($VR_N);
        this.$VR_COURSE = $VR_C;
    ::EFcc
::ECLASS

Void Fcc_WELCOME(Person $VR_P) ::
    $VR_P.Fcc_GREET();
::EFcc

Int Fcc_MAIN() ::
    Student $VR_A = NEW Student("Ana", "Physics");
    Fcc_WELCOME($VR_A);
    Psh >> $VR_A.$VR_NAME >> " " >> $VR_A.$VR_COURSE \L;
    ret 0;
::EFcc
```
```output
Hi, Ana
Ana Physics
```

- **Base.** Uma classe tem uma base, declarada antes dela, no mesmo arquivo ou em um arquivo que ela importa. A base pode ter sua própria base.
- **Nomes.** Uma classe derivada não pode repetir o nome de um atributo herdado, nem de um método sem `VIRT` ou `ABSTRACT`.
- **Compatibilidade.** Um objeto da classe derivada é aceito onde se espera um objeto de uma classe ancestral, sem cópia. O contrário é recusado, e `REF` exige a mesma classe.
- **`SUPER(...)`** executa o construtor da base, como a primeira instrução do construtor. Pode ser omitido quando a base não precisa de argumentos.

`VIRT` marca um método que uma classe derivada pode sobrescrever com `OVRD`. A classe real do objeto determina qual versão será executada, não o tipo da variável:

```akdlang
ABSTRACT CLASS Shape ::
    PUBLIC ABSTRACT Int Fcc_AREA();

    PUBLIC VIRT Str Fcc_NAME() ::
        ret "shape";
    ::EFcc

    PUBLIC Void Fcc_SHOW() ::
        Psh >> this.Fcc_NAME() >> ": " >> this.Fcc_AREA() \L;
    ::EFcc
::ECLASS

FINAL CLASS Square EXTENDS Shape ::
    PUBLIC Int $VR_SIDE;

    PUBLIC Square(Int $VR_S) ::
        this.$VR_SIDE = $VR_S;
    ::EFcc

    PUBLIC OVRD Int Fcc_AREA() ::
        ret this.$VR_SIDE * this.$VR_SIDE;
    ::EFcc

    PUBLIC OVRD Str Fcc_NAME() ::
        ret "square, a " + SUPER.Fcc_NAME();
    ::EFcc
::ECLASS

Int Fcc_MAIN() ::
    Shape $VR_X = NEW Square(4);
    $VR_X.Fcc_SHOW();
    ret 0;
::EFcc
```
```output
square, a shape: 16
```

- **`OVRD`** é obrigatório, com os mesmos parâmetros e tipo de retorno. O método pode ser novamente sobrescrito nas classes derivadas, exceto se for `OVRD FINAL`.
- **`ABSTRACT`.** Um método abstrato não tem corpo e existe apenas em uma `ABSTRACT CLASS`, cuja instanciação com `NEW` é recusada. Uma classe não abstrata precisa implementar cada método abstrato.
- **`FINAL CLASS`** não pode ser uma classe base.
- **`SUPER.Fcc_NAME()`** chama a versão da base, em qualquer método ou construtor da classe derivada.
- **Construtores.** Um método virtual chamado no construtor da base já executa a versão do objeto. Nesse momento, os atributos da classe derivada ainda têm seus valores padrão.

Escreva `CLASS`, `EXTENDS`, `PUBLIC`, `NEW`, `SUPER` e `::ECLASS` em maiúsculas. Cada atributo e método exige visibilidade explícita: `PUBLIC`, `PROTECTED` ou `PRIVATE`. Os construtores continuam `PUBLIC`. Os tipos de atributos incluem `Int`, `Float`, `Double`, `Bool`, `Byte`, `Char`, `Str`, `ENUM`, `STRUCT`, `LIVE STRUCT`, classes e tipos científicos `Vector`, `Matrix`, `Complex`, `BigInt` e `BigRat`. Classes podem ser declaradas posteriormente. Os exemplos usam atributos sem valor inicial e sem arrays; arrays como campos não são admitidos. `CLASS`, `ECLASS`, `PUBLIC` e `NEW` são palavras reservadas.

- **Interfaces:** declare `INTF Nome :: ... ::EINTF` e declare a implementação explicitamente com `IMPL`. Os métodos públicos próprios ou herdados precisam corresponder à assinatura do contrato. Não há herança entre interfaces nem corpos padrão.
- **Referências em arrays:** classes e interfaces podem ser tipos dos elementos de arrays locais de uma ou duas dimensões e parâmetros de array de dimensões abertas. O tamanho permanece fixo após a criação; referências começam em `NULL`.
- **Sobrecarga:** métodos comuns e construtores podem ter alternativas com quantidades distintas de argumentos. Não há seleção por tipos com a mesma aridade nem sobrecarga de métodos virtuais ou de contratos de interface.
- **Membros da classe:** `STATIC` e `CONST` são acessados pelo nome da classe declarante. A visibilidade é obrigatória; `CONST` exige literal. Métodos estáticos não recebem `this` ou `SUPER`.
- **Identificação e conversão:** o teste de compatibilidade `is` produz Bool; `as` preserva a referência ou retorna `NULL` no caso incompatível.
- **Metadados:** anotações sobre classes, interfaces ou membros podem ser exportadas com `--metadata`. Não realizam acesso ao banco de dados.

Consulte os contratos em português [POO-01](../POO-01.md), [POO-02](../POO-02.md), [POO-03](../POO-03.md), [POO-04](../POO-04.md), [POO-05](../POO-05.md), [POO-06](../POO-06.md), [POO-07](../POO-07.md), [POO-08](../POO-08.md), [POO-09](../POO-09.md), [POO-10](../POO-10.md), [POO-11](../POO-11.md), [POO-12](../POO-12.md), [POO-13](../POO-13.md) e [POO-15 a 18](../POO-15-18.md).

## Tratamento de erros

`TRY` executa um bloco. Se ocorre um erro, o restante do bloco não é executado e o programa continua em `CATCH`. Sem erro, `CATCH` é ignorado.

```akdlang
Int Fcc_SACAR(Int $VR_SALDO, Int $VR_VALOR) ::
    IF $VR_VALOR > $VR_SALDO :: THROW "saldo insuficiente"; ::EIF
    ret $VR_SALDO - $VR_VALOR;
::EFcc

Int Fcc_MAIN() ::
    Str $VR_TEXTO = "12x";
    TRY ::
        Int $VR_N = Int($VR_TEXTO);
        Psh >> 100 / $VR_N \L;
    ::ETRY
    CATCH Error $VR_E ::
        Psh >> $VR_E.$VR_LINE >> " " >> $VR_E.$VR_CODE \L;
    ::ECATCH

    TRY ::
        Psh >> Fcc_SACAR(50, 80) \L;
    ::ETRY
    CATCH Error $VR_E ::
        Psh >> $VR_E.$VR_MESSAGE \L;
    ::ECATCH
    ret 0;
::EFcc
```
```output
9 R039
saldo insuficiente
```

| Campo | Conteúdo |
|---|---|
| `$VR_E.$VR_MESSAGE` | A mensagem, no idioma do programa em execução |
| `$VR_E.$VR_LINE` | A linha do código-fonte em que o erro ocorreu |
| `$VR_E.$VR_CODE` | O identificador da [mensagem](errors.md), igual nos sete idiomas. Vazio em `THROW` |

`THROW` cria um erro com um texto do programa. Fora de `TRY`, um erro ou um `THROW` encerra o programa com código de saída 2.

`TRY` captura os erros da linguagem: divisão de `Int` por zero, overflow de `Int`, índice fora de array, `List`, `Matrix` ou `Vector`, chave ausente em `Map`, coleção alterada durante `FOREACH`, conversão ou entrada de `Scn` inválida, uso de `NULL` e tamanho de array inválido. O erro também pode vir de uma função chamada no bloco, mesmo por meio de AKSOLVER, AKFLUX, AKOPT, AKODE, AKSIGNAL, AKQUALY ou `Fcc_SORT`.

**Ainda encerram o programa, mesmo dentro de `TRY`:** erros das bibliotecas (como AKMATH, AKTRIX, AKFILE e AKDB), falta de memória, limites de memória, `ASSERT` e underflow em função protegida pela AKSOLVER.

O que o bloco já mudou permanece mudado, e arquivos abertos continuam abertos. `ret`, `BREAK` e `CONTINUE` podem sair de `TRY` e de `CATCH`. Um `TRY` pode ficar dentro de outro, e um erro dentro de `CATCH` vai para o `TRY` de fora.

`Error` só é um tipo depois de `CATCH`. Dois `CATCH` da mesma função podem usar o mesmo nome de variável, se um não estiver dentro do outro. Um programa que já usa `TRY`, `CATCH`, `THROW` ou `Error` como nome continua compilando.

## Verificações

`ASSERT condition, "message";` interrompe o programa com código de saída 2 quando a condição é falsa. A mensagem é um literal de texto.

## Mais de um arquivo

`IMPORT "file.akdl";` disponibiliza as funções e os tipos de outro arquivo. `IMPORT_LIB "file.akdl";` importa uma biblioteca, que é um arquivo cujas funções estão dentro de `LIB NAME :: … ::ELIB`. O caminho é relativo ao arquivo que faz a importação. Cada arquivo importa diretamente o que utiliza, sem ciclos. Há uma biblioteca completa em [applications/custom-library](../../applications/custom-library/boletim.akdl).

`IMPORT_LIB` também declara funções de uma biblioteca `.so` compilada: consulte [examples/nativa.akdl](../../examples/nativa.akdl).

## Memória

Textos, matrizes e outros objetos são liberados automaticamente. Feche arquivos com `Fcc_CLOSE` e conexões com `Fcc_DBCLOSE` ou `Fcc_NETCLOSE`.

## Códigos de saída de um programa

| Código | Significado |
|---|---|
| O valor de `ret` em `Fcc_MAIN` | Encerramento normal |
| 2 | Erro em tempo de execução: a mensagem e a linha do código-fonte são enviadas à saída de erro padrão |
