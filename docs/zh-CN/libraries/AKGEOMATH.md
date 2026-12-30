# AKGEOMATH

[🇺🇸 English](../../en/libraries/AKGEOMATH.md) · [🇧🇷 Português (Brasil)](../../libraries/AKGEOMATH.md) · [🇪🇸 Español](../../es-ES/libraries/AKGEOMATH.md) · [🇫🇷 Français](../../fr-FR/libraries/AKGEOMATH.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKGEOMATH.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKGEOMATH.md) · [🇨🇳 简体中文](AKGEOMATH.md)

平面及空间几何。使用 AKTRIX 的 Vector 和 Matrix。

**约定**

- 角度使用弧度。点为具有 2 或 3 个坐标的 Vector，通过 `POINT2` 和 `POINT3` 创建。
- 正向旋转为逆时针方向，从旋转轴指向观察者的方向观察。
- 球坐标：半径、从 +Z 起算的极角，以及从 +X 起算的方位角。
- `ROTEULER` 依次在 X 轴应用滚转、Y 轴俯仰、Z 轴偏航。
- 四元数表示为 `[w, x, y, z]`。
- 平面表示为 `[nx, ny, nz, k]`，法向量为单位向量。
- `AFFINE` 将旋转和平移组合成 4x4 Matrix，可由 `MATMUL` 进行复合，由 `TRANSFORM` 执行变换。

**精度。** `HERON` 使用 Kahan 稳定形式，对接近退化的三角形也适用。平行及重合的判断采用 1e-14 的相对容差。

**错误。** 非有限值、负的度量值、共线点、平行直线以及无面积的多边形。在 `INPOLYGON` 中，边界属于多边形。

[可执行示例](../../../examples/libraries/akgeomath.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_DEG2RAD(Double Graus)` | Double | 度转弧度 |
| `Fcc_RAD2DEG(Double Radianos)` | Double | 弧度转度 |
| `Fcc_WRAPANGLE(Double Angulo)` | Double | 折算到 -PI 与 PI 之间的同一角度 |
| `Fcc_POINT2(Double X, Double Y)` | Vector | 平面上的点 |
| `Fcc_POINT3(Double X, Double Y, Double Z)` | Vector | 空间中的点 |
| `Fcc_DISTANCE(Vector A, Vector B)` | Double | 两点间距离 |
| `Fcc_MIDPOINT(Vector A, Vector B)` | Vector | 中点 |
| `Fcc_ANGLEBETWEEN(Vector U, Vector V)` | Double | 两向量夹角,0 到 PI |
| `Fcc_LINEDIST(Vector Ponto, Vector A, Vector B)` | Double | 到过 A、B 直线的距离 |
| `Fcc_SEGMENTDIST(Vector Ponto, Vector A, Vector B)` | Double | 到线段 AB 的距离 |
| `Fcc_PLANE(Vector A, Vector B, Vector C)` | Vector | 过三点的平面:单位法向量和偏移 |
| `Fcc_PLANEDIST(Vector Ponto, Vector Plano)` | Double | 到平面的距离 |
| `Fcc_LINEPLANE(Vector A, Vector B, Vector Plano)` | Vector | 直线与平面的交点 |
| `Fcc_PARALLEL(Vector U, Vector V)` | Bool | 判断向量是否平行 |
| `Fcc_LINECROSS(Vector A, Vector B, Vector C, Vector D)` | Vector | 平面内直线 AB 与 CD 的交点 |
| `Fcc_SEGMENTCROSS(Vector A, Vector B, Vector C, Vector D)` | Bool | 判断线段 AB 与 CD 是否相交 |
| `Fcc_CIRCLEHITS(Vector A, Vector B, Vector Centro, Double Raio)` | Int | 直线与圆或球的交点数 |
| `Fcc_LINECIRCLE(Vector A, Vector B, Vector Centro, Double Raio)` | Matrix | 直线与圆或球的交点,每行一个 |
| `Fcc_CIRCLEAREA(Double Raio)` | Double | 圆的面积 |
| `Fcc_CIRCLELENGTH(Double Raio)` | Double | 圆的周长 |
| `Fcc_SECTORAREA(Double Raio, Double Angulo)` | Double | 扇形面积 |
| `Fcc_ELLIPSEAREA(Double SemieixoA, Double SemieixoB)` | Double | 椭圆面积 |
| `Fcc_TRAPAREA(Double BaseMaior, Double BaseMenor, Double Altura)` | Double | 梯形面积 |
| `Fcc_HERON(Double A, Double B, Double C)` | Double | 由边长求三角形面积 |
| `Fcc_TRIANGLEAREA(Vector A, Vector B, Vector C)` | Double | 由顶点求三角形面积 |
| `Fcc_POLYGONAREA(Matrix Vertices)` | Double | 简单多边形面积,每行一个顶点 |
| `Fcc_POLYGONLENGTH(Matrix Vertices)` | Double | 多边形周长 |
| `Fcc_POLYGONCENTER(Matrix Vertices)` | Vector | 多边形形心 |
| `Fcc_INPOLYGON(Matrix Vertices, Vector Ponto)` | Bool | 判断点是否在多边形内或边上 |
| `Fcc_SPHEREAREA(Double Raio)` | Double | 球的表面积 |
| `Fcc_SPHEREVOLUME(Double Raio)` | Double | 球的体积 |
| `Fcc_CYLINDERAREA(Double Raio, Double Altura)` | Double | 圆柱总表面积 |
| `Fcc_CYLINDERVOLUME(Double Raio, Double Altura)` | Double | 圆柱体积 |
| `Fcc_CONEAREA(Double Raio, Double Altura)` | Double | 圆锥总表面积 |
| `Fcc_CONEVOLUME(Double Raio, Double Altura)` | Double | 圆锥体积 |
| `Fcc_BOXAREA(Double A, Double B, Double C)` | Double | 长方体表面积 |
| `Fcc_BOXVOLUME(Double A, Double B, Double C)` | Double | 长方体体积 |
| `Fcc_PYRAMIDVOLUME(Double AreaBase, Double Altura)` | Double | 棱锥体积 |
| `Fcc_TETRAVOLUME(Vector A, Vector B, Vector C, Vector D)` | Double | 四面体体积 |
| `Fcc_TORUSVOLUME(Double RaioMaior, Double RaioTubo)` | Double | 圆环体体积 |
| `Fcc_POLAR2CART(Double R, Double Teta)` | Vector | 极坐标转直角坐标 |
| `Fcc_CART2POLAR(Double X, Double Y)` | Vector | 直角坐标转极坐标 |
| `Fcc_SPHERE2CART(Double R, Double Polar, Double Azimute)` | Vector | 球坐标转直角坐标;极角从 z 轴量起 |
| `Fcc_CART2SPHERE(Double X, Double Y, Double Z)` | Vector | 直角坐标转球坐标 |
| `Fcc_CYL2CART(Double R, Double Teta, Double Z)` | Vector | 柱坐标转直角坐标 |
| `Fcc_CART2CYL(Double X, Double Y, Double Z)` | Vector | 直角坐标转柱坐标 |
| `Fcc_ROT2(Double Angulo)` | Matrix | 平面旋转 |
| `Fcc_ROTX(Double Angulo)` | Matrix | 绕 x 轴旋转 |
| `Fcc_ROTY(Double Angulo)` | Matrix | 绕 y 轴旋转 |
| `Fcc_ROTZ(Double Angulo)` | Matrix | 绕 z 轴旋转 |
| `Fcc_ROTAXIS(Vector Eixo, Double Angulo)` | Matrix | 绕任意轴旋转 |
| `Fcc_ROTEULER(Double Guinada, Double Arfagem, Double Rolagem)` | Matrix | 旋转 Rz Ry Rx |
| `Fcc_SCALEMATRIX(Double X, Double Y, Double Z)` | Matrix | 按轴缩放 |
| `Fcc_AFFINE(Matrix Matriz, Vector Translacao)` | Matrix | 4x4 变换:先 3x3 矩阵后平移 |
| `Fcc_TRANSFORM(Matrix Matriz, Vector Ponto)` | Vector | 应用 2x2、3x3 或 4x4 变换 |
| `Fcc_QUATAXIS(Vector Eixo, Double Angulo)` | Vector | 旋转的四元数 [w, x, y, z] |
| `Fcc_QUATMUL(Vector P, Vector Q)` | Vector | 四元数乘积:先 Q 后 P |
| `Fcc_QUATROTATE(Vector Quaternion, Vector Ponto)` | Vector | 旋转该点 |
<!-- fim -->
