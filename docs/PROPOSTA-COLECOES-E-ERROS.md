# Proposta: coleções e tratamento de erros

**Aprovada pelo responsável em 2026-12-30, com as quatro recomendações.** As etapas 1 e 3 estão no [contrato das coleções](COLECOES.md) e a etapa 2 no [contrato dos erros](ERROS.md); as demais ainda não foram implementadas. As duas mudanças criam palavras e sintaxe, por isso o contrato vem antes do código. A terceira prioridade, a memória, já tem os [limites configuráveis](pt-BR/limitations.md).

## 1. Coleções

### Lista

```text
List<Str> $VR_NOMES;
$VR_NOMES.Fcc_ADD("Bia");
$VR_NOMES.Fcc_ADD("Ana");
$VR_NOMES[0] = "Carla";
$VR_NOMES.Fcc_SORT();
Psh >> $VR_NOMES[0] >> " " >> $VR_NOMES.Fcc_LEN() \L;
```

Métodos: `Fcc_ADD`, `Fcc_INSERT`, `Fcc_REMOVE`, `Fcc_CLEAR`, `Fcc_LEN`, `Fcc_FIND`, `Fcc_SORT` e `Fcc_COPY`.

### Mapa

```text
Map<Str, Int> $VR_ESTOQUE;
$VR_ESTOQUE["caneta"] = 10;
IF $VR_ESTOQUE.Fcc_HAS("caneta") ::
    $VR_ESTOQUE["caneta"] -= 1;
::EIF
```

Métodos: `Fcc_HAS`, `Fcc_REMOVE`, `Fcc_CLEAR`, `Fcc_LEN` e `Fcc_KEYS`, que devolve uma `List`.

### Percorrer

```text
FOREACH Str $VR_N IN $VR_NOMES ::
    Psh >> $VR_N \L;
::EFOREACH
```

### Regras propostas

| Assunto | Regra |
|---|---|
| Tipos aceitos | Todos os escalares, `Str`, `ENUM`, `STRUCT`, `CLASS`, `LIVE STRUCT`, objetos das bibliotecas e outras coleções |
| Atribuição | Compartilha a coleção, como em objetos. `Fcc_COPY` copia |
| Onde cabem | Variável, parâmetro, retorno, atributo de `CLASS` e campo de `STRUCT` |
| Declaração sem valor | Cria a coleção vazia |
| Índice fora da lista ou chave ausente | Erro, que o `TRY` pode capturar |
| Chave de mapa | `Str`, `Int`, `Char`, `Byte`, `Bool` ou `ENUM` |
| Ordem do mapa | A de inserção, para o resultado ser sempre o mesmo |
| Ordenação | Estável. Números e textos em ordem crescente; outros tipos recebem uma função de comparação |
| Mudar o tamanho durante o `FOREACH` | Erro |

Os arrays atuais não mudam.

## 2. Erros

```text
TRY ::
    Int $VR_N = Int($VR_TEXTO);
    Psh >> 100 / $VR_N \L;
::ETRY
CATCH Error $VR_E ::
    Psh >> "Linha " >> $VR_E.$VR_LINE >> ": " >> $VR_E.$VR_MESSAGE \L;
::ECATCH
```

`THROW "saldo insuficiente";` cria um erro do próprio programa. Sem `TRY`, um erro encerra o programa com código 2, como hoje: nenhum programa existente muda.

### Regras propostas

| Assunto | Regra |
|---|---|
| O que se captura | Divisão por zero, overflow, índice, conversão, NULL, domínio das bibliotecas e `THROW` |
| O que não se captura | Falta de memória do sistema e estado interno inválido |
| `$VR_E.$VR_CODE` | O identificador estável da mensagem, como `R129`, igual nos sete idiomas. Vazio no `THROW` |
| `FINALLY` | Roda sempre, inclusive com `ret`, `BREAK` e `CONTINUE` |
| Dentro de uma função chamada por AKSOLVER, AKFLUX, AKOPT ou AKODE | O erro pode ser capturado ali. Se escapar, atravessa o método até o `TRY` de fora |

**Por que `TRY`, e não um tipo de resultado:** as 700 funções atuais encerram o programa em vez de devolver um resultado. Com `TRY`, todas passam a ser tratáveis sem mudar a assinatura.

**Maior risco:** hoje o runtime pode parar no meio de uma conta porque o processo termina. Para continuar, arquivos, memória temporária e estado dos métodos numéricos precisam ser desfeitos em cada ponto de parada. É preciso revisar as bibliotecas uma a uma e testar com falhas simuladas.

## 3. Memória: o que falta

`Matrix` e `Vector` continuam com 8.192 elementos. Alguns algoritmos guardam linhas inteiras na pilha, e um objeto maior poderia estourá-la. A ampliação exige revisar esses algoritmos e aceitar um tamanho calculado na execução: hoje só um número literal é aceito.

## Etapas

Cada etapa é um PR com testes, documentação e revisão.

| Etapa | Entrega |
|---|---|
| 1 | `List` de `Int`, `Double`, `Str` e objetos, com índice e `Fcc_SORT` |
| 2 | `TRY`, `CATCH` e `THROW`, com os erros da linguagem |
| 3 | `Map` e `FOREACH` |
| 4 | Erros de todas as bibliotecas dentro do `TRY` e `FINALLY` |
| 5 | Os demais tipos nas coleções, e coleções dentro de coleções |
| 6 | `Matrix` e `Vector` maiores e com tamanho calculado |

## Decisões

1. **Sintaxe:** `List<Str>` e `Map<Str, Int>`, como em Java e C#? Recomendado.
2. **Chamadas:** métodos, `$VR_L.Fcc_ADD(x)`, em vez de funções, `Fcc_LISTADD($VR_L, x)`? Recomendado, porque não ocupa nomes de função.
3. **Palavras novas:** `List`, `Map`, `Error`, `TRY`, `CATCH`, `FINALLY`, `THROW`, `FOREACH` e `IN`. Um programa que já usa uma delas como nome continua compilando? Recomendado: sim, a palavra só vale onde a sintaxe nova é possível.
4. **Congelamento:** o README registra o congelamento de funcionalidades de 2026-12-24. Estas entregas entram antes da Beta, na alpha.3? Recomendado, porque mudam a linguagem.
