# AKGEOMATH

[🇺🇸 English](AKGEOMATH.md) · [🇧🇷 Português (Brasil)](../../libraries/AKGEOMATH.md) · [🇪🇸 Español](../../es-ES/libraries/AKGEOMATH.md) · [🇫🇷 Français](../../fr-FR/libraries/AKGEOMATH.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKGEOMATH.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKGEOMATH.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKGEOMATH.md)

Plane and solid geometry using Vector and Matrix from AKTRIX.

**Conventions**

- Angles are in radians. Points are Vectors with 2 or 3 coordinates, created by `POINT2` and `POINT3`.
- A positive rotation is counterclockwise when viewed with its axis pointing toward the observer.
- Spherical coordinates: radius, angle from +Z and azimuth from +X.
- `ROTEULER` applies roll about X, pitch about Y and yaw about Z, in that order.
- Quaternions are `[w, x, y, z]`.
- A plane is `[nx, ny, nz, k]`, with a unit normal.
- `AFFINE` combines rotation and translation in a 4x4 Matrix, which `MATMUL` composes and `TRANSFORM` applies.

**Accuracy.** `HERON` uses Kahan's form, stable for nearly flat triangles. Parallelism and coincidence are tested using a relative tolerance of 1e-14.

**Errors.** Non-finite values, negative measurements, collinear points, parallel lines and polygons with no area. The boundary belongs to the polygon in `INPOLYGON`.

[Executable example](../../../examples/libraries/akgeomath.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_DEG2RAD(Double Graus)` | Double | Degrees to radians |
| `Fcc_RAD2DEG(Double Radianos)` | Double | Radians to degrees |
| `Fcc_WRAPANGLE(Double Angulo)` | Double | Same angle between -PI and PI |
| `Fcc_POINT2(Double X, Double Y)` | Vector | Point of the plane |
| `Fcc_POINT3(Double X, Double Y, Double Z)` | Vector | Point of space |
| `Fcc_DISTANCE(Vector A, Vector B)` | Double | Distance between points |
| `Fcc_MIDPOINT(Vector A, Vector B)` | Vector | Midpoint |
| `Fcc_ANGLEBETWEEN(Vector U, Vector V)` | Double | Angle between two vectors, from 0 to PI |
| `Fcc_LINEDIST(Vector Ponto, Vector A, Vector B)` | Double | Distance to the line through A and B |
| `Fcc_SEGMENTDIST(Vector Ponto, Vector A, Vector B)` | Double | Distance to the segment from A to B |
| `Fcc_PLANE(Vector A, Vector B, Vector C)` | Vector | Plane through three points: unit normal and offset |
| `Fcc_PLANEDIST(Vector Ponto, Vector Plano)` | Double | Distance to the plane |
| `Fcc_LINEPLANE(Vector A, Vector B, Vector Plano)` | Vector | Meeting point of the line and the plane |
| `Fcc_PARALLEL(Vector U, Vector V)` | Bool | Tells whether the vectors are parallel |
| `Fcc_LINECROSS(Vector A, Vector B, Vector C, Vector D)` | Vector | Meeting point of the lines AB and CD in the plane |
| `Fcc_SEGMENTCROSS(Vector A, Vector B, Vector C, Vector D)` | Bool | Tells whether the segments AB and CD touch |
| `Fcc_CIRCLEHITS(Vector A, Vector B, Vector Centro, Double Raio)` | Int | Number of meeting points of the line and the circle or sphere |
| `Fcc_LINECIRCLE(Vector A, Vector B, Vector Centro, Double Raio)` | Matrix | Meeting points of the line and the circle or sphere, one per row |
| `Fcc_CIRCLEAREA(Double Raio)` | Double | Area of the circle |
| `Fcc_CIRCLELENGTH(Double Raio)` | Double | Length of the circumference |
| `Fcc_SECTORAREA(Double Raio, Double Angulo)` | Double | Area of the circular sector |
| `Fcc_ELLIPSEAREA(Double SemieixoA, Double SemieixoB)` | Double | Area of the ellipse |
| `Fcc_TRAPAREA(Double BaseMaior, Double BaseMenor, Double Altura)` | Double | Area of the trapezoid |
| `Fcc_HERON(Double A, Double B, Double C)` | Double | Area of the triangle from its sides |
| `Fcc_TRIANGLEAREA(Vector A, Vector B, Vector C)` | Double | Area of the triangle from its vertices |
| `Fcc_POLYGONAREA(Matrix Vertices)` | Double | Area of the simple polygon, one vertex per row |
| `Fcc_POLYGONLENGTH(Matrix Vertices)` | Double | Perimeter of the polygon |
| `Fcc_POLYGONCENTER(Matrix Vertices)` | Vector | Centroid of the polygon |
| `Fcc_INPOLYGON(Matrix Vertices, Vector Ponto)` | Bool | Tells whether the point is in the polygon or on its edge |
| `Fcc_SPHEREAREA(Double Raio)` | Double | Surface of the sphere |
| `Fcc_SPHEREVOLUME(Double Raio)` | Double | Volume of the sphere |
| `Fcc_CYLINDERAREA(Double Raio, Double Altura)` | Double | Total surface of the cylinder |
| `Fcc_CYLINDERVOLUME(Double Raio, Double Altura)` | Double | Volume of the cylinder |
| `Fcc_CONEAREA(Double Raio, Double Altura)` | Double | Total surface of the cone |
| `Fcc_CONEVOLUME(Double Raio, Double Altura)` | Double | Volume of the cone |
| `Fcc_BOXAREA(Double A, Double B, Double C)` | Double | Surface of the box |
| `Fcc_BOXVOLUME(Double A, Double B, Double C)` | Double | Volume of the box |
| `Fcc_PYRAMIDVOLUME(Double AreaBase, Double Altura)` | Double | Volume of the pyramid |
| `Fcc_TETRAVOLUME(Vector A, Vector B, Vector C, Vector D)` | Double | Volume of the tetrahedron |
| `Fcc_TORUSVOLUME(Double RaioMaior, Double RaioTubo)` | Double | Volume of the torus |
| `Fcc_POLAR2CART(Double R, Double Teta)` | Vector | Polar to Cartesian |
| `Fcc_CART2POLAR(Double X, Double Y)` | Vector | Cartesian to polar |
| `Fcc_SPHERE2CART(Double R, Double Polar, Double Azimute)` | Vector | Spherical to Cartesian. The polar angle starts at the z axis |
| `Fcc_CART2SPHERE(Double X, Double Y, Double Z)` | Vector | Cartesian to spherical |
| `Fcc_CYL2CART(Double R, Double Teta, Double Z)` | Vector | Cylindrical to Cartesian |
| `Fcc_CART2CYL(Double X, Double Y, Double Z)` | Vector | Cartesian to cylindrical |
| `Fcc_ROT2(Double Angulo)` | Matrix | Rotation of the plane |
| `Fcc_ROTX(Double Angulo)` | Matrix | Rotation around x |
| `Fcc_ROTY(Double Angulo)` | Matrix | Rotation around y |
| `Fcc_ROTZ(Double Angulo)` | Matrix | Rotation around z |
| `Fcc_ROTAXIS(Vector Eixo, Double Angulo)` | Matrix | Rotation around an axis |
| `Fcc_ROTEULER(Double Guinada, Double Arfagem, Double Rolagem)` | Matrix | Rotation Rz Ry Rx |
| `Fcc_SCALEMATRIX(Double X, Double Y, Double Z)` | Matrix | Scale per axis |
| `Fcc_AFFINE(Matrix Matriz, Vector Translacao)` | Matrix | 4x4 transform: 3x3 matrix and then translation |
| `Fcc_TRANSFORM(Matrix Matriz, Vector Ponto)` | Vector | Applies the 2x2, 3x3 or 4x4 transform |
| `Fcc_QUATAXIS(Vector Eixo, Double Angulo)` | Vector | Quaternion [w, x, y, z] of the rotation |
| `Fcc_QUATMUL(Vector P, Vector Q)` | Vector | Product of quaternions: first Q, then P |
| `Fcc_QUATROTATE(Vector Quaternion, Vector Ponto)` | Vector | Rotates the point |

## Worked examples

All inputs must be finite. Lengths in one calculation must use the same unit; areas and volumes are in its square and cube, respectively. Results are formatted to six decimal places; non-finite results produce an error.

### Fcc_DEG2RAD

$$
\begin{gathered}
\theta_{rad}=\theta_{deg}\frac{\pi}{180}\\
180\frac{\pi}{180}=\pi
\end{gathered}
$$

- **Domain and units:** Converts degrees to radians; any finite angle.

Example and expected output:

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

- **Domain and units:** Converts radians to degrees; any finite angle. The program uses a Double approximation of pi.

Example and expected output:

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

- **Domain and units:** Returns an equivalent angle in the interval from −π (inclusive) to π (exclusive); radians.

Example and expected output:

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

- **Domain and units:** Radius r ≥ 0; area of the disk.

Example and expected output:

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

- **Domain and units:** Radius r ≥ 0; circumference, in length units.

Example and expected output:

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

- **Domain and units:** Radius r ≥ 0 and angle θ between 0 and 2π inclusive, in radians.

Example and expected output:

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

- **Domain and units:** Semiaxes a and b ≥ 0.

Example and expected output:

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

- **Domain and units:** Parallel bases a and b and perpendicular height h, all nonnegative.

Example and expected output:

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

- **Domain and units:** Nonnegative sides a, b and c satisfying the triangle inequalities, equality allowed. The implementation evaluates Kahan’s rearrangement of Heron’s formula; a degenerate triangle has zero area.

Example and expected output:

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

- **Domain and units:** Radius r ≥ 0; total spherical surface.

Example and expected output:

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

- **Domain and units:** Radius r ≥ 0; enclosed volume.

Example and expected output:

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

- **Domain and units:** Radius r and height h ≥ 0; includes both circular bases.

Example and expected output:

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

- **Domain and units:** Radius r and height h ≥ 0.

Example and expected output:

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

- **Domain and units:** Radius r and perpendicular height h ≥ 0; total surface including the base. The slant height is √(r²+h²).

Example and expected output:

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

- **Domain and units:** Radius r and perpendicular height h ≥ 0.

Example and expected output:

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

- **Domain and units:** Rectangular box with side lengths a, b and c ≥ 0; all six faces.

Example and expected output:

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

- **Domain and units:** Rectangular box with side lengths a, b and c ≥ 0.

Example and expected output:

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

- **Domain and units:** Base area B and perpendicular height h ≥ 0; B is already in square units.

Example and expected output:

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

- **Domain and units:** Major radius R and tube radius r with 0 ≤ r ≤ R.

Example and expected output:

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
