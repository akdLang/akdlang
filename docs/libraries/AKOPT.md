# AKOPT

[🇺🇸 English](../en/libraries/AKOPT.md) · [🇧🇷 Português (Brasil)](AKOPT.md) · [🇪🇸 Español](../es-ES/libraries/AKOPT.md) · [🇫🇷 Français](../fr-FR/libraries/AKOPT.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKOPT.md) · [🇯🇵 日本語](../ja-JP/libraries/AKOPT.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKOPT.md)

Mínimos e máximos de funções do programa.

| Função | Método | Quando usar |
|---|---|---|
| `MINIMIZE1`, `MAXIMIZE1` | Brent | Uma variável, em um intervalo |
| `GOLDEN` | Seção áurea | Uma variável, convergência previsível |
| `MINIMIZE`, `MAXIMIZE` | Nelder-Mead | Sem gradiente, até cerca de 10 variáveis |
| `GRADMIN` | BFGS com gradiente numérico | Função suave |
| `GRADMINWITH` | BFGS com gradiente do programa | Função suave, maior precisão |

- A função é passada pelo nome, como `Fcc_CUSTO`, ou por um parâmetro FBACK.
- Todos encontram um extremo **local** (mínimo ou máximo, conforme o método). Em um intervalo com vários, o resultado pode ser qualquer um deles.
- **Confira `OPTCONVERGED` depois de cada busca.** Se for falso, o resultado é o melhor ponto encontrado, e `OPTSTATUS` diz por que a busca parou.
- Em `GRADMIN`, a tolerância é sobre o gradiente. O gradiente numérico raramente permite menos de 1e-7.

**Erros.** Intervalo invertido, tolerância não positiva, função que devolve NaN ou infinito e gradiente com outra dimensão.

[Exemplo executável](../../examples/libraries/akopt.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_MINIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Mínimo no intervalo pelo método de Brent |
| `Fcc_MAXIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Máximo no intervalo pelo método de Brent |
| `Fcc_GOLDEN(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Mínimo no intervalo pela seção áurea |
| `Fcc_MINIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Mínimo sem derivadas pelo método de Nelder-Mead |
| `Fcc_MAXIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Máximo sem derivadas pelo método de Nelder-Mead |
| `Fcc_GRADMIN(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Mínimo por BFGS com gradiente numérico |
| `Fcc_GRADMINWITH(FBACK Double(Vector) Funcao, FBACK Vector(Vector) Gradiente, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Mínimo por BFGS com o gradiente do programa |
| `Fcc_GRADIENT(FBACK Double(Vector) Funcao, Vector Ponto)` | Vector | Gradiente numérico |
| `Fcc_OPTCONVERGED()` | Bool | Informa se a última busca atingiu a tolerância |
| `Fcc_OPTITER()` | Int | Iterações da última busca |
| `Fcc_OPTVALUE()` | Double | Valor da função no ponto encontrado |
| `Fcc_OPTSTATUS()` | Str | Motivo do fim da última busca |
<!-- fim -->
