# Backlog técnico

## TECH-005 · Custo do rastreamento de underflow em callbacks

Pendente. Otimização adiada enquanto a confiabilidade numérica do [PR 15](https://github.com/thiagoalanjs/akade-lang/pull/15) está em revisão. [Relatório técnico](testes/bug003-origem.md).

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

[Comparação com 9a7c98b](testes/evidencias/origem-pares.csv) · [Comparação com 68064c1](testes/evidencias/origem-acumulado.csv). Execute `python3 qa/benchmark-provenance.py CAMINHO_BASE ./akdlangc` para cada revisão. Os CSV incluem tamanho do ELF e pico de payload do GC.

Na etapa futura, investigar separadamente custo de consulta a fenv, ponte e manipulação de marcas. Para aceite, demonstrar redução reproduzível com as mesmas cargas, informar dispersão, memória e tamanho dos executáveis, preservar as expectativas históricas, os diagnósticos e a independência entre avaliações. Reexecutar o gate, sanitizers e testes de estresse. Não habilitar modos de compilação que descartem as exceções monitoradas.

## TECH-006 · IMPORT no editor e no depurador

Resolvido na [Sprint 09](SPRINT-09.md#import-no-editor). A interface real do VS Code continua sem teste automatizado.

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

Pendente. O limite homologado de 8.192 elementos restringe sinais a 8.192 amostras, espectros a 4.096 e trajetórias de AKODE. Ampliá-lo muda um contrato, mensagens e testes existentes. Requer aprovação do responsável.

## TECH-009 · Fcc_ROUND na AKMATH

Aprovado pelo responsável para a Sprint 10. Ainda não implementado.

`Fcc_ROUND(Double Valor, Int Casas)` devolve Double: `Fcc_ROUND(33.212, 2)` é o Double mais próximo de 33.21.

- Arredonda como `Fcc_FMTFIXED`, pelo valor binário exato, para que o número e o texto concordem. Casas de 0 a 100.
- O nome não é reservado, como nas funções novas da AKFILE. Um programa que já tem uma `Fcc_ROUND` continua usando a dele.
- O texto que o `Psh` mostra é tratado no TECH-010.

## TECH-010 · Psh com o menor texto exato

Aprovado pelo responsável para a Sprint 10. Ainda não implementado.

O `Psh` passa a mostrar um número real com a menor quantidade de dígitos que relê o mesmo valor, em vez de 17 dígitos fixos em Double e 9 em Float. Nenhuma precisão se perde.

| Valor | Hoje | Depois |
|---|---|---|
| `33.21` | `33.210000000000001` | `33.21` |
| `0.1+0.2` | `0.30000000000000004` | `0.30000000000000004` |
| `5.0` | `5` | `5` |

- Vale também para Vector, Matrix e Complex no `Psh` e para o depurador.
- A regra já existe em `shortest`, de `bibliotecas/akconvert.c`. Float precisa de uma versão própria, de até 9 dígitos.
- Muda uma saída homologada. Cada valor esperado alterado nos testes precisa de justificativa e revisão, e o novo valor vem de uma referência independente, como o `repr` do Python.
- Medir o custo em programas que imprimem muito.
- **A decidir:** `Str(Double)` tem hoje o mesmo formato do `Psh`. A recomendação é mudar os dois juntos, para que o texto seja igual.

## Pendências das bibliotecas para a Beta

- **AKDB:** testar com um servidor MySQL da Oracle, ler linha a linha, `BLOB` como bytes e TLS no Redis.
- **AKNET:** testar IPv6 em uma máquina que o tenha e atender várias conexões ao mesmo tempo.
- **AKASTRO:** precessão e órbitas parabólicas e hiperbólicas.
- **AKODE:** método implícito para problemas rígidos.
- **AKPIXEL:** orientação EXIF e PNG de 16 bits sem redução.
- **Testes extensivos** de todas as bibliotecas, inclusive desempenho, conforme a [estratégia Alpha/Beta](../CONTRIBUTING.md).
