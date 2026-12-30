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

## Exemples détaillés

Les méthodes à pas fixe acceptent de 1 à 10 000 000 de pas ; `ODEADAPT` accepte des tolérances de `1e-14` à `1`. La matrice de `ODEPATH` ne doit pas dépasser 8 192 éléments, colonne temporelle comprise. La dérivée doit avoir la même dimension que l'état. Les exemples utilisent des grandeurs sans dimension ; six décimales relèvent du format d'affichage et ne garantissent pas la précision.

### Fcc_ODEEULER

$$
h=\frac12,\quad y_{n+1}=y_n+h y_n,\quad y_2=(1+h)^2=\frac94
$$

Pour le problème de Cauchy sans dimension $y'=y,\ y(0)=1$, on effectue deux pas égaux de 0 à 1. La valeur exacte est $e$ ; les résultats sont des approximations numériques.

Résultat attendu:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Double Fcc_RATE(Double $VR_T, Double $VR_Y) ::
    ret $VR_Y;
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ODEEULER(Fcc_RATE, 0, 1, 1, 2), 6) \L;
    ret 0;
::EFcc
```
```output
2.250000
```

### Fcc_ODEHEUN

$$
h=\frac12,\quad y_{n+1}=y_n\left(1+h+\frac{h^2}{2}\right),\quad y_2=\left(\frac{13}{8}\right)^2=\frac{169}{64}
$$

Pour le problème de Cauchy sans dimension $y'=y,\ y(0)=1$, on effectue deux pas égaux de 0 à 1. La valeur exacte est $e$ ; les résultats sont des approximations numériques.

Résultat attendu:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Double Fcc_RATE(Double $VR_T, Double $VR_Y) ::
    ret $VR_Y;
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ODEHEUN(Fcc_RATE, 0, 1, 1, 2), 6) \L;
    ret 0;
::EFcc
```
```output
2.640625
```

### Fcc_ODERK4

$$
h=\frac12,\quad R(z)=1+z+\frac{z^2}{2}+\frac{z^3}{6}+\frac{z^4}{24},\quad y_2=R(h)^2=\left(\frac{211}{128}\right)^2\approx2.717346
$$

Pour le problème de Cauchy sans dimension $y'=y,\ y(0)=1$, on effectue deux pas égaux de 0 à 1. La valeur exacte est $e$ ; les résultats sont des approximations numériques.

Résultat attendu:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Double Fcc_RATE(Double $VR_T, Double $VR_Y) ::
    ret $VR_Y;
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ODERK4(Fcc_RATE, 0, 1, 1, 2), 6) \L;
    ret 0;
::EFcc
```
```output
2.717346
```

### Fcc_ODEEULERSYS

$$
A=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad h=\frac12,\quad y_2=(I+hA)^2\binom10=\binom{3/4}{-1}
$$

Pour l'oscillateur sans dimension $x'=v,\ v'=-x$, on part de $(1,0)$ et on effectue deux pas égaux jusqu'à l'instant 1. L'état exact est $(\cos 1,-\sin 1)$.

Résultat attendu:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Vector Fcc_RATE(Double $VR_T, Vector $VT_Y) ::
    Vector $VT_D[2];
    $VT_D[0] = $VT_Y[1];
    $VT_D[1] = -$VT_Y[0];
    ret $VT_D;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_Y0[2] = {1, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_ODEEULERSYS(Fcc_RATE, 0, $VT_Y0, 1, 2);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
0.750000 -1.000000
```

### Fcc_ODEHEUNSYS

$$
A=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad h=\frac12,\quad y_2=\left(I+hA+\frac{h^2A^2}{2}\right)^2\binom10=\binom{33/64}{-7/8}
$$

Pour l'oscillateur sans dimension $x'=v,\ v'=-x$, on part de $(1,0)$ et on effectue deux pas égaux jusqu'à l'instant 1. L'état exact est $(\cos 1,-\sin 1)$.

Résultat attendu:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Vector Fcc_RATE(Double $VR_T, Vector $VT_Y) ::
    Vector $VT_D[2];
    $VT_D[0] = $VT_Y[1];
    $VT_D[1] = -$VT_Y[0];
    ret $VT_D;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_Y0[2] = {1, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_ODEHEUNSYS(Fcc_RATE, 0, $VT_Y0, 1, 2);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
0.515625 -0.875000
```

### Fcc_ODERK4SYS

$$
A=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad h=\frac12,\quad R(Z)=I+Z+\frac{Z^2}{2}+\frac{Z^3}{6}+\frac{Z^4}{24},\quad y_2=R(hA)^2\binom10\approx\binom{0.540588}{-0.841037}
$$

Pour l'oscillateur sans dimension $x'=v,\ v'=-x$, on part de $(1,0)$ et on effectue deux pas égaux jusqu'à l'instant 1. L'état exact est $(\cos 1,-\sin 1)$.

Résultat attendu:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Vector Fcc_RATE(Double $VR_T, Vector $VT_Y) ::
    Vector $VT_D[2];
    $VT_D[0] = $VT_Y[1];
    $VT_D[1] = -$VT_Y[0];
    ret $VT_D;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_Y0[2] = {1, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_ODERK4SYS(Fcc_RATE, 0, $VT_Y0, 1, 2);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
0.540588 -0.841037
```

### Fcc_ODEPATH

$$
A=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad R(Z)=I+Z+\frac{Z^2}{2}+\frac{Z^3}{6}+\frac{Z^4}{24},\quad h=\frac12,\quad P_n=(nh,x_n,v_n),\quad y_{n+1}=R(hA)y_n
$$

La trajectoire obtenue avec le RK4 classique comporte trois lignes, dont l'état initial. Chaque ligne indique le temps, la position et la vitesse, arrondis à six décimales.

Résultat attendu:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Vector Fcc_RATE(Double $VR_T, Vector $VT_Y) ::
    Vector $VT_D[2];
    $VT_D[0] = $VT_Y[1];
    $VT_D[1] = -$VT_Y[0];
    ret $VT_D;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_Y0[2] = {1, 0};
    Matrix $VT_R[1][1];
    $VT_R = Fcc_ODEPATH(Fcc_RATE, 0, $VT_Y0, 1, 2);
    Psh >> Fcc_FMTFIXED($VT_R[0][0], 6) >> " " >> Fcc_FMTFIXED($VT_R[0][1], 6) >> " " >> Fcc_FMTFIXED($VT_R[0][2], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1][0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1][1], 6) >> " " >> Fcc_FMTFIXED($VT_R[1][2], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[2][0], 6) >> " " >> Fcc_FMTFIXED($VT_R[2][1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2][2], 6) \L;
    ret 0;
::EFcc
```
```output
0.000000 1.000000 0.000000
0.500000 0.877604 -0.479167
1.000000 0.540588 -0.841037
```

### Fcc_ODEADAPT

$$
x'=v,\quad v'=-x,\quad (x(0),v(0))=(1,0),\quad (x(1),v(1))=(\cos 1,-\sin 1)\approx(0.540302,-0.841471)
$$

La méthode adaptative de Dormand–Prince utilise une tolérance locale de `1e-10` et une limite de 1000 pas. La tolérance ne borne pas l'erreur globale.

Résultat attendu:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Vector Fcc_RATE(Double $VR_T, Vector $VT_Y) ::
    Vector $VT_D[2];
    $VT_D[0] = $VT_Y[1];
    $VT_D[1] = -$VT_Y[0];
    ret $VT_D;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_Y0[2] = {1, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_ODEADAPT(Fcc_RATE, 0, $VT_Y0, 1, 1e-10, 1000);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
0.540302 -0.841471
```

### Fcc_ODESTEPS

$$
h=\frac{1-0}{4}=\frac14,\quad N_{\mathrm{accepted}}=4
$$

Après une résolution réussie par RK4 en quatre pas fixes, on lit le compteur de pas acceptés.

Résultat attendu:

```akdlang
CALL_LIB AKODE;

Double Fcc_RATE(Double $VR_T, Double $VR_Y) ::
    ret $VR_Y;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_ODERK4(Fcc_RATE, 0, 1, 1, 4);
    Psh >> Fcc_ODESTEPS() \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_ODEREFUSED

$$
y'=1,\quad y(0)=0,\quad y(t)=t,\quad N_{\mathrm{retried}}=0
$$

Dans cet exemple, une dérivée constante ne produit aucune erreur de troncature ; la méthode adaptative n'a besoin de rejeter aucun pas d'essai.

Résultat attendu:

```akdlang
CALL_LIB AKODE;

Vector Fcc_RATE(Double $VR_T, Vector $VT_Y) ::
    Vector $VT_D[1] = {1};
    ret $VT_D;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_Y0[1] = {0};
    Vector $VT_R[1];
    $VT_R = Fcc_ODEADAPT(Fcc_RATE, 0, $VT_Y0, 1, 1e-8, 1000);
    Psh >> Fcc_ODEREFUSED() \L;
    ret 0;
::EFcc
```
```output
0
```
