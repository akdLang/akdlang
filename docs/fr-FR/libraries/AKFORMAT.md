# AKFORMAT

[🇺🇸 English](../../en/libraries/AKFORMAT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFORMAT.md) · [🇪🇸 Español](../../es-ES/libraries/AKFORMAT.md) · [🇫🇷 Français](AKFORMAT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKFORMAT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKFORMAT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKFORMAT.md)

Nombres et textes destinés à l’affichage.

- Les séparateurs sont toujours spécifiés. La langue du système n’intervient pas.
- `FMTMONEY` reçoit la valeur en centimes, sous forme d’Int ; elle est donc exacte.
- L’arrondi des valeurs à mi-chemin se décide d’après la valeur binaire exacte, comme dans `printf` : 2,675 à deux décimales donne 2.67, car le Double est inférieur à 2,675.
- `PADLEFT`, `PADRIGHT` et `CENTER` comptent les caractères et ne tronquent jamais le texte.
- `ZEROFILL` compte uniquement les chiffres, sans le signe.

**Erreurs.** Plus de 100 décimales, largeur négative ou caractère de remplissage constitué de plusieurs caractères.

[Exemple exécutable](../../../examples/libraries/akformat.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_FMTFIXED(Double Valor, Int Casas)` | Str | Nombre avec décimales fixes |
| `Fcc_FMTSCI(Double Valor, Int Casas)` | Str | Notation scientifique |
| `Fcc_FMTINT(Int Valor, Str Milhar)` | Str | Int avec séparateur de milliers |
| `Fcc_FMTNUM(Double Valor, Int Casas, Str Decimal, Str Milhar)` | Str | Nombre avec les séparateurs indiqués |
| `Fcc_FMTPERCENT(Double Fracao, Int Casas)` | Str | Pourcentage : 0.125 avec 1 décimale donne 12.5% |
| `Fcc_FMTMONEY(Int Centavos, Str Simbolo, Str Decimal, Str Milhar)` | Str | Montant exact, en centimes |
| `Fcc_PADLEFT(Str Texto, Int Largura, Str Caractere)` | Str | Aligne à droite en remplissant le début |
| `Fcc_PADRIGHT(Str Texto, Int Largura, Str Caractere)` | Str | Aligne à gauche en remplissant la fin |
| `Fcc_CENTER(Str Texto, Int Largura, Str Caractere)` | Str | Centre le texte |
| `Fcc_ZEROFILL(Int Valor, Int Digitos)` | Str | Int avec zéros à gauche |
<!-- fim -->
