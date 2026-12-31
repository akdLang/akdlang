# Coleções: contrato

Aprovado em 2026-12-30 na [proposta de coleções e erros](PROPOSTA-COLECOES-E-ERROS.md). Uso: [capítulo de listas](pt-BR/language.md#listas).

## Etapa 1: `List`

| Assunto | Regra |
|---|---|
| Sintaxe | `List<Tipo>`. `List` só é palavra da linguagem antes de `<` |
| Itens | `Int`, `Float`, `Double`, `Bool`, `Byte`, `Char`, `Str`, `ENUM`, `CLASS`, `INTF` e `LIVE STRUCT`. Os demais são recusados até a etapa 5 |
| Valor | Uma referência. Atribuição e parâmetro compartilham; `Fcc_COPY` copia os itens, não os objetos |
| Declaração sem valor | Lista vazia, também em atributo, membro `STATIC` e campo de `STRUCT` |
| `NULL`, `==` e `Psh` | Recusados para a lista inteira |
| Índice | De 0 a `Fcc_LEN()-1`, conferido na leitura e na gravação. Na gravação, é conferido de novo depois de calcular o valor, que pode mudar a lista |
| `Fcc_SORT()` | Estável, crescente. Números, `Byte`, `Char` e `Str`. `Str` por código Unicode; `NaN` no fim |
| `Fcc_SORT(função)` | `Int(Tipo, Tipo)`, de qualquer forma aceita por `FBACK`. Obrigatória em `Bool`, `ENUM` e objetos |
| Uso da lista pela função de comparação | Erro |
| Underflow em função protegida | Interrompe o programa ao gravar na lista, que não guarda a marca |
| Memória | Itens somam com os arrays de tamanho calculado no limite de `AKDLANG_MEMORY`. Lixo é coletado antes do erro. `Fcc_SORT` usa mais 16 bytes por item enquanto ordena, fora desse limite |

## Etapa 3: `Map` e `FOREACH`

Uso: [capítulo de mapas](pt-BR/language.md#mapas).

| Assunto | Regra |
|---|---|
| Sintaxe | `Map<Chave, Valor>` e `FOREACH Tipo $VR_X IN colecao :: … ::EFOREACH`. `Map`, `FOREACH` e `IN` não são reservadas |
| Chaves | `Str`, `Int`, `Char`, `Byte`, `Bool` e `ENUM`. `Str` compara o texto |
| Valores | Os mesmos tipos dos itens de `List` |
| Referência, declaração, `NULL`, `==` e `Psh` | Como em `List` |
| Leitura, `+=` e `++` de chave ausente | Erro `R526`, com a chave no texto. Um `Char` aparece como caractere, um `ENUM` pelo ordinal, e um texto com mais de 255 bytes é cortado entre dois caracteres |
| `=` e `Scn` | Trocam o valor ou acrescentam a chave. O lugar é procurado depois de calcular o valor |
| Métodos | `Fcc_HAS`, `Fcc_REMOVE`, que devolve o valor, `Fcc_CLEAR`, `Fcc_LEN`, `Fcc_KEYS` e `Fcc_COPY` |
| Ordem | A de inserção. Trocar o valor mantém o lugar; retirar e inserir de novo leva ao fim |
| Tabela | SipHash-1-3 com semente sorteada em cada execução. A ordem não depende dela. Quem fornece as chaves não consegue escolher textos que tornem o mapa lento |
| `FOREACH` | Itens de `List` ou chaves de `Map`. A coleção é calculada uma vez e continua viva até o fim do laço. Se um erro sai do laço para um `CATCH` da mesma função, ela pode continuar viva até a função terminar |
| Variável do `FOREACH` | Cópia do item, com as conversões de uma atribuição. Vale na função inteira. Outro `FOREACH` com o mesmo tipo pode reusar o nome, se não estiver dentro do primeiro |
| Mudar o tamanho durante o `FOREACH` | Erro `R528` na volta seguinte, inclusive depois do último item e se o tamanho voltou ao anterior. Trocar valores e ordenar é permitido, e `BREAK` antes da volta seguinte evita o erro |
| Underflow em função protegida | Interrompe o programa ao gravar um valor ou ao usar uma chave calculada com perda |
| Memória | 40 bytes por lugar, no mesmo limite de `List`. Os lugares dobram quando faltam e não diminuem, exceto em `Fcc_CLEAR`. Se o dobro passa do limite, o mapa é refeito no mesmo tamanho, sem as chaves retiradas. Com o mapa quase cheio, isso pode se repetir a cada troca de chave e deixar o programa lento |

`FOREACH` sobre `Map` entrega só as chaves. A proposta não dizia o que ele entregaria.

## Etapas seguintes

A etapa 2, `TRY`/`CATCH`/`THROW`, tem [contrato próprio](ERROS.md). Faltam: erros das bibliotecas e `FINALLY`; demais tipos e coleções dentro de coleções; `Matrix` e `Vector` maiores.
