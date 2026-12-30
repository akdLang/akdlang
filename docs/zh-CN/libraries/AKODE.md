# AKODE

[🇺🇸 English](../../en/libraries/AKODE.md) · [🇧🇷 Português (Brasil)](../../libraries/AKODE.md) · [🇪🇸 Español](../../es-ES/libraries/AKODE.md) · [🇫🇷 Français](../../fr-FR/libraries/AKODE.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKODE.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKODE.md) · [🇨🇳 简体中文](AKODE.md)

初值问题，y' = f(t, y)。

| 方法 | 单个方程 | 方程组 | 阶数 |
|---|---|---|---:|
| Euler | `ODEEULER` | `ODEEULERSYS` | 1 |
| 改进 Euler 法（Heun） | `ODEHEUN` | `ODEHEUNSYS` | 2 |
| 经典 Runge-Kutta | `ODERK4` | `ODERK4SYS` | 4 |
| 自适应步长 Dormand-Prince | – | `ODEADAPT` | 5 |

- 终止时间可以早于初始时间。
- `ODEPATH` 返回完整轨迹，第一列为时间。一个 Matrix 最多包含 8192 个元素，因此 (步数 + 1) × (分量数 + 1) 不能超过此值。
- `ODEADAPT` 的容差是逐步误差相对于 max(1, |y|) 的容差。累积误差可能更大。
- `ODESTEPS` 返回已接受的步数，`ODEREFUSED` 返回重新计算的步数。

**限制。** 算法均为显式方法。刚性问题需要很小的步长，可能因达到限制而停止。

**错误。** 解超出 Double 范围、步长小于时间的数值精度、达到步数限制及导数维数不符。

[可执行示例](../../../examples/libraries/akode.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_ODEEULER(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | 用欧拉法求 T1 处的解 |
| `Fcc_ODEHEUN(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | 用改进欧拉法求 T1 处的解 |
| `Fcc_ODERK4(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | 用四阶龙格-库塔法求 T1 处的解 |
| `Fcc_ODEEULERSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | 用欧拉法求解方程组 |
| `Fcc_ODEHEUNSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | 用改进欧拉法求解方程组 |
| `Fcc_ODERK4SYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | 用四阶龙格-库塔法求解方程组 |
| `Fcc_ODEPATH(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Matrix | 用龙格-库塔法求轨迹:每行为 t 和状态 |
| `Fcc_ODEADAPT(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Double Tolerancia, Int Limite)` | Vector | 自动步长求解方程组(Dormand-Prince 5(4)) |
| `Fcc_ODESTEPS()` | Int | 上次求解接受的步数 |
| `Fcc_ODEREFUSED()` | Int | 上次自适应求解重做的步数 |
<!-- fim -->
