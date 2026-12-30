# AKMAG

[🇺🇸 English](../../en/libraries/AKMAG.md) · [🇧🇷 Português (Brasil)](../../libraries/AKMAG.md) · [🇪🇸 Español](../../es-ES/libraries/AKMAG.md) · [🇫🇷 Français](../../fr-FR/libraries/AKMAG.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKMAG.md) · [🇯🇵 日本語](AKMAG.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKMAG.md)

GMP による最大 16384 ビットの厳密な整数と分数。[標準ライブラリ API](../libraries.md#akmag) も参照してください。

[実行可能なサンプル](../../../examples/precisao.akdl) · [ライブラリ一覧](README.md)

## サイズの上限

BigInt は最大 16384 ビット、10 進数で最大 4933 桁です。これを超える結果は `limite de precisao AKMAG excedido` エラーでプログラムが停止します。整数論と組合せ論の関数は計算前、または結果が多数の因子の積になる場合は各因子ごとにサイズを検証します。このため巨大な引数によるメモリ消費を防ぎます。`Fcc_BIGPERMUTATION(9223372036854775807, 9223372036854775807)` は原文の測定で約 1 ミリ秒で停止しています。

`BIGFIBONACCI` 以降の 10 関数は名前を予約しません。すでに `Fcc_BIGSQRT` を持つプログラムは従来どおり独自の関数を使用します。

## 整数論と組合せ論

定義域外の引数はエラーでプログラムを停止します。

| 関数 | 定義域 | 境界での動作 |
|---|---|---|
| `Fcc_BIGFIBONACCI` | N は 0 から 23601 | 第 23602 項を表現できない |
| `Fcc_BIGCATALAN` | N は 0 から 8202 | 第 8203 数を表現できない |
| `Fcc_BIGCOMBINATION`、`Fcc_BIGPERMUTATION` | 0 <= K <= N | K = 0 で 1。最大結果は N と K に依存 |
| `Fcc_BIGLCM` | すべて | 符号は無視。ゼロなら 0 |
| `Fcc_BIGSQRT` | N は 0 以上 | 下に丸める。10 の平方根は 3 |
| `Fcc_BIGMODPOW` | 指数は 0 以上、法は正 | 負の底も受け付ける。法が 1 の場合は 0。法が 1 より大きく、底と指数がともに 0 の場合は 1 |
| `Fcc_BIGMODINV` | 法は 1 より大きく、N と互いに素 | 負の N も受け付ける |
| `Fcc_BIGISPRIME` | すべて | 負数、0、1 で 0 |
| `Fcc_BIGNEXTPRIME` | すべて | N が 2 より小さい場合は 2 |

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

`Fcc_BIGISPRIME` は確実性の度合いを Int で返します。

| 結果 | 意味 |
|---|---|
| 0 | 合成数または 2 未満。常に確実 |
| 1 | 確率的に素数と判定された数（素数である証明ではない） |
| 2 | 証明済みの素数。2^64 未満のすべての N について有効 |

2^64 以上では Baillie-PSW テストの後、同じ N に対して再現される擬似乱数の底による Miller-Rabin テストを 1 回行います。Baillie-PSW を通過する合成数は知られていませんが、存在しないことは証明されていません。したがって結果は 1 です。素数と判定されたかだけを知るには `== 1` ではなく `> 0` で比較してください。

`Fcc_BIGNEXTPRIME` も同じ種類のテストを使用します。結果が 2^64 未満なら確実に素数で、それ以上では素数である可能性が高い数です。飛ばされた 2 以上の整数はすべて合成数です。

計算時間はサイズとともに急増します。`Fcc_BIGNEXTPRIME` は複数の候補を検証します。過去の測定では 2048 ビットで 1 秒未満でしたが、16384 ビットの数から開始した探索には約 15 分かかりました。実行時間は入力や環境に依存します。表現可能な次の素数が存在しない場合は、この付近で上限エラーにより探索が停止することもあります。

## 暗号

**秘密鍵を使って `Fcc_BIGMODPOW` を実行しないでください。** 計算時間は指数や他の数値によって異なり、時間を測定する者が鍵を推測できる可能性があります。同じ注意が `Fcc_BIGMODINV` およびその他の AKMAG 関数にも当てはまります。定数時間ではありません。また値は回収されるまでメモリに残り、消去されません。

これらの関数は学習用、公開データ、実行時間から重要な値が推測されない計算用です。データ保護には [AKCRYPTO](AKCRYPTO.md) を使用してください。

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_BIGINT(Str)` | BigInt | テキストから正確な整数を作る |
| `Fcc_BIGADD(BigInt, BigInt)` | BigInt | 正確な整数の和 |
| `Fcc_BIGSUB(BigInt, BigInt)` | BigInt | 正確な整数の差 |
| `Fcc_BIGMUL(BigInt, BigInt)` | BigInt | 正確な整数の積 |
| `Fcc_BIGQUOT(BigInt, BigInt)` | BigInt | 0方向に切り捨てた整数の商 |
| `Fcc_BIGMOD(BigInt, BigInt)` | BigInt | 整数の剰余 |
| `Fcc_BIGPOW(BigInt, Int)` | BigInt | 非負整数乗 |
| `Fcc_BIGGCD(BigInt, BigInt)` | BigInt | 最大公約数 |
| `Fcc_BIGCMP(BigInt, BigInt)` | Int | 整数の比較 -1、0、1 |
| `Fcc_BIGFACT(Int)` | BigInt | 正確な階乗 |
| `Fcc_BIGRAT(Str)` | BigRat | 小数または分数のテキストから正確な有理数を作る |
| `Fcc_RATFROM(BigInt, BigInt)` | BigRat | 2つの BigInt から有理数を作る |
| `Fcc_RATADD(BigRat, BigRat)` | BigRat | 正確な有理数の和 |
| `Fcc_RATSUB(BigRat, BigRat)` | BigRat | 正確な有理数の差 |
| `Fcc_RATMUL(BigRat, BigRat)` | BigRat | 正確な有理数の積 |
| `Fcc_RATDIV(BigRat, BigRat)` | BigRat | 正確な有理数の商 |
| `Fcc_RATCMP(BigRat, BigRat)` | Int | 有理数の比較 -1、0、1 |
| `Fcc_BIGDECIMAL(BigRat, Int)` | Str | 小数点以下の桁数を指定した小数表記。中間値は偶数丸め |
| `Fcc_RATNUM(BigRat)` | BigInt | 約分後の分子 |
| `Fcc_RATDEN(BigRat)` | BigInt | 約分後の正の分母 |
| `Fcc_BIGFIBONACCI(Int N)` | BigInt | フィボナッチ数列の正確な第 N 項(N は 0 から 23601) |
| `Fcc_BIGLCM(BigInt A, BigInt B)` | BigInt | 最小公倍数(負にならない)。ゼロを含む場合はゼロ |
| `Fcc_BIGISPRIME(BigInt N)` | Int | N が合成数または 2 未満なら 0、おそらく素数なら 1、証明済みの素数なら 2 |
| `Fcc_BIGNEXTPRIME(BigInt N)` | BigInt | N より大きい次の確率的に素数と判定された数 |
| `Fcc_BIGMODPOW(BigInt Base, BigInt Expoente, BigInt Modulo)` | BigInt | Base の Expoente 乗の剰余(0 から Modulo-1)。秘密鍵には使わないこと |
| `Fcc_BIGMODINV(BigInt N, BigInt Modulo)` | BigInt | 法における N の逆元(1 から Modulo-1)。互いに素であることが必要 |
| `Fcc_BIGSQRT(BigInt N)` | BigInt | 整数の平方根(切り捨て) |
| `Fcc_BIGCOMBINATION(Int N, Int K)` | BigInt | N 個から K 個を選ぶ組合せの正確な数(0<=K<=N) |
| `Fcc_BIGPERMUTATION(Int N, Int K)` | BigInt | N 個から K 個を選んで並べる順列の正確な数(0<=K<=N) |
| `Fcc_BIGCATALAN(Int N)` | BigInt | N 番目の正確なカタラン数(N は 0 から 8202) |
<!-- fim -->
