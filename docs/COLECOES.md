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

## Etapas seguintes

`TRY`/`CATCH`/`THROW` ([contrato](ERROS.md)); `Map` e `FOREACH`; erros das bibliotecas e `FINALLY`; demais tipos e coleções dentro de coleções; `Matrix` e `Vector` maiores.
