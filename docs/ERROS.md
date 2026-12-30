# Erros: contrato

Aprovado em 2026-12-30 na [proposta de coleções e erros](PROPOSTA-COLECOES-E-ERROS.md). Uso: [capítulo de tratamento de erros](pt-BR/language.md#tratamento-de-erros).

## Etapa 2: `TRY`, `CATCH` e `THROW`

| Assunto | Regra |
|---|---|
| Sintaxe | `TRY :: … ::ETRY CATCH Error $VR_E :: … ::ECATCH`. Um `CATCH` por `TRY`, obrigatório |
| `THROW` | Aceita qualquer expressão `Str`. O texto não é traduzido |
| Fora de `TRY` | O programa termina com código 2 e a mesma saída de antes |
| `$VR_MESSAGE` | O texto no idioma da execução |
| `$VR_LINE` | A linha em que o erro ocorreu, no arquivo da função que falhou |
| `$VR_CODE` | O identificador da mensagem, igual nos sete idiomas. Vazio em `THROW` |
| Variável do `CATCH` | Vale na função inteira, como as demais. Outro `CATCH` da função pode reusar o nome, se não estiver dentro dele |
| Saídas | `ret`, `BREAK` e `CONTINUE` saem de `TRY` e de `CATCH` |
| Retorno obrigatório | `TRY` conta como retorno se os dois blocos retornam. `THROW` conta como retorno |
| Palavras | Nenhuma é reservada. Um tipo, valor de `ENUM` ou `NAMESPACE` com esses nomes continua valendo |

### O que é capturado

Divisão e resto de `Int` por zero, overflow de `Int`, expoente `Int` negativo, conversões entre tipos, entrada de `Scn`, índice e tamanho de array, índice de `List`, `Matrix` e `Vector`, valor não inicializado desses tipos, uso da lista durante `Fcc_SORT` e acesso por `NULL`.

### O que ainda encerra o programa

| Erro | Motivo |
|---|---|
| Erros das bibliotecas, inclusive AKFILE e AKTRIX | Etapa 4: cada uma precisa desfazer o que deixou pela metade |
| Falta de memória e limites de `AKDLANG_MEMORY` | O programa não teria como continuar com segurança |
| `ASSERT` | Indica defeito do programa |
| Underflow em função protegida pela AKSOLVER | O resultado numérico não seria confiável |
| Estado interno inválido | Defeito da linguagem |

### Função chamada por uma biblioteca

O erro pode ser capturado dentro da função. Se escapar, atravessa o método até o `TRY` de fora, em AKSOLVER, AKFLUX, AKOPT, AKODE, AKSIGNAL, AKQUALY e `Fcc_SORT`. A memória de trabalho é devolvida, a lista em ordenação volta a ter seus itens na ordem anterior e o método pode ser chamado de novo. Em AKQUALY, o caso interrompido não é registrado.

Dentro de uma função protegida, `CATCH` interrompe o programa se houve underflow antes do erro na mesma avaliação, pois a perda pode ter causado o erro. Um valor perdido em uma avaliação anterior e guardado fora da função não é percebido aqui.

### Custo

Sem erro, entrar em um `TRY` grava um registro de 104 bytes no quadro da função e sair dele é uma atribuição. Funções sem `TRY` geram o mesmo código de antes.
