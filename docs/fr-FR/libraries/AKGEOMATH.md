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
