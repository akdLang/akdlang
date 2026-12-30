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

## 计算示例

所有输入必须是有限值。同一次计算中的长度必须采用相同单位；面积和体积的单位分别为该单位的平方和立方。输出保留六位小数；非有限结果会引发错误。

### Fcc_DEG2RAD

$$
\begin{gathered}
\theta_{rad}=\theta_{deg}\frac{\pi}{180}\\
180\frac{\pi}{180}=\pi
\end{gathered}
$$

- **定义域与单位:** 将角度从度转换为弧度；允许任意有限角度。

预期输出:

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

- **定义域与单位:** 将角度从弧度转换为度；允许任意有限角度。程序使用 Double 类型的圆周率近似值。

预期输出:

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

- **定义域与单位:** 返回位于包含 −π、不包含 π 的区间内的等价角度，单位为弧度。

预期输出:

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

- **定义域与单位:** 半径 r ≥ 0；圆的面积。

预期输出:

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

- **定义域与单位:** 半径 r ≥ 0；圆周长。

预期输出:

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

- **定义域与单位:** 半径 r ≥ 0，弧度角 θ 在 0 到 2π 的闭区间内。

预期输出:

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

- **定义域与单位:** 半轴长度 a、b ≥ 0。

预期输出:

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

- **定义域与单位:** 两条平行底边 a、b 和垂直高度 h 均为非负值。

预期输出:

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

- **定义域与单位:** 边长 a、b、c 均非负且满足三角不等式，允许等号成立。实现采用卡汉对海伦公式的变形；退化三角形的面积为零。

预期输出:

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

- **定义域与单位:** 半径 r ≥ 0；球的表面积。

预期输出:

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

- **定义域与单位:** 半径 r ≥ 0；球的体积。

预期输出:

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

- **定义域与单位:** 半径 r、高度 h ≥ 0；包含上下两个圆形底面。

预期输出:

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

- **定义域与单位:** 半径 r、高度 h ≥ 0。

预期输出:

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

- **定义域与单位:** 半径 r、垂直高度 h ≥ 0；包含底面的总表面积。母线长为 √(r²+h²)。

预期输出:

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

- **定义域与单位:** 半径 r、垂直高度 h ≥ 0。

预期输出:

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

- **定义域与单位:** 长方体的棱长 a、b、c ≥ 0；包含全部六个面。

预期输出:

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

- **定义域与单位:** 长方体的棱长 a、b、c ≥ 0。

预期输出:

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

- **定义域与单位:** 底面积 B、垂直高度 h ≥ 0；B 已采用面积单位。

预期输出:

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

- **定义域与单位:** 主半径 R 和管半径 r 满足 0 ≤ r ≤ R。

预期输出:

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

- **定义域与单位:** 两个采用相同长度单位的笛卡尔坐标；返回二分量向量。

预期输出:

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

- **定义域与单位:** 三个采用相同长度单位的笛卡尔坐标；返回三分量向量。

预期输出:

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

- **定义域与单位:** 两点必须具有相同维数（2 或 3）；重合点的距离为零。返回长度。

预期输出:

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

- **定义域与单位:** 两点必须具有相同维数（2 或 3）；结果使用原坐标单位。

预期输出:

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

- **定义域与单位:** 两个同维（2 或 3）非零向量；返回 0 至 π 的弧度角。公式使用归一化方向。

预期输出:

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

- **定义域与单位:** 各点维数相同（2 或 3），且 A、B 不重合。计算到无限直线而非线段的距离。二维情形在公式中令 z 坐标为零。

预期输出:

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

- **定义域与单位:** 各点维数相同（2 或 3）。若 A=B，则取 t=0，返回到 A 的距离。投影限制在线段上。

预期输出:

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

- **定义域与单位:** 三个不共线的三维点；使用 1e-14 的相对阈值拒绝近共线方向。返回 n·x=k 的单位法向量和偏移量；偏移量的单位为长度。

预期输出:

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

- **定义域与单位:** 输入三维点和法向量非零的四分量平面向量。返回无符号垂直距离；同时归一化 n 和 k 不改变平面。

预期输出:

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

- **定义域与单位:** 输入两个不同的三维点及法向量非零的平面。直线不能与平面平行；归一化方向向量的点积绝对值须至少为 1e-14。返回无限直线与平面的交点。

预期输出:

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

- **定义域与单位:** 同维（2 或 3）非零向量；反向也视为平行。

预期输出:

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

- **定义域与单位:** 四个二维点确定两条无限直线，每对点必须不同。拒绝平行或近乎平行的方向（归一化行列式绝对值小于 1e-14）。

预期输出:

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

- **定义域与单位:** 四个二维点；相反的方向符号表示严格相交。共线重叠和端点接触也视为相交，通过检查共线点是否在另一线段上判断。

预期输出:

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

- **定义域与单位:** 各点维数相同（2 或 3），直线两点不同，半径≥0。计算无限直线与圆周或球面的交点数；相切判断受浮点舍入影响。

预期输出:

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

- **定义域与单位:** 定义域同 CIRCLEHITS。相切时返回一行，否则沿 A 到 B 的方向返回两行；无交点则报错。

预期输出:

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

- **定义域与单位:** 三个同维（2 或 3）点；共线点的面积为零。结果采用长度单位的平方。

预期输出:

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

- **定义域与单位:** 简单平面多边形，至少三个有序顶点，以两列矩阵每行表示一个顶点。返回无符号面积；有符号和为零时结果为零。

预期输出:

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

- **定义域与单位:** 矩阵布局同 POLYGONAREA。计入从最后一个顶点到第一个顶点的闭合边；结果采用长度单位。

预期输出:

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

- **定义域与单位:** 有符号面积非零的简单多边形，矩阵布局同 POLYGONAREA。返回面积形心，而非顶点的算术平均值。

预期输出:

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

- **定义域与单位:** 输入简单多边形和二维点。边界点计为内部；否则按半开边规则（一个端点严格位于射线上方，另一个位于射线上或下方）统计水平射线交叉次数。奇数表示内部。

预期输出:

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

- **定义域与单位:** 四个三维点；共面点的体积为零。返回采用长度单位立方的无符号体积。

预期输出:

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

- **定义域与单位:** 按惯例半径 r≥0；角度为从 +X 起算的弧度。实现不拒绝负半径。

预期输出:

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

- **定义域与单位:** 返回半径和通过 atan2 得到的弧度方位角。原点处方位角在数学上未定义；实现遵循浮点 atan2 的约定。

预期输出:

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

- **定义域与单位:** 按惯例 r≥0，极角 φ 从 +Z 起算且在 [0,π]，方位角 θ 从 +X 起算，角度为弧度。函数直接计算公式，不强制这些范围。

预期输出:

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

- **定义域与单位:** 返回半径、从 +Z 起算的极角和从 +X 起算的方位角，角度为弧度。Z 轴上的方位角及原点的两个角度在数学上不唯一；atan2 决定返回值。

预期输出:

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

- **定义域与单位:** 按惯例半径 r≥0；角度为从 +X 起算的弧度。实现不拒绝负半径。 高度 z 保持不变。

预期输出:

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

- **定义域与单位:** 返回半径、弧度方位角及不变的高度。当 x=y=0 时，方位角在数学上未定义；atan2 决定其值。

预期输出:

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

- **定义域与单位:** 角度采用弧度；右手定则下的主动旋转。示例将返回矩阵应用于一个点。

预期输出:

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

- **定义域与单位:** 角度采用弧度；右手定则下的主动旋转。示例将返回矩阵应用于一个点。

预期输出:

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

- **定义域与单位:** 角度采用弧度；右手定则下的主动旋转。示例将返回矩阵应用于一个点。

预期输出:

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

- **定义域与单位:** 角度采用弧度；右手定则下的主动旋转。示例将返回矩阵应用于一个点。

预期输出:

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

- **定义域与单位:** 非零三维轴（内部归一化）及弧度角。示例将旋转矩阵应用于一个点。

预期输出:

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

- **定义域与单位:** 参数为偏航角 ψ、俯仰角 θ、滚转角 φ，采用弧度。主动旋转依次绕 X、Y、Z 轴进行；示例将返回矩阵应用于点。

预期输出:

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

- **定义域与单位:** 三个有限无量纲缩放因子；零使轴方向缩为零，负值使轴方向反转。示例应用返回矩阵。

预期输出:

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

- **定义域与单位:** 需要 3×3 矩阵和三分量平移向量；返回 4×4 齐次矩阵。先进行线性变换，再平移。

预期输出:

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

- **定义域与单位:** 2×2 或 3×3 矩阵配对应维数向量，或 4×4 矩阵配三维点。后一种情形除以第四齐次分量；若为零则报错。

预期输出:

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

- **定义域与单位:** 非零三维轴（内部归一化）及弧度角。返回按 [w,x,y,z] 排列的单位四元数。

预期输出:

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

- **定义域与单位:** 两个四分量四元数 [w,x,y,z]；计算哈密顿积而非逐分量乘法。单位旋转中 Q 先于 P 生效；函数不归一化操作数。

预期输出:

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

- **定义域与单位:** 非零四分量四元数（内部归一化）和三维点。共轭 q* 将向量部分取反；结果保持原坐标单位。

预期输出:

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
