# AKSOLVER

[🇺🇸 English](../../en/libraries/AKSOLVER.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSOLVER.md) · [🇪🇸 Español](../../es-ES/libraries/AKSOLVER.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSOLVER.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSOLVER.md) · [🇯🇵 日本語](AKSOLVER.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSOLVER.md)

関数の根と線形・非線形方程式系。各手法の仕様は [AKSOLVER.md（原文）](../../../AKSOLVER.md) にあります。

[実行可能なサンプル](../../../examples/gauss.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_LUDET(Matrix)` | Double | Fcc_LU の結果から行列式を計算する。置換の符号を含む |
| `Fcc_LUSOLVE(Matrix, Vector)` | Vector | Fcc_LU が返した分解行列を再利用して Ax=b を解く |
| `Fcc_JACOBI(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | X0 から始めるヤコビ法で Ax=B を解く。正の有限許容誤差、正の MaxIter、安全な対角が必要。残差を Double で検証 |
| `Fcc_GAUSSSEIDEL(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | X0 から始める逐次ガウス・ザイデル法で Ax=B を解く。正の有限許容誤差、正の MaxIter、安全な対角が必要。残差を Double で検証 |
| `Fcc_LU(Matrix)` | Matrix | 部分ピボット選択付きで PA=LU に分解する。最後の列が置換 |
| `Fcc_RANK(Matrix)` | Int | 列ごとの相対しきい値による数値的階数 |
| `Fcc_RREF(Matrix)` | Matrix | 正方または長方行列の簡約階段形 |
| `Fcc_GAUSSJORDAN(Matrix, Vector)` | Vector | 部分ピボット選択付きガウス・ジョルダン法で、一意解をもつ Ax=b を解く |
| `Fcc_NEWTONSYSTEM(Str Func, Vector X0, Double Tol, Int MaxIter)` | Vector | 多変数ニュートン法。Vector(Vector) 関数の名前をリテラルで渡す。中心差分ヤコビ行列、式ごとの絶対許容誤差 |
| `Fcc_NEWTON(Str, Number, Number, Int)` | Double | Double(Double) 関数、許容誤差、反復上限によるニュートン・ラフソン法 |
| `Fcc_BISECTION(Str, Number, Number, Number, Int)` | Double | Double(Double) 関数、許容誤差、反復上限による二分法 |
| `Fcc_SECANT(Str, Number, Number, Number, Int)` | Double | Double(Double) 関数、2つの初期値、許容誤差、反復上限による割線法 |
<!-- fim -->
