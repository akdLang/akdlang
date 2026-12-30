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
