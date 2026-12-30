# AKGEOMATH

[🇺🇸 English](../../en/libraries/AKGEOMATH.md) · [🇧🇷 Português (Brasil)](../../libraries/AKGEOMATH.md) · [🇪🇸 Español](../../es-ES/libraries/AKGEOMATH.md) · [🇫🇷 Français](../../fr-FR/libraries/AKGEOMATH.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKGEOMATH.md) · [🇯🇵 日本語](AKGEOMATH.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKGEOMATH.md)

平面幾何学と空間幾何学。AKTRIX の Vector と Matrix を使用します。

**規約**

- 角度はラジアンです。点は `POINT2` と `POINT3` で生成する座標数 2 または 3 の Vector です。
- 正の回転方向は、軸が観測者の方を向いている場合の反時計回りです。
- 球座標：半径、+Z 軸からの角度、+X 軸からの方位角。
- `ROTEULER` は X 軸回りのロール、Y 軸回りのピッチ、Z 軸回りのヨーをこの順で適用します。
- 四元数は `[w, x, y, z]` です。
- 平面は単位法線を持つ `[nx, ny, nz, k]` です。
- `AFFINE` は回転と平行移動を 4×4 の Matrix にまとめ、`MATMUL` で合成し、`TRANSFORM` で適用します。

**精度。** `HERON` はほぼ退化した三角形に対して安定な Kahan 形式を使用します。平行および一致の判定には、1e-14 の相対許容誤差を使用します。

**エラー。** 非有限値、負の測定値、同一直線上の点、平行な直線、面積のない多角形。`INPOLYGON` では境界を多角形に含めます。

[実行可能なサンプル](../../../examples/libraries/akgeomath.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_DEG2RAD(Double Graus)` | Double | 度からラジアンへ |
| `Fcc_RAD2DEG(Double Radianos)` | Double | ラジアンから度へ |
| `Fcc_WRAPANGLE(Double Angulo)` | Double | -PI~PI に直した同じ角度 |
| `Fcc_POINT2(Double X, Double Y)` | Vector | 平面上の点 |
| `Fcc_POINT3(Double X, Double Y, Double Z)` | Vector | 空間上の点 |
| `Fcc_DISTANCE(Vector A, Vector B)` | Double | 点間の距離 |
| `Fcc_MIDPOINT(Vector A, Vector B)` | Vector | 中点 |
| `Fcc_ANGLEBETWEEN(Vector U, Vector V)` | Double | 2つのベクトルのなす角(0~PI) |
| `Fcc_LINEDIST(Vector Ponto, Vector A, Vector B)` | Double | A と B を通る直線までの距離 |
| `Fcc_SEGMENTDIST(Vector Ponto, Vector A, Vector B)` | Double | 線分 AB までの距離 |
| `Fcc_PLANE(Vector A, Vector B, Vector C)` | Vector | 3点を通る平面:単位法線とオフセット |
| `Fcc_PLANEDIST(Vector Ponto, Vector Plano)` | Double | 平面までの距離 |
| `Fcc_LINEPLANE(Vector A, Vector B, Vector Plano)` | Vector | 直線と平面の交点 |
| `Fcc_PARALLEL(Vector U, Vector V)` | Bool | ベクトルが平行かどうか |
| `Fcc_LINECROSS(Vector A, Vector B, Vector C, Vector D)` | Vector | 平面上の直線 AB と CD の交点 |
| `Fcc_SEGMENTCROSS(Vector A, Vector B, Vector C, Vector D)` | Bool | 線分 AB と CD が接するかどうか |
| `Fcc_CIRCLEHITS(Vector A, Vector B, Vector Centro, Double Raio)` | Int | 直線と円または球の交点の数 |
| `Fcc_LINECIRCLE(Vector A, Vector B, Vector Centro, Double Raio)` | Matrix | 直線と円または球の交点(1行に1つ) |
| `Fcc_CIRCLEAREA(Double Raio)` | Double | 円の面積 |
| `Fcc_CIRCLELENGTH(Double Raio)` | Double | 円周の長さ |
| `Fcc_SECTORAREA(Double Raio, Double Angulo)` | Double | 扇形の面積 |
| `Fcc_ELLIPSEAREA(Double SemieixoA, Double SemieixoB)` | Double | 楕円の面積 |
| `Fcc_TRAPAREA(Double BaseMaior, Double BaseMenor, Double Altura)` | Double | 台形の面積 |
| `Fcc_HERON(Double A, Double B, Double C)` | Double | 3辺から求める三角形の面積 |
| `Fcc_TRIANGLEAREA(Vector A, Vector B, Vector C)` | Double | 頂点から求める三角形の面積 |
| `Fcc_POLYGONAREA(Matrix Vertices)` | Double | 単純多角形の面積(1行に1頂点) |
| `Fcc_POLYGONLENGTH(Matrix Vertices)` | Double | 多角形の周囲の長さ |
| `Fcc_POLYGONCENTER(Matrix Vertices)` | Vector | 多角形の重心 |
| `Fcc_INPOLYGON(Matrix Vertices, Vector Ponto)` | Bool | 点が多角形の内部または辺上にあるかどうか |
| `Fcc_SPHEREAREA(Double Raio)` | Double | 球の表面積 |
| `Fcc_SPHEREVOLUME(Double Raio)` | Double | 球の体積 |
| `Fcc_CYLINDERAREA(Double Raio, Double Altura)` | Double | 円柱の全表面積 |
| `Fcc_CYLINDERVOLUME(Double Raio, Double Altura)` | Double | 円柱の体積 |
| `Fcc_CONEAREA(Double Raio, Double Altura)` | Double | 円錐の全表面積 |
| `Fcc_CONEVOLUME(Double Raio, Double Altura)` | Double | 円錐の体積 |
| `Fcc_BOXAREA(Double A, Double B, Double C)` | Double | 直方体の表面積 |
| `Fcc_BOXVOLUME(Double A, Double B, Double C)` | Double | 直方体の体積 |
| `Fcc_PYRAMIDVOLUME(Double AreaBase, Double Altura)` | Double | 角錐の体積 |
| `Fcc_TETRAVOLUME(Vector A, Vector B, Vector C, Vector D)` | Double | 四面体の体積 |
| `Fcc_TORUSVOLUME(Double RaioMaior, Double RaioTubo)` | Double | トーラスの体積 |
| `Fcc_POLAR2CART(Double R, Double Teta)` | Vector | 極座標から直交座標へ |
| `Fcc_CART2POLAR(Double X, Double Y)` | Vector | 直交座標から極座標へ |
| `Fcc_SPHERE2CART(Double R, Double Polar, Double Azimute)` | Vector | 球座標から直交座標へ。極角は z 軸から測る |
| `Fcc_CART2SPHERE(Double X, Double Y, Double Z)` | Vector | 直交座標から球座標へ |
| `Fcc_CYL2CART(Double R, Double Teta, Double Z)` | Vector | 円柱座標から直交座標へ |
| `Fcc_CART2CYL(Double X, Double Y, Double Z)` | Vector | 直交座標から円柱座標へ |
| `Fcc_ROT2(Double Angulo)` | Matrix | 平面の回転 |
| `Fcc_ROTX(Double Angulo)` | Matrix | x 軸まわりの回転 |
| `Fcc_ROTY(Double Angulo)` | Matrix | y 軸まわりの回転 |
| `Fcc_ROTZ(Double Angulo)` | Matrix | z 軸まわりの回転 |
| `Fcc_ROTAXIS(Vector Eixo, Double Angulo)` | Matrix | 任意の軸まわりの回転 |
| `Fcc_ROTEULER(Double Guinada, Double Arfagem, Double Rolagem)` | Matrix | 回転 Rz Ry Rx |
| `Fcc_SCALEMATRIX(Double X, Double Y, Double Z)` | Matrix | 軸ごとの拡大縮小 |
| `Fcc_AFFINE(Matrix Matriz, Vector Translacao)` | Matrix | 4x4 変換:3x3 行列の後に平行移動 |
| `Fcc_TRANSFORM(Matrix Matriz, Vector Ponto)` | Vector | 2x2、3x3、4x4 の変換を適用する |
| `Fcc_QUATAXIS(Vector Eixo, Double Angulo)` | Vector | 回転の四元数 [w, x, y, z] |
| `Fcc_QUATMUL(Vector P, Vector Q)` | Vector | 四元数の積:先に Q、次に P |
| `Fcc_QUATROTATE(Vector Quaternion, Vector Ponto)` | Vector | 点を回転する |
<!-- fim -->

## 計算例

すべての入力値は有限でなければなりません。同じ計算では長さの単位を統一し、面積と体積はそれぞれその二乗および三乗の単位で表します。出力は小数点以下6桁で表示され、有限でない結果はエラーになります。

### Fcc_DEG2RAD

$$
\begin{gathered}
\theta_{rad}=\theta_{deg}\frac{\pi}{180}\\
180\frac{\pi}{180}=\pi
\end{gathered}
$$

- **定義域と単位:** 度をラジアンに変換します。任意の有限な角度を指定できます。

期待される出力:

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

- **定義域と単位:** ラジアンを度に変換します。任意の有限な角度を指定できます。プログラムでは円周率の Double 型の近似値を使用します。

期待される出力:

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

- **定義域と単位:** −π 以上 π 未満の区間にある等価な角度をラジアンで返します。

期待される出力:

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

- **定義域と単位:** 半径 r ≥ 0。円の面積です。

期待される出力:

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

- **定義域と単位:** 半径 r ≥ 0。円周の長さです。

期待される出力:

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

- **定義域と単位:** 半径 r ≥ 0、角度 θ はラジアンで 0 以上 2π 以下です。

期待される出力:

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

- **定義域と単位:** 半軸の長さ a、b ≥ 0。

期待される出力:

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

- **定義域と単位:** 平行な二つの底辺 a、b と垂直な高さ h はすべて非負です。

期待される出力:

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

- **定義域と単位:** 辺 a、b、c は非負で三角不等式を満たす必要があります（等号も可）。実装ではヘロンの公式をカハンの形に変形して評価します。退化した三角形の面積は 0 です。

期待される出力:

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

- **定義域と単位:** 半径 r ≥ 0。球の表面積です。

期待される出力:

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

- **定義域と単位:** 半径 r ≥ 0。球の体積です。

期待される出力:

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

- **定義域と単位:** 半径 r、高さ h ≥ 0。上下の円形の底面を含みます。

期待される出力:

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

- **定義域と単位:** 半径 r、高さ h ≥ 0。

期待される出力:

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

- **定義域と単位:** 半径 r、垂直な高さ h ≥ 0。底面を含む全表面積です。母線の長さは √(r²+h²) です。

期待される出力:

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

- **定義域と単位:** 半径 r、垂直な高さ h ≥ 0。

期待される出力:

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

- **定義域と単位:** 辺の長さ a、b、c ≥ 0 の直方体。6面すべてを含みます。

期待される出力:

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

- **定義域と単位:** 辺の長さ a、b、c ≥ 0 の直方体。

期待される出力:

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

- **定義域と単位:** 底面積 B、垂直な高さ h ≥ 0。B はすでに面積の単位で表されています。

期待される出力:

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

- **定義域と単位:** 大半径 R と管の半径 r は 0 ≤ r ≤ R を満たす必要があります。

期待される出力:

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

- **定義域と単位:** 同じ長さの単位で表した2つの直交座標を受け取り、2成分のベクトルを返す。

期待される出力:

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

- **定義域と単位:** 同じ長さの単位で表した3つの直交座標を受け取り、3成分のベクトルを返す。

期待される出力:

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

- **定義域と単位:** 2点の次元は同じ（2または3）でなければならない。同一点の距離は0。戻り値は長さ。

期待される出力:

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

- **定義域と単位:** 2点の次元は同じ（2または3）でなければならない。結果の座標は元の単位で表される。

期待される出力:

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

- **定義域と単位:** 同じ次元（2または3）の非零ベクトルを指定する。角度は0からπまでのラジアン値。式では正規化した方向を用いる。

期待される出力:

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

- **定義域と単位:** 同じ次元（2または3）の点を指定し、AとBは異なる点とする。線分ではなく無限直線までの距離。2次元では式のz座標を0とする。

期待される出力:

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

- **定義域と単位:** 同じ次元（2または3）の点を指定する。A=Bの場合はt=0とし、Aまでの距離を返す。射影は線分上に制限される。

期待される出力:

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

- **定義域と単位:** 同一直線上にない3つの3次元点を指定する。相対しきい値1e-14でほぼ平行な方向も拒否する。n·x=kの単位法線とオフセットを返す。オフセットの単位は長さ。

期待される出力:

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

- **定義域と単位:** 3次元点と、非零の法線を持つ4成分の平面ベクトルを指定する。符号なしの垂直距離を返す。nとkを同じ係数で正規化しても平面は変わらない。

期待される出力:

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

- **定義域と単位:** 異なる2つの3次元点と、非零の法線を持つ平面を指定する。直線は平面と平行であってはならず、正規化した方向の内積の絶対値が1e-14以上でなければならない。無限直線と平面の交点を返す。

期待される出力:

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

- **定義域と単位:** 同じ次元（2または3）の非零ベクトル。反対方向も平行と判定する。

期待される出力:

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

- **定義域と単位:** 4つの2次元点で2本の無限直線を定義する。各組の点は異なるものとする。平行またはほぼ平行な方向（正規化した行列式の絶対値が1e-14未満）は拒否する。

期待される出力:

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

- **定義域と単位:** 4つの2次元点を指定する。向きの符号が互いに逆なら厳密な交差となる。同一直線上の重なりや端点での接触も、共線点が相手の線分上にあるかを調べて判定する。

期待される出力:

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

- **定義域と単位:** 同じ次元（2または3）の点、直線上の異なる2点、半径≥0を指定する。無限直線と円周または球面の交点数を返す。接線の判定には浮動小数点の丸めが影響する。

期待される出力:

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

- **定義域と単位:** CIRCLEHITSと同じ定義域。接する場合は1行、2交点の場合はAからBの順に2行を返す。交点がなければエラーとなる。

期待される出力:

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

- **定義域と単位:** 同じ次元（2または3）の3点を指定する。共線点の場合は0。結果は長さの単位の2乗。

期待される出力:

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

- **定義域と単位:** 3頂点以上の単純平面多角形を、順序付き頂点1つにつき1行、2列の行列で指定する。符号なし面積を返す。符号付き和が0なら面積は0。

期待される出力:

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

- **定義域と単位:** POLYGONAREAと同じ行列形式。最後の頂点から最初の頂点への辺も含む。結果の単位は長さ。

期待される出力:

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

- **定義域と単位:** 符号付き面積が零でない単純多角形をPOLYGONAREAと同じ行列形式で指定する。頂点の算術平均ではなく面積重心を返す。

期待される出力:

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

- **定義域と単位:** 単純多角形と2次元点を指定する。境界上の点は内側とみなす。それ以外では水平半直線との交差を半開辺規則（一方の端点は半直線より厳密に上、他方は同じ高さか下）で数える。奇数なら内部にある。

期待される出力:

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

- **定義域と単位:** 4つの3次元点を指定する。同一平面上の点の場合は0。符号なし体積を長さの単位の3乗で返す。

期待される出力:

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

- **定義域と単位:** 慣例上は半径r≥0、+Xからの角度はラジアン。実装は負の半径を拒否しない。

期待される出力:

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

- **定義域と単位:** 半径とatan2による方位角（ラジアン）を返す。原点では方位角は数学的に未定義であり、実装は浮動小数点atan2の規約に従う。

期待される出力:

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

- **定義域と単位:** 慣例上r≥0、極角φは+Zから[0,π]、方位角θは+Xから測る。角度はラジアン。実装はこれらの範囲を制限せず式を計算する。

期待される出力:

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

- **定義域と単位:** 半径、+Zからの極角、+Xからの方位角を返す。角度はラジアン。Z軸上の方位角と原点での両角度は数学的に一意でなく、atan2が戻り値を決める。

期待される出力:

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

- **定義域と単位:** 慣例上は半径r≥0、+Xからの角度はラジアン。実装は負の半径を拒否しない。 高さzは変わらない。

期待される出力:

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

- **定義域と単位:** 半径、方位角（ラジアン）、変化しない高さを返す。x=y=0では方位角は数学的に未定義であり、atan2が値を決める。

期待される出力:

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

- **定義域と単位:** 角度はラジアン。右手系の能動回転。例では返された行列を点に適用する。

期待される出力:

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

- **定義域と単位:** 角度はラジアン。右手系の能動回転。例では返された行列を点に適用する。

期待される出力:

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

- **定義域と単位:** 角度はラジアン。右手系の能動回転。例では返された行列を点に適用する。

期待される出力:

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

- **定義域と単位:** 角度はラジアン。右手系の能動回転。例では返された行列を点に適用する。

期待される出力:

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

- **定義域と単位:** 非零の3次元軸（内部で正規化）とラジアン角。例では回転行列を点に適用する。

期待される出力:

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

- **定義域と単位:** 引数はヨーψ、ピッチθ、ロールφ（ラジアン）。能動回転はX、Y、Zの順に適用される。例では返された行列を点に適用する。

期待される出力:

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

- **定義域と単位:** 有限で無次元の3つの拡大縮小係数。0は軸方向をつぶし、負の値は反転する。例では返された行列を適用する。

期待される出力:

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

- **定義域と単位:** 3×3行列と3成分の並進ベクトルを指定する。同次4×4行列を返す。線形変換の後に並進を適用する。

期待される出力:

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

- **定義域と単位:** 対応する次元の2×2または3×3行列、あるいは3次元点と4×4行列。後者では第4同次成分で除算し、0ならエラーとなる。

期待される出力:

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

- **定義域と単位:** 非零の3次元軸（内部で正規化）とラジアン角。単位四元数を[w,x,y,z]の順で返す。

期待される出力:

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

- **定義域と単位:** 4成分の四元数2つ[w,x,y,z]を指定する。成分ごとの積でなくハミルトン積。単位四元数の回転ではQがPより先に作用する。実装はオペランドを正規化しない。

期待される出力:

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

- **定義域と単位:** 非零の4成分四元数（内部で正規化）と3次元点。共役q*はベクトル部の符号を反転する。結果は元の座標単位を保つ。

期待される出力:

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
