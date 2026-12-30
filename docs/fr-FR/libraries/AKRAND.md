# AKRAND

[🇺🇸 English](../../en/libraries/AKRAND.md) · [🇧🇷 Português (Brasil)](../../libraries/AKRAND.md) · [🇪🇸 Español](../../es-ES/libraries/AKRAND.md) · [🇫🇷 Français](AKRAND.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKRAND.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKRAND.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKRAND.md)

Nombres pseudo-aléatoires reproductibles à partir d’une graine. Ils ne conviennent pas à la sécurité : utilisez `RANDOMHEX`, d’[AKCRYPTO](AKCRYPTO.md).

[Exemple exécutable](../../../examples/montecarlo.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_SEED(Int)` | Int | Définit la graine ; renvoie Int 0 |
| `Fcc_RANDOM()` | Double | Double uniforme dans [0,1) |
| `Fcc_RANDINT(Int, Int)` | Int | Int uniforme dans [a,b], bornes incluses, même tout Int64 |
| `Fcc_UNIFORM(Double, Double)` | Double | Double dans [a,b) ; s'ils sont égaux, renvoie a |
| `Fcc_NORMAL(Double, Double)` | Double | Tirage normal ; écart >=0, si nul renvoie la moyenne |
| `Fcc_SHUFFLE(Vector)` | Vector | Nouveau vecteur mélangé, sans modifier l'original |
<!-- fim -->
