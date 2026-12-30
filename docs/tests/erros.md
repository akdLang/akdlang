# Erros · TRY, CATCH e THROW · Evidências

Compilação isolada de `62c9a5833fe5d08361614ed4ce988c42a26d9f77`, com 10.810 verificações antes desta entrega. As [capturas](evidence/erros.jsonl) vão de CT-10811 a CT-11100. O [catálogo](README.md#erros--try-catch-e-throw) passa a 11.100 verificações em 553 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-545](scenarios/CEN-545.md) · TRY | 91 | Erros da linguagem capturados, com mensagem, linha e código, e o mesmo erro sem TRY |
| [CEN-546](scenarios/CEN-546.md) · TRY | 9 | THROW: textos, uso fora de TRY e retorno obrigatório |
| [CEN-547](scenarios/CEN-547.md) · TRY | 25 | Saídas por ret, BREAK e CONTINUE, aninhamento e erro que atravessa funções |
| [CEN-548](scenarios/CEN-548.md) · TRY | 23 | Nomes já usados pelos programas |
| [CEN-549](scenarios/CEN-549.md) · TRY | 21 | Erros de compilação |
| [CEN-550](scenarios/CEN-550.md) · TRY | 46 | Funções chamadas por AKSOLVER, AKFLUX, AKOPT, AKODE, AKSIGNAL, AKQUALY e Fcc_SORT |
| [CEN-551](scenarios/CEN-551.md) · TRY | 6 | Memória, coletor e o que é desfeito |
| [CEN-552](scenarios/CEN-552.md) · TRY | 60 | Programas sorteados, comparados com exceções do Python |
| [CEN-553](scenarios/CEN-553.md) · TRY | 9 | Diagnósticos, autocompletar e depurador no editor |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 99,97% | 99,97% |
| akdlangc.cpp branches | 79,59% | 79,76% |
| runtime.c linhas | 99,41% | 99,78% |
| runtime.c branches | 97,03% | 97,06% |

## O que mudou

`TRY`, `CATCH` e `THROW` são a segunda etapa da [proposta de coleções e erros](../PROPOSTA-COLECOES-E-ERROS.md). O [contrato](../ERROS.md) traz as regras e o [capítulo de tratamento de erros](../pt-BR/language.md#tratamento-de-erros), o uso.

Sem `TRY`, um erro encerra o programa com código 2 e o mesmo texto de antes. Cada erro capturado tem um caso igual sem `TRY` que confere isso.

As palavras novas não são reservadas. Os testes incluem programas que já as usavam como nome de `STRUCT`, `CLASS`, `ENUM` e `NAMESPACE`.

## Erro que atravessa uma biblioteca

Uma função do programa chamada por AKSOLVER, AKFLUX, AKOPT, AKODE, AKSIGNAL, AKQUALY ou `Fcc_SORT` pode falhar dentro de um `TRY` de fora. O runtime então desfaz o que a biblioteca deixou pela metade:

- a profundidade e as marcas dos métodos numéricos;
- a memória de trabalho de AKOPT, AKODE e `Fcc_SORT`;
- a lista que estava sendo ordenada, que volta à ordem anterior.

Cada método é interrompido 40 vezes e depois precisa funcionar. O teste em C confere, com ASan e UBSan, que não sobra memória.

## Testes que faltavam

Foram feitas 30 alterações propositais no compilador e no runtime, uma por vez, e cada uma é detectada. Nas primeiras rodadas várias passavam, por exemplo a perda da marca de underflow em `THROW` e a volta dos registradores do processador. Os testes que faltavam entraram. A alteração que traduz o texto de `THROW` é detectada pelos testes de idiomas, e parte das alterações no estado do runtime, pelo teste em C.

## Tempo

Uma medição de cada: entrar em um `TRY` e sair sem erro leva cerca de 4 ns; um `THROW` capturado, cerca de 13 ns. Um cálculo pesado dentro da AKSOLVER ficou cerca de 10% mais lento em programa com `TRY`, e igual nos demais.

## Limites

Erros das bibliotecas ainda encerram o programa dentro de `TRY`, e `FINALLY` ainda não existe. As duas coisas são da etapa 4.

Dentro de uma função protegida pela AKSOLVER, `CATCH` interrompe o programa se algum valor sofreu underflow antes do erro na mesma avaliação. A regra é conservadora: vale também quando o erro não tem relação com a perda.

## Correções da revisão cruzada

- **Underflow:** um erro causado por um valor perdido em um método interno ou em uma função chamada por biblioteca era capturado dentro de função protegida, e a AKSOLVER devolvia um número errado sem aviso. Agora o programa para, também quando a perda veio de uma avaliação anterior.
- **Segunda rodada:** a mesma perda em `Fcc_NEWTONSYSTEM`, que ainda não era percebida.
- **`Fcc_ABS`:** o overflow de `Fcc_ABS` com `Int` era capturado, ao contrário dos demais erros da AKMATH. Agora encerra o programa, como o manual diz.
- **Manual:** AKSIGNAL e AKQUALY entraram na lista de bibliotecas que o erro pode atravessar, nos sete idiomas.

## Cobertura

Nenhum arquivo perdeu cobertura. O arquivo novo do compilador tem 100% das linhas, e o `runtime.c` passou de 99,41% para 99,78%.
