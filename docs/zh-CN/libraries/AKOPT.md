# AKOPT

[🇺🇸 English](../../en/libraries/AKOPT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKOPT.md) · [🇪🇸 Español](../../es-ES/libraries/AKOPT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKOPT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKOPT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKOPT.md) · [🇨🇳 简体中文](AKOPT.md)

寻找程序函数的极小值和极大值。

| 函数 | 方法 | 适用场景 |
|---|---|---|
| `MINIMIZE1`、`MAXIMIZE1` | Brent | 区间内的一元函数 |
| `GOLDEN` | 黄金分割 | 一元函数，收敛可预测 |
| `MINIMIZE`、`MAXIMIZE` | Nelder-Mead | 无梯度，约不超过 10 个变量 |
| `GRADMIN` | 使用数值梯度的 BFGS | 光滑函数 |
| `GRADMINWITH` | 使用程序提供梯度的 BFGS | 光滑函数，精度较高 |

- 可按函数名称（例如 `Fcc_CUSTO`）或通过 FBACK 参数传递函数。
- 所有算法均寻找**局部**极值。在存在多个局部极值的区间中，结果可能为其中任意一个。
- **每次搜索结束后检查 `OPTCONVERGED`。** 若为 false，结果是找到的最佳点，`OPTSTATUS` 说明搜索停止的原因。
- 在 `GRADMIN` 中，容差作用于梯度。数值梯度通常难以达到小于 1e-7 的容差。

**错误。** 区间反向、非正容差、函数返回 NaN 或无穷大，以及梯度维数不符。

[可执行示例](../../../examples/libraries/akopt.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_MINIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | 用布伦特法求区间内最小值 |
| `Fcc_MAXIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | 用布伦特法求区间内最大值 |
| `Fcc_GOLDEN(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | 用黄金分割法求区间内最小值 |
| `Fcc_MINIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | 用 Nelder-Mead 法(无导数)求最小值 |
| `Fcc_MAXIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | 用 Nelder-Mead 法(无导数)求最大值 |
| `Fcc_GRADMIN(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | 用 BFGS 和数值梯度求最小值 |
| `Fcc_GRADMINWITH(FBACK Double(Vector) Funcao, FBACK Vector(Vector) Gradiente, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | 用 BFGS 和程序提供的梯度求最小值 |
| `Fcc_GRADIENT(FBACK Double(Vector) Funcao, Vector Ponto)` | Vector | 数值梯度 |
| `Fcc_OPTCONVERGED()` | Bool | 判断上次搜索是否达到容差 |
| `Fcc_OPTITER()` | Int | 上次搜索的迭代次数 |
| `Fcc_OPTVALUE()` | Double | 所得点处的函数值 |
| `Fcc_OPTSTATUS()` | Str | 上次搜索结束的原因 |
<!-- fim -->
