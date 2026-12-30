# AKGEOMATH

[🇺🇸 English](../../en/libraries/AKGEOMATH.md) · [🇧🇷 Português (Brasil)](../../libraries/AKGEOMATH.md) · [🇪🇸 Español](../../es-ES/libraries/AKGEOMATH.md) · [🇫🇷 Français](../../fr-FR/libraries/AKGEOMATH.md) · [🇩🇪 Deutsch](AKGEOMATH.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKGEOMATH.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKGEOMATH.md)

Ebene und räumliche Geometrie. Verwendet Vector und Matrix aus AKTRIX.

**Konventionen**

- Winkel im Bogenmaß. Punkte sind Vector-Werte mit 2 oder 3 Koordinaten, die `POINT2` und `POINT3` erzeugen.
- Positive Drehungen erfolgen gegen den Uhrzeigersinn, wenn die Achse zum Betrachter weist.
- Kugelkoordinaten: Radius, Winkel von +Z und Azimut von +X.
- `ROTEULER` wendet Rollen um X, Nicken um Y und Gieren um Z in dieser Reihenfolge an.
- Quaternionen sind `[w, x, y, z]`.
- Eine Ebene ist `[nx, ny, nz, k]`, mit Einheitsnormalenvektor.
- `AFFINE` vereint Drehung und Translation in einer 4x4-Matrix, die `MATMUL` zusammensetzt und `TRANSFORM` anwendet.

**Genauigkeit.** `HERON` nutzt die Kahan-Form, die für nahezu entartete Dreiecke stabil ist. Parallelität und Koinzidenz werden mit relativer Toleranz 1e-14 bestimmt.

**Fehler.** Nichtendliche Werte, negative Maße, kollineare Punkte, parallele Geraden und Polygone ohne Fläche. Der Rand gehört bei `INPOLYGON` zum Polygon.

[Ausführbares Beispiel](../../../examples/libraries/akgeomath.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_DEG2RAD(Double Graus)` | Double | Grad in Bogenmaß |
| `Fcc_RAD2DEG(Double Radianos)` | Double | Bogenmaß in Grad |
| `Fcc_WRAPANGLE(Double Angulo)` | Double | Gleicher Winkel zwischen -PI und PI |
| `Fcc_POINT2(Double X, Double Y)` | Vector | Punkt der Ebene |
| `Fcc_POINT3(Double X, Double Y, Double Z)` | Vector | Punkt des Raums |
| `Fcc_DISTANCE(Vector A, Vector B)` | Double | Abstand zwischen Punkten |
| `Fcc_MIDPOINT(Vector A, Vector B)` | Vector | Mittelpunkt |
| `Fcc_ANGLEBETWEEN(Vector U, Vector V)` | Double | Winkel zwischen zwei Vektoren, von 0 bis PI |
| `Fcc_LINEDIST(Vector Ponto, Vector A, Vector B)` | Double | Abstand zur Geraden durch A und B |
| `Fcc_SEGMENTDIST(Vector Ponto, Vector A, Vector B)` | Double | Abstand zur Strecke von A nach B |
| `Fcc_PLANE(Vector A, Vector B, Vector C)` | Vector | Ebene durch drei Punkte: Einheitsnormale und Abstand |
| `Fcc_PLANEDIST(Vector Ponto, Vector Plano)` | Double | Abstand zur Ebene |
| `Fcc_LINEPLANE(Vector A, Vector B, Vector Plano)` | Vector | Schnittpunkt von Gerade und Ebene |
| `Fcc_PARALLEL(Vector U, Vector V)` | Bool | Gibt an, ob die Vektoren parallel sind |
| `Fcc_LINECROSS(Vector A, Vector B, Vector C, Vector D)` | Vector | Schnittpunkt der Geraden AB und CD in der Ebene |
| `Fcc_SEGMENTCROSS(Vector A, Vector B, Vector C, Vector D)` | Bool | Gibt an, ob sich die Strecken AB und CD berühren |
| `Fcc_CIRCLEHITS(Vector A, Vector B, Vector Centro, Double Raio)` | Int | Anzahl der Schnittpunkte der Geraden mit Kreis oder Kugel |
| `Fcc_LINECIRCLE(Vector A, Vector B, Vector Centro, Double Raio)` | Matrix | Schnittpunkte der Geraden mit Kreis oder Kugel, einer je Zeile |
| `Fcc_CIRCLEAREA(Double Raio)` | Double | Fläche des Kreises |
| `Fcc_CIRCLELENGTH(Double Raio)` | Double | Umfang des Kreises |
| `Fcc_SECTORAREA(Double Raio, Double Angulo)` | Double | Fläche des Kreissektors |
| `Fcc_ELLIPSEAREA(Double SemieixoA, Double SemieixoB)` | Double | Fläche der Ellipse |
| `Fcc_TRAPAREA(Double BaseMaior, Double BaseMenor, Double Altura)` | Double | Fläche des Trapezes |
| `Fcc_HERON(Double A, Double B, Double C)` | Double | Fläche des Dreiecks aus den Seiten |
| `Fcc_TRIANGLEAREA(Vector A, Vector B, Vector C)` | Double | Fläche des Dreiecks aus den Eckpunkten |
| `Fcc_POLYGONAREA(Matrix Vertices)` | Double | Fläche des einfachen Polygons, ein Eckpunkt je Zeile |
| `Fcc_POLYGONLENGTH(Matrix Vertices)` | Double | Umfang des Polygons |
| `Fcc_POLYGONCENTER(Matrix Vertices)` | Vector | Schwerpunkt des Polygons |
| `Fcc_INPOLYGON(Matrix Vertices, Vector Ponto)` | Bool | Gibt an, ob der Punkt im Polygon oder auf dem Rand liegt |
| `Fcc_SPHEREAREA(Double Raio)` | Double | Oberfläche der Kugel |
| `Fcc_SPHEREVOLUME(Double Raio)` | Double | Volumen der Kugel |
| `Fcc_CYLINDERAREA(Double Raio, Double Altura)` | Double | Gesamtoberfläche des Zylinders |
| `Fcc_CYLINDERVOLUME(Double Raio, Double Altura)` | Double | Volumen des Zylinders |
| `Fcc_CONEAREA(Double Raio, Double Altura)` | Double | Gesamtoberfläche des Kegels |
| `Fcc_CONEVOLUME(Double Raio, Double Altura)` | Double | Volumen des Kegels |
| `Fcc_BOXAREA(Double A, Double B, Double C)` | Double | Oberfläche des Quaders |
| `Fcc_BOXVOLUME(Double A, Double B, Double C)` | Double | Volumen des Quaders |
| `Fcc_PYRAMIDVOLUME(Double AreaBase, Double Altura)` | Double | Volumen der Pyramide |
| `Fcc_TETRAVOLUME(Vector A, Vector B, Vector C, Vector D)` | Double | Volumen des Tetraeders |
| `Fcc_TORUSVOLUME(Double RaioMaior, Double RaioTubo)` | Double | Volumen des Torus |
| `Fcc_POLAR2CART(Double R, Double Teta)` | Vector | Polar in kartesisch |
| `Fcc_CART2POLAR(Double X, Double Y)` | Vector | Kartesisch in polar |
| `Fcc_SPHERE2CART(Double R, Double Polar, Double Azimute)` | Vector | Sphärisch in kartesisch. Der Polarwinkel beginnt an der z-Achse |
| `Fcc_CART2SPHERE(Double X, Double Y, Double Z)` | Vector | Kartesisch in sphärisch |
| `Fcc_CYL2CART(Double R, Double Teta, Double Z)` | Vector | Zylindrisch in kartesisch |
| `Fcc_CART2CYL(Double X, Double Y, Double Z)` | Vector | Kartesisch in zylindrisch |
| `Fcc_ROT2(Double Angulo)` | Matrix | Drehung der Ebene |
| `Fcc_ROTX(Double Angulo)` | Matrix | Drehung um x |
| `Fcc_ROTY(Double Angulo)` | Matrix | Drehung um y |
| `Fcc_ROTZ(Double Angulo)` | Matrix | Drehung um z |
| `Fcc_ROTAXIS(Vector Eixo, Double Angulo)` | Matrix | Drehung um eine Achse |
| `Fcc_ROTEULER(Double Guinada, Double Arfagem, Double Rolagem)` | Matrix | Drehung Rz Ry Rx |
| `Fcc_SCALEMATRIX(Double X, Double Y, Double Z)` | Matrix | Skalierung je Achse |
| `Fcc_AFFINE(Matrix Matriz, Vector Translacao)` | Matrix | 4x4-Transformation: 3x3-Matrix, danach Verschiebung |
| `Fcc_TRANSFORM(Matrix Matriz, Vector Ponto)` | Vector | Wendet die 2x2-, 3x3- oder 4x4-Transformation an |
| `Fcc_QUATAXIS(Vector Eixo, Double Angulo)` | Vector | Quaternion [w, x, y, z] der Drehung |
| `Fcc_QUATMUL(Vector P, Vector Q)` | Vector | Produkt von Quaternionen: erst Q, dann P |
| `Fcc_QUATROTATE(Vector Quaternion, Vector Ponto)` | Vector | Dreht den Punkt |
