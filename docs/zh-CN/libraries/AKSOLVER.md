# AKSOLVER

[🇺🇸 English](../../en/libraries/AKSOLVER.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSOLVER.md) · [🇪🇸 Español](../../es-ES/libraries/AKSOLVER.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSOLVER.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSOLVER.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSOLVER.md) · [🇨🇳 简体中文](AKSOLVER.md)

求解函数的根以及线性和非线性方程组。每种方法的合同见 [AKSOLVER.md（原文）](../../../AKSOLVER.md)。

[可执行示例](../../../examples/gauss.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_LUDET(Matrix)` | Double | 由 Fcc_LU 计算行列式,包含置换的符号 |
| `Fcc_LUSOLVE(Matrix, Vector)` | Vector | 复用 Fcc_LU 返回的分解矩阵求解 Ax=b |
| `Fcc_JACOBI(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | 从 X0 起用雅可比法求解 Ax=B。要求正的有限容差、正的 MaxIter 和安全的对角线;以 Double 检验残差 |
| `Fcc_GAUSSSEIDEL(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | 从 X0 起用顺序高斯-赛德尔法求解 Ax=B。要求正的有限容差、正的 MaxIter 和安全的对角线;以 Double 检验残差 |
| `Fcc_LU(Matrix)` | Matrix | 用部分主元分解 PA=LU,最后一列保存置换 |
| `Fcc_RANK(Matrix)` | Int | 按列相对阈值的数值秩 |
| `Fcc_RREF(Matrix)` | Matrix | 方阵或矩形矩阵的简化行阶梯形 |
| `Fcc_GAUSSJORDAN(Matrix, Vector)` | Vector | 用部分主元高斯-若尔当法求解具有唯一解的 Ax=b |
| `Fcc_NEWTONSYSTEM(Str Func, Vector X0, Double Tol, Int MaxIter)` | Vector | 多变量牛顿法:传入 Vector(Vector) 函数的字面名称,中心差分雅可比矩阵,每个方程使用绝对容差 |
| `Fcc_NEWTON(Str, Number, Number, Int)` | Double | 牛顿-拉弗森法:Double(Double) 函数、容差和迭代上限 |
| `Fcc_BISECTION(Str, Number, Number, Number, Int)` | Double | 二分法:Double(Double) 函数、容差和迭代上限 |
| `Fcc_SECANT(Str, Number, Number, Number, Int)` | Double | 割线法:Double(Double) 函数、两个初值、容差和迭代上限 |
<!-- fim -->

## 计算示例

### Fcc_LUDET

$$
\begin{gathered}PA=LU,\quad \det(A)=(-1)^s\prod_{i=1}^n U_{ii}\\A=\begin{pmatrix}0&2\\3&4\end{pmatrix},\ s=1,\ U_{11}=3,\ U_{22}=2\\\det(A)=-6\end{gathered}
$$

根据 Fcc_LU 返回且未修改的分解对象计算行列式；s 是行交换次数。奇置换使符号为负。奇异或数值奇异的矩阵在分解时报错；行列式超出表示范围或因子被修改也会报错。

预期输出：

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

复用 Fcc_LU 返回的真实且未修改的分解对象，右端向量须为有限值且长度匹配。原始矩阵保留在内部，求解结果会接受残差检查。对于病态系统，小残差并不保证精度。

预期输出：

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

所有新分量均使用上一次迭代的值。A 必须为方阵（阶数 1–90），且对角元素在数值上安全；向量长度须匹配。容差须为有限正数，迭代上限须为正数。严格对角占优是收敛的充分条件而非必要条件。未收敛时报错，不返回部分解。

预期输出：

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

按顺序更新分量并立即使用新值。矩阵维度、对角元素要求和容差约束与 Jacobi 法相同。收敛取决于 A 和更新顺序；检查残差和变化量，但计算所得残差恰为零时即可接受。

预期输出：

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

部分主元选择返回 n×(n+1) 个元素（阶数 1–90）。下三角元素存储不含单位对角线的 L；对角线和上三角元素存储 U；最后一列是从零开始的置换索引。分解对象包含私有元数据，不应修改或重建。奇异或数值不安全的主元会导致错误。

预期输出：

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

数值秩为接受的主元数，在相对阈值附近不一定等于精确的代数秩。有限值矩阵（包括矩形矩阵）最多 8192 个元素。较小的非零主元可能被舍弃。

预期输出：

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

通过部分主元选择和相对数值阈值计算简化行阶梯形，保持矩阵形状。有限值矩形矩阵最多 8192 个元素。阈值附近的数值秩和幂等性可能不可靠。

预期输出：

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

对增广系统进行简化以求唯一解。A 可以是矩形矩阵，最多 8192 个元素；b 的长度须等于行数。不相容或欠定系统以及数值不安全的结果会报错。小残差本身不能给出误差界。

预期输出：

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

牛顿法通过数值估计的雅可比矩阵求解线性方程组（不显式求逆）。使用字面名称指定确定性的 Vector(Vector) 回调函数，维数须匹配（1–90）；容差须为有限正数，迭代上限须为正数。初始点影响结果，不保证根的唯一性。不同单位的方程应进行尺度调整。

预期输出：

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

牛顿法使用字面名称指定的确定性 Double(Double) 回调函数的中心差分数值导数（采用实际可表示的采样点间距）。容差为有限正数，迭代上限为 1–100,000 次。要求目标根附近足够光滑且求值安全，可能失败或收敛到其他根。结果显示到小数点后六位。

预期输出：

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

每次迭代选择存在符号变化的一半区间，或返回计算所得的精确零值。要求以字面名称指定 Double(Double) 回调函数、有序有限端点、连续函数和有限正容差；迭代上限为 1–100,000 次。不连续点两侧的符号变化不能证明根存在。实现直接比较符号而不相乘。

预期输出：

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

根据两个不同点估计斜率，不要求符号变化。使用字面名称指定 Double(Double) 回调函数、有限初始点、有限正容差和 1–100,000 次迭代上限。可能离开初始区间；斜率病态、不收敛或求值无效均会报错。

预期输出：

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
