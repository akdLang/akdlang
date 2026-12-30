# AKUNIT

[🇺🇸 English](../../en/libraries/AKUNIT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKUNIT.md) · [🇪🇸 Español](../../es-ES/libraries/AKUNIT.md) · [🇫🇷 Français](AKUNIT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKUNIT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKUNIT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKUNIT.md)

Conversion d’unités avec vérification des dimensions.

- Une unité est un produit de symboles avec des puissances entières : `kg*m/s^2`, `km/h`, `m^-1`.
- `m/s/s` équivaut à `m/s^2` : chaque barre ne divise que par le symbole suivant.
- Les préfixes du SI, de `y` à `Y`, s’appliquent aux unités du SI. Un symbole exact a priorité sur un préfixe : `min` est la minute, et `cd` la candela.
- `degC` et `degF` ont leur propre origine et ne peuvent être combinés avec d’autres unités. Pour les différences de température, utilisez `K` ou `degR`.
- Le radian et le tour sont sans dimension ; `rad/s` et `Hz` sont donc compatibles. Vérifiez le sens physique.
- `kn` désigne le nœud. Les facteurs sont les facteurs exacts du SI, du CODATA 2022 et de l’IAU.

**Erreurs.** Unité inconnue, dimensions différentes et température inférieure au zéro absolu. `UNITVALID` et `UNITCOMPATIBLE` effectuent les vérifications au préalable.

[Exemple exécutable](../../../examples/libraries/akunit.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_UNITCONVERT(Double Valor, Str De, Str Para)` | Double | Convertit entre unités de même grandeur |
| `Fcc_UNITCOMPATIBLE(Str A, Str B)` | Bool | Indique si les unités mesurent la même grandeur |
| `Fcc_UNITVALID(Str Unidade)` | Bool | Indique si l'unité est reconnue |
| `Fcc_UNITFACTOR(Str Unidade)` | Double | Valeur de l'unité dans le SI |
| `Fcc_UNITDIMENSION(Str Unidade)` | Str | Unités de base du SI, comme m*kg*s^-2 |
| `Fcc_UNITERR()` | Str | Motif de la dernière unité invalide |
<!-- fim -->
