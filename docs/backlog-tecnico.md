# Backlog técnico

## TECH-005 · Custo do rastreamento de underflow em callbacks

Pendente. Otimização adiada enquanto a confiabilidade numérica do [PR 15](https://github.com/thiagoalanjs/akade-lang/pull/15) está em revisão. [Relatório técnico](tests/bug003-origem.md).

Medianas em microssegundos por chamada. Cada comparação usa três aquecimentos, 30 pares por carga, ordem alternada e uma CPU. As colunas de variação comparam o candidato 84bdd59 à base indicada em campanhas separadas. As cargas são sintéticas e Newton aceita o ponto inicial quando o resíduo é limpo. A variação é local e não representa toda aplicação.

| Carga | 9a7c98b | 84bdd59 | Desde 9a7c98b | Desde 68064c1 |
|---|---:|---:|---:|---:|
| Newton escalar sem AKFLUX | 0,11822 | 0,16817 | +42,26% | +4,49% |
| Derivada em Newton | 0,21288 | 0,22451 | +5,46% | +19,25% |
| Simpson 4 em Newton | 0,33339 | 0,39264 | +17,77% | +43,32% |
| Trapézios 128 em Newton | 4,66849 | 4,80270 | +2,87% | +80,27% |
| Derivada de Simpson em Newton | 0,63468 | 0,67964 | +7,08% | +63,76% |
| Simpson isolado | 0,92842 | 0,93805 | +1,04% | +35,32% |
| Newton vetorial com derivada | 0,38533 | 0,39448 | +2,38% | +16,24% |

[Comparação com 9a7c98b](tests/evidence/origem-pares.csv) · [Comparação com 68064c1](tests/evidence/origem-acumulado.csv). Execute `python3 qa/benchmark-provenance.py CAMINHO_BASE ./akdlangc` para cada revisão. Os CSV incluem tamanho do ELF e pico de payload do GC.

Na etapa futura, investigar separadamente custo de consulta a fenv, ponte e manipulação de marcas. Para aceite, demonstrar redução reproduzível com as mesmas cargas, informar dispersão, memória e tamanho dos executáveis, preservar as expectativas históricas, os diagnósticos e a independência entre avaliações. Reexecutar o gate, sanitizers e testes de estresse. Não habilitar modos de compilação que descartem as exceções monitoradas.

## TECH-006 · IMPORT no editor e no depurador

Resolvido na [Sprint 09](SPRINT-09.md#import-no-editor). A interface real do VS Code tem teste automatizado desde a Sprint 10, em `extension/tests/interface.js`.

## TECH-007 · Extensões de IMPORT_LIB para bibliotecas compiladas

Parcial. A base foi entregue na [Sprint 08](SPRINT-08.md#bibliotecas-compiladas) e o `int` de 32 bits, na [Sprint 09](SPRINT-09.md#int-do-c-em-import_lib). As bibliotecas da Sprint 09 não dependem do que falta:

| Prioridade | Item | Uso |
|---|---|---|
| 1 | Arrays e Vector na chamada, como ponteiro e quantidade | Bibliotecas numéricas em C |
| 2 | STRUCT, por ponteiro | Bibliotecas com opções em estruturas |
| 3 | Callbacks da biblioteca para o programa | Ordenação, eventos |
| 4 | Declarações geradas a partir de um cabeçalho C | Conveniência |
| 5 | `Float`, `Char`, Matrix, `REF` e inteiros sem sinal | Casos isolados |

## TECH-008 · Tamanho de Matrix e Vector

Pendente. O limite homologado de 8.192 elementos restringe sinais a 8.192 amostras, espectros a 4.096 e trajetórias de AKODE. Ampliá-lo muda um contrato, mensagens e testes existentes. O responsável aprovou limites de memória maiores e configuráveis em 2026-12-30: os totais por grupo foram ampliados, e este item é a etapa 6 da [proposta](PROPOSTA-COLECOES-E-ERROS.md).

## TECH-009 · Fcc_ROUND na AKMATH

Resolvido na Sprint 10. `Fcc_ROUND(Double Valor, Int Casas)` devolve o Double mais próximo do texto de `Fcc_FMTFIXED`. Casas de 0 a 100. NaN e infinito passam sem mudança, como nas demais funções da AKMATH. O nome não é reservado.

## TECH-010 · Formato de números reais no Psh

Decidido pelo responsável: o formato é opcional. `Psh` e `Str` continuam como estão, e o programa pede outro formato quando quiser:

| Pedido | Resultado |
|---|---|
| `Psh >> 33.21` | `33.210000000000001` |
| `Psh >> Fcc_FMTFIXED(33.212, 2)`, da AKFORMAT | `33.21`, com duas casas |
| `Psh >> Fcc_DOUBLESTR(33.21, 0)`, da AKCONVERT | `33.21`, o menor texto exato |

As duas funções já existem. Não há nada a implementar.

## TECH-011 · Revisão das traduções por falantes nativos

Pendente, para a Beta. Severidade baixa: não afeta resultados nem o código gerado. As 740 mensagens, os 92 textos do editor, as 616 descrições de funções e as perguntas do instalador foram traduzidos por IA. Os testes conferem que as mensagens, os textos do editor e as descrições existem em todos os idiomas, e que as mensagens têm os mesmos parâmetros, mas não se soam naturais. As perguntas do instalador não têm essa conferência automática. O responsável aceitou as traduções como estão na Alpha. As correções são feitas em `locales/`, e as do instalador, em `debian/po/`.

## Pendências das bibliotecas para a Beta

- **AKDB:** ler linha a linha, `BLOB` como bytes e TLS no Redis.
- **AKNET:** testar IPv6 em uma máquina que o tenha e atender várias conexões ao mesmo tempo.
- **AKASTRO:** precessão e órbitas parabólicas e hiperbólicas.
- **AKODE:** método implícito para problemas rígidos.
- **AKPIXEL:** orientação EXIF e PNG de 16 bits sem redução.
- **Testes extensivos** de todas as bibliotecas, inclusive desempenho, conforme a [estratégia Alpha/Beta](../CONTRIBUTING.md).
- **AKMATH:** seno, cosseno e tangente hiperbólicos. Resolvido com `Fcc_SINH`, `Fcc_COSH`, `Fcc_TANH` e as inversas.
