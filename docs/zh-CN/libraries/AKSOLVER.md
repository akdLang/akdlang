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
