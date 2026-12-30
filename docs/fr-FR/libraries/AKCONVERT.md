# AKCONVERT

[🇺🇸 English](../../en/libraries/AKCONVERT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCONVERT.md) · [🇪🇸 Español](../../es-ES/libraries/AKCONVERT.md) · [🇫🇷 Français](AKCONVERT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKCONVERT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKCONVERT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKCONVERT.md)

Conversions explicites entre texte, nombre et Bool.

- Chaque conversion susceptible d’échouer possède une fonction de vérification préalable : `CANINT`, `CANDOUBLE`, `CANBOOL`, `FITSINT`, `FITSBYTE`, `FITSCHAR` et `ISEXACT`.
- `PARSEINT` accepte les bases de 2 à 36, le signe et le préfixe `0x`, `0b` ou `0o` de la base correspondante.
- `ROUNDINT` arrondit les valeurs à mi-chemin en s’éloignant de zéro.
- `DOUBLESTR` avec 0 chiffre écrit le texte le plus court permettant de relire exactement la même valeur.
- `DOUBLEBITS` et `BITSDOUBLE` exposent les 64 bits d’IEEE 754.

**Erreurs.** Un texte non valide ou une valeur hors limites met fin au programme.

[Exemple exécutable](../../../examples/libraries/akconvert.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_CANINT(Str Texto, Int Base)` | Bool | Indique si le texte est un Int valide dans la base |
| `Fcc_PARSEINT(Str Texto, Int Base)` | Int | Texte vers Int en base 2 à 36, avec préfixe 0x, 0b ou 0o facultatif |
| `Fcc_CANDOUBLE(Str Texto)` | Bool | Indique si Double(Texte) est accepté |
| `Fcc_TOBASE(Int Valor, Int Base)` | Str | Int signé en base 2 à 36 |
| `Fcc_TOHEX(Int Valor, Int Digitos)` | Str | Hexadécimal des 64 bits, complété par des zéros jusqu'à Digitos |
| `Fcc_TOBIN(Int Valor, Int Digitos)` | Str | Binaire des 64 bits, complété par des zéros jusqu'à Digitos |
| `Fcc_TOOCT(Int Valor, Int Digitos)` | Str | Octal des 64 bits, complété par des zéros jusqu'à Digitos |
| `Fcc_CANBOOL(Str Texto)` | Bool | Indique si le texte est TRUE, FALSE, true, false, 1 ou 0 |
| `Fcc_PARSEBOOL(Str Texto)` | Bool | Texte vers Bool |
| `Fcc_BOOLSTR(Bool Valor)` | Str | TRUE ou FALSE |
| `Fcc_FITSINT(Double Valor)` | Bool | Indique si le Double est entier et tient dans Int |
| `Fcc_FITSBYTE(Int Valor)` | Bool | Indique si l'Int tient dans Byte |
| `Fcc_FITSCHAR(Int Valor)` | Bool | Indique si l'Int est un caractère Unicode |
| `Fcc_ISEXACT(Int Valor)` | Bool | Indique si l'Int tient dans Double sans perte |
| `Fcc_ROUNDINT(Double Valor)` | Int | Int le plus proche. Les demis s'éloignent de zéro |
| `Fcc_CLAMP(Int Valor, Int Minimo, Int Maximo)` | Int | Limite la valeur à l'intervalle |
| `Fcc_DOUBLESTR(Double Valor, Int Digitos)` | Str | Texte avec Digitos chiffres significatifs. Avec 0, le plus court qui restitue la valeur |
| `Fcc_DOUBLEBITS(Double Valor)` | Int | Les 64 bits IEEE 754 du Double |
| `Fcc_BITSDOUBLE(Int Bits)` | Double | Double avec les 64 bits indiqués |
<!-- fim -->
