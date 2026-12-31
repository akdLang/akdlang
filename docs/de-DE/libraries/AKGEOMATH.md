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

Beispiel und erwartete Ausgabe:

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

Beispiel und erwartete Ausgabe:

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

Beispiel und erwartete Ausgabe:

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

Beispiel und erwartete Ausgabe:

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

Beispiel und erwartete Ausgabe:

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

Beispiel und erwartete Ausgabe:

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

Beispiel und erwartete Ausgabe:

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

Beispiel und erwartete Ausgabe:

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

Beispiel und erwartete Ausgabe:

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

Beispiel und erwartete Ausgabe:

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

Beispiel und erwartete Ausgabe:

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

Beispiel und erwartete Ausgabe:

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

Beispiel und erwartete Ausgabe:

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

Beispiel und erwartete Ausgabe:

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

Beispiel und erwartete Ausgabe:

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

Beispiel und erwartete Ausgabe:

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

Beispiel und erwartete Ausgabe:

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

Beispiel und erwartete Ausgabe:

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

Beispiel und erwartete Ausgabe:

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
