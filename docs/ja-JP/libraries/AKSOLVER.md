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

## 計算例

### Fcc_LUDET

$$
\begin{gathered}PA=LU,\quad \det(A)=(-1)^s\prod_{i=1}^n U_{ii}\\A=\begin{pmatrix}0&2\\3&4\end{pmatrix},\ s=1,\ U_{11}=3,\ U_{22}=2\\\det(A)=-6\end{gathered}
$$

Fcc_LU が返した未変更の分解オブジェクトから行列式を求めます。s は行の交換回数です。奇置換により符号が負になります。特異または数値的に特異な行列は分解時にエラーとなり、表現範囲外の行列式や変更された因子もエラーになります。

期待される出力:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{0,2},{3,4}};
    Psh >> Fcc_FMTFIXED(Fcc_LUDET(Fcc_LU($VT_A)), 6) \L;
    ret 0;
::EFcc
```
```output
-6.000000
```

### Fcc_LUSOLVE

$$
\begin{gathered}PA=LU,\quad Ly=Pb,\quad Ux=y\\A=\begin{pmatrix}0&2\\3&4\end{pmatrix},\ b=\begin{pmatrix}4\\11\end{pmatrix}\\x=\begin{pmatrix}1\\2\end{pmatrix},\quad Ax=b\end{gathered}
$$

Fcc_LU が返した未変更の正規の分解オブジェクトと、長さが一致する有限な右辺ベクトルを使用します。元の行列は内部に保持され、解の残差が検査されます。悪条件の系では残差が小さくても精度は保証されません。

期待される出力:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{0,2},{3,4}};
    Vector $VT_B[2] = {4,11};
    Vector $VT_X = Fcc_LUSOLVE(Fcc_LU($VT_A), $VT_B);
    Psh >> Fcc_FMTFIXED($VT_X[0], 6) >> " " >> Fcc_FMTFIXED($VT_X[1], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 2.000000
```

### Fcc_JACOBI

$$
\begin{gathered}x_i^{(k+1)}=\frac{b_i-\sum_{j\ne i}a_{ij}x_j^{(k)}}{a_{ii}}\\A=\begin{pmatrix}4&1\\1&3\end{pmatrix},\ b=(6,7)^T,\ x^{(0)}=(0,0)^T\\x^{(1)}=(3/2,7/3)^T,\quad x^{(k)}\to(1,2)^T\end{gathered}
$$

新しい成分はすべて前回の反復値を使用します。A は数値的に安全な対角成分を持つ正方行列（次数 1–90）で、ベクトルの長さは一致する必要があります。有限で正の許容誤差と正の反復上限を指定します。狭義の対角優位は収束の十分条件ですが必要条件ではありません。収束しない場合、部分解でなくエラーになります。

期待される出力:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{4,1},{1,3}};
    Vector $VT_B[2] = {6,7};
    Vector $VT_X0[2] = {0,0};
    Vector $VT_X = Fcc_JACOBI($VT_A, $VT_B, $VT_X0, 1e-12, 1000);
    Psh >> Fcc_FMTFIXED($VT_X[0], 6) >> " " >> Fcc_FMTFIXED($VT_X[1], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 2.000000
```

### Fcc_GAUSSSEIDEL

$$
\begin{gathered}x_i^{(k+1)}=\frac{b_i-\sum_{j<i}a_{ij}x_j^{(k+1)}-\sum_{j>i}a_{ij}x_j^{(k)}}{a_{ii}}\\A=\begin{pmatrix}4&1\\1&3\end{pmatrix},\ b=(6,7)^T,\ x^{(0)}=(0,0)^T\\x^{(1)}=(3/2,11/6)^T,\quad x^{(k)}\to(1,2)^T\end{gathered}
$$

成分を順に更新し、新しい値を直ちに再利用します。次元、対角成分、許容誤差の制約はヤコビ法と同じです。収束は A と更新順序に依存します。残差と変化量を検査しますが、計算された残差が厳密にゼロならそれだけで受理される場合があります。

期待される出力:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{4,1},{1,3}};
    Vector $VT_B[2] = {6,7};
    Vector $VT_X0[2] = {0,0};
    Vector $VT_X = Fcc_GAUSSSEIDEL($VT_A, $VT_B, $VT_X0, 1e-12, 1000);
    Psh >> Fcc_FMTFIXED($VT_X[0], 6) >> " " >> Fcc_FMTFIXED($VT_X[1], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 2.000000
```

### Fcc_LU

$$
\begin{gathered}PA=LU,\quad A=\begin{pmatrix}0&2\\3&4\end{pmatrix},\ P=\begin{pmatrix}0&1\\1&0\end{pmatrix}\\L=I_2,\quad U=\begin{pmatrix}3&4\\0&2\end{pmatrix},\quad p=(1,0)\\F=\begin{pmatrix}3&4&1\\0&2&0\end{pmatrix}\end{gathered}
$$

部分ピボット選択で n×(n+1) の行列を返します（次数 1–90）。下三角部分は単位対角を除く L、対角および上三角部分は U、最終列は 0 始まりの置換添字です。分解には内部メタデータがあるため、編集や再構成はしないでください。特異または安全でないピボットはエラーになります。

期待される出力:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{0,2},{3,4}};
    Psh >> Fcc_LU($VT_A) \L;
    ret 0;
::EFcc
```
```output
[[3, 4, 1], [0, 2, 0]]
```

### Fcc_RANK

$$
\begin{gathered}\operatorname{rank}(A)=\#\{\text{pivots}\}\\A=\begin{pmatrix}1&2&3\\2&4&6\end{pmatrix},\quad R_2=2R_1\\\operatorname{rank}(A)=1\end{gathered}
$$

数値ランクは受理されたピボットの数です。相対しきい値付近では厳密な代数的ランクと一致しない場合があります。有限な成分を持つ長方形行列も含め、最大 8192 要素です。小さな非ゼロのピボットが除外される可能性があります。

期待される出力:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][3] = {{1,2,3},{2,4,6}};
    Psh >> Fcc_RANK($VT_A) \L;
    ret 0;
::EFcc
```
```output
1
```

### Fcc_RREF

$$
\begin{gathered}A=\begin{pmatrix}1&2&3\\2&4&6\end{pmatrix}\\R_2\gets R_2-2R_1\quad\Longrightarrow\quad\operatorname{rref}(A)=\begin{pmatrix}1&2&3\\0&0&0\end{pmatrix}\end{gathered}
$$

部分ピボット選択と相対的な数値しきい値を用いて、元の形状を保つ簡約行階段形を求めます。有限な成分を持つ長方形行列は最大 8192 要素です。しきい値付近では数値ランクや冪等性の信頼性が低下する場合があります。

期待される出力:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][3] = {{1,2,3},{2,4,6}};
    Psh >> Fcc_RREF($VT_A) \L;
    ret 0;
::EFcc
```
```output
[[1, 2, 3], [0, 0, 0]]
```

### Fcc_GAUSSJORDAN

$$
\begin{gathered}[A\mid b]=\left(\begin{array}{cc|c}0&2&4\\3&4&11\end{array}\right)\\\operatorname{rref}([A\mid b])=\left(\begin{array}{cc|c}1&0&1\\0&1&2\end{array}\right),\quad x=(1,2)^T\end{gathered}
$$

拡大係数行列を簡約して一意解を求めます。A は長方形でもよく、最大 8192 要素です。b の長さは行数と一致する必要があります。不整合系、不定系、数値的に安全でない結果はエラーになります。小さな残差だけでは誤差を評価できません。

期待される出力:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{0,2},{3,4}};
    Vector $VT_B[2] = {4,11};
    Vector $VT_X = Fcc_GAUSSJORDAN($VT_A, $VT_B);
    Psh >> Fcc_FMTFIXED($VT_X[0], 6) >> " " >> Fcc_FMTFIXED($VT_X[1], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 2.000000
```

### Fcc_NEWTONSYSTEM

$$
\begin{gathered}J(x_k)\Delta_k=-F(x_k),\quad x_{k+1}=x_k+\Delta_k\\F(x,y)=\begin{pmatrix}x^2+y^2-25\\x-y-1\end{pmatrix}\\F(4,3)=(0,0)^T,\quad x_0=(3,2)^T\end{gathered}
$$

ニュートン法は数値的に推定したヤコビ行列で線形方程式を解きます（逆行列を明示的に求めません）。リテラル名はサイズが一致する決定的な Vector(Vector) コールバックを指定します（1–90）。許容誤差は有限かつ正、反復上限は正です。初期値が重要で、一意な根は保証されません。単位の異なる方程式はスケーリングしてください。

期待される出力:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Vector Fcc_SYSTEM(Vector $VT_X) ::
    Vector $VT_F[2];
    $VT_F[0] = $VT_X[0]*$VT_X[0] + $VT_X[1]*$VT_X[1] - 25;
    $VT_F[1] = $VT_X[0] - $VT_X[1] - 1;
    ret $VT_F;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X0[2] = {3,2};
    Vector $VT_X = Fcc_NEWTONSYSTEM("Fcc_SYSTEM", $VT_X0, 1e-12, 100);
    Psh >> Fcc_FMTFIXED($VT_X[0], 6) >> " " >> Fcc_FMTFIXED($VT_X[1], 6) \L;
    ret 0;
::EFcc
```
```output
4.000000 3.000000
```

### Fcc_NEWTON

$$
\begin{gathered}D_hf(x)\approx\frac{f(x+h)-f(x-h)}{2h},\quad x_{k+1}=x_k-\frac{f(x_k)}{D_hf(x_k)}\\f(x)=x^2-2,\quad x_0=1,\quad x_k\to\sqrt2\approx1.414214\end{gathered}
$$

ニュートン法はリテラル名で指定された決定的な Double(Double) コールバックの中心差分による数値微分を用います（実際に表現可能な点の間隔を使用）。有限で正の許容誤差、1～100,000 回の反復上限を指定します。求める根の近くでの滑らかさと安全な評価が必要で、失敗や別の根への収束もあり得ます。結果は小数点以下 6 桁に丸めています。

期待される出力:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Double Fcc_F(Double $VR_X) ::
    ret $VR_X * $VR_X - 2;
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_NEWTON("Fcc_F", 1, 1e-12, 50), 6) \L;
    ret 0;
::EFcc
```
```output
1.414214
```

### Fcc_BISECTION

$$
\begin{gathered}f(a_k)f(b_k)<0,\quad m_k=a_k+(b_k-a_k)/2\\f(x)=x^2-2,\quad [a_0,b_0]=[0,2],\quad m_0=1\\{}[a_1,b_1]=[1,2],\quad m_k\to\sqrt2\approx1.414214\end{gathered}
$$

各反復で符号が変わる半区間を選ぶか、計算上厳密なゼロを返します。リテラル名で指定した Double(Double) コールバック、順序付けられた有限な両端点、連続関数、有限で正の許容誤差、1～100,000 回の反復上限が必要です。不連続点での符号変化は根の存在を証明しません。符号は積を計算せず比較します。

期待される出力:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Double Fcc_F(Double $VR_X) ::
    ret $VR_X * $VR_X - 2;
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BISECTION("Fcc_F", 0, 2, 1e-12, 100), 6) \L;
    ret 0;
::EFcc
```
```output
1.414214
```

### Fcc_SECANT

$$
\begin{gathered}x_{k+1}=x_k-f(x_k)\frac{x_k-x_{k-1}}{f(x_k)-f(x_{k-1})}\\f(x)=x^2-2,\quad x_0=0,\ x_1=2,\ x_2=1\\x_k\to\sqrt2\approx1.414214\end{gathered}
$$

二つの異なる点から傾きを推定し、符号変化は要求しません。リテラル名で指定した Double(Double) コールバック、有限な初期点、有限で正の許容誤差、1～100,000 回の反復上限を指定します。初期区間を外れる場合があり、傾きが悪条件の場合や非収束、無効な評価ではエラーになります。

期待される出力:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Double Fcc_F(Double $VR_X) ::
    ret $VR_X * $VR_X - 2;
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SECANT("Fcc_F", 0, 2, 1e-12, 100), 6) \L;
    ret 0;
::EFcc
```
```output
1.414214
```
