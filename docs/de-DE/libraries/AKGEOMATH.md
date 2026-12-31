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

## Durchgerechnete Beispiele

Alle Eingaben müssen endlich sein. Längen innerhalb einer Berechnung müssen dieselbe Einheit verwenden; Flächen und Volumina werden in Quadrat- bzw. Kubikeinheiten angegeben. Die Ausgabe erfolgt mit sechs Nachkommastellen; nicht endliche Ergebnisse führen zu einem Fehler.

### Fcc_DEG2RAD

$$
\begin{gathered}
\theta_{rad}=\theta_{deg}\frac{\pi}{180}\\
180\frac{\pi}{180}=\pi
\end{gathered}
$$

- **Wertebereich und Einheiten:** Wandelt Grad in Bogenmaß um; jeder endliche Winkel ist zulässig.

Erwartete Ausgabe:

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

- **Wertebereich und Einheiten:** Wandelt Bogenmaß in Grad um; jeder endliche Winkel ist zulässig. Das Programm nutzt eine Double-Näherung für Pi.

Erwartete Ausgabe:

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

- **Wertebereich und Einheiten:** Gibt einen äquivalenten Winkel im Intervall von −π einschließlich bis π ausschließlich zurück, im Bogenmaß.

Erwartete Ausgabe:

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

- **Wertebereich und Einheiten:** Radius r ≥ 0; Flächeninhalt der Kreisscheibe.

Erwartete Ausgabe:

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

- **Wertebereich und Einheiten:** Radius r ≥ 0; Kreisumfang.

Erwartete Ausgabe:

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

- **Wertebereich und Einheiten:** Radius r ≥ 0 und Winkel θ im Bogenmaß zwischen 0 und 2π einschließlich.

Erwartete Ausgabe:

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

- **Wertebereich und Einheiten:** Halbachsen a und b ≥ 0.

Erwartete Ausgabe:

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

- **Wertebereich und Einheiten:** Parallele Grundseiten a und b und senkrechte Höhe h, jeweils nicht negativ.

Erwartete Ausgabe:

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

- **Wertebereich und Einheiten:** Nicht negative Seiten a, b und c, die die Dreiecksungleichungen erfüllen; Gleichheit ist zulässig. Die Implementierung verwendet Kahans Umformung der heronschen Formel; ein entartetes Dreieck hat den Flächeninhalt null.

Erwartete Ausgabe:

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

- **Wertebereich und Einheiten:** Radius r ≥ 0; gesamte Kugeloberfläche.

Erwartete Ausgabe:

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

- **Wertebereich und Einheiten:** Radius r ≥ 0; eingeschlossenes Volumen.

Erwartete Ausgabe:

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

- **Wertebereich und Einheiten:** Radius r und Höhe h ≥ 0; beide Kreisgrundflächen sind enthalten.

Erwartete Ausgabe:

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

- **Wertebereich und Einheiten:** Radius r und Höhe h ≥ 0.

Erwartete Ausgabe:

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

- **Wertebereich und Einheiten:** Radius r und senkrechte Höhe h ≥ 0; gesamte Oberfläche einschließlich Grundfläche. Die Mantellinie beträgt √(r²+h²).

Erwartete Ausgabe:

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

- **Wertebereich und Einheiten:** Radius r und senkrechte Höhe h ≥ 0.

Erwartete Ausgabe:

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

- **Wertebereich und Einheiten:** Quader mit Kantenlängen a, b und c ≥ 0; alle sechs Flächen.

Erwartete Ausgabe:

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

- **Wertebereich und Einheiten:** Quader mit Kantenlängen a, b und c ≥ 0.

Erwartete Ausgabe:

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

- **Wertebereich und Einheiten:** Grundfläche B und senkrechte Höhe h ≥ 0; B ist bereits in Quadrateinheiten angegeben.

Erwartete Ausgabe:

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

- **Wertebereich und Einheiten:** Hauptradius R und Rohrradius r mit 0 ≤ r ≤ R.

Erwartete Ausgabe:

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

- **Definitionsbereich und Einheiten:** Zwei kartesische Koordinaten in derselben Längeneinheit; gibt einen Vektor mit zwei Komponenten zurück.

Erwartete Ausgabe:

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

- **Definitionsbereich und Einheiten:** Drei kartesische Koordinaten in derselben Längeneinheit; gibt einen Vektor mit drei Komponenten zurück.

Erwartete Ausgabe:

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

- **Definitionsbereich und Einheiten:** Beide Punkte müssen dieselbe Dimension (2 oder 3) haben; identische Punkte ergeben null. Gibt eine Länge zurück.

Erwartete Ausgabe:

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

- **Definitionsbereich und Einheiten:** Beide Punkte müssen dieselbe Dimension (2 oder 3) haben; das Ergebnis verwendet die ursprünglichen Koordinateneinheiten.

Erwartete Ausgabe:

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

- **Definitionsbereich und Einheiten:** Von null verschiedene Vektoren gleicher Dimension (2 oder 3); der Winkel liegt im Bogenmaß zwischen 0 und π. Die Formel verwendet normierte Richtungsvektoren.

Erwartete Ausgabe:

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

- **Definitionsbereich und Einheiten:** Punkte gleicher Dimension (2 oder 3); A und B müssen verschieden sein. Abstand zur unendlichen Geraden, nicht zur Strecke. In 2D sind die z-Koordinaten in der Formel null.

Erwartete Ausgabe:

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

- **Definitionsbereich und Einheiten:** Punkte gleicher Dimension (2 oder 3). Für A=B gilt t=0; zurückgegeben wird der Abstand zu A. Die Projektion ist auf die Strecke beschränkt.

Erwartete Ausgabe:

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

- **Definitionsbereich und Einheiten:** Drei nicht kollineare 3D-Punkte. Nahezu kollineare Richtungen werden mit einer relativen Schwelle von 1e-14 abgelehnt. Gibt die Einheitsnormale und den Offset von n·x=k zurück; der Offset hat eine Längeneinheit.

Erwartete Ausgabe:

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

- **Definitionsbereich und Einheiten:** Ein 3D-Punkt und ein Ebenenvektor mit vier Komponenten und von null verschiedener Normale. Gibt den vorzeichenlosen senkrechten Abstand zurück; die Normierung von n zusammen mit k erhält die Ebene.

Erwartete Ausgabe:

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

- **Definitionsbereich und Einheiten:** Zwei verschiedene 3D-Punkte und eine Ebene mit von null verschiedener Normale. Die Gerade darf nicht parallel zur Ebene sein; der Betrag des Skalarprodukts der normierten Richtungen muss mindestens 1e-14 betragen. Gibt den Schnittpunkt der unendlichen Geraden zurück.

Erwartete Ausgabe:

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

- **Definitionsbereich und Einheiten:** Von null verschiedene Vektoren gleicher Dimension (2 oder 3); entgegengesetzte Richtungen gelten ebenfalls als parallel.

Erwartete Ausgabe:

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

- **Definitionsbereich und Einheiten:** Vier 2D-Punkte bestimmen zwei unendliche Geraden; die Punkte jedes Paars müssen verschieden sein. Parallele oder nahezu parallele Richtungen (Betrag der normierten Determinante unter 1e-14) werden abgelehnt.

Erwartete Ausgabe:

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

- **Definitionsbereich und Einheiten:** Vier 2D-Punkte; entgegengesetzte Orientierungszeichen kennzeichnen eine echte Kreuzung. Kollineare Überlappung und Berührung an Endpunkten zählen ebenfalls, sofern ein kollinearer Punkt auf der anderen Strecke liegt.

Erwartete Ausgabe:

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

- **Definitionsbereich und Einheiten:** Punkte gleicher Dimension (2 oder 3), verschiedene Geradenpunkte und Radius ≥ 0. Zählt die Schnittpunkte der unendlichen Geraden mit Kreislinie oder Kugeloberfläche; Tangentialität unterliegt Gleitkommarundung.

Erwartete Ausgabe:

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

- **Definitionsbereich und Einheiten:** Gleicher Definitionsbereich wie CIRCLEHITS. Gibt bei Tangentialität eine Zeile oder zwei Zeilen in Richtung A nach B zurück; ohne Schnittpunkt tritt ein Fehler auf.

Erwartete Ausgabe:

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

- **Definitionsbereich und Einheiten:** Drei Punkte gleicher Dimension (2 oder 3); kollineare Punkte ergeben null. Ergebnis in Quadrat-Längeneinheiten.

Erwartete Ausgabe:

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

- **Definitionsbereich und Einheiten:** Einfaches ebenes Polygon mit mindestens drei geordneten Eckpunkten, je einer pro Zeile einer Matrix mit zwei Spalten. Gibt den vorzeichenlosen Flächeninhalt zurück; eine vorzeichenbehaftete Summe von null ergibt null.

Erwartete Ausgabe:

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

- **Definitionsbereich und Einheiten:** Gleicher Matrixaufbau wie POLYGONAREA. Enthält die Schlusskante vom letzten zum ersten Eckpunkt; Ergebnis in Längeneinheiten.

Erwartete Ausgabe:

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

- **Definitionsbereich und Einheiten:** Einfaches Polygon mit von null verschiedener vorzeichenbehafteter Fläche, gleicher Matrixaufbau wie POLYGONAREA. Gibt den Flächenschwerpunkt zurück, nicht den arithmetischen Mittelwert der Eckpunkte.

Erwartete Ausgabe:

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

- **Definitionsbereich und Einheiten:** Einfaches Polygon und ein 2D-Punkt. Randpunkte sind enthalten; andernfalls werden Kreuzungen des horizontalen Strahls nach der halboffenen Kantenregel gezählt (ein Endpunkt strikt oberhalb, der andere auf oder unterhalb des Strahls). Ungerade Parität bedeutet innen.

Erwartete Ausgabe:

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

- **Definitionsbereich und Einheiten:** Vier 3D-Punkte; koplanare Punkte ergeben null. Gibt das vorzeichenlose Volumen in kubischen Längeneinheiten zurück.

Erwartete Ausgabe:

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

### Fcc_POLAR2CART

$$
\begin{gathered}x=r\cos\theta,\quad y=r\sin\theta\\r=2,\ \theta=\pi/3\Rightarrow(x,y)=(1,\sqrt3)\end{gathered}
$$

- **Definitionsbereich und Einheiten:** Konventioneller Radius r ≥ 0; Winkel im Bogenmaß ab +X. Die Implementierung lehnt negative Radien nicht ab.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_POLAR2CART(2, 1.0471975511965976);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 1.732051
```

### Fcc_CART2POLAR

$$
\begin{gathered}r=\sqrt{x^2+y^2},\quad\theta=\operatorname{atan2}(y,x)\\(x,y)=(3,4)\Rightarrow(r,\theta)=(5,\operatorname{atan2}(4,3))\end{gathered}
$$

- **Definitionsbereich und Einheiten:** Gibt Radius und Azimut im Bogenmaß mittels atan2 zurück. Am Ursprung ist der Azimut mathematisch undefiniert; die Implementierung verwendet die Gleitkommakonvention von atan2.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_CART2POLAR(3, 4);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
5.000000 0.927295
```

### Fcc_SPHERE2CART

$$
\begin{gathered}(x,y,z)=(r\sin\phi\cos\theta,r\sin\phi\sin\theta,r\cos\phi)\\r=2,\ \phi=\theta=\pi/3\Rightarrow(x,y,z)=(\sqrt3/2,3/2,1)\end{gathered}
$$

- **Definitionsbereich und Einheiten:** Konventionell r ≥ 0, Polarwinkel φ ab +Z in [0,π], Azimut θ ab +X; Winkel im Bogenmaß. Die Funktion wertet die Formeln ohne diese Bereichsbeschränkungen aus.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_SPHERE2CART(2, 1.0471975511965976, 1.0471975511965976);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
0.866025 1.500000 1.000000
```

### Fcc_CART2SPHERE

$$
\begin{gathered}\rho=\sqrt{x^2+y^2},\quad r=\sqrt{\rho^2+z^2}\\\phi=\operatorname{atan2}(\rho,z),\quad\theta=\operatorname{atan2}(y,x)\\(x,y,z)=(3,4,12)\Rightarrow(r,\phi,\theta)=(13,\operatorname{atan2}(5,12),\operatorname{atan2}(4,3))\end{gathered}
$$

- **Definitionsbereich und Einheiten:** Gibt Radius, Polarwinkel ab +Z und Azimut ab +X zurück, beide Winkel im Bogenmaß. Der Azimut auf der Z-Achse sowie beide Winkel am Ursprung sind mathematisch nicht eindeutig; atan2 bestimmt die Rückgabewerte.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_CART2SPHERE(3, 4, 12);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
13.000000 0.394791 0.927295
```

### Fcc_CYL2CART

$$
\begin{gathered}(x,y,z)=(r\cos\theta,r\sin\theta,z)\\r=2,\ \theta=\pi/3,\ z=5\Rightarrow(x,y,z)=(1,\sqrt3,5)\end{gathered}
$$

- **Definitionsbereich und Einheiten:** Konventioneller Radius r ≥ 0; Winkel im Bogenmaß ab +X. Die Implementierung lehnt negative Radien nicht ab. Die Höhe z bleibt unverändert.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_CYL2CART(2, 1.0471975511965976, 5);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 1.732051 5.000000
```

### Fcc_CART2CYL

$$
\begin{gathered}(r,\theta,z)=(\sqrt{x^2+y^2},\operatorname{atan2}(y,x),z)\\(x,y,z)=(3,4,5)\Rightarrow(r,\theta,z)=(5,\operatorname{atan2}(4,3),5)\end{gathered}
$$

- **Definitionsbereich und Einheiten:** Gibt Radius, Azimut im Bogenmaß und unveränderte Höhe zurück. Für x=y=0 ist der Azimut mathematisch undefiniert; atan2 bestimmt ihn.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_CART2CYL(3, 4, 5);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
5.000000 0.927295 5.000000
```

### Fcc_ROT2

$$
\begin{gathered}R(\theta)=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}\\R(\pi/2)(2,3)^T=(-3,2)^T\end{gathered}
$$

- **Definitionsbereich und Einheiten:** Winkel im Bogenmaß; aktive Rotation nach der Rechte-Hand-Regel. Das Beispiel wendet die zurückgegebene Matrix auf einen Punkt an.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_TRANSFORM(Fcc_ROT2(Fcc_DEG2RAD(90)), Fcc_POINT2(2, 3));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
-3.000000 2.000000
```

### Fcc_ROTX

$$
\begin{gathered}R_x(\theta)=\begin{pmatrix}1&0&0\\0&\cos\theta&-\sin\theta\\0&\sin\theta&\cos\theta\end{pmatrix}\\R_x(\pi/2)(1,2,3)^T=(1,-3,2)^T\end{gathered}
$$

- **Definitionsbereich und Einheiten:** Winkel im Bogenmaß; aktive Rotation nach der Rechte-Hand-Regel. Das Beispiel wendet die zurückgegebene Matrix auf einen Punkt an.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_TRANSFORM(Fcc_ROTX(Fcc_DEG2RAD(90)), Fcc_POINT3(1, 2, 3));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 -3.000000 2.000000
```

### Fcc_ROTY

$$
\begin{gathered}R_y(\theta)=\begin{pmatrix}\cos\theta&0&\sin\theta\\0&1&0\\-\sin\theta&0&\cos\theta\end{pmatrix}\\R_y(\pi/2)(1,2,3)^T=(3,2,-1)^T\end{gathered}
$$

- **Definitionsbereich und Einheiten:** Winkel im Bogenmaß; aktive Rotation nach der Rechte-Hand-Regel. Das Beispiel wendet die zurückgegebene Matrix auf einen Punkt an.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_TRANSFORM(Fcc_ROTY(Fcc_DEG2RAD(90)), Fcc_POINT3(1, 2, 3));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
3.000000 2.000000 -1.000000
```

### Fcc_ROTZ

$$
\begin{gathered}R_z(\theta)=\begin{pmatrix}\cos\theta&-\sin\theta&0\\\sin\theta&\cos\theta&0\\0&0&1\end{pmatrix}\\R_z(\pi/2)(1,2,3)^T=(-2,1,3)^T\end{gathered}
$$

- **Definitionsbereich und Einheiten:** Winkel im Bogenmaß; aktive Rotation nach der Rechte-Hand-Regel. Das Beispiel wendet die zurückgegebene Matrix auf einen Punkt an.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_TRANSFORM(Fcc_ROTZ(Fcc_DEG2RAD(90)), Fcc_POINT3(1, 2, 3));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000 1.000000 3.000000
```

### Fcc_ROTAXIS

$$
\begin{gathered}\hat u=u/\|u\|,\quad R=I\cos\theta+(1-\cos\theta)\hat u\hat u^T+[\hat u]_\times\sin\theta\\{}[\hat u]_\times v=\hat u\times v\\u=(0,0,2),\ \theta=\pi/2,\ v=(1,2,3)\Rightarrow Rv=(-2,1,3)\end{gathered}
$$

- **Definitionsbereich und Einheiten:** Von null verschiedene 3D-Achse, intern normiert, und Winkel im Bogenmaß. Das Beispiel wendet die Rotationsmatrix auf einen Punkt an.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_TRANSFORM(Fcc_ROTAXIS(Fcc_POINT3(0, 0, 2), Fcc_DEG2RAD(90)), Fcc_POINT3(1, 2, 3));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000 1.000000 3.000000
```

### Fcc_ROTEULER

$$
\begin{gathered}R=R_z(\psi)R_y(\theta)R_x(\phi)\\\psi=\theta=\phi=\pi/2,\ v=(1,2,3)^T\Rightarrow Rv=(3,2,-1)^T\end{gathered}
$$

- **Definitionsbereich und Einheiten:** Argumente sind Gierwinkel ψ, Nickwinkel θ und Rollwinkel φ im Bogenmaß. Aktive Rotationen erfolgen um X, dann Y, dann Z; die zurückgegebene Matrix wird auf einen Punkt angewendet.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_TRANSFORM(Fcc_ROTEULER(Fcc_DEG2RAD(90), Fcc_DEG2RAD(90), Fcc_DEG2RAD(90)), Fcc_POINT3(1, 2, 3));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
3.000000 2.000000 -1.000000
```

### Fcc_SCALEMATRIX

$$
\begin{gathered}S=\operatorname{diag}(s_x,s_y,s_z)\\S=\operatorname{diag}(2,3,4),\ v=(1,2,3)^T\Rightarrow Sv=(2,6,12)^T\end{gathered}
$$

- **Definitionsbereich und Einheiten:** Drei endliche dimensionslose Skalierungsfaktoren; null lässt eine Achse kollabieren, negative Werte spiegeln sie. Das Beispiel wendet die zurückgegebene Matrix an.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_TRANSFORM(Fcc_SCALEMATRIX(2, 3, 4), Fcc_POINT3(1, 2, 3));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
2.000000 6.000000 12.000000
```

### Fcc_AFFINE

$$
\begin{gathered}H=\begin{pmatrix}R&t\\0&1\end{pmatrix},\quad H\binom{v}{1}=\binom{Rv+t}{1}\\R=\operatorname{diag}(2,3,4),\ v=(1,2,3)^T,\ t=(5,6,7)^T\\Rv+t=(7,12,19)^T\end{gathered}
$$

- **Definitionsbereich und Einheiten:** Erfordert eine 3×3-Matrix und einen Translationsvektor mit drei Komponenten; gibt eine homogene 4×4-Matrix zurück. Die lineare Transformation geht der Translation voraus.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_TRANSFORM(Fcc_AFFINE(Fcc_SCALEMATRIX(2, 3, 4), Fcc_POINT3(5, 6, 7)), Fcc_POINT3(1, 2, 3));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
7.000000 12.000000 19.000000
```

### Fcc_TRANSFORM

$$
\begin{gathered}v'=Mv\quad(M\in\mathbb R^{n\times n},\ n=2,3)\\(w_1,w_2,w_3,w_4)^T=H(v_1,v_2,v_3,1)^T,\quad v'=(w_1,w_2,w_3)^T/w_4\\M=\operatorname{diag}(2,3,4),\ v=(1,2,3)^T\Rightarrow v'=(2,6,12)^T\end{gathered}
$$

- **Definitionsbereich und Einheiten:** 2×2- oder 3×3-Matrix mit passender Vektorgröße oder 4×4-Matrix mit 3D-Punkt. Im letzten Fall wird durch die vierte homogene Komponente geteilt; null führt zu einem Fehler.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_TRANSFORM(Fcc_SCALEMATRIX(2, 3, 4), Fcc_POINT3(1, 2, 3));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
2.000000 6.000000 12.000000
```

### Fcc_QUATAXIS

$$
\begin{gathered}\hat u=u/\|u\|,\quad q=(\cos(\theta/2),\hat u\sin(\theta/2))\\u=(0,0,2),\ \theta=\pi/2\Rightarrow q=(\sqrt2/2,0,0,\sqrt2/2)\end{gathered}
$$

- **Definitionsbereich und Einheiten:** Von null verschiedene 3D-Achse, intern normiert, und Winkel im Bogenmaß. Gibt eine Einheitsquaternion in der Reihenfolge [w,x,y,z] zurück.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_QUATAXIS(Fcc_POINT3(0, 0, 2), Fcc_DEG2RAD(90));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) >> " " >> Fcc_FMTFIXED($VT_R[3], 6) \L;
    ret 0;
::EFcc
```
```output
0.707107 0.000000 0.000000 0.707107
```

### Fcc_QUATMUL

$$
\begin{gathered}p=(a,u),\ q=(b,v),\quad pq=(ab-u\cdot v,av+bu+u\times v)\\p=(1,2,3,4),\ q=(5,6,7,8)\Rightarrow pq=(-60,12,30,24)\end{gathered}
$$

- **Definitionsbereich und Einheiten:** Zwei Quaternionen mit vier Komponenten [w,x,y,z]; Hamilton-Produkt, keine komponentenweise Multiplikation. Bei Einheitsrotationen wirkt Q vor P; die Funktion normiert die Operanden nicht.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_P[4] = {1,2,3,4};
    Vector $VT_Q[4] = {5,6,7,8};
    Vector $VT_R[1];
    $VT_R = Fcc_QUATMUL($VT_P, $VT_Q);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) >> " " >> Fcc_FMTFIXED($VT_R[3], 6) \L;
    ret 0;
::EFcc
```
```output
-60.000000 12.000000 30.000000 24.000000
```

### Fcc_QUATROTATE

$$
\begin{gathered}\hat q=q/\|q\|,\quad (0,v')=\hat q(0,v)\hat q^*\\q=(\sqrt2/2,0,0,\sqrt2/2),\ v=(1,2,3)\Rightarrow v'=(-2,1,3)\end{gathered}
$$

- **Definitionsbereich und Einheiten:** Von null verschiedene Quaternion mit vier Komponenten, intern normiert, und 3D-Punkt. Das Konjugierte q* negiert den Vektorteil; das Ergebnis behält die Koordinateneinheiten bei.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_QUATROTATE(Fcc_QUATAXIS(Fcc_POINT3(0, 0, 2), Fcc_DEG2RAD(90)), Fcc_POINT3(1, 2, 3));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000 1.000000 3.000000
```
