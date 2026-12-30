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
