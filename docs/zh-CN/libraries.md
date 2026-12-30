# 库

[🇺🇸 English](../en/libraries.md) · [🇧🇷 Português (Brasil)](../pt-BR/libraries.md) · [🇪🇸 Español](../es-ES/libraries.md) · [🇫🇷 Français](../fr-FR/libraries.md) · [🇩🇪 Deutsch](../de-DE/libraries.md) · [🇯🇵 日本語](../ja-JP/libraries.md) · [🇨🇳 简体中文](../zh-CN/libraries.md)

31 个库，700 个函数。在文件开头编写 `CALL_LIB NAME;`。参数名称与编译器一致。请查阅契约了解限制和假设。

- [AKMATH](#akmath): 数学
- [AKFILE](#akfile): 文件与文件夹
- [AKTRIX](#aktrix): 矩阵与向量
- [AKSOLVER](#aksolver): 线性方程组与方程求根
- [AKSTAT](#akstat): 统计
- [AKRAND](#akrand): 随机数
- [AKPROB](#akprob): 概率
- [AKCOMPLEX](#akcomplex): 复数
- [AKMAG](#akmag): 任意精度精确数
- [AKFLUX](#akflux): 插值、导数与积分
- [AKSTR](#akstr): 文本与文本列表
- [AKCONVERT](#akconvert): 转换
- [AKFORMAT](#akformat): 格式化
- [AKTIME](#aktime): 日期与时间
- [AKJSON](#akjson): JSON
- [AKCSV](#akcsv): CSV 表格
- [AKSYS](#aksys): 操作系统
- [AKGEOMATH](#akgeomath): 几何
- [AKUNIT](#akunit): 计量单位
- [AKPHYS](#akphys): 物理学
- [AKASTRO](#akastro): 天文学
- [AKOPT](#akopt): 优化
- [AKODE](#akode): 微分方程
- [AKFFT](#akfft): 傅里叶变换
- [AKSIGNAL](#aksignal): 信号与滤波器
- [AKPIXEL](#akpixel): 图像
- [AKQUALY](#akqualy): 测试与质量报告
- [AKREGEX](#akregex): 正则表达式
- [AKCRYPTO](#akcrypto): 密码学
- [AKDB](#akdb): 数据库
- [AKNET](#aknet): 网络与 HTTP

## AKMATH

数学. [契约和限制（葡萄牙语）](../libraries/AKMATH.md).

| 函数 | 返回值 | 说明 |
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
| `Fcc_GAMMA(Double X)` | Double | 伽马函数。对整数为 X-1 的阶乘 |
| `Fcc_LGAMMA(Double X)` | Double | 伽马函数绝对值的自然对数 |
| `Fcc_BETA(Double X, Double Y)` | Double | 正数的贝塔函数 |
| `Fcc_ERF(Double X)` | Double | 误差函数 |
| `Fcc_ERFC(Double X)` | Double | 互补误差函数 1 - erf(X),X 很大时仍然精确 |
| `Fcc_BESSELJ(Int Ordem, Double X)` | Double | 第一类贝塞尔函数,阶数为 0 到 1000000 |
| `Fcc_BESSELY(Int Ordem, Double X)` | Double | 第二类贝塞尔函数,阶数为 0 到 1000000,X 为正数 |
| `Fcc_ZETA(Double X)` | Double | 黎曼 ζ 函数,X 不小于 1 |
| `Fcc_LAMBERTW(Double X)` | Double | 朗伯 W 函数的主支:满足 W*exp(W) = X 的 W,X 不小于 -1/e |

## AKFILE

文件与文件夹. [契约和限制（葡萄牙语）](../libraries/AKFILE.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_OPEN(Str, Str)` | File | 返回 File;失败时为 NULL;模式 r(读)、w(清空并写)、a(追加) |
| `Fcc_CLOSE(File)` | Int | 成功关闭返回 Int 1,出错返回 0 |
| `Fcc_READ(File)` | Str | 以 Str 返回剩余文本,保留换行 |
| `Fcc_WRITE(File, Str)` | Int | 写入的字节数(Int),不自动换行 |
| `Fcc_EOF(File)` | Int | 到末尾返回 Int 1,否则 0(通过预读判断) |
| `Fcc_DELETE(Str)` | Int | 删除文件成功返回 Int 1,失败返回 0;不删除文件夹 |
| `Fcc_EXISTS(Str)` | Int | 普通文件存在返回 Int 1,否则 0 |
| `Fcc_READLINE(File, Str (variável))` | Int | 读到一行(含空行)返回 Int 1,EOF 返回 0;更新 Str 变量;去掉末尾 LF 和 CR |
| `Fcc_FILEERR()` | Str | AKFILE 最近一次失败的原因 |
| `Fcc_FILESIZE(Str Caminho)` | Int | 字节大小,或 -1 |
| `Fcc_FILETIME(Str Caminho)` | Int | 最后修改时间,或 -1 |
| `Fcc_FILEMODE(Str Caminho)` | Int | 权限位,或 -1 |
| `Fcc_CHMOD(Str Caminho, Int Modo)` | Bool | 修改权限 |
| `Fcc_CANREAD(Str Caminho)` | Bool | 判断路径是否可读 |
| `Fcc_CANWRITE(Str Caminho)` | Bool | 判断路径是否可写 |
| `Fcc_FILECOPY(Str Origem, Str Destino)` | Bool | 复制文件并替换目标 |
| `Fcc_FILEMOVE(Str Origem, Str Destino)` | Bool | 移动文件,也可跨磁盘 |
| `Fcc_RENAME(Str Antigo, Str Novo)` | Bool | 重命名文件或文件夹 |
| `Fcc_ISDIR(Str Caminho)` | Bool | 判断路径是否为文件夹 |
| `Fcc_MKDIR(Str Caminho)` | Bool | 创建文件夹 |
| `Fcc_RMDIR(Str Caminho)` | Bool | 删除空文件夹 |
| `Fcc_DIRLIST(Str Caminho)` | StrList | 文件夹中的名称(已排序),或 NULL。StrList 类型来自 AKSTR |
| `Fcc_FILEOPEN(Str Caminho, Str Modo)` | File | 以 r、w、a、r+、w+ 或 a+ 打开;失败返回 NULL |
| `Fcc_READBYTES(File Arquivo, Int[] Bytes)` | Int | 读取直到填满 Int 数组;返回数量,末尾返回 0,失败返回 -1 |
| `Fcc_WRITEBYTES(File Arquivo, Int[] Bytes, Int Quantidade)` | Int | 写入 Int 数组的前若干字节,或返回 -1 |
| `Fcc_SEEK(File Arquivo, Int Posicao)` | Bool | 移动到字节位置 |
| `Fcc_TELL(File Arquivo)` | Int | 当前字节位置,或 -1 |
| `Fcc_FLUSH(File Arquivo)` | Bool | 将待写数据交给系统 |

## AKTRIX

矩阵与向量. [契约和限制（葡萄牙语）](../libraries/AKTRIX.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_MATMUL(Matrix, Matrix)` | Matrix | 矩阵乘积:Matrix |
| `Fcc_MATADD(Matrix, Matrix)` | Matrix | 和:Matrix |
| `Fcc_MATSUB(Matrix, Matrix)` | Matrix | 差:Matrix |
| `Fcc_DET(Matrix)` | Double | 方阵的行列式:Double |
| `Fcc_INV(Matrix)` | Matrix | 非奇异方阵的逆:Matrix |
| `Fcc_TRANSPOSE(Matrix)` | Matrix | 转置:Matrix |
| `Fcc_IDENTITY(Int)` | Matrix | n × n 单位矩阵:Matrix |
| `Fcc_TRACE(Matrix)` | Double | 方阵的迹:Double |
| `Fcc_SOLVE(Matrix, Vector)` | Vector | 用部分主元高斯法求解 Ax=b。可由 AKTRIX 或 AKSOLVER 使用 |
| `Fcc_DOT(Vector, Vector)` | Double | 等长向量的点积:Double |
| `Fcc_CROSS(Vector, Vector)` | Vector | 两个三元素向量的叉积:Vector |
| `Fcc_NORM(Vector)` | Double | 欧几里得范数:Double |
| `Fcc_ROWS(Matrix)` | Int | 行数:Int |
| `Fcc_COLS(Matrix)` | Int | 列数:Int |
| `Fcc_LEN(Vector)` | Int | 大小:Int。也接受数值数组(无需库),返回元素总数 |

## AKSOLVER

线性方程组与方程求根. [契约和限制（葡萄牙语）](../libraries/AKSOLVER.md).

| 函数 | 返回值 | 说明 |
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

## AKSTAT

统计. [契约和限制（葡萄牙语）](../libraries/AKSTAT.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_MEAN(Vector)` | Double | 算术平均值:Double |
| `Fcc_MEDIAN(Vector)` | Double | 中位数:Double |
| `Fcc_MODE(Vector)` | Double | 众数:Double;并列时取最小值(即使全部唯一) |
| `Fcc_VARIANCE(Vector)` | Double | 总体方差(除数 n):Double |
| `Fcc_STDDEV(Vector)` | Double | 总体标准差:Double |
| `Fcc_MIN(Vector)` | Double | 最小值:Double |
| `Fcc_MAX(Vector)` | Double | 最大值:Double |
| `Fcc_SUM(Vector)` | Double | 补偿求和:Double |
| `Fcc_PERCENTILE(Vector, Double)` | Double | 0 到 100 的百分位 p;线性插值 h=(n-1)p/100 |
| `Fcc_COVARIANCE(Vector, Vector)` | Double | 总体协方差:Double |
| `Fcc_CORRELATION(Vector, Vector)` | Double | 皮尔逊相关系数:Double;两者均不得为常量 |
| `Fcc_REGRESSION(Vector, Vector)` | Vector | 线性回归 y=a*x+b;返回 Vector [a,b];x 不得为常量 |
| `Fcc_GEOMEAN(Vector)` | Double | 几何平均;值必须严格为正 |
| `Fcc_HARMEAN(Vector)` | Double | 调和平均;值必须严格为正 |
| `Fcc_QUARTILE(Vector, Int)` | Double | 四分位数 0 到 4,等于百分位 25q |
| `Fcc_SAMPLEVAR(Vector)` | Double | 样本方差(n-1):Double;n>=2 |
| `Fcc_SAMPLESTD(Vector)` | Double | 样本标准差:Double;n>=2 |

## AKRAND

随机数. [契约和限制（葡萄牙语）](../libraries/AKRAND.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_SEED(Int)` | Int | 设置种子;返回 Int 0 |
| `Fcc_RANDOM()` | Double | [0,1) 上的均匀 Double |
| `Fcc_RANDINT(Int, Int)` | Int | [a,b] (含端点)上的均匀 Int,可覆盖整个 Int64 |
| `Fcc_UNIFORM(Double, Double)` | Double | [a,b) 上的 Double;若相等则返回 a |
| `Fcc_NORMAL(Double, Double)` | Double | 正态样本;偏差 >=0,为零时返回均值 |
| `Fcc_SHUFFLE(Vector)` | Vector | 返回打乱后的新向量,不改变原向量 |

## AKPROB

概率. [契约和限制（葡萄牙语）](../libraries/AKPROB.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_FACTORIAL(Int)` | Int | 精确 Int64 阶乘;0&lt;=n&lt;=20 |
| `Fcc_COMBINATION(Int, Int)` | Int | 精确 Int64 组合数 C(n,k),0&lt;=k&lt;=n;溢出会被拒绝 |
| `Fcc_PERMUTATION(Int, Int)` | Int | 精确 Int64 排列数 P(n,k),0&lt;=k&lt;=n;溢出会被拒绝 |
| `Fcc_BINOMIAL(Int, Int, Double)` | Double | 二项分布的 P(X=k),0&lt;=n&lt;=1000000,0&lt;=k&lt;=n,0&lt;=p&lt;=1 |
| `Fcc_POISSON(Double, Int)` | Double | 泊松分布的 P(X=k),lambda>=0,0&lt;=k&lt;=1000000 |
| `Fcc_GAUSSIAN(Double, Double, Double)` | Double | 正态密度(非 CDF),偏差>0 |

## AKCOMPLEX

复数. [契约和限制（葡萄牙语）](../libraries/AKCOMPLEX.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_COMPLEX(Double, Double)` | Complex | 创建复数 |
| `Fcc_REAL(Complex)` | Double | 实部 |
| `Fcc_IMAG(Complex)` | Double | 虚部 |
| `Fcc_CABS(Complex)` | Double | 复数的模 |
| `Fcc_CARG(Complex)` | Double | 辐角(弧度) |
| `Fcc_CONJ(Complex)` | Complex | 共轭 |
| `Fcc_CADD(Complex, Complex)` | Complex | 复数加法 |
| `Fcc_CSUB(Complex, Complex)` | Complex | 复数减法 |
| `Fcc_CMUL(Complex, Complex)` | Complex | 复数乘法 |
| `Fcc_CDIV(Complex, Complex)` | Complex | 复数除法 |
| `Fcc_CSQRT(Complex)` | Complex | 复数主平方根 |
| `Fcc_CEXP(Complex)` | Complex | 复指数函数 |
| `Fcc_CLOG(Complex)` | Complex | 复对数主值 |
| `Fcc_CSIN(Complex)` | Complex | 复正弦 |
| `Fcc_CCOS(Complex)` | Complex | 复余弦 |
| `Fcc_CPOW(Complex, Complex)` | Complex | 复数幂 |

## AKMAG

任意精度精确数. [契约和限制（葡萄牙语）](../libraries/AKMAG.md).

| 函数 | 返回值 | 说明 |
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
| `Fcc_BIGCOMBINATION(Int N, Int K)` | BigInt | 从 N 个元素中取 K 个的精确组合数,0&lt;=K&lt;=N |
| `Fcc_BIGPERMUTATION(Int N, Int K)` | BigInt | 从 N 个元素中取 K 个的精确排列数,0&lt;=K&lt;=N |
| `Fcc_BIGCATALAN(Int N)` | BigInt | 精确的第 N 个卡特兰数,N 为 0 到 8202 |

## AKFLUX

插值、导数与积分. [契约和限制（葡萄牙语）](../libraries/AKFLUX.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_LAGRANGE(Vector X, Vector Y, Double XQ)` | Double | 2 到 256 个节点的全局多项式插值,不外推 |
| `Fcc_INTERPLIN(Vector X, Vector Y, Double XQ)` | Double | 在严格递增的 X 上线性插值,不外推 |
| `Fcc_DERIV(Str, Number, Number)` | Double | 中心差分导数,传入 Double(Double) 函数的字面名称 |
| `Fcc_SIMPSON(Str, Number, Number, Int)` | Double | 复合辛普森法,传入 Double(Double) 函数的字面名称 |
| `Fcc_TRAPEZOID(Str, Number, Number, Int)` | Double | 复合梯形法,传入 Double(Double) 函数的字面名称 |

## AKSTR

文本与文本列表. [契约和限制（葡萄牙语）](../libraries/AKSTR.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_STRLEN(Str Texto)` | Int | Unicode 字符数 |
| `Fcc_STRBYTES(Str Texto)` | Int | UTF-8 字节数 |
| `Fcc_STRVALID(Str Texto)` | Bool | 判断文本是否为有效 UTF-8 |
| `Fcc_STRCAT(Str A, Str B)` | Str | 连接两个文本 |
| `Fcc_SUBSTR(Str Texto, Int Inicio, Int Quantidade)` | Str | 文本的一部分,以末尾为界 |
| `Fcc_STRAT(Str Texto, Int Posicao)` | Char | 指定位置的字符,从 0 开始 |
| `Fcc_STRFIND(Str Texto, Str Procurado, Int Inicio)` | Int | 从 Inicio 起首次出现的位置,或 -1 |
| `Fcc_STRRFIND(Str Texto, Str Procurado)` | Int | 最后一次出现的位置,或 -1 |
| `Fcc_STRCOUNT(Str Texto, Str Procurado)` | Int | 不重叠的出现次数 |
| `Fcc_STRREPLACE(Str Texto, Str Antigo, Str Novo)` | Str | 替换所有出现 |
| `Fcc_UPPER(Str Texto)` | Str | 转为大写,含重音字母 |
| `Fcc_LOWER(Str Texto)` | Str | 转为小写,含重音字母 |
| `Fcc_TRIM(Str Texto)` | Str | 去掉两端空格 |
| `Fcc_LTRIM(Str Texto)` | Str | 去掉开头空格 |
| `Fcc_RTRIM(Str Texto)` | Str | 去掉末尾空格 |
| `Fcc_SPLIT(Str Texto, Str Separador)` | StrList | 分割文本;空分隔符按字符分割 |
| `Fcc_JOIN(StrList Lista, Str Separador)` | Str | 连接列表各项 |
| `Fcc_LISTNEW()` | StrList | 空文本列表 |
| `Fcc_LISTLEN(StrList Lista)` | Int | 项数 |
| `Fcc_LISTGET(StrList Lista, Int Indice)` | Str | 列表项,从 0 开始 |
| `Fcc_LISTSET(StrList Lista, Int Indice, Str Texto)` | Void | 替换列表项 |
| `Fcc_LISTADD(StrList Lista, Str Texto)` | Void | 在末尾添加一项 |
| `Fcc_STRCMP(Str A, Str B)` | Int | 按 Unicode 码顺序返回 -1、0 或 1 |
| `Fcc_STRICMP(Str A, Str B)` | Int | 不区分大小写的比较 |
| `Fcc_STARTSWITH(Str Texto, Str Prefixo)` | Bool | 判断文本是否以 Prefixo 开头 |
| `Fcc_ENDSWITH(Str Texto, Str Sufixo)` | Bool | 判断文本是否以 Sufixo 结尾 |
| `Fcc_STRREPEAT(Str Texto, Int Vezes)` | Str | 重复文本 |
| `Fcc_STRREVERSE(Str Texto)` | Str | 反转字符顺序 |

## AKCONVERT

转换. [契约和限制（葡萄牙语）](../libraries/AKCONVERT.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_CANINT(Str Texto, Int Base)` | Bool | 判断文本在该进制下是否为有效 Int |
| `Fcc_PARSEINT(Str Texto, Int Base)` | Int | 将 2 到 36 进制文本转为 Int,可带 0x、0b 或 0o 前缀 |
| `Fcc_CANDOUBLE(Str Texto)` | Bool | 判断 Double(文本) 是否可行 |
| `Fcc_TOBASE(Int Valor, Int Base)` | Str | 以 2 到 36 进制表示带符号 Int |
| `Fcc_TOHEX(Int Valor, Int Digitos)` | Str | 64 位的十六进制,用零补齐到 Digitos 位 |
| `Fcc_TOBIN(Int Valor, Int Digitos)` | Str | 64 位的二进制,用零补齐到 Digitos 位 |
| `Fcc_TOOCT(Int Valor, Int Digitos)` | Str | 64 位的八进制,用零补齐到 Digitos 位 |
| `Fcc_CANBOOL(Str Texto)` | Bool | 判断文本是否为 TRUE、FALSE、true、false、1 或 0 |
| `Fcc_PARSEBOOL(Str Texto)` | Bool | 文本转 Bool |
| `Fcc_BOOLSTR(Bool Valor)` | Str | TRUE 或 FALSE |
| `Fcc_FITSINT(Double Valor)` | Bool | 判断 Double 是否为整数且可放入 Int |
| `Fcc_FITSBYTE(Int Valor)` | Bool | 判断 Int 是否可放入 Byte |
| `Fcc_FITSCHAR(Int Valor)` | Bool | 判断 Int 是否为 Unicode 字符 |
| `Fcc_ISEXACT(Int Valor)` | Bool | 判断 Int 是否可无损放入 Double |
| `Fcc_ROUNDINT(Double Valor)` | Int | 最接近的 Int;半数远离零舍入 |
| `Fcc_CLAMP(Int Valor, Int Minimo, Int Maximo)` | Int | 将值限制在区间内 |
| `Fcc_DOUBLESTR(Double Valor, Int Digitos)` | Str | 具有 Digitos 位有效数字的文本;为 0 时取能还原该值的最短形式 |
| `Fcc_DOUBLEBITS(Double Valor)` | Int | Double 的 64 位 IEEE 754 表示 |
| `Fcc_BITSDOUBLE(Int Bits)` | Double | 由给定 64 位得到的 Double |

## AKFORMAT

格式化. [契约和限制（葡萄牙语）](../libraries/AKFORMAT.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_FMTFIXED(Double Valor, Int Casas)` | Str | 固定小数位的数字 |
| `Fcc_FMTSCI(Double Valor, Int Casas)` | Str | 科学计数法 |
| `Fcc_FMTINT(Int Valor, Str Milhar)` | Str | 带千位分隔符的 Int |
| `Fcc_FMTNUM(Double Valor, Int Casas, Str Decimal, Str Milhar)` | Str | 使用指定分隔符的数字 |
| `Fcc_FMTPERCENT(Double Fracao, Int Casas)` | Str | 百分比:0.125 保留 1 位为 12.5% |
| `Fcc_FMTMONEY(Int Centavos, Str Simbolo, Str Decimal, Str Milhar)` | Str | 精确金额,以分为单位 |
| `Fcc_PADLEFT(Str Texto, Int Largura, Str Caractere)` | Str | 右对齐,在开头填充 |
| `Fcc_PADRIGHT(Str Texto, Int Largura, Str Caractere)` | Str | 左对齐,在末尾填充 |
| `Fcc_CENTER(Str Texto, Int Largura, Str Caractere)` | Str | 文本居中 |
| `Fcc_ZEROFILL(Int Valor, Int Digitos)` | Str | 带前导零的 Int |

## AKTIME

日期与时间. [契约和限制（葡萄牙语）](../libraries/AKTIME.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_NOW()` | Int | 当前 Unix 秒 |
| `Fcc_NOWMS()` | Int | 当前 Unix 毫秒 |
| `Fcc_MONOTONIC()` | Int | 单调时钟(纳秒),用于测量间隔 |
| `Fcc_DATEUTC(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | UTC 日期对应的时刻 |
| `Fcc_DATELOCAL(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | 本地时区日期对应的时刻 |
| `Fcc_TIMEPART(Int Instante, Str Parte, Bool Utc)` | Int | year、month、day、hour、minute、second、weekday(0 为星期日)或 yearday |
| `Fcc_TIMEFORMAT(Int Instante, Str Formato, Bool Utc)` | Str | 按 %Y %m %d %H %M %S %j %w %z 格式化的文本 |
| `Fcc_TIMEISO(Int Instante)` | Str | UTC 的 ISO 8601 文本 |
| `Fcc_TIMEVALID(Str Texto, Str Formato)` | Bool | 判断文本在该格式下是否为有效日期 |
| `Fcc_TIMEPARSE(Str Texto, Str Formato, Bool Utc)` | Int | 由 %Y %m %d %H %M %S %z 文本得到时刻 |
| `Fcc_TIMEDIFF(Int Fim, Int Inicio)` | Int | 相差秒数 |
| `Fcc_DAYDIFF(Int Fim, Int Inicio)` | Int | 相差的 UTC 日历天数 |
| `Fcc_ADDDAYS(Int Instante, Int Dias)` | Int | 加上以 24 小时计的天数 |
| `Fcc_ADDMONTHS(Int Instante, Int Meses)` | Int | 按 UTC 加月份,日期以月末为限 |
| `Fcc_ISLEAP(Int Ano)` | Bool | 判断是否为闰年 |
| `Fcc_DAYSINMONTH(Int Ano, Int Mes)` | Int | 该月天数 |
| `Fcc_UTCOFFSET(Int Instante)` | Int | 本地时区与 UTC 的偏差(秒) |
| `Fcc_SLEEP(Int Milissegundos)` | Void | 暂停程序 |

## AKJSON

JSON. [契约和限制（葡萄牙语）](../libraries/AKJSON.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_JSONPARSE(Str Texto)` | Json | 解析文本得到文档,无效则为 NULL |
| `Fcc_JSONVALID(Str Texto)` | Bool | 判断文本是否为有效 JSON |
| `Fcc_JSONERR()` | Str | 最近一次失败的行、列和原因 |
| `Fcc_JSONSTR(Json Documento)` | Str | 紧凑 JSON 文本 |
| `Fcc_JSONPRETTY(Json Documento, Int Recuo)` | Str | 带缩进的 JSON 文本 |
| `Fcc_JSONOBJECT()` | Json | 空对象 |
| `Fcc_JSONARRAY()` | Json | 空数组 |
| `Fcc_JSONNULL()` | Json | null 值 |
| `Fcc_JSONFROMSTR(Str Texto)` | Json | 文本值 |
| `Fcc_JSONFROMINT(Int Valor)` | Json | 整数值 |
| `Fcc_JSONFROMDOUBLE(Double Valor)` | Json | 有限实数值 |
| `Fcc_JSONFROMBOOL(Bool Valor)` | Json | 布尔值 |
| `Fcc_JSONTYPE(Json Valor)` | Str | null、bool、int、double、string、array 或 object |
| `Fcc_JSONISNULL(Json Valor)` | Bool | 判断是否为 null 或不存在 |
| `Fcc_JSONTEXT(Json Valor)` | Str | 文本的内容 |
| `Fcc_JSONINT(Json Valor)` | Int | 整数的内容 |
| `Fcc_JSONDOUBLE(Json Valor)` | Double | 数字的内容 |
| `Fcc_JSONBOOL(Json Valor)` | Bool | 布尔值的内容 |
| `Fcc_JSONLEN(Json Valor)` | Int | 项或属性的数量 |
| `Fcc_JSONHAS(Json Objeto, Str Nome)` | Bool | 判断属性是否存在 |
| `Fcc_JSONGET(Json Objeto, Str Nome)` | Json | 属性的副本,不存在则为 NULL |
| `Fcc_JSONAT(Json Array, Int Indice)` | Json | 该项的副本 |
| `Fcc_JSONKEY(Json Objeto, Int Indice)` | Str | 指定位置的属性名 |
| `Fcc_JSONFIND(Json Documento, Str Caminho)` | Json | 由路径 /名称/0(RFC 6901)指定部分的副本,或 NULL |
| `Fcc_JSONSET(Json Objeto, Str Nome, Json Valor)` | Void | 创建或修改属性 |
| `Fcc_JSONDELETE(Json Objeto, Str Nome)` | Bool | 删除属性 |
| `Fcc_JSONPUSH(Json Array, Json Valor)` | Void | 在末尾添加一项 |
| `Fcc_JSONPUT(Json Array, Int Indice, Json Valor)` | Void | 替换一项 |
| `Fcc_JSONREMOVE(Json Array, Int Indice)` | Void | 删除一项 |
| `Fcc_JSONEQUAL(Json A, Json B)` | Bool | 比较值,属性顺序无关 |
| `Fcc_JSONREAD(Str Caminho)` | Json | 读取文档,失败为 NULL |
| `Fcc_JSONWRITE(Json Documento, Str Caminho)` | Bool | 以缩进格式写入文档 |

## AKCSV

CSV 表格. [契约和限制（葡萄牙语）](../libraries/AKCSV.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_CSVPARSE(Str Texto, Str Separador, Bool Cabecalho)` | Csv | 解析文本得到表,无效则为 NULL |
| `Fcc_CSVREAD(Str Caminho, Str Separador, Bool Cabecalho)` | Csv | 读取表,失败为 NULL |
| `Fcc_CSVERR()` | Str | 最近一次失败的行和原因 |
| `Fcc_CSVNEW(Int Colunas)` | Csv | 空表 |
| `Fcc_CSVSTR(Csv Tabela, Str Separador)` | Str | CSV 文本,必要处加引号 |
| `Fcc_CSVWRITE(Csv Tabela, Str Caminho, Str Separador)` | Bool | 写入表 |
| `Fcc_CSVROWS(Csv Tabela)` | Int | 行数,不含表头 |
| `Fcc_CSVCOLS(Csv Tabela)` | Int | 列数 |
| `Fcc_CSVADDROW(Csv Tabela)` | Void | 添加空行 |
| `Fcc_CSVCELL(Csv Tabela, Int Linha, Int Coluna)` | Str | 单元格文本 |
| `Fcc_CSVSETCELL(Csv Tabela, Int Linha, Int Coluna, Str Texto)` | Void | 修改单元格 |
| `Fcc_CSVHEADER(Csv Tabela, Int Coluna)` | Str | 列名 |
| `Fcc_CSVSETHEADER(Csv Tabela, Int Coluna, Str Nome)` | Void | 修改列名 |
| `Fcc_CSVCOLUMN(Csv Tabela, Str Nome)` | Int | 具有该名称的列位置,或 -1 |
| `Fcc_CSVINT(Csv Tabela, Int Linha, Int Coluna)` | Int | 以 Int 取单元格 |
| `Fcc_CSVDOUBLE(Csv Tabela, Int Linha, Int Coluna)` | Double | 以 Double 取单元格 |
| `Fcc_CSVVECTOR(Csv Tabela, Int Coluna)` | Vector | 将数值列作为 Vector,供 AKSTAT 使用 |

## AKSYS

操作系统. [契约和限制（葡萄牙语）](../libraries/AKSYS.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_OSNAME()` | Str | 操作系统名称 |
| `Fcc_OSVERSION()` | Str | 内核版本 |
| `Fcc_OSARCH()` | Str | 机器架构 |
| `Fcc_HOSTNAME()` | Str | 机器名 |
| `Fcc_CPUCOUNT()` | Int | 活动处理器数 |
| `Fcc_PAGESIZE()` | Int | 内存页字节数 |
| `Fcc_MEMTOTAL()` | Int | 机器内存字节数 |
| `Fcc_MEMFREE()` | Int | 可用内存字节数 |
| `Fcc_MEMUSED()` | Int | 程序占用内存字节数 |
| `Fcc_DISKFREE(Str Caminho)` | Int | 路径所在磁盘的可用字节数,或 -1 |
| `Fcc_UPTIME()` | Int | 机器启动以来的秒数 |
| `Fcc_CPUTIME()` | Double | 程序使用的处理器秒数 |
| `Fcc_PID()` | Int | 进程号 |
| `Fcc_PARENTPID()` | Int | 父进程号 |
| `Fcc_USERID()` | Int | 用户编号 |
| `Fcc_PROGRAMPATH()` | Str | 程序路径 |
| `Fcc_ARGCOUNT()` | Int | 参数数量,不含程序名 |
| `Fcc_ARG(Int Indice)` | Str | 指定位置的参数,从 0 开始 |
| `Fcc_HASENV(Str Nome)` | Bool | 判断环境变量是否存在 |
| `Fcc_ENV(Str Nome)` | Str | 环境变量,或空文本 |
| `Fcc_SETENV(Str Nome, Str Valor)` | Bool | 仅在本程序中修改变量 |
| `Fcc_CWD()` | Str | 当前文件夹 |
| `Fcc_CHDIR(Str Caminho)` | Bool | 切换当前文件夹 |
| `Fcc_SYSERR()` | Str | 最近一次失败的原因 |

## AKGEOMATH

几何. [契约和限制（葡萄牙语）](../libraries/AKGEOMATH.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_DEG2RAD(Double Graus)` | Double | 度转弧度 |
| `Fcc_RAD2DEG(Double Radianos)` | Double | 弧度转度 |
| `Fcc_WRAPANGLE(Double Angulo)` | Double | 折算到 -PI 与 PI 之间的同一角度 |
| `Fcc_POINT2(Double X, Double Y)` | Vector | 平面上的点 |
| `Fcc_POINT3(Double X, Double Y, Double Z)` | Vector | 空间中的点 |
| `Fcc_DISTANCE(Vector A, Vector B)` | Double | 两点间距离 |
| `Fcc_MIDPOINT(Vector A, Vector B)` | Vector | 中点 |
| `Fcc_ANGLEBETWEEN(Vector U, Vector V)` | Double | 两向量夹角,0 到 PI |
| `Fcc_LINEDIST(Vector Ponto, Vector A, Vector B)` | Double | 到过 A、B 直线的距离 |
| `Fcc_SEGMENTDIST(Vector Ponto, Vector A, Vector B)` | Double | 到线段 AB 的距离 |
| `Fcc_PLANE(Vector A, Vector B, Vector C)` | Vector | 过三点的平面:单位法向量和偏移 |
| `Fcc_PLANEDIST(Vector Ponto, Vector Plano)` | Double | 到平面的距离 |
| `Fcc_LINEPLANE(Vector A, Vector B, Vector Plano)` | Vector | 直线与平面的交点 |
| `Fcc_PARALLEL(Vector U, Vector V)` | Bool | 判断向量是否平行 |
| `Fcc_LINECROSS(Vector A, Vector B, Vector C, Vector D)` | Vector | 平面内直线 AB 与 CD 的交点 |
| `Fcc_SEGMENTCROSS(Vector A, Vector B, Vector C, Vector D)` | Bool | 判断线段 AB 与 CD 是否相交 |
| `Fcc_CIRCLEHITS(Vector A, Vector B, Vector Centro, Double Raio)` | Int | 直线与圆或球的交点数 |
| `Fcc_LINECIRCLE(Vector A, Vector B, Vector Centro, Double Raio)` | Matrix | 直线与圆或球的交点,每行一个 |
| `Fcc_CIRCLEAREA(Double Raio)` | Double | 圆的面积 |
| `Fcc_CIRCLELENGTH(Double Raio)` | Double | 圆的周长 |
| `Fcc_SECTORAREA(Double Raio, Double Angulo)` | Double | 扇形面积 |
| `Fcc_ELLIPSEAREA(Double SemieixoA, Double SemieixoB)` | Double | 椭圆面积 |
| `Fcc_TRAPAREA(Double BaseMaior, Double BaseMenor, Double Altura)` | Double | 梯形面积 |
| `Fcc_HERON(Double A, Double B, Double C)` | Double | 由边长求三角形面积 |
| `Fcc_TRIANGLEAREA(Vector A, Vector B, Vector C)` | Double | 由顶点求三角形面积 |
| `Fcc_POLYGONAREA(Matrix Vertices)` | Double | 简单多边形面积,每行一个顶点 |
| `Fcc_POLYGONLENGTH(Matrix Vertices)` | Double | 多边形周长 |
| `Fcc_POLYGONCENTER(Matrix Vertices)` | Vector | 多边形形心 |
| `Fcc_INPOLYGON(Matrix Vertices, Vector Ponto)` | Bool | 判断点是否在多边形内或边上 |
| `Fcc_SPHEREAREA(Double Raio)` | Double | 球的表面积 |
| `Fcc_SPHEREVOLUME(Double Raio)` | Double | 球的体积 |
| `Fcc_CYLINDERAREA(Double Raio, Double Altura)` | Double | 圆柱总表面积 |
| `Fcc_CYLINDERVOLUME(Double Raio, Double Altura)` | Double | 圆柱体积 |
| `Fcc_CONEAREA(Double Raio, Double Altura)` | Double | 圆锥总表面积 |
| `Fcc_CONEVOLUME(Double Raio, Double Altura)` | Double | 圆锥体积 |
| `Fcc_BOXAREA(Double A, Double B, Double C)` | Double | 长方体表面积 |
| `Fcc_BOXVOLUME(Double A, Double B, Double C)` | Double | 长方体体积 |
| `Fcc_PYRAMIDVOLUME(Double AreaBase, Double Altura)` | Double | 棱锥体积 |
| `Fcc_TETRAVOLUME(Vector A, Vector B, Vector C, Vector D)` | Double | 四面体体积 |
| `Fcc_TORUSVOLUME(Double RaioMaior, Double RaioTubo)` | Double | 圆环体体积 |
| `Fcc_POLAR2CART(Double R, Double Teta)` | Vector | 极坐标转直角坐标 |
| `Fcc_CART2POLAR(Double X, Double Y)` | Vector | 直角坐标转极坐标 |
| `Fcc_SPHERE2CART(Double R, Double Polar, Double Azimute)` | Vector | 球坐标转直角坐标;极角从 z 轴量起 |
| `Fcc_CART2SPHERE(Double X, Double Y, Double Z)` | Vector | 直角坐标转球坐标 |
| `Fcc_CYL2CART(Double R, Double Teta, Double Z)` | Vector | 柱坐标转直角坐标 |
| `Fcc_CART2CYL(Double X, Double Y, Double Z)` | Vector | 直角坐标转柱坐标 |
| `Fcc_ROT2(Double Angulo)` | Matrix | 平面旋转 |
| `Fcc_ROTX(Double Angulo)` | Matrix | 绕 x 轴旋转 |
| `Fcc_ROTY(Double Angulo)` | Matrix | 绕 y 轴旋转 |
| `Fcc_ROTZ(Double Angulo)` | Matrix | 绕 z 轴旋转 |
| `Fcc_ROTAXIS(Vector Eixo, Double Angulo)` | Matrix | 绕任意轴旋转 |
| `Fcc_ROTEULER(Double Guinada, Double Arfagem, Double Rolagem)` | Matrix | 旋转 Rz Ry Rx |
| `Fcc_SCALEMATRIX(Double X, Double Y, Double Z)` | Matrix | 按轴缩放 |
| `Fcc_AFFINE(Matrix Matriz, Vector Translacao)` | Matrix | 4x4 变换:先 3x3 矩阵后平移 |
| `Fcc_TRANSFORM(Matrix Matriz, Vector Ponto)` | Vector | 应用 2x2、3x3 或 4x4 变换 |
| `Fcc_QUATAXIS(Vector Eixo, Double Angulo)` | Vector | 旋转的四元数 [w, x, y, z] |
| `Fcc_QUATMUL(Vector P, Vector Q)` | Vector | 四元数乘积:先 Q 后 P |
| `Fcc_QUATROTATE(Vector Quaternion, Vector Ponto)` | Vector | 旋转该点 |

## AKUNIT

计量单位. [契约和限制（葡萄牙语）](../libraries/AKUNIT.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_UNITCONVERT(Double Valor, Str De, Str Para)` | Double | 在同类量的单位间换算 |
| `Fcc_UNITCOMPATIBLE(Str A, Str B)` | Bool | 判断单位是否度量同类量 |
| `Fcc_UNITVALID(Str Unidade)` | Bool | 判断单位是否可识别 |
| `Fcc_UNITFACTOR(Str Unidade)` | Double | 单位的 SI 值 |
| `Fcc_UNITDIMENSION(Str Unidade)` | Str | SI 基本单位,如 m*kg*s^-2 |
| `Fcc_UNITERR()` | Str | 最近一个无效单位的原因 |

## AKPHYS

物理学. [契约和限制（葡萄牙语）](../libraries/AKPHYS.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_PHYSCONST(Str Nome)` | Double | CODATA 2022 常量:c, G, h, hbar, k, e, NA, R, F, eps0, mu0, sigma, wien, me, mp, mn, u, a0, Rinf, alpha, g 或 atm |
| `Fcc_POSITIONAT(Double X0, Double V0, Double A, Double T)` | Double | 匀变速运动的位置 |
| `Fcc_VELOCITYAT(Double V0, Double A, Double T)` | Double | 匀变速运动的速度 |
| `Fcc_TORRICELLI(Double V0, Double A, Double Deslocamento)` | Double | 位移后的速度 |
| `Fcc_LAUNCHRANGE(Double V, Double Angulo, Double G)` | Double | 无阻力抛射的射程 |
| `Fcc_LAUNCHHEIGHT(Double V, Double Angulo, Double G)` | Double | 抛射最大高度 |
| `Fcc_LAUNCHTIME(Double V, Double Angulo, Double G)` | Double | 抛射飞行时间 |
| `Fcc_LAUNCHAT(Double V, Double Angulo, Double G, Double T)` | Vector | 抛射位置 [x, y] |
| `Fcc_FORCE(Double Massa, Double Aceleracao)` | Double | 合力;用重力加速度时为重量 |
| `Fcc_FRICTION(Double Coeficiente, Double Normal)` | Double | 摩擦力 |
| `Fcc_INCLINE(Double Angulo, Double Atrito, Double G)` | Double | 斜面上的加速度 |
| `Fcc_MOMENTUM(Double Massa, Double Velocidade)` | Double | 动量 |
| `Fcc_SPRINGFORCE(Double K, Double Deformacao)` | Double | 弹簧力 |
| `Fcc_DRAG(Double Densidade, Double Velocidade, Double Coeficiente, Double Area)` | Double | 二次阻力 |
| `Fcc_TERMINALSPEED(Double Massa, Double G, Double Densidade, Double Coeficiente, Double Area)` | Double | 终端速度 |
| `Fcc_ELASTIC(Double M1, Double V1, Double M2, Double V2)` | Vector | 弹性碰撞后的速度 |
| `Fcc_INELASTIC(Double M1, Double V1, Double M2, Double V2)` | Double | 完全非弹性碰撞后的速度 |
| `Fcc_KINETIC(Double Massa, Double Velocidade)` | Double | 动能 |
| `Fcc_POTENTIAL(Double Massa, Double G, Double Altura)` | Double | 重力势能 |
| `Fcc_SPRINGENERGY(Double K, Double Deformacao)` | Double | 弹性势能 |
| `Fcc_MASSENERGY(Double Massa)` | Double | 静止能量 |
| `Fcc_WORK(Double Forca, Double Deslocamento, Double Angulo)` | Double | 功 |
| `Fcc_POWER(Double Trabalho, Double Tempo)` | Double | 平均功率 |
| `Fcc_GRAVITY(Double M1, Double M2, Double Distancia)` | Double | 万有引力 |
| `Fcc_GRAVFIELD(Double Massa, Double Distancia)` | Double | 引力场 |
| `Fcc_GRAVENERGY(Double M1, Double M2, Double Distancia)` | Double | 两质量间的势能 |
| `Fcc_CENTRIPETAL(Double Velocidade, Double Raio)` | Double | 向心加速度 |
| `Fcc_ANGULARSPEED(Double Periodo)` | Double | 角速度 |
| `Fcc_SPRINGPERIOD(Double Massa, Double K)` | Double | 振子(弹簧)周期 |
| `Fcc_PENDULUMPERIOD(Double Comprimento, Double G)` | Double | 小角度单摆周期 |
| `Fcc_HYDROSTATIC(Double P0, Double Densidade, Double G, Double Profundidade)` | Double | 液体中的压强 |
| `Fcc_BUOYANCY(Double Densidade, Double Volume, Double G)` | Double | 浮力 |
| `Fcc_IDEALGAS(Double Mols, Double Temperatura, Double Volume)` | Double | 理想气体压强 |
| `Fcc_HEAT(Double Massa, Double CalorEspecifico, Double Variacao)` | Double | 显热 |
| `Fcc_EXPANSION(Double Comprimento, Double Coeficiente, Double Variacao)` | Double | 膨胀后的长度 |
| `Fcc_CARNOT(Double Quente, Double Fria)` | Double | 两绝对温度间的最大效率 |
| `Fcc_CONDUCTION(Double Condutividade, Double Area, Double Variacao, Double Espessura)` | Double | 热流量 |
| `Fcc_RADIATION(Double Emissividade, Double Area, Double Temperatura)` | Double | 辐射功率 |
| `Fcc_GASSPEED(Double Temperatura, Double MassaMolar)` | Double | 方均根速率 |
| `Fcc_ADIABATIC(Double P1, Double V1, Double V2, Double Gama)` | Double | 绝热过程后的压强 |
| `Fcc_ISOTHERMALWORK(Double Mols, Double Temperatura, Double V1, Double V2)` | Double | 等温过程中气体所做的功 |
| `Fcc_ENTROPY(Double Calor, Double Temperatura)` | Double | 熵变 |
| `Fcc_COULOMB(Double Q1, Double Q2, Double Distancia)` | Double | 电场力;排斥为正 |
| `Fcc_ELECTRICFIELD(Double Carga, Double Distancia)` | Double | 电场 |
| `Fcc_ELECTRICPOTENTIAL(Double Carga, Double Distancia)` | Double | 电势 |
| `Fcc_OHM(Double Resistencia, Double Corrente)` | Double | 电压 |
| `Fcc_JOULE(Double Resistencia, Double Corrente)` | Double | 耗散功率 |
| `Fcc_RSERIES(Vector Resistencias)` | Double | 串联电阻 |
| `Fcc_RPARALLEL(Vector Resistencias)` | Double | 并联电阻 |
| `Fcc_CAPENERGY(Double Capacitancia, Double Tensao)` | Double | 电容器能量 |
| `Fcc_PLATECAP(Double Permissividade, Double Area, Double Distancia)` | Double | 平行板电容 |
| `Fcc_CAPCHARGE(Double R, Double C, Double Tensao, Double T)` | Double | 充电中电容器的电压 |
| `Fcc_WIREFIELD(Double Corrente, Double Distancia)` | Double | 直导线的磁场 |
| `Fcc_SOLENOIDFIELD(Double EspirasPorMetro, Double Corrente)` | Double | 螺线管的磁场 |
| `Fcc_FARADAY(Double Espiras, Double VariacaoFluxo, Double Tempo)` | Double | 感应电动势 |
| `Fcc_LORENTZ(Double Carga, Vector E, Vector V, Vector B)` | Vector | 电荷所受的力 |
| `Fcc_PHOTON(Double Frequencia)` | Double | 光子能量 |
| `Fcc_WAVELENGTH(Double Velocidade, Double Frequencia)` | Double | 波长 |
| `Fcc_LORENTZFACTOR(Double Velocidade)` | Double | 洛伦兹因子 |

## AKASTRO

天文学. [契约和限制（葡萄牙语）](../libraries/AKASTRO.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_BODYGM(Str Corpo)` | Double | 引力参数:sol、mercurio、venus、terra、lua、marte、jupiter、saturno、urano 或 netuno |
| `Fcc_BODYMASS(Str Corpo)` | Double | 质量 |
| `Fcc_BODYRADIUS(Str Corpo)` | Double | 平均半径 |
| `Fcc_BODYAXIS(Str Corpo)` | Double | 轨道半长轴 |
| `Fcc_PARALLAX(Double Segundos)` | Double | 由视差(角秒)求距离(秒差距) |
| `Fcc_MAGDIST(Double Aparente, Double Absoluta)` | Double | 由星等求距离(秒差距) |
| `Fcc_ABSMAG(Double Aparente, Double Parsecs)` | Double | 绝对星等 |
| `Fcc_REDSHIFTSPEED(Double Z)` | Double | 相对论径向速度 |
| `Fcc_ORBITPERIOD(Double Semieixo, Double GM)` | Double | 轨道周期 |
| `Fcc_ORBITSPEED(Double Raio, Double GM)` | Double | 圆轨道速度 |
| `Fcc_ESCAPESPEED(Double Raio, Double GM)` | Double | 逃逸速度 |
| `Fcc_VISVIVA(Double Raio, Double Semieixo, Double GM)` | Double | 轨道某点的速度 |
| `Fcc_ORBITAXIS(Double Periodo, Double GM)` | Double | 由周期求半长轴 |
| `Fcc_PERIAPSIS(Double Semieixo, Double Excentricidade)` | Double | 近拱点距离 |
| `Fcc_APOAPSIS(Double Semieixo, Double Excentricidade)` | Double | 远拱点距离 |
| `Fcc_SYNODIC(Double T1, Double T2)` | Double | 会合周期 |
| `Fcc_HILL(Double Semieixo, Double Excentricidade, Double Massa, Double MassaCentral)` | Double | 希尔球半径 |
| `Fcc_ROCHE(Double Raio, Double Densidade, Double DensidadeSatelite)` | Double | 刚体卫星的洛希极限 |
| `Fcc_SCHWARZSCHILD(Double Massa)` | Double | 史瓦西半径 |
| `Fcc_KEPLER(Double AnomaliaMedia, Double Excentricidade)` | Double | 偏近点角 |
| `Fcc_TRUEANOMALY(Double AnomaliaExcentrica, Double Excentricidade)` | Double | 真近点角 |
| `Fcc_MEANANOMALY(Double Tempo, Double Periodo)` | Double | 自近拱点起的平近点角 |
| `Fcc_ORBITRADIUS(Double Semieixo, Double Excentricidade, Double AnomaliaVerdadeira)` | Double | 到焦点的距离 |
| `Fcc_HOHMANN(Double R1, Double R2, Double GM)` | Vector | 两次速度增量和转移时间 |
| `Fcc_ORBITSTATE(Vector Elementos, Double GM)` | Vector | 由 [a, e, i, 升交点, 近点幅角, 近点角] 求位置和速度 |
| `Fcc_ORBITELEMENTS(Vector Estado, Double GM)` | Vector | 由位置和速度求轨道根数 |
| `Fcc_JULIANDATE(Double SegundosUnix)` | Double | 儒略日 |
| `Fcc_SIDEREAL(Double DataJuliana, Double Longitude)` | Double | 地方平恒星时(弧度) |
| `Fcc_EQ2ECL(Double Ascensao, Double Declinacao)` | Vector | 赤道坐标转黄道坐标(J2000) |
| `Fcc_ECL2EQ(Double Longitude, Double Latitude)` | Vector | 黄道坐标转赤道坐标(J2000) |
| `Fcc_EQ2GAL(Double Ascensao, Double Declinacao)` | Vector | 赤道坐标转银道坐标 |
| `Fcc_GAL2EQ(Double Longitude, Double Latitude)` | Vector | 银道坐标转赤道坐标 |
| `Fcc_EQ2HOR(Double Ascensao, Double Declinacao, Double Latitude, Double TempoSideral)` | Vector | 方位角(由北向东)和高度角 |
| `Fcc_HOR2EQ(Double Azimute, Double Altura, Double Latitude, Double TempoSideral)` | Vector | 赤经和赤纬 |
| `Fcc_SKYDIST(Double A1, Double D1, Double A2, Double D2)` | Double | 角距离 |
| `Fcc_HMS2RAD(Double Horas, Double Minutos, Double Segundos)` | Double | 赤经转弧度 |
| `Fcc_DMS2RAD(Double Graus, Double Minutos, Double Segundos)` | Double | 角度转弧度;符号取自度数 |

## AKOPT

优化. [契约和限制（葡萄牙语）](../libraries/AKOPT.md).

| 函数 | 返回值 | 说明 |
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

## AKODE

微分方程. [契约和限制（葡萄牙语）](../libraries/AKODE.md).

| 函数 | 返回值 | 说明 |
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

## AKFFT

傅里叶变换. [契约和限制（葡萄牙语）](../libraries/AKFFT.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_FFT(Vector Sinal)` | Matrix | 最多 4096 个样本的实信号频谱 |
| `Fcc_FFTCOMPLEX(Matrix Sinal)` | Matrix | 两列复信号的频谱 |
| `Fcc_IFFT(Matrix Espectro)` | Matrix | 逆变换,两列 |
| `Fcc_IFFTREAL(Matrix Espectro)` | Vector | 由频谱得到的实信号 |
| `Fcc_DFT(Vector Sinal)` | Matrix | 按定义计算的频谱 |
| `Fcc_MAGNITUDE(Matrix Espectro)` | Vector | 各频率的幅值 |
| `Fcc_PHASE(Matrix Espectro)` | Vector | 各频率的相位(弧度) |
| `Fcc_POWERSPECTRUM(Matrix Espectro)` | Vector | 幅值平方除以 N |
| `Fcc_FFTFREQ(Int Amostras, Double Taxa)` | Vector | 频谱每行对应的频率 |
| `Fcc_FFTSHIFT(Matrix Espectro)` | Matrix | 将零频移到中心 |
| `Fcc_FFTBIN(Matrix Espectro, Int Indice)` | Complex | 该频率的 Complex 值 |
| `Fcc_FFTSETBIN(Matrix Espectro, Int Indice, Complex Valor)` | Void | 修改该频率的值 |

## AKSIGNAL

信号与滤波器. [契约和限制（葡萄牙语）](../libraries/AKSIGNAL.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_SINEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | 正弦波 |
| `Fcc_SQUAREWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | 方波 |
| `Fcc_SAWWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | 锯齿波 |
| `Fcc_TRIANGLEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | 三角波 |
| `Fcc_CHIRP(Int Amostras, Double F0, Double F1, Double Taxa)` | Vector | 频率从 F0 升至 F1 的正弦波 |
| `Fcc_SAMPLE(FBACK Double(Double) Funcao, Double T0, Double Taxa, Int Amostras)` | Vector | 程序函数的采样 |
| `Fcc_PEAK(Vector Sinal)` | Double | 最大绝对值 |
| `Fcc_NORMALIZE(Vector Sinal)` | Vector | 峰值为 1 的信号 |
| `Fcc_REMOVEMEAN(Vector Sinal)` | Vector | 均值为零的信号 |
| `Fcc_ENERGY(Vector Sinal)` | Double | 平方和 |
| `Fcc_RMS(Vector Sinal)` | Double | 均方根 |
| `Fcc_CONVOLVE(Vector X, Vector Y)` | Vector | 完整卷积 |
| `Fcc_CORRELATE(Vector X, Vector Y)` | Vector | 完整互相关;零延迟位于 Y 的长度减 1 处 |
| `Fcc_WINDOW(Str Nome, Int Amostras)` | Vector | 窗函数 rect、hann、hamming 或 blackman |
| `Fcc_FIRLOW(Int Coeficientes, Double Corte, Double Taxa)` | Vector | FIR 低通滤波器 |
| `Fcc_FIRHIGH(Int Coeficientes, Double Corte, Double Taxa)` | Vector | FIR 高通滤波器 |
| `Fcc_FIRBAND(Int Coeficientes, Double Inicio, Double Fim, Double Taxa)` | Vector | FIR 带通滤波器 |
| `Fcc_FILTERFIR(Vector B, Vector Sinal)` | Vector | 应用 FIR 滤波器 |
| `Fcc_FILTERIIR(Vector B, Vector A, Vector Sinal)` | Vector | 应用 IIR 滤波器 |
| `Fcc_BIQUADLOW(Double Corte, Double Taxa, Double Q)` | Matrix | 二阶低通系数 |
| `Fcc_BIQUADHIGH(Double Corte, Double Taxa, Double Q)` | Matrix | 二阶高通系数 |
| `Fcc_FILTERBIQUAD(Matrix Coeficientes, Vector Sinal)` | Vector | 应用二阶滤波器 |
| `Fcc_MOVINGAVG(Vector Sinal, Int Janela)` | Vector | 中心移动平均 |
| `Fcc_MEDIANFILTER(Vector Sinal, Int Janela)` | Vector | 中心移动中位数 |
| `Fcc_RESAMPLE(Vector Sinal, Int Amostras)` | Vector | 用线性插值改变样本数 |
| `Fcc_DECIMATE(Vector Sinal, Int Fator)` | Vector | 每 Fator 个样本保留一个 |

## AKPIXEL

图像. [契约和限制（葡萄牙语）](../libraries/AKPIXEL.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_RGB(Int R, Int G, Int B)` | Int | 不透明颜色 0xRRGGBBAA |
| `Fcc_RGBA(Int R, Int G, Int B, Int A)` | Int | 带透明度的颜色 |
| `Fcc_COLORCHANNEL(Int Cor, Int Canal)` | Int | 颜色通道:0 R、1 G、2 B、3 A |
| `Fcc_IMGNEW(Int Largura, Int Altura, Int Cor)` | Image | 用单色填充的图像 |
| `Fcc_IMGCOPY(Image Imagem)` | Image | 独立副本 |
| `Fcc_IMGWIDTH(Image Imagem)` | Int | 宽度 |
| `Fcc_IMGHEIGHT(Image Imagem)` | Int | 高度 |
| `Fcc_IMGPIXEL(Image Imagem, Int X, Int Y)` | Int | 像素颜色 |
| `Fcc_IMGSET(Image Imagem, Int X, Int Y, Int Cor)` | Void | 修改像素 |
| `Fcc_IMGGRAY(Image Imagem)` | Image | 灰度(BT.601) |
| `Fcc_IMGINVERT(Image Imagem)` | Image | 反色 |
| `Fcc_IMGBRIGHT(Image Imagem, Double Soma)` | Image | 亮度 |
| `Fcc_IMGCONTRAST(Image Imagem, Double Fator)` | Image | 对比度 |
| `Fcc_IMGTHRESHOLD(Image Imagem, Int Limite)` | Image | 黑白二值化 |
| `Fcc_IMGCROP(Image Imagem, Int X, Int Y, Int Largura, Int Altura)` | Image | 裁剪 |
| `Fcc_IMGRESIZE(Image Imagem, Int Largura, Int Altura)` | Image | 用插值或面积平均调整大小 |
| `Fcc_IMGNEAREST(Image Imagem, Int Largura, Int Altura)` | Image | 按最近像素调整大小 |
| `Fcc_IMGROTATE(Image Imagem, Int Quartos)` | Image | 按四分之一圈顺时针旋转 |
| `Fcc_IMGTURN(Image Imagem, Double Angulo, Int Fundo)` | Image | 按任意弧度顺时针旋转 |
| `Fcc_IMGFLIPH(Image Imagem)` | Image | 水平翻转 |
| `Fcc_IMGFLIPV(Image Imagem)` | Image | 垂直翻转 |
| `Fcc_IMGFILTER(Image Imagem, Matrix Nucleo)` | Image | 应用奇数尺寸的卷积核 |
| `Fcc_IMGBLUR(Image Imagem, Double Desvio)` | Image | 高斯模糊 |
| `Fcc_IMGSHARPEN(Image Imagem)` | Image | 锐化 |
| `Fcc_IMGEDGES(Image Imagem)` | Image | 边缘(Sobel) |
| `Fcc_IMGMATRIX(Image Imagem, Int Canal)` | Matrix | 以 Matrix 返回通道 |
| `Fcc_IMGFROMMATRIX(Matrix Valores)` | Image | 灰度图像 |
| `Fcc_IMGERR()` | Str | 最近一次失败的原因 |
| `Fcc_IMGLOAD(Str Caminho)` | Image | 读取 PNG、JPEG、BMP、PPM 或 PGM,失败返回 NULL |
| `Fcc_IMGSAVE(Image Imagem, Str Caminho)` | Bool | 按扩展名保存为 PNG、JPEG、BMP 或 PPM |

## AKQUALY

测试与质量报告. [契约和限制（葡萄牙语）](../libraries/AKQUALY.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_SUITE(Str Nome)` | Qualy | 创建独立测试套件 |
| `Fcc_CHECK(Qualy Suite, Str Nome, Bool Condicao, Str Mensagem)` | Bool | 记录用例并返回条件 |
| `Fcc_TEST(Qualy Suite, Str Nome, FBACK Bool() Caso)` | Bool | 执行 Bool 回调并记录结果 |
| `Fcc_TESTWITH(Qualy Suite, Str Nome, FBACK Bool() Antes, FBACK Bool() Caso, FBACK Bool() Depois)` | Bool | 执行准备、测试和清理 |
| `Fcc_SKIP(Qualy Suite, Str Nome, Str Motivo)` | Void | 记录跳过的用例及原因 |
| `Fcc_TESTCOUNT(Qualy Suite)` | Int | 已记录用例数 |
| `Fcc_TESTPASSED(Qualy Suite)` | Int | 通过的用例数 |
| `Fcc_TESTFAILED(Qualy Suite)` | Int | 失败的用例数 |
| `Fcc_TESTSKIPPED(Qualy Suite)` | Int | 跳过的用例数 |
| `Fcc_TESTEXIT(Qualy Suite)` | Int | 至少一个通过且无失败时为零，否则为一 |
| `Fcc_TESTDURATION(Qualy Suite)` | Int | 总耗时（纳秒） |
| `Fcc_ASSERTEQUALINT(Int Obtido, Int Esperado)` | Bool | 精确比较整数 |
| `Fcc_ASSERTNOTEQUALINT(Int Obtido, Int Esperado)` | Bool | 检查整数不相等 |
| `Fcc_ASSERTEQUALSTR(Str Obtido, Str Esperado)` | Bool | 精确比较文本 |
| `Fcc_ASSERTNOTEQUALSTR(Str Obtido, Str Esperado)` | Bool | 检查文本不相等 |
| `Fcc_ASSERTTRUE(Bool Condicao)` | Bool | 检查条件为真 |
| `Fcc_ASSERTFALSE(Bool Condicao)` | Bool | 检查条件为假 |
| `Fcc_ASSERTNEAR(Double Obtido, Double Esperado, Double Tolerancia)` | Bool | 按绝对容差比较有限值 |
| `Fcc_ASSERTCONTAINS(Str Texto, Str Procurado)` | Bool | 检查文本是否包含子串 |
| `Fcc_REPORTJSON(Qualy Suite, Str Arquivo)` | Bool | 原子写入 JSON 报告 |
| `Fcc_REPORTJUNIT(Qualy Suite, Str Arquivo)` | Bool | 原子写入 JUnit XML 报告 |
| `Fcc_QUALYERR()` | Str | 最近一次写入失败的原因 |

## AKREGEX

正则表达式. [契约和限制（葡萄牙语）](../libraries/AKREGEX.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_REGEXVALID(Str Expressao)` | Bool | 判断表达式是否有效 |
| `Fcc_REGEXERR()` | Str | 最近一个无效表达式的位置和原因 |
| `Fcc_REGEXTEST(Str Expressao, Str Texto)` | Bool | 判断表达式是否出现在文本中 |
| `Fcc_REGEXMATCH(Str Expressao, Str Texto)` | Bool | 判断表达式是否匹配整个文本 |
| `Fcc_REGEXFIND(Str Expressao, Str Texto, Int Inicio)` | Int | 首次匹配的位置,或 -1 |
| `Fcc_REGEXGROUPS(Str Expressao, Str Texto)` | StrList | 整个匹配及其分组,或 NULL |
| `Fcc_REGEXALL(Str Expressao, Str Texto)` | StrList | 所有匹配 |
| `Fcc_REGEXREPLACE(Str Expressao, Str Texto, Str Novo)` | Str | 替换匹配;$1 为第一个分组,$$ 为美元符号 |

## AKCRYPTO

密码学. [契约和限制（葡萄牙语）](../libraries/AKCRYPTO.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_SHA256(Str Texto)` | Str | 文本的 SHA-256(十六进制) |
| `Fcc_SHA512(Str Texto)` | Str | 文本的 SHA-512(十六进制) |
| `Fcc_SHA256HEX(Str Hex)` | Str | 十六进制字节的 SHA-256 |
| `Fcc_SHA256FILE(Str Caminho)` | Str | 文件的 SHA-256,失败为空文本 |
| `Fcc_HMACSHA256(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-256 |
| `Fcc_HMACSHA512(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-512 |
| `Fcc_RANDOMHEX(Int Bytes)` | Str | 安全随机字节(十六进制) |
| `Fcc_PBKDF2(Str Senha, Str SalHex, Int Iteracoes, Int Bytes)` | Str | 用 PBKDF2-HMAC-SHA-256 派生的密钥 |
| `Fcc_SCRYPT(Str Senha, Str SalHex, Int N, Int R, Int P, Int Bytes)` | Str | 用 scrypt 派生的密钥 |
| `Fcc_HKDF(Str ChaveHex, Str SalHex, Str Contexto, Int Bytes)` | Str | 用 HKDF-SHA-256 派生的密钥 |
| `Fcc_AESENCRYPT(Str ChaveHex, Str Texto, Str Contexto)` | Str | 使用随机 nonce 的 AES-GCM:nonce、数据和认证标签的十六进制 |
| `Fcc_AESVERIFY(Str ChaveHex, Str Cifrado, Str Contexto)` | Bool | 判断密钥、数据和上下文是否匹配 |
| `Fcc_AESDECRYPT(Str ChaveHex, Str Cifrado, Str Contexto)` | Str | 原始文本;认证失败时终止程序 |
| `Fcc_HASHEQUAL(Str A, Str B)` | Bool | 以恒定时间比较摘要 |
| `Fcc_CRYPTOERR()` | Str | 最近一次失败的原因 |

## AKDB

数据库. [契约和限制（葡萄牙语）](../libraries/AKDB.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_DBOPEN(Str Banco, Str Conexao, Int Milissegundos)` | Database | 打开 sqlite、postgresql、mysql、mariadb、mongodb 或 redis;失败为 NULL |
| `Fcc_DBCLOSE(Database Banco)` | Void | 关闭连接并撤销未提交的事务 |
| `Fcc_DBAVAILABLE(Str Banco)` | Bool | 判断数据库客户端是否已安装 |
| `Fcc_DBERR()` | Str | 最近一次失败的原因 |
| `Fcc_DBEXEC(Database Banco, Str Sql, Json Parametros)` | Int | 执行 SQL 命令并返回受影响行数,或 -1 |
| `Fcc_DBQUERY(Database Banco, Str Sql, Json Parametros)` | DbResult | 执行 SQL 查询,失败返回 NULL |
| `Fcc_DBCOMMAND(Database Banco, Json Comando)` | Json | 以对象表示的 MongoDB 命令或以数组表示的 Redis 命令;失败为 NULL |
| `Fcc_DBBEGIN(Database Banco)` | Bool | 开始事务 |
| `Fcc_DBCOMMIT(Database Banco)` | Bool | 提交事务 |
| `Fcc_DBROLLBACK(Database Banco)` | Bool | 回滚事务 |
| `Fcc_DBROWS(DbResult Resultado)` | Int | 行数 |
| `Fcc_DBCOLS(DbResult Resultado)` | Int | 列数 |
| `Fcc_DBCOLNAME(DbResult Resultado, Int Coluna)` | Str | 列名 |
| `Fcc_DBCOLUMN(DbResult Resultado, Str Nome)` | Int | 具有该名称的列位置,或 -1 |
| `Fcc_DBISNULL(DbResult Resultado, Int Linha, Int Coluna)` | Bool | 判断单元格是否为 NULL |
| `Fcc_DBTEXT(DbResult Resultado, Int Linha, Int Coluna)` | Str | 以文本取单元格 |
| `Fcc_DBINT(DbResult Resultado, Int Linha, Int Coluna)` | Int | 整数单元格 |
| `Fcc_DBDOUBLE(DbResult Resultado, Int Linha, Int Coluna)` | Double | 数值单元格 |
| `Fcc_DBJSON(DbResult Resultado)` | Json | 每行一个对象的数组 |

## AKNET

网络与 HTTP. [契约和限制（葡萄牙语）](../libraries/AKNET.md).

| 函数 | 返回值 | 说明 |
|---|---|---|
| `Fcc_NETERR()` | Str | 最近一次失败的原因 |
| `Fcc_TCPCONNECT(Str Servidor, Int Porta, Int Milissegundos)` | Socket | 通过 IPv4 或 IPv6 连接,失败返回 NULL |
| `Fcc_TCPLISTEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | 打开服务器;端口 0 自动选择空闲端口 |
| `Fcc_TCPACCEPT(Socket Servidor)` | Socket | 等待客户端,失败返回 NULL |
| `Fcc_NETSEND(Socket Conexao, Str Texto)` | Bool | 发送整个文本 |
| `Fcc_NETRECV(Socket Conexao, Int Limite)` | Str | 接收已到达的内容;结束或失败时为空文本 |
| `Fcc_NETRECVLINE(Socket Conexao, Int Limite)` | Str | 接收一行,不含换行符 |
| `Fcc_NETSENDBYTES(Socket Conexao, Int[] Bytes, Int Quantidade)` | Bool | 发送 Int 数组的前若干字节 |
| `Fcc_NETRECVBYTES(Socket Conexao, Int[] Bytes)` | Int | 将字节接收到 Int 数组;返回数量,结束为 0,失败为 -1 |
| `Fcc_NETEOF(Socket Conexao)` | Bool | 判断对方是否已结束 |
| `Fcc_NETTIMEOUT(Socket Socket, Int Milissegundos)` | Void | 修改时间限制 |
| `Fcc_NETPORT(Socket Socket)` | Int | 本地端口 |
| `Fcc_NETPEER(Socket Socket)` | Str | 对方的地址和端口 |
| `Fcc_NETCLOSE(Socket Socket)` | Void | 关闭套接字 |
| `Fcc_UDPOPEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | 打开 UDP 套接字;端口 0 自动选择空闲端口 |
| `Fcc_UDPSEND(Socket Socket, Str Servidor, Int Porta, Str Texto)` | Bool | 发送数据报 |
| `Fcc_UDPRECV(Socket Socket)` | Str | 接收数据报;无失败时 Fcc_NETERR 为空,Fcc_NETPEER 为发送方 |
| `Fcc_DNSLOOKUP(Str Nome)` | StrList | 名称对应的地址,或 NULL |
| `Fcc_ISIPV4(Str Texto)` | Bool | 判断是否为 IPv4 地址 |
| `Fcc_ISIPV6(Str Texto)` | Bool | 判断是否为 IPv6 地址 |
| `Fcc_HTTPREQUEST(Str Metodo, Str Url, Json Cabecalhos, Str Corpo, Int Milissegundos)` | HttpResponse | HTTP 或 HTTPS 请求,失败为 NULL |
| `Fcc_HTTPGET(Str Url, Int Milissegundos)` | HttpResponse | 不带自定义头的 GET |
| `Fcc_HTTPSTATUS(HttpResponse Resposta)` | Int | 响应状态码 |
| `Fcc_HTTPSIZE(HttpResponse Resposta)` | Int | 响应体字节数 |
| `Fcc_HTTPBODY(HttpResponse Resposta)` | Str | 以文本返回响应体 |
| `Fcc_HTTPJSON(HttpResponse Resposta)` | Json | 以 Json 返回响应体,无效则为 NULL |
| `Fcc_HTTPHEADER(HttpResponse Resposta, Str Nome)` | Str | 响应头,或空文本 |
| `Fcc_HTTPSAVE(HttpResponse Resposta, Str Caminho)` | Bool | 保存响应体,支持二进制 |
| `Fcc_HTTPLIMIT(Int Bytes)` | Void | 后续响应的最大大小,初始为 16 MiB |
| `Fcc_HTTPREDIRECTS(Int Quantidade)` | Void | 后续请求跟随的重定向次数,初始为 0 |
| `Fcc_HTTPCA(Str Caminho)` | Void | 受信任机构的 PEM 文件;为空则使用系统的 |
| `Fcc_URLENCODE(Str Texto)` | Str | 为 URL 编码的文本 |
