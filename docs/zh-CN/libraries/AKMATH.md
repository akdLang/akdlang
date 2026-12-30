# AKMATH

[🇺🇸 English](../../en/libraries/AKMATH.md) · [🇧🇷 Português (Brasil)](../../libraries/AKMATH.md) · [🇪🇸 Español](../../es-ES/libraries/AKMATH.md) · [🇫🇷 Français](../../fr-FR/libraries/AKMATH.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKMATH.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKMATH.md) · [🇨🇳 简体中文](AKMATH.md)

适用于 Int 和 Double 的基本数学函数。角度使用弧度，`PI` 是语言常量。

[可执行示例](../../../examples/calculo.akdl) · [所有库](../libraries.md)

## 舍入与截断

| 需求 | 使用 |
|---|---|
| 保留 N 位小数以便继续计算 | `Fcc_ROUND(Valor, N)` |
| 显示带 N 位小数的文本 | AKFORMAT 的 `Fcc_FMTFIXED(Valor, N)` |
| 最接近的整数 | AKCONVERT 的 `Fcc_ROUNDINT(Valor)` |
| 截去小数部分 | `Int(Valor)` |
| 截去小数部分而保留 Double 类型，包括超出 Int 范围的数值 | `Fcc_TRUNC(Valor)` |
| 仅保留小数部分 | `Fcc_FRAC(Valor)` |
| 精确计算金额 | 使用以分为单位的 Int 和 `Fcc_FMTMONEY`，或使用 BigRat |

`Fcc_ROUND` 按精确的二进制数值决定舍入，与 `Fcc_FMTFIXED` 相同。因此 2.675 变为 2.67：最接近 2.675 的 Double 数值略小于该十进制数。

最初 14 个函数之后添加的函数，从 `ROUND` 开始，都不保留其名称。程序如果已有自己的 `Fcc_ROUND` 函数，会继续使用该函数。

## 定义域和特殊值

对于返回 Double 的函数，不会因值本身而停止程序：超出定义域时结果为 NaN，过大的结果为无穷大。`Fcc_SIGN` 返回 Int，无法表示 NaN，因此收到 NaN 时会报错终止。AKSOLVER 或 AKFLUX 的算法内部还遵循该算法自身对下溢及有限值的规则。

| 函数 | 返回 NaN 的条件 | 边界情况 |
|---|---|---|
| `Fcc_CBRT` | 仅当输入为 NaN | 接受负数：-8 的结果为 -2 |
| `Fcc_NROOT` | 根指数小于 1，或者负数且根指数为偶数 | 奇数根指数接受负数：-32 的五次方根为 -2 |
| `Fcc_LOG2` | 值为负数 | 零得到负无穷大，与 `Fcc_LN` 相同 |
| `Fcc_LOGBASE` | 值为负数，或者底数小于等于 0、等于 1 或无穷大 | 零在底数大于 1 时得到负无穷大，底数小于 1 时得到正无穷大 |
| `Fcc_LOG1P` | 值小于 -1 | -1 得到负无穷大 |
| `Fcc_FRAC` | 值为无穷大 | 保留符号：-2.75 得到 -0.75 |
| `Fcc_HYPOT` | 一条边为 NaN 且另一条边并非无穷大 | 一条边为无穷大时结果为无穷大 |
| `Fcc_SINH`、`Fcc_COSH`、`Fcc_EXPM1` | 仅当输入为 NaN | 结果超出 Double 的表示范围时为无穷大 |
| `Fcc_ACOSH` | 值小于 1 | 1 得到 0 |
| `Fcc_ATANH` | 值超出 -1 到 1 的范围 | -1 和 1 分别得到负无穷大与正无穷大 |
| `Fcc_HARMONIC` | N 为负数 | 0 得到 0 |

**精度：** 在接近零时，优先使用 `Fcc_LOG1P(X)` 而非 `Fcc_LN(1+X)`，使用 `Fcc_EXPM1(X)` 而非 `Fcc_EXP(X)-1`，以及直接使用双曲函数而非包含 `Fcc_EXP` 的公式。后者会因相消而损失有效数字。测试以 60 位数字计算的值作为参考，在 1e-15 的相对误差范围内检查函数。

## 整数

数论函数使用 Int 并提供精确结果。Int 没有代表“超出定义域”的值，因此参数无效或结果无法表示时，程序会报错终止。返回 Bool 的函数则返回 FALSE。

`Fcc_PRIMES`、`Fcc_DIVISORS` 和 `Fcc_PRIMEFACTORS` 填充程序中的 Int 数组并返回结果数量。数组其他位置保持不变。若数组不足以容纳结果，程序报错终止并告知所需数量。绝不会返回不完整的列表。

```akdl
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_F[62];
    Int $VR_N = Fcc_PRIMEFACTORS(360, $VR_F);
    FOR Int $VR_I = 0; $VR_I < $VR_N; $VR_I++ ::
        Psh >> $VR_F[$VR_I] >> " ";
    ::EFOR
    ret 0;
::EFcc
```

| 函数 | 总能满足要求的数组大小 |
|---|---|
| `Fcc_PRIMEFACTORS` | 62 |
| `Fcc_DIVISORS` | 对任意 Int 为 103680；对十亿以内的整数为 1344 |
| `Fcc_PRIMES` | 区间内整数的个数。1 至 1,000,000 内共有 78,498 个素数 |

| 函数 | 限制 |
|---|---|
| `Fcc_ISPRIME` | Miller-Rabin 素性测试采用可在整个 Int 范围内确定结果的底数，不是概率测试 |
| `Fcc_PRIMES` | 每次调用最多处理区间内 10,000,000 个整数，Inicio 不大于 Fim。更大的区间应分段 |
| `Fcc_PRIMEFACTORS`、`Fcc_DIVISORS`、`Fcc_TOTIENT` | 数值大于零 |
| `Fcc_GCD`、`Fcc_LCM` | 结果始终为非负数。`Fcc_GCD(0, 0)` 为 0 |
| `Fcc_MODPOW` | 指数不小于 0，模数大于 0。接受负底数 |
| `Fcc_MODINV` | 模数大于 1，且整数与模数互素 |

**安全：** `Fcc_MODPOW` 和 `Fcc_MODINV` 不适用于密码学。运行时间依赖参数值，可能泄露密钥，而且 63 位的位数太小。请使用 [AKCRYPTO](AKCRYPTO.md)。

## 数列

数列从索引 0 开始。返回 Int 的数列函数计算精确结果。索引为负数或结果无法以 Int 表示时，程序报错终止。

| 函数 | 初始各项 | 最大索引 |
|---|---|---:|
| `Fcc_FIBONACCI` | 0, 1, 1, 2, 3, 5 | 92 |
| `Fcc_LUCAS` | 2, 1, 3, 4, 7, 11 | 90 |
| `Fcc_TRIBONACCI` | 0, 0, 1, 1, 2, 4 | 74 |
| `Fcc_PELL` | 0, 1, 2, 5, 12, 29 | 50 |
| `Fcc_CATALAN` | 1, 1, 2, 5, 14, 42 | 35 |
| `Fcc_BELL` | 1, 1, 2, 5, 15, 52 | 25 |
| `Fcc_TRIANGULAR` | 0, 1, 3, 6, 10, 15 | 4294967295 |

`Fcc_FIBONACCI_RANGE` 按**数值**筛选各项，`Fcc_FIBONACCI_TERMS` 按**索引**筛选各项。两者均包含区间端点，填充程序中的 Int 数组，并返回结果数量，与 `Fcc_PRIMES` 类似。93 个元素的数组总是足够。若数组容量不足，程序报错终止并告知所需项数。第一个边界必须小于等于第二个边界：区间反向也会报错终止。

```akdl
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_F[93];
    Int $VR_N = Fcc_FIBONACCI_RANGE(0, 1000, $VR_F);
    FOR Int $VR_I = 0; $VR_I < $VR_N; $VR_I++ ::
        Psh >> $VR_F[$VR_I] >> " ";
    ::EFOR
    ret 0;
::EFcc
```

值 1 出现在索引 1 和 2，`Fcc_FIBONACCI_RANGE` 会保留两项。数值区间可从负数开始，也可能不包含任何项：此时数量为 0。`Fcc_ISFIBONACCI` 对负数返回 FALSE。

`Fcc_HARMONIC` 返回 Double，接受任意大于等于 0 的 N，执行时间为常量。N 不大于 64 时逐项求和，更大时采用 Euler-Maclaurin 级数。

## 特殊函数

遵循返回 Double 的函数规则：超出定义域返回 NaN，函数趋于无穷大或结果超出表示范围时返回无穷大。输入为 NaN 时结果为 NaN。

| 函数 | 返回 NaN 的条件 | 边界情况 |
|---|---|---|
| `Fcc_GAMMA` | 零、负整数或负无穷大 | 从 171.63 起返回无穷大。使用 `Fcc_LGAMMA` |
| `Fcc_LGAMMA` | 仅当输入为 NaN | 零、负整数及无穷大得到无穷大；Gamma 的符号不保留 |
| `Fcc_BETA` | 参数之一为负数，或者一个为零、另一个为无穷大 | 零得到无穷大，无穷大得到 0 |
| `Fcc_ERF`、`Fcc_ERFC` | 仅当输入为 NaN | `Fcc_ERFC` 从 27.3 起得到 0 |
| `Fcc_BESSELJ` | 阶数为负数或大于 1000000 | 接受负的 X；无穷大得到 0 |
| `Fcc_BESSELY` | 阶数条件同上，或 X 为负数 | 零得到负无穷大；无穷大得到 0 |
| `Fcc_ZETA` | X 小于 1 | 1 得到无穷大，无穷大得到 1 |
| `Fcc_LAMBERTW` | X 小于 -1/e | -1/e 得到 -1 |

最接近 -1/e 的 Double 数值略低于精确值。`Fcc_LAMBERTW` 将这个 Double 当作 -1/e，以便 `Fcc_LAMBERTW(-1.0/Fcc_EXP(1.0))` 得到 -1。

**精度：** X 较大时，优先使用 `Fcc_ERFC(X)` 而非 `1-Fcc_ERF(X)`，并使用 `Fcc_BETA(X, Y)` 而非使用 `Fcc_GAMMA` 或 `Fcc_LGAMMA` 的公式：前者会超出 Double 范围，后者会损失有效数字。计算使用扩展精度，误差约为最后一位的一个单位。例外是 `Fcc_BESSELJ` 和 `Fcc_BESSELY` 非常接近零点时；相对误差会增大，但对于绝对值不超过 1 的结果，绝对误差仍小于 1e-16。

**时间：** 对 `Fcc_BESSELJ` 和 `Fcc_BESSELY`，运行时间随阶数增长。阶数为 1000000 时，一次调用需数毫秒。

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_SQRT(Number)` | Double | 平方根 |
| `Fcc_SIN(Number)` | Double | 弧度角的正弦 |
| `Fcc_COS(Number)` | Double | 弧度角的余弦 |
| `Fcc_TAN(Number)` | Double | 弧度角的正切 |
| `Fcc_LN(Number)` | Double | 自然对数 |
| `Fcc_LOG(Number)` | Double | 以 10 为底的对数 |
| `Fcc_LOG10(Number)` | Double | 以 10 为底的对数 |
| `Fcc_EXP(Number)` | Double | 自然指数函数 |
| `Fcc_ABS(Number)` | Int/Double | 绝对值(Int 保持类型,其他返回 Double) |
| `Fcc_POW(Number, Number)` | Double | Double 幂 |
| `Fcc_FLOOR(Number)` | Double | 向下取整(Double) |
| `Fcc_CEIL(Number)` | Double | 向上取整(Double) |
| `Fcc_ISFINITE(Number)` | Int | 判断值是否有限 |
| `Fcc_ISNAN(Number)` | Int | 判断值是否为 NaN |
| `Fcc_ROUND(Double Valor, Int Casas)` | Double | 按给定小数位数取最接近的 Double,与 Fcc_FMTFIXED 相同 |
| `Fcc_ASIN(Double Valor)` | Double | 反正弦(弧度,-PI/2 到 PI/2) |
| `Fcc_ACOS(Double Valor)` | Double | 反余弦(弧度,0 到 PI) |
| `Fcc_ATAN(Double Valor)` | Double | 反正切(弧度,-PI/2 到 PI/2) |
| `Fcc_ATAN2(Double Y, Double X)` | Double | 点 (X, Y) 的角度(弧度,-PI 到 PI) |
| `Fcc_CBRT(Double Valor)` | Double | 实数立方根,也适用于负数 |
| `Fcc_NROOT(Double Valor, Int Ordem)` | Double | 1 次或更高次的实数方根。负数仅限奇数次 |
| `Fcc_LOG2(Double Valor)` | Double | 以 2 为底的对数 |
| `Fcc_LOGBASE(Double Valor, Double Base)` | Double | 以不等于 1 的正数为底的对数 |
| `Fcc_LOG1P(Double Valor)` | Double | 1 + Valor 的自然对数,在零附近保持精确 |
| `Fcc_EXPM1(Double Valor)` | Double | 自然指数减 1,在零附近保持精确 |
| `Fcc_SIGN(Double Valor)` | Int | 值的符号:-1、0 或 1。NaN 会终止程序 |
| `Fcc_TRUNC(Double Valor)` | Double | 去掉小数部分,向零取整 (Double) |
| `Fcc_FRAC(Double Valor)` | Double | 小数部分,符号与原值相同 |
| `Fcc_HYPOT(Double A, Double B)` | Double | 斜边长度,中间过程不会上溢或下溢 |
| `Fcc_ISINF(Double Valor)` | Bool | 判断值是否为正或负无穷大 |
| `Fcc_SINH(Double Valor)` | Double | 双曲正弦 |
| `Fcc_COSH(Double Valor)` | Double | 双曲余弦 |
| `Fcc_TANH(Double Valor)` | Double | 双曲正切 |
| `Fcc_ASINH(Double Valor)` | Double | 反双曲正弦 |
| `Fcc_ACOSH(Double Valor)` | Double | 反双曲余弦,适用于不小于 1 的值 |
| `Fcc_ATANH(Double Valor)` | Double | 反双曲正切,范围 -1 到 1 |
| `Fcc_ISPRIME(Int N)` | Bool | 判断 N 是否为素数,对所有 Int 均为确定结果 |
| `Fcc_PRIMES(Int Inicio, Int Fim, Int[] Primos)` | Int | 按顺序用 Inicio 到 Fim 的素数填充数组,返回数量 |
| `Fcc_NEXTPRIME(Int N)` | Int | 大于 N 的最小素数 |
| `Fcc_GCD(Int A, Int B)` | Int | 最大公约数 |
| `Fcc_LCM(Int A, Int B)` | Int | 最小公倍数。含零时结果为零 |
| `Fcc_DIVISORS(Int N, Int[] Divisores)` | Int | 按顺序用正约数填充数组,返回数量 |
| `Fcc_PRIMEFACTORS(Int N, Int[] Fatores)` | Int | 按顺序用素因数(含重复)填充数组,返回数量 |
| `Fcc_TOTIENT(Int N)` | Int | 1 到 N 中与 N 互素的整数个数(欧拉函数) |
| `Fcc_ISEVEN(Int N)` | Bool | 判断 N 是否为偶数 |
| `Fcc_ISODD(Int N)` | Bool | 判断 N 是否为奇数 |
| `Fcc_ISPERFECT(Int N)` | Bool | 判断 N 是否等于其真约数之和 |
| `Fcc_ISPERFECTSQUARE(Int N)` | Bool | 判断 N 是否为整数的平方 |
| `Fcc_MODPOW(Int Base, Int Expoente, Int Modulo)` | Int | Base 的 Expoente 次幂的余数,不会溢出。结果为 0 到 Modulo-1 |
| `Fcc_MODINV(Int N, Int Modulo)` | Int | N 在模下的逆元,1 到 Modulo-1。要求两数互素 |
| `Fcc_ISQRT(Int N)` | Int | 整数平方根,向下取整 |
| `Fcc_FIBONACCI(Int N)` | Int | 斐波那契数列的第 N 项,N 为 0 到 92 |
| `Fcc_FIBONACCI_RANGE(Int Inicio, Int Fim, Int[] Termos)` | Int | 用值在 Inicio 到 Fim 之间的斐波那契项填充数组,返回数量 |
| `Fcc_FIBONACCI_TERMS(Int Primeiro, Int Ultimo, Int[] Termos)` | Int | 用下标 Primeiro 到 Ultimo 的斐波那契项填充数组,返回数量 |
| `Fcc_ISFIBONACCI(Int N)` | Bool | 判断 N 是否属于斐波那契数列 |
| `Fcc_LUCAS(Int N)` | Int | 卢卡斯数列(2, 1, 3, 4...)的第 N 项,N 为 0 到 90 |
| `Fcc_TRIBONACCI(Int N)` | Int | 泰波那契数列(0, 0, 1, 1, 2...)的第 N 项,N 为 0 到 74 |
| `Fcc_CATALAN(Int N)` | Int | 第 N 个卡特兰数,N 为 0 到 35 |
| `Fcc_BELL(Int N)` | Int | N 个元素的集合的划分数,N 为 0 到 25 |
| `Fcc_PELL(Int N)` | Int | 佩尔数列(0, 1, 2, 5...)的第 N 项,N 为 0 到 50 |
| `Fcc_TRIANGULAR(Int N)` | Int | 1 到 N 的整数之和,N 为 0 到 4294967295 |
| `Fcc_HARMONIC(Int N)` | Double | K 从 1 到 N 的 1/K 之和。零得 0,负数得 NaN |
| `Fcc_GAMMA(Double X)` | Double | 伽马函数。对于正整数 X，结果为 (X-1)! |
| `Fcc_LGAMMA(Double X)` | Double | 伽马函数绝对值的自然对数 |
| `Fcc_BETA(Double X, Double Y)` | Double | 正数的贝塔函数 |
| `Fcc_ERF(Double X)` | Double | 误差函数 |
| `Fcc_ERFC(Double X)` | Double | 互补误差函数 1 - erf(X),X 很大时仍然精确 |
| `Fcc_BESSELJ(Int Ordem, Double X)` | Double | 第一类贝塞尔函数,阶数为 0 到 1000000 |
| `Fcc_BESSELY(Int Ordem, Double X)` | Double | 第二类贝塞尔函数,阶数为 0 到 1000000,X 为正数 |
| `Fcc_ZETA(Double X)` | Double | 黎曼 ζ 函数,X 不小于 1 |
| `Fcc_LAMBERTW(Double X)` | Double | 朗伯 W 函数的主支:满足 W*exp(W) = X 的 W,X 不小于 -1/e |
<!-- fim -->

## 计算示例

以下示例涵盖 AKMATH 的全部函数，包括别名。每个程序都可以独立运行。所列定义域为通常的数学定义域或示例中使用的子集；有关实现限制和特殊值的处理，请参阅上文的函数约定。三角函数的参数和反三角函数的返回值均以弧度为单位。其他示例中的量均无量纲；对于 HYPOT，结果的单位与两个输入量的单位相同。Double 类型的结果显示到小数点后六位，这只是显示格式，并不保证数值精度。预期输出根据给出的数学表达式独立推导，并由文档测试进行验证。

### Fcc_SQRT

- **计算:** √16 = 4.
- **定义域:** x ≥ 0.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SQRT(16), 6) \L;
    ret 0;
::EFcc
```
```output
4.000000
```

### Fcc_SIN

- **计算:** sin(π/6) = 1/2.
- **定义域:** x ∈ ℝ.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SIN(PI/6.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.500000
```

### Fcc_COS

- **计算:** cos(π/3) = 1/2.
- **定义域:** x ∈ ℝ.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_COS(PI/3.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.500000
```

### Fcc_TAN

- **计算:** tan(π/4) = 1.
- **定义域:** x ∉ {π/2 + kπ}.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TAN(PI/4.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.000000
```

### Fcc_LN

- **计算:** ln(10).
- **定义域:** x > 0.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LN(10), 6) \L;
    ret 0;
::EFcc
```
```output
2.302585
```

### Fcc_LOG

- **计算:** log₁₀(1000) = 3.
- **定义域:** x > 0.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOG(1000), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
```

### Fcc_LOG10

- **计算:** log₁₀(1000) = 3.
- **定义域:** x > 0.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOG10(1000), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
```

### Fcc_EXP

- **计算:** e¹ = e.
- **定义域:** x ∈ ℝ.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_EXP(1), 6) \L;
    ret 0;
::EFcc
```
```output
2.718282
```

### Fcc_ABS

- **计算:** abs(−7) = 7.
- **定义域:** x ∈ ℝ.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_ABS(-7) \L;
    ret 0;
::EFcc
```
```output
7
```

### Fcc_POW

- **计算:** 2¹⁰ = 1024.
- **定义域:** x > 0; y ∈ ℝ.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_POW(2, 10), 6) \L;
    ret 0;
::EFcc
```
```output
1024.000000
```

### Fcc_FLOOR

- **计算:** ⌊−2.25⌋ = −3.
- **定义域:** x ∈ ℝ.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_FLOOR(-2.25), 6) \L;
    ret 0;
::EFcc
```
```output
-3.000000
```

### Fcc_CEIL

- **计算:** ⌈−2.25⌉ = −2.
- **定义域:** x ∈ ℝ.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CEIL(-2.25), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_ISFINITE

- **计算:** 1 ∈ ℝ.
- **定义域:** x ∈ Double.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_ISFINITE(1.0) \L;
    ret 0;
::EFcc
```
```output
1
```

### Fcc_ISNAN

- **计算:** 1 ≠ NaN.
- **定义域:** x ∈ Double.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_ISNAN(1.0) \L;
    ret 0;
::EFcc
```
```output
0
```

### Fcc_ROUND

- **计算:** 2.375 → 2.38.
- **定义域:** x ∈ ℝ.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ROUND(2.375, 2), 6) \L;
    ret 0;
::EFcc
```
```output
2.380000
```

### Fcc_ASIN

- **计算:** arcsin(1/2) = π/6.
- **定义域:** −1 ≤ x ≤ 1.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ASIN(0.5), 6) \L;
    ret 0;
::EFcc
```
```output
0.523599
```

### Fcc_ACOS

- **计算:** arccos(1/2) = π/3.
- **定义域:** −1 ≤ x ≤ 1.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ACOS(0.5), 6) \L;
    ret 0;
::EFcc
```
```output
1.047198
```

### Fcc_ATAN

- **计算:** arctan(1) = π/4.
- **定义域:** x ∈ ℝ.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ATAN(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.785398
```

### Fcc_ATAN2

- **计算:** arg(−1+i) = 3π/4.
- **定义域:** (x,y) ≠ (0,0).

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ATAN2(1.0, -1.0), 6) \L;
    ret 0;
::EFcc
```
```output
2.356194
```

### Fcc_CBRT

- **计算:** ∛(−8) = −2.
- **定义域:** x ∈ ℝ.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CBRT(-8.0), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_NROOT

- **计算:** ⁵√(−32) = −2.
- **定义域:** n ≥ 1; x ≥ 0 ∨ n ≡ 1 (mod 2).

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_NROOT(-32.0, 5), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_LOG2

- **计算:** log₂(32) = 5.
- **定义域:** x > 0.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOG2(32.0), 6) \L;
    ret 0;
::EFcc
```
```output
5.000000
```

### Fcc_LOGBASE

- **计算:** log₃(81) = 4.
- **定义域:** x > 0; b > 0; b ≠ 1.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOGBASE(81.0, 3.0), 6) \L;
    ret 0;
::EFcc
```
```output
4.000000
```

### Fcc_LOG1P

- **计算:** ln(1+1/2) = ln(1.5).
- **定义域:** x > −1.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOG1P(0.5), 6) \L;
    ret 0;
::EFcc
```
```output
0.405465
```

### Fcc_EXPM1

- **计算:** e¹−1.
- **定义域:** x ∈ ℝ.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_EXPM1(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.718282
```

### Fcc_SIGN

- **计算:** sgn(−3) = −1.
- **定义域:** x ∈ ℝ.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_SIGN(-3.0) \L;
    ret 0;
::EFcc
```
```output
-1
```

### Fcc_TRUNC

- **计算:** trunc(−2.75) = −2.
- **定义域:** x ∈ ℝ.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TRUNC(-2.75), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_FRAC

- **计算:** −2.75 − (−2) = −0.75.
- **定义域:** x ∈ ℝ.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_FRAC(-2.75), 6) \L;
    ret 0;
::EFcc
```
```output
-0.750000
```

### Fcc_HYPOT

- **计算:** √(3²+4²) = 5.
- **定义域:** a,b ∈ ℝ.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_HYPOT(3.0, 4.0), 6) \L;
    ret 0;
::EFcc
```
```output
5.000000
```

### Fcc_ISINF

- **计算:** 1 ≠ ±∞.
- **定义域:** x ∈ Double.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISINF(1.0) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
FALSE
```

### Fcc_SINH

- **计算:** (e−1/e)/2.
- **定义域:** x ∈ ℝ.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SINH(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.175201
```

### Fcc_COSH

- **计算:** (e+1/e)/2.
- **定义域:** x ∈ ℝ.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_COSH(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.543081
```

### Fcc_TANH

- **计算:** (e−1/e)/(e+1/e).
- **定义域:** x ∈ ℝ.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TANH(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.761594
```

### Fcc_ASINH

- **计算:** ln(1+√2).
- **定义域:** x ∈ ℝ.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ASINH(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.881374
```

### Fcc_ACOSH

- **计算:** ln(2+√3).
- **定义域:** x ≥ 1.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ACOSH(2.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.316958
```

### Fcc_ATANH

- **计算:** ln(3)/2.
- **定义域:** −1 &lt; x &lt; 1.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ATANH(0.5), 6) \L;
    ret 0;
::EFcc
```
```output
0.549306
```

### Fcc_ISPRIME

- **计算:** 17: {1,17}.
- **定义域:** n ∈ Int.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISPRIME(17) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_PRIMES

- **计算:** {2,3,5,7}.
- **定义域:** a ≤ b; b−a+1 ≤ 10⁷.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_PRIMES[93];
    Int $VR_COUNT = Fcc_PRIMES(2, 10, $VR_PRIMES);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_PRIMES[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
4
2
3
5
7
```

### Fcc_NEXTPRIME

- **计算:** 19 > 17; 19 ∈ ℙ; 18 ∉ ℙ.
- **定义域:** n ∈ Int.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_NEXTPRIME(17) \L;
    ret 0;
::EFcc
```
```output
19
```

### Fcc_GCD

- **计算:** gcd(18,24) = 6.
- **定义域:** a,b ∈ Int.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_GCD(18, 24) \L;
    ret 0;
::EFcc
```
```output
6
```

### Fcc_LCM

- **计算:** lcm(18,24) = 72.
- **定义域:** a,b ∈ Int.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_LCM(18, 24) \L;
    ret 0;
::EFcc
```
```output
72
```

### Fcc_DIVISORS

- **计算:** {1,2,3,4,6,12}.
- **定义域:** n > 0.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_DIVISORS[93];
    Int $VR_COUNT = Fcc_DIVISORS(12, $VR_DIVISORS);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_DIVISORS[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
6
1
2
3
4
6
12
```

### Fcc_PRIMEFACTORS

- **计算:** 60 = 2·2·3·5.
- **定义域:** n > 0.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_PRIMEFACTORS[93];
    Int $VR_COUNT = Fcc_PRIMEFACTORS(60, $VR_PRIMEFACTORS);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_PRIMEFACTORS[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
4
2
2
3
5
```

### Fcc_TOTIENT

- **计算:** φ(12) = #{1,5,7,11} = 4.
- **定义域:** n > 0.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_TOTIENT(12) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_ISEVEN

- **计算:** 8 = 2·4.
- **定义域:** n ∈ Int.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISEVEN(8) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_ISODD

- **计算:** 7 = 2·3+1.
- **定义域:** n ∈ Int.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISODD(7) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_ISPERFECT

- **计算:** 28 = 1+2+4+7+14.
- **定义域:** n ∈ Int.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISPERFECT(28) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_ISPERFECTSQUARE

- **计算:** 49 = 7².
- **定义域:** n ∈ Int.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISPERFECTSQUARE(49) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_MODPOW

- **计算:** 1024 mod 7 = 2.
- **定义域:** e ≥ 0; m > 0.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_MODPOW(2, 10, 7) \L;
    ret 0;
::EFcc
```
```output
2
```

### Fcc_MODINV

- **计算:** 3·4 ≡ 1 (mod 11).
- **定义域:** m > 1; gcd(n,m) = 1.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_MODINV(3, 11) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_ISQRT

- **计算:** ⌊√20⌋ = 4.
- **定义域:** n ≥ 0.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_ISQRT(20) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_FIBONACCI

- **计算:** F₇ = 8+5 = 13.
- **定义域:** 0 ≤ n ≤ 92.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_FIBONACCI(7) \L;
    ret 0;
::EFcc
```
```output
13
```

### Fcc_FIBONACCI_RANGE

- **计算:** (F₁,F₂,F₃,F₄,F₅) = (1,1,2,3,5).
- **定义域:** a ≤ b.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_FIBONACCI_RANGE[93];
    Int $VR_COUNT = Fcc_FIBONACCI_RANGE(1, 5, $VR_FIBONACCI_RANGE);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_FIBONACCI_RANGE[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
5
1
1
2
3
5
```

### Fcc_FIBONACCI_TERMS

- **计算:** (F₂,F₃,F₄,F₅) = (1,2,3,5).
- **定义域:** 0 ≤ a ≤ b ≤ 92.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_FIBONACCI_TERMS[93];
    Int $VR_COUNT = Fcc_FIBONACCI_TERMS(2, 5, $VR_FIBONACCI_TERMS);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_FIBONACCI_TERMS[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
4
1
2
3
5
```

### Fcc_ISFIBONACCI

- **计算:** 13 = F₇.
- **定义域:** n ∈ Int.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISFIBONACCI(13) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_LUCAS

- **计算:** L₅ = 7+4 = 11.
- **定义域:** 0 ≤ n ≤ 90.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_LUCAS(5) \L;
    ret 0;
::EFcc
```
```output
11
```

### Fcc_TRIBONACCI

- **计算:** T₅ = 2+1+1 = 4.
- **定义域:** 0 ≤ n ≤ 74.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_TRIBONACCI(5) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_CATALAN

- **计算:** C₄ = (8!/(4!·4!))/5 = 14.
- **定义域:** 0 ≤ n ≤ 35.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_CATALAN(4) \L;
    ret 0;
::EFcc
```
```output
14
```

### Fcc_BELL

- **计算:** B₃ = 1+3+1 = 5.
- **定义域:** 0 ≤ n ≤ 25.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_BELL(3) \L;
    ret 0;
::EFcc
```
```output
5
```

### Fcc_PELL

- **计算:** P₅ = 2·12+5 = 29.
- **定义域:** 0 ≤ n ≤ 50.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_PELL(5) \L;
    ret 0;
::EFcc
```
```output
29
```

### Fcc_TRIANGULAR

- **计算:** 6·7/2 = 21.
- **定义域:** 0 ≤ n ≤ 4294967295.

预期输出:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_TRIANGULAR(6) \L;
    ret 0;
::EFcc
```
```output
21
```

### Fcc_HARMONIC

- **计算:** 1+1/2+1/3+1/4 = 25/12.
- **定义域:** n ≥ 0.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_HARMONIC(4), 6) \L;
    ret 0;
::EFcc
```
```output
2.083333
```

### Fcc_GAMMA

- **计算:** Γ(5) = 4! = 24.
- **定义域:** x ∉ {0,−1,−2,…}.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_GAMMA(5.0), 6) \L;
    ret 0;
::EFcc
```
```output
24.000000
```

### Fcc_LGAMMA

- **计算:** ln(abs(Γ(5))) = ln(24).
- **定义域:** x ∉ {0,−1,−2,…}.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LGAMMA(5.0), 6) \L;
    ret 0;
::EFcc
```
```output
3.178054
```

### Fcc_BETA

- **计算:** B(2,3) = 1!·2!/4! = 1/12.
- **定义域:** x,y > 0.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BETA(2.0, 3.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.083333
```

### Fcc_ERF

- **计算:** (2/√π) ∫₀¹ exp(−t²) dt.
- **定义域:** x ∈ ℝ.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ERF(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.842701
```

### Fcc_ERFC

- **计算:** 1−erf(1).
- **定义域:** x ∈ ℝ.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ERFC(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.157299
```

### Fcc_BESSELJ

- **计算:** J₀(0) = 1.
- **定义域:** 0 ≤ n ≤ 10⁶; x ∈ ℝ.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BESSELJ(0, 0.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.000000
```

### Fcc_BESSELY

- **计算:** Y₀(1) ≈ 0.088256964.
- **定义域:** 0 ≤ n ≤ 10⁶; x > 0.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BESSELY(0, 1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.088257
```

### Fcc_ZETA

- **计算:** ζ(2) = π²/6.
- **定义域:** x > 1.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ZETA(2.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.644934
```

### Fcc_LAMBERTW

- **计算:** W₀(0) = 0; 0·exp(0) = 0.
- **定义域:** x ≥ −1/e.

预期输出:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LAMBERTW(0.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.000000
```
