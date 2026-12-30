# AKMAG

[🇺🇸 English](../../en/libraries/AKMAG.md) · [🇧🇷 Português (Brasil)](../../libraries/AKMAG.md) · [🇪🇸 Español](../../es-ES/libraries/AKMAG.md) · [🇫🇷 Français](../../fr-FR/libraries/AKMAG.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKMAG.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKMAG.md) · [🇨🇳 简体中文](AKMAG.md)

通过 GMP 提供最多 16384 位的精确整数和分数。另请参阅[标准库 API 中的 AKMAG](../libraries.md#akmag)。

[可执行示例](../../../examples/precisao.akdl) · [所有库](../libraries.md)

## 容量限制

BigInt 最多 16384 位，至多 4933 个十进制数字。超出限制的结果会停止程序并给出 `limite de precisao AKMAG excedido` 错误（葡萄牙语消息）。数论和组合数学函数在计算之前检查大小；如果结果是大量因子的乘积，则逐个因子检查大小。因此极大的参数也不会耗费大量内存：`Fcc_BIGPERMUTATION(9223372036854775807, 9223372036854775807)` 在原技术合同记录的测量中，约一毫秒后停止。

从 `BIGFIBONACCI` 开始新增的十个函数不保留名称。程序中已有自己的 `Fcc_BIGSQRT` 函数时仍使用该函数。

## 数论与组合数学

参数超出定义域会使程序报错终止。

| 函数 | 定义域 | 边界情况 |
|---|---|---|
| `Fcc_BIGFIBONACCI` | N 为 0 至 23601 | 第 23602 项超出表示范围 |
| `Fcc_BIGCATALAN` | N 为 0 至 8202 | 第 8203 个数超出表示范围 |
| `Fcc_BIGCOMBINATION`、`Fcc_BIGPERMUTATION` | 0 <= K <= N | K = 0 时结果为 1。最大结果取决于 N 和 K |
| `Fcc_BIGLCM` | 所有整数 | 忽略符号；任一参数为零时结果为 0 |
| `Fcc_BIGSQRT` | N 不小于 0 | 向下取整：10 的平方根结果为 3 |
| `Fcc_BIGMODPOW` | 指数不小于 0 且模数大于零 | 接受负底数。模数为 1 时结果为 0；模数大于 1 且底数和指数均为 0 时结果为 1 |
| `Fcc_BIGMODINV` | 模数大于 1 且与 N 互素 | 接受负的 N |
| `Fcc_BIGISPRIME` | 所有整数 | 负数、0 和 1 返回 0 |
| `Fcc_BIGNEXTPRIME` | 所有整数 | N 小于 2 时返回 2 |

```akdl
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGFIBONACCI(100) \L;                                               // 354224848179261915075
    Psh >> Fcc_BIGMODPOW(Fcc_BIGINT("2"), Fcc_BIGINT("10"), Fcc_BIGINT("1000")) \L; // 24
    Psh >> Fcc_BIGNEXTPRIME(Fcc_BIGINT("7")) \L;                                    // 11
    ret 0;
::EFcc
```

## 素数

`Fcc_BIGISPRIME` 返回 Int，表示确定程度：

| 结果 | 含义 |
|---|---|
| 0 | 合数，或小于 2。结果确定无疑 |
| 1 | 概率素数，不能作为证明 |
| 2 | 已证明为素数。适用于所有小于 2^64 的 N |

从 2^64 开始，使用 Baillie-PSW 测试，再用对同一 N 可重复生成的伪随机底数执行一轮 Miller-Rabin 测试。虽然尚未发现通过 Baillie-PSW 测试的合数，但尚无证明能够排除这类合数的存在。因此返回 1。若只需判断是否可能为素数，请与 `> 0` 比较，而不是 `== 1`。

`Fcc_BIGNEXTPRIME` 采用相同类型的测试：小于 2^64 的结果确实为素数，大于等于该范围的结果为概率素数。被跳过且大于等于 2 的整数均为合数。

运行时间随数值大小迅速增长。`Fcc_BIGNEXTPRIME` 测试多个候选数：此前的测量表明，2048 位数值的耗时不到一秒，而从一个 16384 位数值开始的搜索耗时接近 15 分钟。实际耗时取决于输入和运行环境。如果找不到未超出范围的下一个素数，搜索也可能以容量限制错误结束。

## 密码学

**不要将 `Fcc_BIGMODPOW` 用于秘密密钥。** 计算时间取决于指数及其他数值，对运行时间的测量可能泄露密钥。同样的警告也适用于 `Fcc_BIGMODINV` 以及 AKMAG 的其他函数，它们同样不具备恒定执行时间。此外，数值在被垃圾回收前仍保留在内存中，并且不会被擦除。

这些函数适合学习、公共数据和运行时间不会泄露信息的计算。若需保护数据，请使用 [AKCRYPTO](AKCRYPTO.md)。

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_BIGINT(Str)` | BigInt | 由文本得到精确整数 |
| `Fcc_BIGADD(BigInt, BigInt)` | BigInt | 精确整数加法 |
| `Fcc_BIGSUB(BigInt, BigInt)` | BigInt | 精确整数减法 |
| `Fcc_BIGMUL(BigInt, BigInt)` | BigInt | 精确整数乘法 |
| `Fcc_BIGQUOT(BigInt, BigInt)` | BigInt | 截断的整数商 |
| `Fcc_BIGMOD(BigInt, BigInt)` | BigInt | 整数余数 |
| `Fcc_BIGPOW(BigInt, Int)` | BigInt | 非负整数幂 |
| `Fcc_BIGGCD(BigInt, BigInt)` | BigInt | 最大公约数 |
| `Fcc_BIGCMP(BigInt, BigInt)` | Int | 整数比较 -1、0、1 |
| `Fcc_BIGFACT(Int)` | BigInt | 精确阶乘 |
| `Fcc_BIGRAT(Str)` | BigRat | 由小数或分数文本得到精确有理数 |
| `Fcc_RATFROM(BigInt, BigInt)` | BigRat | 由两个 BigInt 得到有理数 |
| `Fcc_RATADD(BigRat, BigRat)` | BigRat | 精确有理数加法 |
| `Fcc_RATSUB(BigRat, BigRat)` | BigRat | 精确有理数减法 |
| `Fcc_RATMUL(BigRat, BigRat)` | BigRat | 精确有理数乘法 |
| `Fcc_RATDIV(BigRat, BigRat)` | BigRat | 精确有理数除法 |
| `Fcc_RATCMP(BigRat, BigRat)` | Int | 有理数比较 -1、0、1 |
| `Fcc_BIGDECIMAL(BigRat, Int)` | Str | 指定小数位的十进制文本,半数向偶数舍入 |
| `Fcc_RATNUM(BigRat)` | BigInt | 约分后的分子 |
| `Fcc_RATDEN(BigRat)` | BigInt | 约分后的正分母 |
| `Fcc_BIGFIBONACCI(Int N)` | BigInt | 斐波那契数列的精确第 N 项,N 为 0 到 23601 |
| `Fcc_BIGLCM(BigInt A, BigInt B)` | BigInt | 最小公倍数,不为负。含零时结果为零 |
| `Fcc_BIGISPRIME(BigInt N)` | Int | N 为合数或小于 2 时为 0,可能为素数时为 1,已证明为素数时为 2 |
| `Fcc_BIGNEXTPRIME(BigInt N)` | BigInt | 大于 N 的下一个可能素数 |
| `Fcc_BIGMODPOW(BigInt Base, BigInt Expoente, BigInt Modulo)` | BigInt | Base 的 Expoente 次幂的余数,0 到 Modulo-1。请勿用于密钥 |
| `Fcc_BIGMODINV(BigInt N, BigInt Modulo)` | BigInt | N 在模下的逆元,1 到 Modulo-1。要求两数互素 |
| `Fcc_BIGSQRT(BigInt N)` | BigInt | 整数平方根,向下取整 |
| `Fcc_BIGCOMBINATION(Int N, Int K)` | BigInt | 从 N 个元素中取 K 个的精确组合数,0<=K<=N |
| `Fcc_BIGPERMUTATION(Int N, Int K)` | BigInt | 从 N 个元素中取 K 个的精确排列数,0<=K<=N |
| `Fcc_BIGCATALAN(Int N)` | BigInt | 精确的第 N 个卡特兰数,N 为 0 到 8202 |
<!-- fim -->
