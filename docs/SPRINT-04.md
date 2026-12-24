# akdLang · Sprint 04 · ASSERT

O [exemplo executável](../examples/assert.akdl) confere a entrada e o resultado de uma função. A [validação](testes/assert.md) lista os casos por regra.

```akdl
ASSERT $VR_N >= 0;
ASSERT $VR_N >= 0, "N nao pode ser negativo";
```

## Regras

- A condição segue as regras do IF. Aceita Int, Float, Double, Bool e Byte, inclusive o resultado de comparações e de operadores lógicos. Zero é falso. Str, Char, ENUM, NULL e os demais tipos precisam de uma comparação.
- A condição é avaliada uma única vez. Se for verdadeira, a execução continua sem nenhuma saída.
- A mensagem é opcional e deve ser um texto literal entre aspas duplas. Variável, CONST, expressão, conversão e literal Char são rejeitados na compilação. Os escapes são os de Str.
- ASSERT está sempre ativo, também em `--debug`. Não há opção para desligá-lo.

## Falha

O programa encerra com o código 2, o mesmo dos demais erros de execução. A saída já escrita por `Psh` é preservada. O stderr recebe a mensagem e a linha em que o ASSERT começa:

```text
akdLang runtime: ASSERT falhou: N nao pode ser negativo
AKD_RUNTIME /caminho/assert.akdl:3: ASSERT falhou: N nao pode ser negativo
```

Sem mensagem, ou com `""`, o texto é `ASSERT falhou`. Um erro ao avaliar a condição, como uma divisão por zero, mantém a própria mensagem.

## Compatibilidade e implementação

- `ASSERT` passa a ser reservada. Um alias, ENUM, valor de ENUM ou STRUCT com esse nome precisa ser renomeado.
- ASSERT não substitui `ret`. Uma função que exige retorno em todos os caminhos continua exigindo depois de `ASSERT FALSE;`.
- Com a condição verdadeira, o custo é o de um IF. O runtime ganhou uma função, que usa o encerramento dos demais erros.
- No editor, AKD314 indica mensagem que não é texto literal. Há sugestão da palavra e snippet.
