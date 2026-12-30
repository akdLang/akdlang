# AKRAND

[🇺🇸 English](../en/libraries/AKRAND.md) · [🇧🇷 Português (Brasil)](AKRAND.md) · [🇪🇸 Español](../es-ES/libraries/AKRAND.md) · [🇫🇷 Français](../fr-FR/libraries/AKRAND.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKRAND.md) · [🇯🇵 日本語](../ja-JP/libraries/AKRAND.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKRAND.md)

Números pseudoaleatórios reproduzíveis a partir de uma semente. Não servem para segurança: use `RANDOMHEX`, da [AKCRYPTO](AKCRYPTO.md).

[Exemplo executável](../../examples/montecarlo.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_SEED(Int)` | Int | Define semente; retorna Int 0 |
| `Fcc_RANDOM()` | Double | Double uniforme em [0,1) |
| `Fcc_RANDINT(Int, Int)` | Int | Int uniforme em [a,b], inclusivo, inclusive todo Int64 |
| `Fcc_UNIFORM(Double, Double)` | Double | Double em [a,b); se iguais, retorna a |
| `Fcc_NORMAL(Double, Double)` | Double | Amostra normal; desvio >=0, se zero retorna média |
| `Fcc_SHUFFLE(Vector)` | Vector | Novo vetor embaralhado, sem alterar original |
<!-- fim -->
