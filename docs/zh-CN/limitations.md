# 已知限制

[🇺🇸 English](../en/limitations.md) · [🇧🇷 Português (Brasil)](../pt-BR/limitations.md) · [🇪🇸 Español](../es-ES/limitations.md) · [🇫🇷 Français](../fr-FR/limitations.md) · [🇩🇪 Deutsch](../de-DE/limitations.md) · [🇯🇵 日本語](../ja-JP/limitations.md) · [🇨🇳 简体中文](../zh-CN/limitations.md)

最新已发布的预发行版为 [beta.1](https://github.com/akdLang/akdlang/releases/tag/v1.0.0-beta.1)。请勿用于生产环境。

**源文件**

- `.akdl` 是唯一支持的源文件后缀。旧的 `.akd` 文件必须重命名并更新导入语句。

**语言**

- 类的成员支持 `PUBLIC`、`PROTECTED` 和 `PRIVATE`；构造函数必须为 `PUBLIC`。支持接口 (`INTF` / `IMPL`)。普通方法和构造函数仅按参数个数重载，不支持参数个数相同而仅类型不同的重载。局部变量和参数可以使用一维或二维的类或接口对象数组，但不支持将这种数组声明为对象字段。链式调用及临时对象调用受支持；访问临时对象字段须先赋值给变量。参阅[类与实例方法回调](objects.md)及官方 [POO-15-18 技术记录（葡萄牙语）](../POO-15-18.md)。
- 代码块、圆括号、符号、调用和链式方法合计最多嵌套 256 层。长的 `ELSE IF` 链或长加法表达式不属于嵌套。`NAMESPACE` 代码块单独计数，最多也是 256 层。

**平台**

- 仅支持 Linux x86-64。软件包已在 Ubuntu 24.04 上测试。
- 单线程，不保证实时性。
- 编译后的程序采用静态方式，但使用 SQLite、HTTP、图像、密码学或正则表达式的库需要系统软件包。
- `TRY` 不捕获库的错误、内存不足或 `ASSERT`：程序以代码 2 结束。没有 `FINALLY`。

**容量**

- `Matrix`、`Vector` 及使用字面量大小的数组：8192 个元素。一个频谱最多 4096 个采样点。
- 文本：同时使用的容量为 1 GiB。矩阵和向量的限制相同。
- 已编译程序的环境变量 `AKDLANG_MEMORY` 可更改这些限制，单位为 MiB：`AKDLANG_MEMORY=4096 ./program` 为每组提供 4 GiB。库对象的限制是其四倍。单个文本最多 1 GiB。接近限制时，即使存在程序已不再使用但尚未释放的内存，非常大的文本或对象也可能被拒绝。
- `List`：元素共 1 GiB，与计算大小的数组共用。`AKDLANG_MEMORY` 也会改变此限制。`Fcc_SORT` 在排序期间每个元素额外使用 16 字节，不计入此限制。
- `Map`：与 `List` 共用限制，每个位置占 40 字节。位置不足时容量加倍，因此默认限制可容纳 16,777,216 个键。接近限制时，映射仍会重用已移除键的位置。
- `BigInt`、`BigRat` 和 `Complex`：同时最多 262144 个对象。`BigInt`：16384 位。

**数值**

- 与其他采用 IEEE 754 的语言一样，`Double` 存在舍入。若要精确表示金额，请使用以分为单位的 `Int` 或 `BigRat`。
- `Psh` 输出 `Double` 时最多使用 17 位有效数字：33.21 显示为 33.210000000000001。使用 `Fcc_FMTFIXED` 或 `Fcc_DOUBLESTR`。
- `Fcc_BIGDECIMAL` 将中间值舍入到偶数位（ties to even）。

**库**

- AKODE 不包含适用于刚性问题的方法。
- AKASTRO 仅支持二体问题及椭圆轨道。它供学习使用，不用于导航。
- AKNET 一次服务一个连接。IPv6 尚未在真实网络中测试。
- AKDB 将整个结果读取到内存；Redis 不支持 TLS。

**工具**

- 参阅[调试器限制](debugging.md#限制)。
- 译文[尚未由母语使用者审校](languages.md#翻译状态)。
- 如果仓库是私有的，下载软件包需要访问权限。目前尚无 PPA，文件也没有数字签名。
