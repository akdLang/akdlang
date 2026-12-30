# AKOPT

[🇺🇸 English](../../en/libraries/AKOPT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKOPT.md) · [🇪🇸 Español](../../es-ES/libraries/AKOPT.md) · [🇫🇷 Français](AKOPT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKOPT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKOPT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKOPT.md)

Minima et maxima des fonctions du programme.

| Fonction | Méthode | Utilisation |
|---|---|---|
| `MINIMIZE1`, `MAXIMIZE1` | Brent | Une variable, dans un intervalle |
| `GOLDEN` | Section dorée | Une variable, convergence prévisible |
| `MINIMIZE`, `MAXIMIZE` | Nelder-Mead | Sans gradient, jusqu’à environ 10 variables |
| `GRADMIN` | BFGS avec gradient numérique | Fonction lisse |
| `GRADMINWITH` | BFGS avec gradient du programme | Fonction lisse, précision accrue |

- La fonction est passée par son nom, comme `Fcc_CUSTO`, ou par un paramètre FBACK.
- Ces méthodes trouvent un extremum **local**, minimum ou maximum selon la fonction appelée. Dans un intervalle qui en compte plusieurs, le résultat peut être n’importe lequel d’entre eux.
- **Vérifiez `OPTCONVERGED` après chaque recherche.** Si cette valeur est fausse, le résultat est le meilleur point trouvé, et `OPTSTATUS` indique pourquoi la recherche s’est arrêtée.
- Dans `GRADMIN`, la tolérance porte sur le gradient. Le gradient numérique permet rarement d’atteindre moins de 1e-7.

**Erreurs.** Intervalle inversé, tolérance non positive, fonction renvoyant NaN ou l’infini et gradient de dimension différente.

[Exemple exécutable](../../../examples/libraries/akopt.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_MINIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Minimum dans l'intervalle par la méthode de Brent |
| `Fcc_MAXIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Maximum dans l'intervalle par la méthode de Brent |
| `Fcc_GOLDEN(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Minimum dans l'intervalle par la section dorée |
| `Fcc_MINIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Minimum sans dérivées par la méthode de Nelder-Mead |
| `Fcc_MAXIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Maximum sans dérivées par la méthode de Nelder-Mead |
| `Fcc_GRADMIN(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Minimum par BFGS avec gradient numérique |
| `Fcc_GRADMINWITH(FBACK Double(Vector) Funcao, FBACK Vector(Vector) Gradiente, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Minimum par BFGS avec le gradient du programme |
| `Fcc_GRADIENT(FBACK Double(Vector) Funcao, Vector Ponto)` | Vector | Gradient numérique |
| `Fcc_OPTCONVERGED()` | Bool | Indique si la dernière recherche a atteint la tolérance |
| `Fcc_OPTITER()` | Int | Itérations de la dernière recherche |
| `Fcc_OPTVALUE()` | Double | Valeur de la fonction au point trouvé |
| `Fcc_OPTSTATUS()` | Str | Motif de fin de la dernière recherche |
<!-- fim -->
