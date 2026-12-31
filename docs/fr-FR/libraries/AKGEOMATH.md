# AKGEOMATH

[🇺🇸 English](../../en/libraries/AKGEOMATH.md) · [🇧🇷 Português (Brasil)](../../libraries/AKGEOMATH.md) · [🇪🇸 Español](../../es-ES/libraries/AKGEOMATH.md) · [🇫🇷 Français](AKGEOMATH.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKGEOMATH.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKGEOMATH.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKGEOMATH.md)

Géométrie plane et dans l’espace. Utilise Vector et Matrix d’AKTRIX.

**Conventions**

- Angles en radians. Les points sont des Vector de 2 ou 3 coordonnées, créés par `POINT2` et `POINT3`.
- La rotation positive se fait dans le sens antihoraire, vue avec l’axe orienté vers l’observateur.
- Coordonnées sphériques : rayon, angle mesuré depuis +Z et azimut mesuré depuis +X.
- `ROTEULER` applique le roulis selon X, le tangage selon Y et le lacet selon Z, dans cet ordre.
- Les quaternions sont `[w, x, y, z]`.
- Un plan est `[nx, ny, nz, k]`, avec une normale unitaire.
- `AFFINE` réunit rotation et translation dans une Matrix 4x4, que `MATMUL` compose et `TRANSFORM` applique.

**Précision.** `HERON` utilise la formulation de Kahan, stable pour les triangles presque plats. Le parallélisme et la coïncidence sont déterminés avec une tolérance relative de 1e-14.

**Erreurs.** Valeurs non finies, mesures négatives, points alignés, droites parallèles et polygone d’aire nulle. Dans `INPOLYGON`, le bord appartient au polygone.

[Exemple exécutable](../../../examples/libraries/akgeomath.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_DEG2RAD(Double Graus)` | Double | Degrés vers radians |
| `Fcc_RAD2DEG(Double Radianos)` | Double | Radians vers degrés |
| `Fcc_WRAPANGLE(Double Angulo)` | Double | Même angle entre -PI et PI |
| `Fcc_POINT2(Double X, Double Y)` | Vector | Point du plan |
| `Fcc_POINT3(Double X, Double Y, Double Z)` | Vector | Point de l'espace |
| `Fcc_DISTANCE(Vector A, Vector B)` | Double | Distance entre points |
| `Fcc_MIDPOINT(Vector A, Vector B)` | Vector | Milieu |
| `Fcc_ANGLEBETWEEN(Vector U, Vector V)` | Double | Angle entre deux vecteurs, de 0 à PI |
| `Fcc_LINEDIST(Vector Ponto, Vector A, Vector B)` | Double | Distance à la droite passant par A et B |
| `Fcc_SEGMENTDIST(Vector Ponto, Vector A, Vector B)` | Double | Distance au segment de A à B |
| `Fcc_PLANE(Vector A, Vector B, Vector C)` | Vector | Plan par trois points : normale unitaire et décalage |
| `Fcc_PLANEDIST(Vector Ponto, Vector Plano)` | Double | Distance au plan |
| `Fcc_LINEPLANE(Vector A, Vector B, Vector Plano)` | Vector | Intersection de la droite et du plan |
| `Fcc_PARALLEL(Vector U, Vector V)` | Bool | Indique si les vecteurs sont parallèles |
| `Fcc_LINECROSS(Vector A, Vector B, Vector C, Vector D)` | Vector | Intersection des droites AB et CD dans le plan |
| `Fcc_SEGMENTCROSS(Vector A, Vector B, Vector C, Vector D)` | Bool | Indique si les segments AB et CD se touchent |
| `Fcc_CIRCLEHITS(Vector A, Vector B, Vector Centro, Double Raio)` | Int | Nombre d'intersections de la droite avec le cercle ou la sphère |
| `Fcc_LINECIRCLE(Vector A, Vector B, Vector Centro, Double Raio)` | Matrix | Intersections de la droite avec le cercle ou la sphère, une par ligne |
| `Fcc_CIRCLEAREA(Double Raio)` | Double | Aire du disque |
| `Fcc_CIRCLELENGTH(Double Raio)` | Double | Longueur de la circonférence |
| `Fcc_SECTORAREA(Double Raio, Double Angulo)` | Double | Aire du secteur circulaire |
| `Fcc_ELLIPSEAREA(Double SemieixoA, Double SemieixoB)` | Double | Aire de l'ellipse |
| `Fcc_TRAPAREA(Double BaseMaior, Double BaseMenor, Double Altura)` | Double | Aire du trapèze |
| `Fcc_HERON(Double A, Double B, Double C)` | Double | Aire du triangle par ses côtés |
| `Fcc_TRIANGLEAREA(Vector A, Vector B, Vector C)` | Double | Aire du triangle par ses sommets |
| `Fcc_POLYGONAREA(Matrix Vertices)` | Double | Aire du polygone simple, un sommet par ligne |
| `Fcc_POLYGONLENGTH(Matrix Vertices)` | Double | Périmètre du polygone |
| `Fcc_POLYGONCENTER(Matrix Vertices)` | Vector | Centre de gravité du polygone |
| `Fcc_INPOLYGON(Matrix Vertices, Vector Ponto)` | Bool | Indique si le point est dans le polygone ou sur le bord |
| `Fcc_SPHEREAREA(Double Raio)` | Double | Surface de la sphère |
| `Fcc_SPHEREVOLUME(Double Raio)` | Double | Volume de la sphère |
| `Fcc_CYLINDERAREA(Double Raio, Double Altura)` | Double | Surface totale du cylindre |
| `Fcc_CYLINDERVOLUME(Double Raio, Double Altura)` | Double | Volume du cylindre |
| `Fcc_CONEAREA(Double Raio, Double Altura)` | Double | Surface totale du cône |
| `Fcc_CONEVOLUME(Double Raio, Double Altura)` | Double | Volume du cône |
| `Fcc_BOXAREA(Double A, Double B, Double C)` | Double | Surface du parallélépipède |
| `Fcc_BOXVOLUME(Double A, Double B, Double C)` | Double | Volume du parallélépipède |
| `Fcc_PYRAMIDVOLUME(Double AreaBase, Double Altura)` | Double | Volume de la pyramide |
| `Fcc_TETRAVOLUME(Vector A, Vector B, Vector C, Vector D)` | Double | Volume du tétraèdre |
| `Fcc_TORUSVOLUME(Double RaioMaior, Double RaioTubo)` | Double | Volume du tore |
| `Fcc_POLAR2CART(Double R, Double Teta)` | Vector | Polaires vers cartésiennes |
| `Fcc_CART2POLAR(Double X, Double Y)` | Vector | Cartésiennes vers polaires |
| `Fcc_SPHERE2CART(Double R, Double Polar, Double Azimute)` | Vector | Sphériques vers cartésiennes. L'angle polaire part de l'axe z |
| `Fcc_CART2SPHERE(Double X, Double Y, Double Z)` | Vector | Cartésiennes vers sphériques |
| `Fcc_CYL2CART(Double R, Double Teta, Double Z)` | Vector | Cylindriques vers cartésiennes |
| `Fcc_CART2CYL(Double X, Double Y, Double Z)` | Vector | Cartésiennes vers cylindriques |
| `Fcc_ROT2(Double Angulo)` | Matrix | Rotation du plan |
| `Fcc_ROTX(Double Angulo)` | Matrix | Rotation autour de x |
| `Fcc_ROTY(Double Angulo)` | Matrix | Rotation autour de y |
| `Fcc_ROTZ(Double Angulo)` | Matrix | Rotation autour de z |
| `Fcc_ROTAXIS(Vector Eixo, Double Angulo)` | Matrix | Rotation autour d'un axe |
| `Fcc_ROTEULER(Double Guinada, Double Arfagem, Double Rolagem)` | Matrix | Rotation Rz Ry Rx |
| `Fcc_SCALEMATRIX(Double X, Double Y, Double Z)` | Matrix | Échelle par axe |
| `Fcc_AFFINE(Matrix Matriz, Vector Translacao)` | Matrix | Transformation 4x4 : matrice 3x3 puis translation |
| `Fcc_TRANSFORM(Matrix Matriz, Vector Ponto)` | Vector | Applique la transformation 2x2, 3x3 ou 4x4 |
| `Fcc_QUATAXIS(Vector Eixo, Double Angulo)` | Vector | Quaternion [w, x, y, z] de la rotation |
| `Fcc_QUATMUL(Vector P, Vector Q)` | Vector | Produit de quaternions : d'abord Q, puis P |
| `Fcc_QUATROTATE(Vector Quaternion, Vector Ponto)` | Vector | Fait tourner le point |
<!-- fim -->

## Exemples résolus

Toutes les entrées doivent être finies. Les longueurs d'un même calcul doivent utiliser la même unité ; les aires et les volumes s'expriment respectivement dans son carré et son cube. Les résultats sont affichés avec six décimales ; tout résultat non fini provoque une erreur.

### Fcc_DEG2RAD

$$
\begin{gathered}
\theta_{rad}=\theta_{deg}\frac{\pi}{180}\\
180\frac{\pi}{180}=\pi
\end{gathered}
$$

- **Domaine et unités:** Convertit des degrés en radians ; tout angle fini.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_DEG2RAD(180), 6) \L;
    ret 0;
::EFcc
```
```output
3.141593
```

### Fcc_RAD2DEG

$$
\begin{gathered}
\theta_{deg}=\theta_{rad}\frac{180}{\pi}\\
\pi\frac{180}{\pi}=180
\end{gathered}
$$

- **Domaine et unités:** Convertit des radians en degrés ; tout angle fini. Le programme utilise une approximation de pi de type Double.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_RAD2DEG(3.141592653589793), 6) \L;
    ret 0;
::EFcc
```
```output
180.000000
```

### Fcc_WRAPANGLE

$$
\begin{gathered}
\theta'=\theta-2\pi\left\lfloor\frac{\theta+\pi}{2\pi}\right\rfloor\\
4-2\pi\approx-2.283185
\end{gathered}
$$

- **Domaine et unités:** Renvoie un angle équivalent dans l'intervalle de −π inclus à π exclu, en radians.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_WRAPANGLE(4), 6) \L;
    ret 0;
::EFcc
```
```output
-2.283185
```

### Fcc_CIRCLEAREA

$$
\begin{gathered}
A=\pi r^2\\
A=\pi(2)^2=4\pi
\end{gathered}
$$

- **Domaine et unités:** Rayon r ≥ 0 ; aire du disque.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CIRCLEAREA(2), 6) \L;
    ret 0;
::EFcc
```
```output
12.566371
```

### Fcc_CIRCLELENGTH

$$
\begin{gathered}
L=2\pi r\\
L=2\pi(2)=4\pi
\end{gathered}
$$

- **Domaine et unités:** Rayon r ≥ 0 ; longueur de la circonférence.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CIRCLELENGTH(2), 6) \L;
    ret 0;
::EFcc
```
```output
12.566371
```

### Fcc_SECTORAREA

$$
\begin{gathered}
A=\frac{r^2\theta}{2}\\
A=\frac{2^2\cdot1}{2}=2
\end{gathered}
$$

- **Domaine et unités:** Rayon r ≥ 0 et angle θ compris entre 0 et 2π inclus, en radians.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SECTORAREA(2, 1), 6) \L;
    ret 0;
::EFcc
```
```output
2.000000
```

### Fcc_ELLIPSEAREA

$$
\begin{gathered}
A=\pi ab\\
A=\pi\cdot2\cdot3=6\pi
\end{gathered}
$$

- **Domaine et unités:** Demi-axes a et b ≥ 0.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ELLIPSEAREA(2, 3), 6) \L;
    ret 0;
::EFcc
```
```output
18.849556
```

### Fcc_TRAPAREA

$$
\begin{gathered}
A=\frac{(a+b)h}{2}\\
A=\frac{(5+3)4}{2}=16
\end{gathered}
$$

- **Domaine et unités:** Bases parallèles a et b et hauteur perpendiculaire h, toutes non négatives.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TRAPAREA(5, 3, 4), 6) \L;
    ret 0;
::EFcc
```
```output
16.000000
```

### Fcc_HERON

$$
\begin{gathered}
s=\frac{a+b+c}{2},\quad A=\sqrt{s(s-a)(s-b)(s-c)}\\
s=6,\quad A=\sqrt{6\cdot3\cdot2\cdot1}=6
\end{gathered}
$$

- **Domaine et unités:** Côtés a, b et c non négatifs satisfaisant les inégalités triangulaires, égalité admise. L'implémentation utilise la reformulation de Kahan de la formule de Héron ; un triangle dégénéré a une aire nulle.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_HERON(3, 4, 5), 6) \L;
    ret 0;
::EFcc
```
```output
6.000000
```

### Fcc_SPHEREAREA

$$
\begin{gathered}
A=4\pi r^2\\
A=4\pi\cdot2^2=16\pi
\end{gathered}
$$

- **Domaine et unités:** Rayon r ≥ 0 ; aire totale de la surface sphérique.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SPHEREAREA(2), 6) \L;
    ret 0;
::EFcc
```
```output
50.265482
```

### Fcc_SPHEREVOLUME

$$
\begin{gathered}
V=\frac{4\pi r^3}{3}\\
V=\frac{4\pi\cdot2^3}{3}=\frac{32\pi}{3}
\end{gathered}
$$

- **Domaine et unités:** Rayon r ≥ 0 ; volume intérieur.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SPHEREVOLUME(2), 6) \L;
    ret 0;
::EFcc
```
```output
33.510322
```

### Fcc_CYLINDERAREA

$$
\begin{gathered}
A=2\pi r(r+h)\\
A=2\pi\cdot2(2+3)=20\pi
\end{gathered}
$$

- **Domaine et unités:** Rayon r et hauteur h ≥ 0 ; comprend les deux bases circulaires.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CYLINDERAREA(2, 3), 6) \L;
    ret 0;
::EFcc
```
```output
62.831853
```

### Fcc_CYLINDERVOLUME

$$
\begin{gathered}
V=\pi r^2h\\
V=\pi\cdot2^2\cdot3=12\pi
\end{gathered}
$$

- **Domaine et unités:** Rayon r et hauteur h ≥ 0.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CYLINDERVOLUME(2, 3), 6) \L;
    ret 0;
::EFcc
```
```output
37.699112
```

### Fcc_CONEAREA

$$
\begin{gathered}
A=\pi r(r+\sqrt{r^2+h^2})\\
A=3\pi(3+5)=24\pi
\end{gathered}
$$

- **Domaine et unités:** Rayon r et hauteur perpendiculaire h ≥ 0 ; aire totale, base comprise. La génératrice vaut √(r²+h²).

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CONEAREA(3, 4), 6) \L;
    ret 0;
::EFcc
```
```output
75.398224
```

### Fcc_CONEVOLUME

$$
\begin{gathered}
V=\frac{\pi r^2 h}{3}\\
V=\frac{\pi\cdot3^2\cdot4}{3}=12\pi
\end{gathered}
$$

- **Domaine et unités:** Rayon r et hauteur perpendiculaire h ≥ 0.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CONEVOLUME(3, 4), 6) \L;
    ret 0;
::EFcc
```
```output
37.699112
```

### Fcc_BOXAREA

$$
\begin{gathered}
A=2(ab+bc+ac)\\
A=2(6+12+8)=52
\end{gathered}
$$

- **Domaine et unités:** Pavé droit d'arêtes a, b et c ≥ 0 ; comprend les six faces.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BOXAREA(2, 3, 4), 6) \L;
    ret 0;
::EFcc
```
```output
52.000000
```

### Fcc_BOXVOLUME

$$
\begin{gathered}
V=abc\\
V=2\cdot3\cdot4=24
\end{gathered}
$$

- **Domaine et unités:** Pavé droit d'arêtes a, b et c ≥ 0.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BOXVOLUME(2, 3, 4), 6) \L;
    ret 0;
::EFcc
```
```output
24.000000
```

### Fcc_PYRAMIDVOLUME

$$
\begin{gathered}
V=\frac{Bh}{3}\\
V=\frac{12\cdot5}{3}=20
\end{gathered}
$$

- **Domaine et unités:** Aire de base B et hauteur perpendiculaire h ≥ 0 ; B est déjà en unités carrées.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_PYRAMIDVOLUME(12, 5), 6) \L;
    ret 0;
::EFcc
```
```output
20.000000
```

### Fcc_TORUSVOLUME

$$
\begin{gathered}
V=2\pi^2 Rr^2\\
V=2\pi^2\cdot3\cdot1^2=6\pi^2
\end{gathered}
$$

- **Domaine et unités:** Rayon majeur R et rayon du tube r, avec 0 ≤ r ≤ R.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TORUSVOLUME(3, 1), 6) \L;
    ret 0;
::EFcc
```
```output
59.217626
```

### Fcc_POINT2

$$
P=(x,y),\quad P(2,3)=(2,3)
$$

- **Domaine et unités:** Deux coordonnées cartésiennes dans la même unité de longueur ; renvoie un vecteur à deux composantes.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_POINT2(2, 3);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
2.000000 3.000000
```

### Fcc_POINT3

$$
P=(x,y,z),\quad P(2,3,4)=(2,3,4)
$$

- **Domaine et unités:** Trois coordonnées cartésiennes dans la même unité de longueur ; renvoie un vecteur à trois composantes.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_POINT3(2, 3, 4);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
2.000000 3.000000 4.000000
```

### Fcc_DISTANCE

$$
\begin{gathered}d(A,B)=\|B-A\|_2\\d((1,2),(4,6))=\sqrt{3^2+4^2}=5\end{gathered}
$$

- **Domaine et unités:** Les deux points doivent avoir la même dimension (2 ou 3) ; des points identiques donnent zéro. Renvoie une longueur.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_DISTANCE(Fcc_POINT2(1, 2), Fcc_POINT2(4, 6)), 6) \L;
    ret 0;
::EFcc
```
```output
5.000000
```

### Fcc_MIDPOINT

$$
\begin{gathered}M=\frac{A+B}{2}\\M=\frac{(1,2)+(5,6)}{2}=(3,4)\end{gathered}
$$

- **Domaine et unités:** Les deux points doivent avoir la même dimension (2 ou 3) ; le résultat utilise les unités initiales des coordonnées.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_MIDPOINT(Fcc_POINT2(1, 2), Fcc_POINT2(5, 6));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
3.000000 4.000000
```

### Fcc_ANGLEBETWEEN

$$
\begin{gathered}\theta=2\operatorname{atan2}(\|\hat u-\hat v\|,\|\hat u+\hat v\|),\quad \hat u=\frac{u}{\|u\|},\quad\hat v=\frac{v}{\|v\|}\\u=(1,0),\ v=(0,1)\Rightarrow\theta=\frac{\pi}{2}\end{gathered}
$$

- **Domaine et unités:** Vecteurs non nuls de même dimension (2 ou 3) ; l’angle est exprimé en radians entre 0 et π. La formule utilise des directions normalisées.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ANGLEBETWEEN(Fcc_POINT2(1, 0), Fcc_POINT2(0, 1)), 6) \L;
    ret 0;
::EFcc
```
```output
1.570796
```

### Fcc_LINEDIST

$$
\begin{gathered}d(P,AB)=\frac{\|(P-A)\times(B-A)\|}{\|B-A\|}\\P=(2,3,0),\ A=(0,0,0),\ B=(4,0,0)\Rightarrow d=3\end{gathered}
$$

- **Domaine et unités:** Points de même dimension (2 ou 3) ; A et B doivent être distincts. Distance à la droite infinie, et non au segment. En 2D, les coordonnées z sont nulles dans la formule.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LINEDIST(Fcc_POINT3(2, 3, 0), Fcc_POINT3(0, 0, 0), Fcc_POINT3(4, 0, 0)), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
```

### Fcc_SEGMENTDIST

$$
\begin{gathered}u=B-A,\quad t=\min(1,\max(0,\frac{(P-A)\cdot u}{u\cdot u})),\quad d=\|P-(A+tu)\|\\P=(5,3),\ A=(0,0),\ B=(1,0)\Rightarrow t=1,\ d=5\end{gathered}
$$

- **Domaine et unités:** Points de même dimension (2 ou 3). Si A=B, prendre t=0 et renvoyer la distance à A. La projection est limitée au segment.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SEGMENTDIST(Fcc_POINT2(5, 3), Fcc_POINT2(0, 0), Fcc_POINT2(1, 0)), 6) \L;
    ret 0;
::EFcc
```
```output
5.000000
```

### Fcc_PLANE

$$
\begin{gathered}u=(B-A)\times(C-A),\quad n=\frac{u}{\|u\|},\quad k=n\cdot A\\A=(0,0,2),\ B=(1,0,2),\ C=(0,1,2)\Rightarrow(n,k)=(0,0,1,2)\end{gathered}
$$

- **Domaine et unités:** Trois points 3D non alignés. Les directions presque colinéaires sont rejetées avec un seuil relatif de 1e-14. Renvoie la normale unitaire et le décalage de n·x=k ; le décalage a une unité de longueur.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_PLANE(Fcc_POINT3(0, 0, 2), Fcc_POINT3(1, 0, 2), Fcc_POINT3(0, 1, 2));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) >> " " >> Fcc_FMTFIXED($VT_R[3], 6) \L;
    ret 0;
::EFcc
```
```output
0.000000 0.000000 1.000000 2.000000
```

### Fcc_PLANEDIST

$$
\begin{gathered}d(P,\Pi)=\frac{|n\cdot P-k|}{\|n\|}\\n=(0,0,1),\ k=2,\ P=(1,1,5)\Rightarrow d=3\end{gathered}
$$

- **Domaine et unités:** Un point 3D et un vecteur de plan à quatre composantes avec une normale non nulle. Renvoie la distance perpendiculaire non signée ; normaliser n et k conserve le plan.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_PLANEDIST(Fcc_POINT3(1, 1, 5), Fcc_PLANE(Fcc_POINT3(0, 0, 2), Fcc_POINT3(1, 0, 2), Fcc_POINT3(0, 1, 2))), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
```

### Fcc_LINEPLANE

$$
\begin{gathered}u=B-A,\quad X=A+\frac{k-n\cdot A}{n\cdot u}u\\A=(1,1,0),\ B=(1,1,4),\ n=(0,0,1),\ k=2\Rightarrow X=(1,1,2)\end{gathered}
$$

- **Domaine et unités:** Deux points 3D distincts et un plan de normale non nulle. La droite ne doit pas être parallèle au plan ; la valeur absolue du produit scalaire des directions normalisées doit être au moins égale à 1e-14. Renvoie l’intersection de la droite infinie.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_LINEPLANE(Fcc_POINT3(1, 1, 0), Fcc_POINT3(1, 1, 4), Fcc_PLANE(Fcc_POINT3(0, 0, 2), Fcc_POINT3(1, 0, 2), Fcc_POINT3(0, 1, 2)));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 1.000000 2.000000
```

### Fcc_PARALLEL

$$
\begin{gathered}\|\hat u\times\hat v\|<10^{-14},\quad \hat u=u/\|u\|,\ \hat v=v/\|v\|\\u=(2,0,0),\ v=(-3,0,0)\Rightarrow0<10^{-14}\end{gathered}
$$

- **Domaine et unités:** Vecteurs non nuls de même dimension (2 ou 3) ; les directions opposées sont également parallèles.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    IF Fcc_PARALLEL(Fcc_POINT3(2, 0, 0), Fcc_POINT3(-3, 0, 0)) ::
        Psh >> 1 \L;
    ::EIF

    ret 0;
::EFcc
```
```output
1
```

### Fcc_LINECROSS

$$
\begin{gathered}u=B-A,\ v=D-C,\quad X=A+\frac{\det(C-A,v)}{\det(u,v)}u\\A=(0,0),\ B=(4,4),\ C=(0,4),\ D=(4,0)\Rightarrow X=(2,2)\end{gathered}
$$

- **Domaine et unités:** Quatre points 2D définissent deux droites infinies ; les points de chaque paire doivent être distincts. Les directions parallèles ou presque parallèles (valeur absolue du déterminant normalisé inférieure à 1e-14) sont rejetées.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_LINECROSS(Fcc_POINT2(0, 0), Fcc_POINT2(4, 4), Fcc_POINT2(0, 4), Fcc_POINT2(4, 0));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
2.000000 2.000000
```

### Fcc_SEGMENTCROSS

$$
\begin{gathered}o(P,Q,R)=\det(Q-P,R-P)\\o(A,B,C)o(A,B,D)<0,\quad o(C,D,A)o(C,D,B)<0\\A=(0,0),\ B=(4,4),\ C=(0,4),\ D=(4,0)\\o(A,B,C)o(A,B,D)=-256,\quad o(C,D,A)o(C,D,B)=-256\end{gathered}
$$

- **Domaine et unités:** Quatre points 2D ; des signes d’orientation opposés indiquent un croisement strict. Le recouvrement colinéaire et le contact aux extrémités comptent également, en vérifiant si un point colinéaire appartient à l’autre segment.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    IF Fcc_SEGMENTCROSS(Fcc_POINT2(0, 0), Fcc_POINT2(4, 4), Fcc_POINT2(0, 4), Fcc_POINT2(4, 0)) ::
        Psh >> 1 \L;
    ::EIF

    ret 0;
::EFcc
```
```output
1
```

### Fcc_CIRCLEHITS

$$
\begin{gathered}h=\frac{\|(O-A)\times(B-A)\|}{\|B-A\|},\quad N=\begin{cases}0&h>r\\1&h=r\\2&h<r\end{cases}\\O=(0,0,0),\ A=(-3,0,0),\ B=(3,0,0),\ r=2\Rightarrow h=0,\ N=2\end{gathered}
$$

- **Domaine et unités:** Points de même dimension (2 ou 3), deux points distincts pour la droite et rayon ≥ 0. Compte les intersections de la droite infinie avec le cercle ou la surface sphérique ; la tangence est soumise aux arrondis en virgule flottante.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Psh >> Fcc_CIRCLEHITS(Fcc_POINT3(-3, 0, 0), Fcc_POINT3(3, 0, 0), Fcc_POINT3(0, 0, 0), 2) \L;
    ret 0;
::EFcc
```
```output
2
```

### Fcc_LINECIRCLE

$$
\begin{gathered}u=(B-A)/\|B-A\|,\quad c=(O-A)\cdot u,\quad h=\|(O-A)\times u\|\\X_{\pm}=A+(c\pm\sqrt{r^2-h^2})u\\A=(-3,0,0),\ B=(3,0,0),\ O=(0,0,0),\ r=2\\X_-=(-2,0,0),\quad X_+=(2,0,0)\end{gathered}
$$

- **Domaine et unités:** Même domaine que CIRCLEHITS. Renvoie une ligne en cas de tangence ou deux lignes ordonnées dans le sens de A vers B ; l’absence d’intersection provoque une erreur.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Matrix $VT_R[1][1];
    $VT_R = Fcc_LINECIRCLE(Fcc_POINT3(-3, 0, 0), Fcc_POINT3(3, 0, 0), Fcc_POINT3(0, 0, 0), 2);
    Psh >> Fcc_FMTFIXED($VT_R[0][0], 6) >> " " >> Fcc_FMTFIXED($VT_R[0][1], 6) >> " " >> Fcc_FMTFIXED($VT_R[0][2], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1][0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1][1], 6) >> " " >> Fcc_FMTFIXED($VT_R[1][2], 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000 0.000000 0.000000
2.000000 0.000000 0.000000
```

### Fcc_TRIANGLEAREA

$$
\begin{gathered}S=\tfrac12\|(B-A)\times(C-A)\|\\A=(0,0,0),\ B=(4,0,0),\ C=(0,3,0)\Rightarrow S=\tfrac12(12)=6\end{gathered}
$$

- **Domaine et unités:** Trois points de même dimension (2 ou 3) ; des points alignés donnent zéro. Résultat en unités de longueur au carré.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TRIANGLEAREA(Fcc_POINT3(0, 0, 0), Fcc_POINT3(4, 0, 0), Fcc_POINT3(0, 3, 0)), 6) \L;
    ret 0;
::EFcc
```
```output
6.000000
```

### Fcc_POLYGONAREA

$$
\begin{gathered}S=\frac12\left|\sum_{i=1}^{n}(x_i y_{i+1}-x_{i+1}y_i)\right|,\quad P_{n+1}=P_1\\P=((0,0),(4,0),(4,3),(0,3))\Rightarrow S=12\end{gathered}
$$

- **Domaine et unités:** Polygone plan simple d’au moins trois sommets ordonnés, un par ligne d’une matrice à deux colonnes. Renvoie l’aire non signée ; une somme algébrique nulle donne zéro.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Matrix $VT_P[4][2] = {{0,0},{4,0},{4,3},{0,3}};
    Psh >> Fcc_FMTFIXED(Fcc_POLYGONAREA($VT_P), 6) \L;
    ret 0;
::EFcc
```
```output
12.000000
```

### Fcc_POLYGONLENGTH

$$
\begin{gathered}L=\sum_{i=1}^{n}\|P_{i+1}-P_i\|,\quad P_{n+1}=P_1\\P=((0,0),(4,0),(4,3),(0,3))\Rightarrow L=4+3+4+3=14\end{gathered}
$$

- **Domaine et unités:** Même disposition matricielle que POLYGONAREA. Inclut le côté de fermeture du dernier sommet au premier ; résultat en unités de longueur.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Matrix $VT_P[4][2] = {{0,0},{4,0},{4,3},{0,3}};
    Psh >> Fcc_FMTFIXED(Fcc_POLYGONLENGTH($VT_P), 6) \L;
    ret 0;
::EFcc
```
```output
14.000000
```

### Fcc_POLYGONCENTER

$$
\begin{gathered}q_i=x_i y_{i+1}-x_{i+1}y_i,\quad S_s=\tfrac12\sum_i q_i\\C=\frac{1}{6S_s}\sum_i(P_i+P_{i+1})q_i,\quad P_{n+1}=P_1\\P=((0,0),(4,0),(4,3),(0,3))\Rightarrow S_s=12,\ C=(2,1.5)\end{gathered}
$$

- **Domaine et unités:** Polygone simple d’aire algébrique non nulle, même disposition matricielle que POLYGONAREA. Renvoie le centroïde de l’aire, et non la moyenne arithmétique des sommets.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Matrix $VT_P[4][2] = {{0,0},{4,0},{4,3},{0,3}};
    Vector $VT_R[1];
    $VT_R = Fcc_POLYGONCENTER($VT_P);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
2.000000 1.500000
```

### Fcc_INPOLYGON

$$
\begin{gathered}P\in\Omega\iff P\in\partial\Omega\ \lor\ N_{\mathrm{ray}}(P)\equiv1\pmod2\\\Omega=[0,4]\times[0,3],\quad P=(2,1),\quad N_{\mathrm{ray}}=1\end{gathered}
$$

- **Domaine et unités:** Polygone simple et point 2D. Les points du bord sont inclus ; sinon, compter les intersections du rayon horizontal selon la règle semi-ouverte (une extrémité strictement au-dessus du rayon, l’autre sur celui-ci ou en dessous). Une parité impaire indique l’intérieur.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Matrix $VT_P[4][2] = {{0,0},{4,0},{4,3},{0,3}};
    IF Fcc_INPOLYGON($VT_P, Fcc_POINT2(2, 1)) ::
        Psh >> 1 \L;
    ::EIF

    ret 0;
::EFcc
```
```output
1
```

### Fcc_TETRAVOLUME

$$
\begin{gathered}V=\frac{|(B-A)\cdot((C-A)\times(D-A))|}{6}\\A=(0,0,0),\ B=(2,0,0),\ C=(0,3,0),\ D=(0,0,4)\Rightarrow V=4\end{gathered}
$$

- **Domaine et unités:** Quatre points 3D ; des points coplanaires donnent zéro. Renvoie le volume non signé en unités de longueur au cube.

Sortie attendue:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TETRAVOLUME(Fcc_POINT3(0, 0, 0), Fcc_POINT3(2, 0, 0), Fcc_POINT3(0, 3, 0), Fcc_POINT3(0, 0, 4)), 6) \L;
    ret 0;
::EFcc
```
```output
4.000000
```
