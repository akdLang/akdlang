# AKODE

[🇺🇸 English](../en/libraries/AKODE.md) · [🇧🇷 Português (Brasil)](AKODE.md) · [🇪🇸 Español](../es-ES/libraries/AKODE.md) · [🇫🇷 Français](../fr-FR/libraries/AKODE.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKODE.md) · [🇯🇵 日本語](../ja-JP/libraries/AKODE.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKODE.md)

Problemas de valor inicial, y' = f(t, y).

| Método | Uma equação | Sistema | Ordem |
|---|---|---|---:|
| Euler | `ODEEULER` | `ODEEULERSYS` | 1 |
| Euler melhorado (Heun) | `ODEHEUN` | `ODEHEUNSYS` | 2 |
| Runge-Kutta clássico | `ODERK4` | `ODERK4SYS` | 4 |
| Dormand-Prince com passo adaptativo | – | `ODEADAPT` | 5 |

- O tempo final pode ser anterior ao inicial.
- `ODEPATH` devolve toda a trajetória, com o tempo na primeira coluna. Uma Matrix tem até 8.192 elementos, então (passos + 1) × (componentes + 1) não pode passar disso.
- Em `ODEADAPT`, a tolerância é o erro por passo, relativo a max(1, |y|). O erro acumulado pode ser maior.
- `ODESTEPS` informa os passos aceitos, e `ODEREFUSED`, os refeitos.

**Limitações.** Os métodos são explícitos. Problemas rígidos pedem passos muito pequenos e podem parar no limite.

**Erros.** Solução que deixa o intervalo de Double, passo menor que a precisão do tempo, limite de passos atingido e derivada com outra dimensão.

[Exemplo executável](../../examples/libraries/akode.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_ODEEULER(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solução em T1 pelo método de Euler |
| `Fcc_ODEHEUN(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solução em T1 pelo método de Euler melhorado |
| `Fcc_ODERK4(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solução em T1 por Runge-Kutta de quarta ordem |
| `Fcc_ODEEULERSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | Sistema pelo método de Euler |
| `Fcc_ODEHEUNSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | Sistema pelo método de Euler melhorado |
| `Fcc_ODERK4SYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | Sistema por Runge-Kutta de quarta ordem |
| `Fcc_ODEPATH(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Matrix | Trajetória por Runge-Kutta: t e estado em cada linha |
| `Fcc_ODEADAPT(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Double Tolerancia, Int Limite)` | Vector | Sistema com passo automático (Dormand-Prince 5(4)) |
| `Fcc_ODESTEPS()` | Int | Passos aceitos na última solução |
| `Fcc_ODEREFUSED()` | Int | Passos refeitos pela última solução adaptativa |
<!-- fim -->
