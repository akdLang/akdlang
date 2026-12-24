# akdLang · Sprint 07 · REF e FBACK

`REF` permite que a função altere a variável de quem chamou. [FBACK](#fback) permite passar uma função como argumento.

## REF

O [exemplo executável](../examples/ref.akdl) dobra uma variável, troca dois elementos de um array e altera uma STRUCT. A [validação](testes/ref.md) lista os casos por regra.

```akdl
VOID Fcc_DOBRAR(REF Int $VR_X) ::
    $VR_X = $VR_X * 2;
::EFcc

Int Fcc_MAIN () ::
    Int $VR_A = 5;
    Fcc_DOBRAR(REF $VR_A);
    Psh >> $VR_A \L;      // 10
    ret 0;
::EFcc
```

### Regras

- `REF` vem antes do tipo no parâmetro e antes do argumento na chamada. A falta de um dos dois é erro de compilação.
- O argumento é uma variável, um campo de STRUCT ou LIVE STRUCT, ou um elemento de array. O índice é avaliado uma vez, antes da chamada.
- O tipo deve ser igual ao do parâmetro. Não há conversão, nem de Byte para Int. Um alias de DEFINITION equivale ao tipo base.
- Literal, expressão, chamada, parênteses e CONST são rejeitados.
- `REF` não existe em variável local, campo, retorno, CONST nem DEFINITION. Por isso, uma referência não pode ser guardada nem retornada e nunca sobrevive à variável original.
- Não há aritmética de ponteiros. Dentro da função, o parâmetro é usado como uma variável comum, e toda operação atinge o valor original.
- Um parâmetro REF pode ser repassado com `REF` a outra função, inteiro ou por campo.

Todos os tipos declaráveis são aceitos, inclusive STRUCT, LIVE STRUCT, Matrix, Vector e File. Em LIVE STRUCT, Matrix e Vector, `REF` permite trocar a instância ou a matriz inteira de quem chamou.

### Detalhes

- A mesma variável pode ir para dois parâmetros REF da mesma chamada. Os dois nomes indicam o mesmo valor, e cada escrita aparece no outro.
- Os argumentos são avaliados da esquerda para a direita. Um argumento por valor guarda o valor daquele momento, mesmo que uma chamada seguinte altere a variável.
- Se a função troca ou solta a LIVE STRUCT que contém o campo recebido, a referência continua válida até o fim da chamada e atinge a instância original.
- `REF` não se aplica a parâmetro array, que já [compartilha os dados](SPRINT-06.md#funções).
- Uma função com parâmetro REF não serve como callback de AKSOLVER ou AKFLUX, que exigem `Double(Double)` ou `Vector(Vector)`. Ela pode ser chamada dentro de um callback, e as marcas de underflow acompanham o valor.

### Fora desta entrega

- Elemento de Matrix ou Vector como argumento REF. Passe a matriz e o índice.
- Consolidação do GC. O coletor não mudou nesta sprint.

### Compatibilidade

`REF` passa a ser palavra reservada. Um programa que usava `REF` como nome de DEFINITION, ENUM, valor de ENUM ou STRUCT precisa trocar esse nome. Os demais programas válidos não mudam de resultado. No editor, AKD315 indica uso incorreto de REF, e o depurador mostra o valor original no parâmetro.

## FBACK

FBACK vem de *function back*. O [exemplo executável](../examples/fback.akdl) escolhe uma operação e ordena um array com dois critérios. A [validação](testes/fback.md) lista os casos por regra.

```akdl
FBACK Int Operacao(Int $VR_A, Int $VR_B);

Int Fcc_SOMAR(Int $VR_A, Int $VR_B) ::
    ret $VR_A + $VR_B;
::EFcc

Int Fcc_APLICAR(Operacao $VR_F, Int $VR_X, Int $VR_Y) ::
    ret $VR_F($VR_X, $VR_Y);
::EFcc

Int Fcc_MAIN () ::
    Psh >> Fcc_APLICAR(Fcc_SOMAR, 3, 4) \L;      // 7
    ret 0;
::EFcc
```

### Regras do FBACK

- `FBACK Tipo Nome(parâmetros);` declara a assinatura antes das funções, junto de ENUM e STRUCT. O retorno pode ser VOID. Os parâmetros são escritos como em uma função, inclusive com `REF` e `[]`, e podem usar um FBACK já declarado.
- O nome só serve como tipo de parâmetro. Variável local, campo, retorno, CONST, DEFINITION, array e `REF` são rejeitados.
- O argumento é o nome de uma função do programa, sem aspas nem parênteses, ou um parâmetro FBACK repassado. A função pode estar antes ou depois no arquivo.
- O retorno e os parâmetros da função devem ser iguais aos do FBACK, sem conversão. Os nomes dos parâmetros não contam. Dois FBACK de mesma assinatura são equivalentes.
- O parâmetro só pode ser chamado ou repassado. Não pode ser guardado, retornado, comparado, impresso nem receber NULL. Por isso, sempre indica uma função válida.
- Na chamada pelo parâmetro, os argumentos seguem as regras comuns, inclusive a conversão entre números.
- `Fcc_MAIN` e funções de biblioteca não podem ser passadas. Para usar uma delas, escreva uma função que a chame.

### AKSOLVER e AKFLUX

O nome da função pode vir sem aspas. `Fcc_NEWTON(Fcc_F, ...)` equivale a `Fcc_NEWTON("Fcc_F", ...)`, que continua válido. As assinaturas exigidas são as mesmas. Uma função chamada por FBACK dentro de um cálculo mantém as marcas de underflow.

### Fora da entrega do FBACK

Repassar um parâmetro FBACK a AKSOLVER ou AKFLUX, que exigem uma função conhecida na compilação, e funções anônimas.

### Compatibilidade do FBACK

`FBACK` passa a ser palavra reservada. Um programa que usava `FBACK` como nome de tipo ou valor de ENUM precisa trocar esse nome. Os demais programas válidos não mudam de resultado. No editor, AKD316 indica uso incorreto de FBACK, e o depurador mostra o parâmetro como `<referencia>`.
