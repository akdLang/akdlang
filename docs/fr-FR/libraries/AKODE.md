# AKODE

[🇺🇸 English](../../en/libraries/AKODE.md) · [🇧🇷 Português (Brasil)](../../libraries/AKODE.md) · [🇪🇸 Español](../../es-ES/libraries/AKODE.md) · [🇫🇷 Français](AKODE.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKODE.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKODE.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKODE.md)

Problèmes à valeurs initiales, y' = f(t, y).

| Méthode | Une équation | Système | Ordre |
|---|---|---|---:|
| Euler | `ODEEULER` | `ODEEULERSYS` | 1 |
| Euler améliorée (Heun) | `ODEHEUN` | `ODEHEUNSYS` | 2 |
| Runge-Kutta classique | `ODERK4` | `ODERK4SYS` | 4 |
| Dormand-Prince à pas adaptatif | – | `ODEADAPT` | 5 |

- Le temps final peut être antérieur au temps initial.
- `ODEPATH` renvoie toute la trajectoire, avec le temps dans la première colonne. Une Matrix contient jusqu’à 8 192 éléments ; (pas + 1) × (composantes + 1) ne doit donc pas dépasser cette valeur.
- Dans `ODEADAPT`, la tolérance représente l’erreur par pas, relative à max(1, |y|). L’erreur cumulée peut être plus grande.
- `ODESTEPS` indique les pas acceptés et `ODEREFUSED`, ceux qui ont été recommencés.

**Limites.** Les méthodes sont explicites. Les problèmes raides exigent des pas très petits et peuvent s’arrêter à la limite.

**Erreurs.** Solution qui sort de l’intervalle de Double, pas inférieur à la précision temporelle, limite de pas atteinte ou dérivée de dimension différente.

[Exemple exécutable](../../../examples/libraries/akode.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_ODEEULER(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solution en T1 par la méthode d'Euler |
| `Fcc_ODEHEUN(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solution en T1 par la méthode d'Euler améliorée |
| `Fcc_ODERK4(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solution en T1 par Runge-Kutta d'ordre 4 |
| `Fcc_ODEEULERSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | Système par la méthode d'Euler |
| `Fcc_ODEHEUNSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | Système par la méthode d'Euler améliorée |
| `Fcc_ODERK4SYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | Système par Runge-Kutta d'ordre 4 |
| `Fcc_ODEPATH(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Matrix | Trajectoire par Runge-Kutta : t et état sur chaque ligne |
| `Fcc_ODEADAPT(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Double Tolerancia, Int Limite)` | Vector | Système à pas automatique (Dormand-Prince 5(4)) |
| `Fcc_ODESTEPS()` | Int | Pas acceptés dans la dernière solution |
| `Fcc_ODEREFUSED()` | Int | Pas refaits par la dernière solution adaptative |
<!-- fim -->
