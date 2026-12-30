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

Expected output:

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

Expected output:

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

Expected output:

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

Expected output:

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

Expected output:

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

Expected output:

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

Expected output:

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

Expected output:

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

Expected output:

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

Expected output:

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

Expected output:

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

Expected output:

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

Expected output:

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

Expected output:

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

Expected output:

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

Expected output:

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

Expected output:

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

Expected output:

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

Expected output:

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

- **Domain and units:** Two Cartesian coordinates in the same length unit; returns a two-component vector.

Expected output:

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

- **Domain and units:** Three Cartesian coordinates in the same length unit; returns a three-component vector.

Expected output:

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

- **Domain and units:** Both points must have the same dimension (2 or 3); identical points give zero. Returns a length.

Expected output:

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

- **Domain and units:** Both points must have the same dimension (2 or 3); the result uses the original coordinate units.

Expected output:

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

- **Domain and units:** Nonzero vectors of the same dimension (2 or 3); the angle is in radians from 0 to π. The formula uses normalized directions.

Expected output:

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

- **Domain and units:** Points of the same dimension (2 or 3); A and B must differ. Distance to the infinite line, not the segment. For 2D, use zero z coordinates in the formula.

Expected output:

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

- **Domain and units:** Points of the same dimension (2 or 3). If A=B, use t=0 and return the distance to A. The projection is restricted to the segment.

Expected output:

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

- **Domain and units:** Three non-collinear 3D points. Near-collinear directions are rejected using a relative threshold of 1e-14. Returns the unit normal and offset of n·x=k; the offset has length units.

Expected output:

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

- **Domain and units:** A 3D point and a four-component plane vector with nonzero normal. Returns the unsigned perpendicular distance; normalizing both n and k preserves the plane.

Expected output:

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

- **Domain and units:** Two distinct 3D points and a plane with nonzero normal. The line must not be parallel to the plane; the absolute dot product of the normalized directions must be at least 1e-14. Returns the intersection of the infinite line.

Expected output:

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

- **Domain and units:** Nonzero vectors of the same dimension (2 or 3); opposite directions also count as parallel.

Expected output:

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

- **Domain and units:** Four 2D points determine two infinite lines; each pair must be distinct. Parallel or nearly parallel directions (normalized determinant magnitude below 1e-14) are rejected.

Expected output:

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

- **Domain and units:** Four 2D points; opposite orientation signs identify a proper crossing. Collinear overlap and endpoint contact also count, by checking whether a collinear point lies within the other segment.

Expected output:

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

- **Domain and units:** Points of equal dimension (2 or 3), distinct line endpoints and radius ≥ 0. Counts intersections of the infinite line with the circle or sphere surface; tangency is subject to floating-point rounding.

Expected output:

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

- **Domain and units:** Same domain as CIRCLEHITS. Returns one row for tangency or two rows ordered along A to B; no intersection produces an error.

Expected output:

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

- **Domain and units:** Three points of equal dimension (2 or 3); collinear points give zero. Result in square length units.

Expected output:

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

- **Domain and units:** Simple planar polygon with at least three ordered vertices, one per matrix row, two columns. Returns unsigned area; a zero signed sum gives zero.

Expected output:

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

- **Domain and units:** Same matrix layout as POLYGONAREA. Includes the closing edge from the last vertex to the first; result in length units.

Expected output:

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

- **Domain and units:** Simple polygon with nonzero signed area, same matrix layout as POLYGONAREA. Returns the area centroid, not the arithmetic mean of vertices.

Expected output:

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

- **Domain and units:** Simple polygon and a 2D point. Boundary points count as inside; otherwise count crossings of the horizontal ray using the half-open edge rule (one endpoint strictly above the ray and the other at or below it). Odd parity means inside.

Expected output:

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

- **Domain and units:** Four 3D points; coplanar points give zero. Returns unsigned volume in cubic length units.

Expected output:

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

- **Domain and units:** Conventional radius r ≥ 0; angles in radians from +X. The implementation does not reject negative radii.

Expected output:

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

- **Domain and units:** Returns radius and azimuth in radians via atan2. At the origin the azimuth is mathematically undefined; the implementation uses the floating-point atan2 convention.

Expected output:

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

- **Domain and units:** Conventional r ≥ 0, polar angle φ from +Z in [0,π], azimuth θ from +X; angles in radians. The function evaluates the formulas without imposing those coordinate range restrictions.

Expected output:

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

- **Domain and units:** Returns radius, polar angle from +Z and azimuth from +X, both radians. The azimuth on the Z axis and both angles at the origin are mathematically nonunique; atan2 determines the returned values.

Expected output:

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

- **Domain and units:** Conventional radius r ≥ 0; angles in radians from +X. The implementation does not reject negative radii. Height z is unchanged.

Expected output:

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

- **Domain and units:** Returns radius, azimuth in radians and unchanged height. When x=y=0 the azimuth is mathematically undefined; atan2 determines it.

Expected output:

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

- **Domain and units:** Angle in radians; right-handed active rotation. The example applies the returned matrix to a point.

Expected output:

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

- **Domain and units:** Angle in radians; right-handed active rotation. The example applies the returned matrix to a point.

Expected output:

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

- **Domain and units:** Angle in radians; right-handed active rotation. The example applies the returned matrix to a point.

Expected output:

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

- **Domain and units:** Angle in radians; right-handed active rotation. The example applies the returned matrix to a point.

Expected output:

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

- **Domain and units:** Nonzero 3D axis, normalized internally, and angle in radians. The example applies the rotation matrix to a point.

Expected output:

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

- **Domain and units:** Arguments are yaw ψ, pitch θ and roll φ, in radians. Active rotations apply X, then Y, then Z; the returned matrix is applied to a point.

Expected output:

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

- **Domain and units:** Three finite, dimensionless scale factors; zero collapses an axis and negative values reflect it. The example applies the returned matrix.

Expected output:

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

- **Domain and units:** Requires a 3×3 matrix and a three-component translation vector; returns a homogeneous 4×4 matrix. Linear transformation precedes translation.

Expected output:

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

- **Domain and units:** Matrix 2×2 or 3×3 with matching vector size, or 4×4 with a 3D point. The latter divides by the fourth homogeneous component; zero causes an error.

Expected output:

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

- **Domain and units:** Nonzero 3D axis, normalized internally, and angle in radians. Returns a unit quaternion in [w,x,y,z] order.

Expected output:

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

- **Domain and units:** Two four-component quaternions [w,x,y,z]; Hamilton product, not componentwise multiplication. For unit rotations, Q acts before P; the function does not normalize operands.

Expected output:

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

- **Domain and units:** Nonzero four-component quaternion, normalized internally, and a 3D point. The conjugate q* negates the vector part; the result has the original coordinate units.

Expected output:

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
