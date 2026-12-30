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

## Exemples résolus

### Fcc_UNITCONVERT

$$
\begin{gathered}v_{\mathrm{SI}}=a_xv_x+b_x,\quad v_y=(v_{\mathrm{SI}}-b_y)/a_y\\72\,\mathrm{km/h}=72(1000/3600)\,\mathrm{m/s}=20\,\mathrm{m/s}\\25\,^\circ\mathrm C=25(9/5)+32=77\,^\circ\mathrm F\end{gathered}
$$

Convertit des valeurs finies entre unités de mêmes dimensions SI. Le facteur est a et le décalage est b (nul pour les unités linéaires). L’exemple convertit une vitesse et une température absolue. Les unités inconnues, les dimensions incompatibles et les résultats hors plage provoquent une erreur. Le contrôle du zéro absolu s’applique aux conversions avec décalage entre symboles différents ; il ne constitue pas une validation générale des températures.

Sortie attendue :

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_UNITCONVERT(72, "km/h", "m/s"), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_UNITCONVERT(25, "degC", "degF"), 6) \L;
    ret 0;
::EFcc
```
```output
20.000000
77.000000
```

### Fcc_UNITCOMPATIBLE

$$
\begin{gathered}[U]=(d_m,d_{kg},d_s,d_A,d_K,d_{mol},d_{cd})\\{}[N\,m]=[J]=(2,1,-2,0,0,0,0),\quad[W]=(2,1,-3,0,0,0,0)\\{}[N\,m]=[J],\quad[N\,m]\ne[W]\end{gathered}
$$

Compare les sept exposants du SI dans l’ordre m, kg, s, A, K, mol, cd. Des dimensions identiques n’impliquent pas la même signification physique (par exemple, couple et énergie). Renvoie 1 si les dimensions sont égales, 0 sinon ; une unité inconnue provoque une erreur.

Sortie attendue :

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_UNITCOMPATIBLE("N*m", "J") >> " " >> Fcc_UNITCOMPATIBLE("N*m", "W") \L;
    ret 0;
::EFcc
```
```output
1 0
```

### Fcc_UNITVALID

$$
\begin{gathered}[kg\,m/s^2]=(1,1,-2,0,0,0,0)\\\operatorname{valid}(\mathrm{kg*m/s^2})=1,\quad\operatorname{valid}(\mathrm{unknown})=0\end{gathered}
$$

Vérifie la reconnaissance et la syntaxe sans arrêter le programme. Les symboles sont sensibles à la casse ; les exposants entiers doivent être non nuls et compris entre −20 et 20. Les unités à décalage degC et degF sont destinées à être utilisées seules.

Sortie attendue :

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_UNITVALID("kg*m/s^2") >> " " >> Fcc_UNITVALID("unknown") \L;
    ret 0;
::EFcc
```
```output
1 0
```

### Fcc_UNITFACTOR

$$
\begin{gathered}a_{\mathrm{km/h}}=10^3/3600=5/18\\1\,\mathrm{km/h}=(5/18)\,\mathrm{m/s}\approx0.277778\,\mathrm{m/s}\end{gathered}
$$

Renvoie le multiplicateur vers l’unité SI correspondante sous forme de Double, sans le décalage de température. Le résultat pour km/h est arrondi à six décimales à l’affichage. Une unité invalide provoque une erreur.

Sortie attendue :

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_UNITFACTOR("km/h"), 6) \L;
    ret 0;
::EFcc
```
```output
0.277778
```

### Fcc_UNITDIMENSION

$$
\begin{gathered}F=ma,\quad[N]=[kg][m][s]^{-2}\\d_N=(1,1,-2,0,0,0,0)\end{gathered}
$$

Renvoie le produit canonique des unités de base du SI dont les exposants sont non nuls ; une grandeur sans dimension renvoie `1`. L’exemple représente la dimension d’une force. Une unité invalide provoque une erreur.

Sortie attendue :

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_UNITDIMENSION("N") \L;
    ret 0;
::EFcc
```
```output
m*kg*s^-2
```

### Fcc_UNITERR

$$
\operatorname{valid}(\mathrm{unknown})=0\ \Longrightarrow\ \operatorname{len}(\mathrm{error})>0
$$

Lorsque UNITVALID rejette une unité, UNITERR fournit le motif sous forme de texte. L’exemple vérifie que ce texte n’est pas vide, indépendamment de la langue du message. Lisez-le immédiatement après l’échec ; une analyse ultérieure réussie ne garantit pas l’effacement de l’erreur mémorisée.

Sortie attendue :

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_UNITVALID("unknown") \L;
    Psh >> (Fcc_UNITERR() != "") \L;
    ret 0;
::EFcc
```
```output
0
1
```
