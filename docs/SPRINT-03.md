# akdLang · Sprint 03 · Controle de fluxo

O [exemplo executável](../examples/controle-fluxo.akdl) combina as quatro construções. A [validação](testes/controlflow.md) lista os casos por regra.

## DO e WHILE

```akdl
DO ::
    $VR_I++;
::EDO WHILE $VR_I < 10;
```

O corpo executa uma vez antes do primeiro teste. O laço repete enquanto a condição for verdadeira. O ponto e vírgula final é obrigatório. A condição segue as regras de `WHILE`.

## SWITCH

```akdl
SWITCH $VR_N ::
    CASE 1 :: Psh >> "um"; ::ECASE
    CASE 2, 3 :: Psh >> "dois ou tres"; ::ECASE
    DEFAULT :: Psh >> "outro"; ::ECASE
::ESWITCH
```

- A expressão deve ser Int ou Char, inclusive por alias de `DEFINITION`. Ela é avaliada uma única vez. Bool, Byte e os demais tipos são rejeitados, sem promoção implícita.
- Cada CASE recebe uma ou mais constantes do mesmo tipo da expressão. Para Int, use um literal decimal, `0x` ou `0b`, com sinal opcional. Para Char, use um literal entre aspas simples. Expressões como `1+1` e variáveis não são constantes de CASE.
- A repetição é verificada pelo valor em todo o SWITCH. `CASE 10` e `CASE 0xA` são repetidos.
- Só o bloco correspondente executa. Não há passagem para o CASE seguinte.
- DEFAULT é opcional, único e vem por último. Sem correspondência e sem DEFAULT, a execução continua depois de `::ESWITCH`.

Como nos literais de [CORE-004](CORE-004-O4.md), a magnitude máxima é 2⁶³−1. O valor −2⁶³ não pode ser escrito em um CASE. A [Sprint 02](SPRINT-02.md) acrescenta ENUM ao SWITCH e CONST ao CASE.

## BREAK e CONTINUE

`BREAK;` encerra o laço mais interno. `CONTINUE;` vai para a próxima iteração desse laço, passando pelo incremento em FOR e pela condição em WHILE e DO. SWITCH não é um laço. Dentro de um CASE, os dois atuam sobre o laço que contém o SWITCH. Fora de um laço, inclusive em um SWITCH isolado, a compilação falha.

## Retorno obrigatório

Funções Bool, Byte e Char exigem retorno em todos os caminhos. Um SWITCH atende à regra quando tem DEFAULT e todos os blocos retornam. Um DO atende quando o corpo retorna e não contém BREAK nem CONTINUE desse laço. FOR e WHILE continuam sem atender, pois podem não executar.

## Compatibilidade e implementação

`DO`, `EDO`, `SWITCH`, `ESWITCH`, `CASE`, `ECASE`, `DEFAULT`, `BREAK` e `CONTINUE` passam a ser reservadas em `DEFINITION`. Um programa que usava uma delas como alias precisa renomeá-la. Os outros identificadores têm prefixo e não são afetados.

O SWITCH compara o valor com as constantes em sequência, com custo linear no número de constantes. Runtime, ABI e bibliotecas permanecem inalterados. O DO tem um ponto seguro do GC antes de cada teste. No editor, AKD309 indica desvio fora de laço e AKD310 indica erro de SWITCH, CASE ou DEFAULT.
