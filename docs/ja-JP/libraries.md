# ライブラリ

[🇺🇸 English](../en/libraries.md) · [🇧🇷 Português (Brasil)](../pt-BR/libraries.md) · [🇪🇸 Español](../es-ES/libraries.md) · [🇫🇷 Français](../fr-FR/libraries.md) · [🇩🇪 Deutsch](../de-DE/libraries.md) · [🇯🇵 日本語](../ja-JP/libraries.md) · [🇨🇳 简体中文](../zh-CN/libraries.md)

31 個のライブラリ、700 個の関数。ファイルの先頭に `CALL_LIB NAME;` を記述します。引数名はコンパイラに準拠します。制限や前提条件は仕様を参照してください。

- [AKMATH](#akmath): 数学
- [AKFILE](#akfile): ファイルとフォルダー
- [AKTRIX](#aktrix): 行列とベクトル
- [AKSOLVER](#aksolver): 連立一次方程式と方程式の根
- [AKSTAT](#akstat): 統計
- [AKRAND](#akrand): 乱数
- [AKPROB](#akprob): 確率
- [AKCOMPLEX](#akcomplex): 複素数
- [AKMAG](#akmag): 任意精度の厳密数
- [AKFLUX](#akflux): 補間・微分・積分
- [AKSTR](#akstr): 文字列と文字列リスト
- [AKCONVERT](#akconvert): 変換
- [AKFORMAT](#akformat): 書式設定
- [AKTIME](#aktime): 日付と時刻
- [AKJSON](#akjson): JSON
- [AKCSV](#akcsv): CSV テーブル
- [AKSYS](#aksys): オペレーティングシステム
- [AKGEOMATH](#akgeomath): 幾何学
- [AKUNIT](#akunit): 計量単位
- [AKPHYS](#akphys): 物理学
- [AKASTRO](#akastro): 天文学
- [AKOPT](#akopt): 最適化
- [AKODE](#akode): 微分方程式
- [AKFFT](#akfft): フーリエ変換
- [AKSIGNAL](#aksignal): 信号とフィルター
- [AKPIXEL](#akpixel): 画像
- [AKQUALY](#akqualy): テストと品質レポート
- [AKREGEX](#akregex): 正規表現
- [AKCRYPTO](#akcrypto): 暗号技術
- [AKDB](#akdb): データベース
- [AKNET](#aknet): ネットワークと HTTP

## AKMATH

数学. [仕様と制限（ポルトガル語）](../libraries/AKMATH.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_SQRT(Number)` | Double | 平方根 |
| `Fcc_SIN(Number)` | Double | ラジアン角の正弦 |
| `Fcc_COS(Number)` | Double | ラジアン角の余弦 |
| `Fcc_TAN(Number)` | Double | ラジアン角の正接 |
| `Fcc_LN(Number)` | Double | 自然対数 |
| `Fcc_LOG(Number)` | Double | 常用対数(底10) |
| `Fcc_LOG10(Number)` | Double | 常用対数(底10) |
| `Fcc_EXP(Number)` | Double | 自然指数関数 |
| `Fcc_ABS(Number)` | Int/Double | 絶対値(Int はそのまま、他は Double を返す) |
| `Fcc_POW(Number, Number)` | Double | Double のべき乗 |
| `Fcc_FLOOR(Number)` | Double | 切り捨て(Double) |
| `Fcc_CEIL(Number)` | Double | 切り上げ(Double) |
| `Fcc_ISFINITE(Number)` | Int | 値が有限かどうか |
| `Fcc_ISNAN(Number)` | Int | 値が NaN かどうか |
| `Fcc_ROUND(Double Valor, Int Casas)` | Double | 指定した小数桁数に最も近い Double。Fcc_FMTFIXED と同じ規則 |
| `Fcc_ASIN(Double Valor)` | Double | 逆正弦(ラジアン、-PI/2~PI/2) |
| `Fcc_ACOS(Double Valor)` | Double | 逆余弦(ラジアン、0~PI) |
| `Fcc_ATAN(Double Valor)` | Double | 逆正接(ラジアン、-PI/2~PI/2) |
| `Fcc_ATAN2(Double Y, Double X)` | Double | 点 (X, Y) の角度(ラジアン、-PI~PI) |
| `Fcc_CBRT(Double Valor)` | Double | 実数の立方根(負の数も可) |
| `Fcc_NROOT(Double Valor, Int Ordem)` | Double | 1 次以上の実数の累乗根。負の数は奇数次のみ |
| `Fcc_LOG2(Double Valor)` | Double | 2 を底とする対数 |
| `Fcc_LOGBASE(Double Valor, Double Base)` | Double | 1 以外の正の底の対数 |
| `Fcc_LOG1P(Double Valor)` | Double | 1 + Valor の自然対数。ゼロ付近でも正確 |
| `Fcc_EXPM1(Double Valor)` | Double | 自然指数関数から 1 を引いた値。ゼロ付近でも正確 |
| `Fcc_SIGN(Double Valor)` | Int | 値の符号: -1、0、1。NaN はプログラムを終了する |
| `Fcc_TRUNC(Double Valor)` | Double | 小数部分をゼロ方向に切り捨てる (Double) |
| `Fcc_FRAC(Double Valor)` | Double | 小数部分。符号は値と同じ |
| `Fcc_HYPOT(Double A, Double B)` | Double | 斜辺の長さ。途中でオーバーフローやアンダーフローを起こさない |
| `Fcc_ISINF(Double Valor)` | Bool | 値が正または負の無限大かどうか |
| `Fcc_SINH(Double Valor)` | Double | 双曲線正弦 |
| `Fcc_COSH(Double Valor)` | Double | 双曲線余弦 |
| `Fcc_TANH(Double Valor)` | Double | 双曲線正接 |
| `Fcc_ASINH(Double Valor)` | Double | 逆双曲線正弦 |
| `Fcc_ACOSH(Double Valor)` | Double | 逆双曲線余弦(1 以上の値) |
| `Fcc_ATANH(Double Valor)` | Double | 逆双曲線正接(-1 から 1) |
| `Fcc_ISPRIME(Int N)` | Bool | N が素数かどうか(すべての Int で証明済み) |
| `Fcc_PRIMES(Int Inicio, Int Fim, Int[] Primos)` | Int | Inicio から Fim までの素数を順に配列へ入れ、個数を返す |
| `Fcc_NEXTPRIME(Int N)` | Int | N より大きい最小の素数 |
| `Fcc_GCD(Int A, Int B)` | Int | 最大公約数 |
| `Fcc_LCM(Int A, Int B)` | Int | 最小公倍数。ゼロを含む場合はゼロ |
| `Fcc_DIVISORS(Int N, Int[] Divisores)` | Int | 正の約数を順に配列へ入れ、個数を返す |
| `Fcc_PRIMEFACTORS(Int N, Int[] Fatores)` | Int | 素因数を重複も含めて順に配列へ入れ、個数を返す |
| `Fcc_TOTIENT(Int N)` | Int | 1 から N までで N と互いに素な整数の個数(オイラー) |
| `Fcc_ISEVEN(Int N)` | Bool | N が偶数かどうか |
| `Fcc_ISODD(Int N)` | Bool | N が奇数かどうか |
| `Fcc_ISPERFECT(Int N)` | Bool | N が真の約数の和に等しいかどうか |
| `Fcc_ISPERFECTSQUARE(Int N)` | Bool | N が整数の平方かどうか |
| `Fcc_MODPOW(Int Base, Int Expoente, Int Modulo)` | Int | Base の Expoente 乗の剰余。オーバーフローしない。結果は 0 から Modulo-1 |
| `Fcc_MODINV(Int N, Int Modulo)` | Int | 法における N の逆元(1 から Modulo-1)。互いに素であることが必要 |
| `Fcc_ISQRT(Int N)` | Int | 整数の平方根(切り捨て) |
| `Fcc_FIBONACCI(Int N)` | Int | フィボナッチ数列の第 N 項(N は 0 から 92) |
| `Fcc_FIBONACCI_RANGE(Int Inicio, Int Fim, Int[] Termos)` | Int | 値が Inicio から Fim までのフィボナッチ数列の項を配列へ入れ、個数を返す |
| `Fcc_FIBONACCI_TERMS(Int Primeiro, Int Ultimo, Int[] Termos)` | Int | 添字 Primeiro から Ultimo までのフィボナッチ数列の項を配列へ入れ、個数を返す |
| `Fcc_ISFIBONACCI(Int N)` | Bool | N がフィボナッチ数列に含まれるかどうか |
| `Fcc_LUCAS(Int N)` | Int | リュカ数列(2, 1, 3, 4...)の第 N 項(N は 0 から 90) |
| `Fcc_TRIBONACCI(Int N)` | Int | トリボナッチ数列(0, 0, 1, 1, 2...)の第 N 項(N は 0 から 74) |
| `Fcc_CATALAN(Int N)` | Int | N 番目のカタラン数(N は 0 から 35) |
| `Fcc_BELL(Int N)` | Int | N 個の要素をもつ集合の分割の総数(N は 0 から 25) |
| `Fcc_PELL(Int N)` | Int | ペル数列(0, 1, 2, 5...)の第 N 項(N は 0 から 50) |
| `Fcc_TRIANGULAR(Int N)` | Int | 1 から N までの整数の和(N は 0 から 4294967295) |
| `Fcc_HARMONIC(Int N)` | Double | K が 1 から N までの 1/K の和。0 は 0、負数は NaN |
| `Fcc_GAMMA(Double X)` | Double | ガンマ関数。整数では X-1 の階乗 |
| `Fcc_LGAMMA(Double X)` | Double | ガンマ関数の絶対値の自然対数 |
| `Fcc_BETA(Double X, Double Y)` | Double | 正の数のベータ関数 |
| `Fcc_ERF(Double X)` | Double | 誤差関数 |
| `Fcc_ERFC(Double X)` | Double | 相補誤差関数 1 - erf(X)。大きな X でも正確 |
| `Fcc_BESSELJ(Int Ordem, Double X)` | Double | 第 1 種ベッセル関数(次数は 0 から 1000000) |
| `Fcc_BESSELY(Int Ordem, Double X)` | Double | 第 2 種ベッセル関数(次数は 0 から 1000000、X は正) |
| `Fcc_ZETA(Double X)` | Double | リーマンのゼータ関数(1 以上の X) |
| `Fcc_LAMBERTW(Double X)` | Double | ランベルトの W 関数の主枝。W*exp(W) = X となる W(X は -1/e 以上) |

## AKFILE

ファイルとフォルダー. [仕様と制限（ポルトガル語）](../libraries/AKFILE.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_OPEN(Str, Str)` | File | File を返す。失敗時は NULL。モード r(読む)、w(空にして書く)、a(追記) |
| `Fcc_CLOSE(File)` | Int | 正常に閉じれば Int 1、エラーなら 0 |
| `Fcc_READ(File)` | Str | 残りのテキストを Str で返す。改行は保持 |
| `Fcc_WRITE(File, Str)` | Int | 書き込んだバイト数(Int)。改行は付けない |
| `Fcc_EOF(File)` | Int | 終端なら Int 1、それ以外は 0(先読みで判定) |
| `Fcc_DELETE(Str)` | Int | ファイルを削除できれば Int 1、失敗は 0。フォルダーは削除しない |
| `Fcc_EXISTS(Str)` | Int | 通常ファイルが存在すれば Int 1、なければ 0 |
| `Fcc_READLINE(File, Str (variável))` | Int | 1行(空行も)読めば Int 1、EOF なら 0。Str 変数を更新し、末尾の LF と CR を除く |
| `Fcc_FILEERR()` | Str | AKFILE の直前の失敗理由 |
| `Fcc_FILESIZE(Str Caminho)` | Int | バイト数、または -1 |
| `Fcc_FILETIME(Str Caminho)` | Int | 最終更新時刻、または -1 |
| `Fcc_FILEMODE(Str Caminho)` | Int | アクセス権ビット、または -1 |
| `Fcc_CHMOD(Str Caminho, Int Modo)` | Bool | アクセス権を変更する |
| `Fcc_CANREAD(Str Caminho)` | Bool | パスを読めるかどうか |
| `Fcc_CANWRITE(Str Caminho)` | Bool | パスを変更できるかどうか |
| `Fcc_FILECOPY(Str Origem, Str Destino)` | Bool | ファイルをコピーし、コピー先を置き換える |
| `Fcc_FILEMOVE(Str Origem, Str Destino)` | Bool | ファイルを移動する。ディスク間でも可 |
| `Fcc_RENAME(Str Antigo, Str Novo)` | Bool | ファイルまたはフォルダーの名前を変える |
| `Fcc_ISDIR(Str Caminho)` | Bool | パスがフォルダーかどうか |
| `Fcc_MKDIR(Str Caminho)` | Bool | フォルダーを作る |
| `Fcc_RMDIR(Str Caminho)` | Bool | 空のフォルダーを削除する |
| `Fcc_DIRLIST(Str Caminho)` | StrList | フォルダー内の名前(整列済み)、または NULL。StrList 型は AKSTR のもの |
| `Fcc_FILEOPEN(Str Caminho, Str Modo)` | File | r、w、a、r+、w+、a+ で開く。失敗時は NULL |
| `Fcc_READBYTES(File Arquivo, Int[] Bytes)` | Int | Int 配列が埋まるまで読む。個数、終端は 0、失敗は -1 |
| `Fcc_WRITEBYTES(File Arquivo, Int[] Bytes, Int Quantidade)` | Int | Int 配列の先頭バイトを書く。失敗は -1 |
| `Fcc_SEEK(File Arquivo, Int Posicao)` | Bool | バイト位置へ移動する |
| `Fcc_TELL(File Arquivo)` | Int | 現在のバイト位置、または -1 |
| `Fcc_FLUSH(File Arquivo)` | Bool | 未書き込みのデータをシステムに渡す |

## AKTRIX

行列とベクトル. [仕様と制限（ポルトガル語）](../libraries/AKTRIX.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_MATMUL(Matrix, Matrix)` | Matrix | 行列積:Matrix |
| `Fcc_MATADD(Matrix, Matrix)` | Matrix | 和:Matrix |
| `Fcc_MATSUB(Matrix, Matrix)` | Matrix | 差:Matrix |
| `Fcc_DET(Matrix)` | Double | 正方行列の行列式:Double |
| `Fcc_INV(Matrix)` | Matrix | 正則な正方行列の逆行列:Matrix |
| `Fcc_TRANSPOSE(Matrix)` | Matrix | 転置行列:Matrix |
| `Fcc_IDENTITY(Int)` | Matrix | n × n の単位行列:Matrix |
| `Fcc_TRACE(Matrix)` | Double | 正方行列の跡:Double |
| `Fcc_SOLVE(Matrix, Vector)` | Vector | 部分ピボット選択付きガウス法で Ax=b を解く。AKTRIX または AKSOLVER で利用可 |
| `Fcc_DOT(Vector, Vector)` | Double | 同じ長さのベクトルの内積:Double |
| `Fcc_CROSS(Vector, Vector)` | Vector | 3要素ベクトル同士の外積:Vector |
| `Fcc_NORM(Vector)` | Double | ユークリッドノルム:Double |
| `Fcc_ROWS(Matrix)` | Int | 行数:Int |
| `Fcc_COLS(Matrix)` | Int | 列数:Int |
| `Fcc_LEN(Vector)` | Int | サイズ:Int。数値配列もライブラリなしで受け取り、全要素数を返す |

## AKSOLVER

連立一次方程式と方程式の根. [仕様と制限（ポルトガル語）](../libraries/AKSOLVER.md).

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

## AKSTAT

統計. [仕様と制限（ポルトガル語）](../libraries/AKSTAT.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_MEAN(Vector)` | Double | 算術平均:Double |
| `Fcc_MEDIAN(Vector)` | Double | 中央値:Double |
| `Fcc_MODE(Vector)` | Double | 最頻値:Double。同数なら最小値(すべて異なる場合も) |
| `Fcc_VARIANCE(Vector)` | Double | 母分散(除数 n):Double |
| `Fcc_STDDEV(Vector)` | Double | 母標準偏差:Double |
| `Fcc_MIN(Vector)` | Double | 最小値:Double |
| `Fcc_MAX(Vector)` | Double | 最大値:Double |
| `Fcc_SUM(Vector)` | Double | 補償付き総和:Double |
| `Fcc_PERCENTILE(Vector, Double)` | Double | 0~100 のパーセンタイル p。線形補間 h=(n-1)p/100 |
| `Fcc_COVARIANCE(Vector, Vector)` | Double | 母共分散:Double |
| `Fcc_CORRELATION(Vector, Vector)` | Double | ピアソン相関:Double。どちらも定数でないこと |
| `Fcc_REGRESSION(Vector, Vector)` | Vector | 線形回帰 y=a*x+b。Vector [a,b] を返す。x は定数でないこと |
| `Fcc_GEOMEAN(Vector)` | Double | 幾何平均。値はすべて正 |
| `Fcc_HARMEAN(Vector)` | Double | 調和平均。値はすべて正 |
| `Fcc_QUARTILE(Vector, Int)` | Double | 四分位数 0~4。パーセンタイル 25q と同じ |
| `Fcc_SAMPLEVAR(Vector)` | Double | 標本分散(n-1):Double。n>=2 |
| `Fcc_SAMPLESTD(Vector)` | Double | 標本標準偏差:Double。n>=2 |

## AKRAND

乱数. [仕様と制限（ポルトガル語）](../libraries/AKRAND.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_SEED(Int)` | Int | シードを設定し、Int 0 を返す |
| `Fcc_RANDOM()` | Double | [0,1) の一様な Double |
| `Fcc_RANDINT(Int, Int)` | Int | [a,b] (両端を含む)の一様な Int。Int64 全域も可 |
| `Fcc_UNIFORM(Double, Double)` | Double | [a,b) の Double。等しければ a |
| `Fcc_NORMAL(Double, Double)` | Double | 正規乱数。偏差 >=0、0 なら平均を返す |
| `Fcc_SHUFFLE(Vector)` | Vector | シャッフルした新しいベクトル。元は変わらない |

## AKPROB

確率. [仕様と制限（ポルトガル語）](../libraries/AKPROB.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_FACTORIAL(Int)` | Int | 正確な Int64 階乗。0&lt;=n&lt;=20 |
| `Fcc_COMBINATION(Int, Int)` | Int | 正確な Int64 の C(n,k)、0&lt;=k&lt;=n。オーバーフローは拒否 |
| `Fcc_PERMUTATION(Int, Int)` | Int | 正確な Int64 の P(n,k)、0&lt;=k&lt;=n。オーバーフローは拒否 |
| `Fcc_BINOMIAL(Int, Int, Double)` | Double | 二項分布の P(X=k)、0&lt;=n&lt;=1000000、0&lt;=k&lt;=n、0&lt;=p&lt;=1 |
| `Fcc_POISSON(Double, Int)` | Double | ポアソン分布の P(X=k)、lambda>=0、0&lt;=k&lt;=1000000 |
| `Fcc_GAUSSIAN(Double, Double, Double)` | Double | 正規分布の密度(CDF ではない)、偏差>0 |

## AKCOMPLEX

複素数. [仕様と制限（ポルトガル語）](../libraries/AKCOMPLEX.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_COMPLEX(Double, Double)` | Complex | 複素数を作る |
| `Fcc_REAL(Complex)` | Double | 実部 |
| `Fcc_IMAG(Complex)` | Double | 虚部 |
| `Fcc_CABS(Complex)` | Double | 複素数の絶対値 |
| `Fcc_CARG(Complex)` | Double | 偏角(ラジアン) |
| `Fcc_CONJ(Complex)` | Complex | 共役 |
| `Fcc_CADD(Complex, Complex)` | Complex | 複素数の和 |
| `Fcc_CSUB(Complex, Complex)` | Complex | 複素数の差 |
| `Fcc_CMUL(Complex, Complex)` | Complex | 複素数の積 |
| `Fcc_CDIV(Complex, Complex)` | Complex | 複素数の商 |
| `Fcc_CSQRT(Complex)` | Complex | 複素平方根の主値 |
| `Fcc_CEXP(Complex)` | Complex | 複素指数関数 |
| `Fcc_CLOG(Complex)` | Complex | 複素対数の主値 |
| `Fcc_CSIN(Complex)` | Complex | 複素正弦 |
| `Fcc_CCOS(Complex)` | Complex | 複素余弦 |
| `Fcc_CPOW(Complex, Complex)` | Complex | 複素べき乗 |

## AKMAG

任意精度の厳密数. [仕様と制限（ポルトガル語）](../libraries/AKMAG.md).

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
| `Fcc_BIGDECIMAL(BigRat, Int)` | Str | 桁数を指定した小数。ちょうど半分は偶数へ丸める |
| `Fcc_RATNUM(BigRat)` | BigInt | 約分後の分子 |
| `Fcc_RATDEN(BigRat)` | BigInt | 約分後の正の分母 |
| `Fcc_BIGFIBONACCI(Int N)` | BigInt | フィボナッチ数列の正確な第 N 項(N は 0 から 23601) |
| `Fcc_BIGLCM(BigInt A, BigInt B)` | BigInt | 最小公倍数(負にならない)。ゼロを含む場合はゼロ |
| `Fcc_BIGISPRIME(BigInt N)` | Int | N が合成数または 2 未満なら 0、おそらく素数なら 1、証明済みの素数なら 2 |
| `Fcc_BIGNEXTPRIME(BigInt N)` | BigInt | N より大きい次の確率的素数 |
| `Fcc_BIGMODPOW(BigInt Base, BigInt Expoente, BigInt Modulo)` | BigInt | Base の Expoente 乗の剰余(0 から Modulo-1)。秘密鍵には使わないこと |
| `Fcc_BIGMODINV(BigInt N, BigInt Modulo)` | BigInt | 法における N の逆元(1 から Modulo-1)。互いに素であることが必要 |
| `Fcc_BIGSQRT(BigInt N)` | BigInt | 整数の平方根(切り捨て) |
| `Fcc_BIGCOMBINATION(Int N, Int K)` | BigInt | N 個から K 個を選ぶ組合せの正確な数(0&lt;=K&lt;=N) |
| `Fcc_BIGPERMUTATION(Int N, Int K)` | BigInt | N 個から K 個を選んで並べる順列の正確な数(0&lt;=K&lt;=N) |
| `Fcc_BIGCATALAN(Int N)` | BigInt | N 番目の正確なカタラン数(N は 0 から 8202) |

## AKFLUX

補間・微分・積分. [仕様と制限（ポルトガル語）](../libraries/AKFLUX.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_LAGRANGE(Vector X, Vector Y, Double XQ)` | Double | 2~256 点の大域多項式補間。外挿なし |
| `Fcc_INTERPLIN(Vector X, Vector Y, Double XQ)` | Double | 狭義単調増加な X での線形補間。外挿なし |
| `Fcc_DERIV(Str, Number, Number)` | Double | 中心差分による微分。Double(Double) 関数名をリテラルで渡す |
| `Fcc_SIMPSON(Str, Number, Number, Int)` | Double | 複合シンプソン則。Double(Double) 関数名をリテラルで渡す |
| `Fcc_TRAPEZOID(Str, Number, Number, Int)` | Double | 複合台形則。Double(Double) 関数名をリテラルで渡す |

## AKSTR

文字列と文字列リスト. [仕様と制限（ポルトガル語）](../libraries/AKSTR.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_STRLEN(Str Texto)` | Int | Unicode 文字数 |
| `Fcc_STRBYTES(Str Texto)` | Int | UTF-8 のバイト数 |
| `Fcc_STRVALID(Str Texto)` | Bool | テキストが有効な UTF-8 かどうか |
| `Fcc_STRCAT(Str A, Str B)` | Str | 2つのテキストを連結する |
| `Fcc_SUBSTR(Str Texto, Int Inicio, Int Quantidade)` | Str | テキストの一部。末尾で打ち切る |
| `Fcc_STRAT(Str Texto, Int Posicao)` | Char | 指定位置の文字(0 から) |
| `Fcc_STRFIND(Str Texto, Str Procurado, Int Inicio)` | Int | Inicio 以降で最初に現れる位置、または -1 |
| `Fcc_STRRFIND(Str Texto, Str Procurado)` | Int | 最後に現れる位置、または -1 |
| `Fcc_STRCOUNT(Str Texto, Str Procurado)` | Int | 重なりを除いた出現回数 |
| `Fcc_STRREPLACE(Str Texto, Str Antigo, Str Novo)` | Str | すべての出現を置き換える |
| `Fcc_UPPER(Str Texto)` | Str | 大文字にする。アクセント付き文字も対象 |
| `Fcc_LOWER(Str Texto)` | Str | 小文字にする。アクセント付き文字も対象 |
| `Fcc_TRIM(Str Texto)` | Str | 両端の空白を除く |
| `Fcc_LTRIM(Str Texto)` | Str | 先頭の空白を除く |
| `Fcc_RTRIM(Str Texto)` | Str | 末尾の空白を除く |
| `Fcc_SPLIT(Str Texto, Str Separador)` | StrList | テキストを分割する。空の区切りは1文字ごと |
| `Fcc_JOIN(StrList Lista, Str Separador)` | Str | リストの項目をつなぐ |
| `Fcc_LISTNEW()` | StrList | 空のテキストリスト |
| `Fcc_LISTLEN(StrList Lista)` | Int | 項目数 |
| `Fcc_LISTGET(StrList Lista, Int Indice)` | Str | リストの項目(0 から) |
| `Fcc_LISTSET(StrList Lista, Int Indice, Str Texto)` | Void | リストの項目を置き換える |
| `Fcc_LISTADD(StrList Lista, Str Texto)` | Void | 末尾に項目を追加する |
| `Fcc_STRCMP(Str A, Str B)` | Int | Unicode コード順で -1、0、1 |
| `Fcc_STRICMP(Str A, Str B)` | Int | 大文字と小文字を区別しない比較 |
| `Fcc_STARTSWITH(Str Texto, Str Prefixo)` | Bool | テキストが Prefixo で始まるかどうか |
| `Fcc_ENDSWITH(Str Texto, Str Sufixo)` | Bool | テキストが Sufixo で終わるかどうか |
| `Fcc_STRREPEAT(Str Texto, Int Vezes)` | Str | テキストを繰り返す |
| `Fcc_STRREVERSE(Str Texto)` | Str | 文字の順序を逆にする |

## AKCONVERT

変換. [仕様と制限（ポルトガル語）](../libraries/AKCONVERT.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_CANINT(Str Texto, Int Base)` | Bool | テキストがその基数で有効な Int かどうか |
| `Fcc_PARSEINT(Str Texto, Int Base)` | Int | 2~36 進のテキストを Int に変換。接頭辞 0x、0b、0o は任意 |
| `Fcc_CANDOUBLE(Str Texto)` | Bool | Double(テキスト) が可能かどうか |
| `Fcc_TOBASE(Int Valor, Int Base)` | Str | 符号付き Int を 2~36 進で表す |
| `Fcc_TOHEX(Int Valor, Int Digitos)` | Str | 64ビットの16進表記。Digitos 桁まで0で埋める |
| `Fcc_TOBIN(Int Valor, Int Digitos)` | Str | 64ビットの2進表記。Digitos 桁まで0で埋める |
| `Fcc_TOOCT(Int Valor, Int Digitos)` | Str | 64ビットの8進表記。Digitos 桁まで0で埋める |
| `Fcc_CANBOOL(Str Texto)` | Bool | テキストが TRUE、FALSE、true、false、1、0 のいずれかどうか |
| `Fcc_PARSEBOOL(Str Texto)` | Bool | テキストを Bool に変換 |
| `Fcc_BOOLSTR(Bool Valor)` | Str | TRUE または FALSE |
| `Fcc_FITSINT(Double Valor)` | Bool | Double が整数で Int に収まるかどうか |
| `Fcc_FITSBYTE(Int Valor)` | Bool | Int が Byte に収まるかどうか |
| `Fcc_FITSCHAR(Int Valor)` | Bool | Int が Unicode 文字かどうか |
| `Fcc_ISEXACT(Int Valor)` | Bool | Int が損失なく Double に収まるかどうか |
| `Fcc_ROUNDINT(Double Valor)` | Int | 最も近い Int。半分は0から遠い方へ |
| `Fcc_CLAMP(Int Valor, Int Minimo, Int Maximo)` | Int | 値を範囲内に収める |
| `Fcc_DOUBLESTR(Double Valor, Int Digitos)` | Str | 有効桁数 Digitos のテキスト。0 なら値を復元できる最短表記 |
| `Fcc_DOUBLEBITS(Double Valor)` | Int | Double の IEEE 754 64ビット |
| `Fcc_BITSDOUBLE(Int Bits)` | Double | 指定した64ビットをもつ Double |

## AKFORMAT

書式設定. [仕様と制限（ポルトガル語）](../libraries/AKFORMAT.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_FMTFIXED(Double Valor, Int Casas)` | Str | 小数桁数を固定した数値 |
| `Fcc_FMTSCI(Double Valor, Int Casas)` | Str | 指数表記 |
| `Fcc_FMTINT(Int Valor, Str Milhar)` | Str | 桁区切り付きの Int |
| `Fcc_FMTNUM(Double Valor, Int Casas, Str Decimal, Str Milhar)` | Str | 指定した区切り文字の数値 |
| `Fcc_FMTPERCENT(Double Fracao, Int Casas)` | Str | 百分率。0.125 を1桁で表すと 12.5% |
| `Fcc_FMTMONEY(Int Centavos, Str Simbolo, Str Decimal, Str Milhar)` | Str | セント単位の正確な金額 |
| `Fcc_PADLEFT(Str Texto, Int Largura, Str Caractere)` | Str | 右寄せ。先頭を埋める |
| `Fcc_PADRIGHT(Str Texto, Int Largura, Str Caractere)` | Str | 左寄せ。末尾を埋める |
| `Fcc_CENTER(Str Texto, Int Largura, Str Caractere)` | Str | テキストを中央に置く |
| `Fcc_ZEROFILL(Int Valor, Int Digitos)` | Str | 先頭を0で埋めた Int |

## AKTIME

日付と時刻. [仕様と制限（ポルトガル語）](../libraries/AKTIME.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_NOW()` | Int | 現在時刻(Unix 秒) |
| `Fcc_NOWMS()` | Int | 現在時刻(Unix ミリ秒) |
| `Fcc_MONOTONIC()` | Int | 間隔測定用の単調増加クロック(ナノ秒) |
| `Fcc_DATEUTC(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | UTC 日付の時刻 |
| `Fcc_DATELOCAL(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | ローカル時間帯の日付の時刻 |
| `Fcc_TIMEPART(Int Instante, Str Parte, Bool Utc)` | Int | year、month、day、hour、minute、second、weekday(0 は日曜)、yearday |
| `Fcc_TIMEFORMAT(Int Instante, Str Formato, Bool Utc)` | Str | %Y %m %d %H %M %S %j %w %z による書式化 |
| `Fcc_TIMEISO(Int Instante)` | Str | UTC の ISO 8601 テキスト |
| `Fcc_TIMEVALID(Str Texto, Str Formato)` | Bool | テキストがその書式で有効な日付かどうか |
| `Fcc_TIMEPARSE(Str Texto, Str Formato, Bool Utc)` | Int | %Y %m %d %H %M %S %z のテキストから時刻を得る |
| `Fcc_TIMEDIFF(Int Fim, Int Inicio)` | Int | 秒数の差 |
| `Fcc_DAYDIFF(Int Fim, Int Inicio)` | Int | UTC 暦日での差 |
| `Fcc_ADDDAYS(Int Instante, Int Dias)` | Int | 24時間単位の日数を加える |
| `Fcc_ADDMONTHS(Int Instante, Int Meses)` | Int | UTC で月数を加える。日は月末で打ち切る |
| `Fcc_ISLEAP(Int Ano)` | Bool | うるう年かどうか |
| `Fcc_DAYSINMONTH(Int Ano, Int Mes)` | Int | 月の日数 |
| `Fcc_UTCOFFSET(Int Instante)` | Int | ローカル時間帯と UTC の差(秒) |
| `Fcc_SLEEP(Int Milissegundos)` | Void | プログラムを一時停止する |

## AKJSON

JSON. [仕様と制限（ポルトガル語）](../libraries/AKJSON.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_JSONPARSE(Str Texto)` | Json | テキストの文書。無効なら NULL |
| `Fcc_JSONVALID(Str Texto)` | Bool | テキストが有効な JSON かどうか |
| `Fcc_JSONERR()` | Str | 直前の失敗の行、列、理由 |
| `Fcc_JSONSTR(Json Documento)` | Str | 詰めた JSON テキスト |
| `Fcc_JSONPRETTY(Json Documento, Int Recuo)` | Str | 字下げした JSON テキスト |
| `Fcc_JSONOBJECT()` | Json | 空のオブジェクト |
| `Fcc_JSONARRAY()` | Json | 空の配列 |
| `Fcc_JSONNULL()` | Json | null 値 |
| `Fcc_JSONFROMSTR(Str Texto)` | Json | テキスト値 |
| `Fcc_JSONFROMINT(Int Valor)` | Json | 整数値 |
| `Fcc_JSONFROMDOUBLE(Double Valor)` | Json | 有限の実数値 |
| `Fcc_JSONFROMBOOL(Bool Valor)` | Json | 真偽値 |
| `Fcc_JSONTYPE(Json Valor)` | Str | null、bool、int、double、string、array、object のいずれか |
| `Fcc_JSONISNULL(Json Valor)` | Bool | null または存在しないかどうか |
| `Fcc_JSONTEXT(Json Valor)` | Str | テキストの内容 |
| `Fcc_JSONINT(Json Valor)` | Int | 整数の内容 |
| `Fcc_JSONDOUBLE(Json Valor)` | Double | 数値の内容 |
| `Fcc_JSONBOOL(Json Valor)` | Bool | 真偽値の内容 |
| `Fcc_JSONLEN(Json Valor)` | Int | 項目またはプロパティの数 |
| `Fcc_JSONHAS(Json Objeto, Str Nome)` | Bool | プロパティが存在するかどうか |
| `Fcc_JSONGET(Json Objeto, Str Nome)` | Json | プロパティの複製。なければ NULL |
| `Fcc_JSONAT(Json Array, Int Indice)` | Json | 項目の複製 |
| `Fcc_JSONKEY(Json Objeto, Int Indice)` | Str | 指定位置のプロパティ名 |
| `Fcc_JSONFIND(Json Documento, Str Caminho)` | Json | パス /名前/0(RFC 6901)が示す部分の複製、または NULL |
| `Fcc_JSONSET(Json Objeto, Str Nome, Json Valor)` | Void | プロパティを作成または変更する |
| `Fcc_JSONDELETE(Json Objeto, Str Nome)` | Bool | プロパティを削除する |
| `Fcc_JSONPUSH(Json Array, Json Valor)` | Void | 末尾に項目を追加する |
| `Fcc_JSONPUT(Json Array, Int Indice, Json Valor)` | Void | 項目を置き換える |
| `Fcc_JSONREMOVE(Json Array, Int Indice)` | Void | 項目を削除する |
| `Fcc_JSONEQUAL(Json A, Json B)` | Bool | 値を比較する。プロパティの順序は問わない |
| `Fcc_JSONREAD(Str Caminho)` | Json | 文書を読む。失敗時は NULL |
| `Fcc_JSONWRITE(Json Documento, Str Caminho)` | Bool | 字下げして文書を保存する |

## AKCSV

CSV テーブル. [仕様と制限（ポルトガル語）](../libraries/AKCSV.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_CSVPARSE(Str Texto, Str Separador, Bool Cabecalho)` | Csv | テキストの表。無効なら NULL |
| `Fcc_CSVREAD(Str Caminho, Str Separador, Bool Cabecalho)` | Csv | 表を読む。失敗時は NULL |
| `Fcc_CSVERR()` | Str | 直前の失敗の行と理由 |
| `Fcc_CSVNEW(Int Colunas)` | Csv | 空の表 |
| `Fcc_CSVSTR(Csv Tabela, Str Separador)` | Str | CSV テキスト。必要な箇所に引用符を付ける |
| `Fcc_CSVWRITE(Csv Tabela, Str Caminho, Str Separador)` | Bool | 表を保存する |
| `Fcc_CSVROWS(Csv Tabela)` | Int | 見出しを除く行数 |
| `Fcc_CSVCOLS(Csv Tabela)` | Int | 列数 |
| `Fcc_CSVADDROW(Csv Tabela)` | Void | 空の行を追加する |
| `Fcc_CSVCELL(Csv Tabela, Int Linha, Int Coluna)` | Str | セルのテキスト |
| `Fcc_CSVSETCELL(Csv Tabela, Int Linha, Int Coluna, Str Texto)` | Void | セルを変更する |
| `Fcc_CSVHEADER(Csv Tabela, Int Coluna)` | Str | 列の名前 |
| `Fcc_CSVSETHEADER(Csv Tabela, Int Coluna, Str Nome)` | Void | 列の名前を変更する |
| `Fcc_CSVCOLUMN(Csv Tabela, Str Nome)` | Int | その名前の列の位置、または -1 |
| `Fcc_CSVINT(Csv Tabela, Int Linha, Int Coluna)` | Int | セルを Int として得る |
| `Fcc_CSVDOUBLE(Csv Tabela, Int Linha, Int Coluna)` | Double | セルを Double として得る |
| `Fcc_CSVVECTOR(Csv Tabela, Int Coluna)` | Vector | 数値列を Vector として得る(AKSTAT 用) |

## AKSYS

オペレーティングシステム. [仕様と制限（ポルトガル語）](../libraries/AKSYS.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_OSNAME()` | Str | オペレーティングシステム名 |
| `Fcc_OSVERSION()` | Str | カーネルのバージョン |
| `Fcc_OSARCH()` | Str | マシンのアーキテクチャ |
| `Fcc_HOSTNAME()` | Str | マシン名 |
| `Fcc_CPUCOUNT()` | Int | 有効なプロセッサ数 |
| `Fcc_PAGESIZE()` | Int | メモリページのバイト数 |
| `Fcc_MEMTOTAL()` | Int | マシンのメモリ量(バイト) |
| `Fcc_MEMFREE()` | Int | 利用可能なメモリ量(バイト) |
| `Fcc_MEMUSED()` | Int | プログラムのメモリ量(バイト) |
| `Fcc_DISKFREE(Str Caminho)` | Int | パスのディスクの空き容量(バイト)、または -1 |
| `Fcc_UPTIME()` | Int | マシン起動からの秒数 |
| `Fcc_CPUTIME()` | Double | プログラムが使った CPU 秒数 |
| `Fcc_PID()` | Int | プロセス番号 |
| `Fcc_PARENTPID()` | Int | 親プロセス番号 |
| `Fcc_USERID()` | Int | ユーザー番号 |
| `Fcc_PROGRAMPATH()` | Str | プログラムのパス |
| `Fcc_ARGCOUNT()` | Int | プログラム名を除く引数の数 |
| `Fcc_ARG(Int Indice)` | Str | 指定位置の引数(0 から) |
| `Fcc_HASENV(Str Nome)` | Bool | 環境変数が存在するかどうか |
| `Fcc_ENV(Str Nome)` | Str | 環境変数、または空のテキスト |
| `Fcc_SETENV(Str Nome, Str Valor)` | Bool | このプログラム内だけで変数を変更する |
| `Fcc_CWD()` | Str | 現在のフォルダー |
| `Fcc_CHDIR(Str Caminho)` | Bool | 現在のフォルダーを変更する |
| `Fcc_SYSERR()` | Str | 直前の失敗理由 |

## AKGEOMATH

幾何学. [仕様と制限（ポルトガル語）](../libraries/AKGEOMATH.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_DEG2RAD(Double Graus)` | Double | 度からラジアンへ |
| `Fcc_RAD2DEG(Double Radianos)` | Double | ラジアンから度へ |
| `Fcc_WRAPANGLE(Double Angulo)` | Double | -PI~PI に直した同じ角度 |
| `Fcc_POINT2(Double X, Double Y)` | Vector | 平面上の点 |
| `Fcc_POINT3(Double X, Double Y, Double Z)` | Vector | 空間上の点 |
| `Fcc_DISTANCE(Vector A, Vector B)` | Double | 点間の距離 |
| `Fcc_MIDPOINT(Vector A, Vector B)` | Vector | 中点 |
| `Fcc_ANGLEBETWEEN(Vector U, Vector V)` | Double | 2つのベクトルのなす角(0~PI) |
| `Fcc_LINEDIST(Vector Ponto, Vector A, Vector B)` | Double | A と B を通る直線までの距離 |
| `Fcc_SEGMENTDIST(Vector Ponto, Vector A, Vector B)` | Double | 線分 AB までの距離 |
| `Fcc_PLANE(Vector A, Vector B, Vector C)` | Vector | 3点を通る平面:単位法線とオフセット |
| `Fcc_PLANEDIST(Vector Ponto, Vector Plano)` | Double | 平面までの距離 |
| `Fcc_LINEPLANE(Vector A, Vector B, Vector Plano)` | Vector | 直線と平面の交点 |
| `Fcc_PARALLEL(Vector U, Vector V)` | Bool | ベクトルが平行かどうか |
| `Fcc_LINECROSS(Vector A, Vector B, Vector C, Vector D)` | Vector | 平面上の直線 AB と CD の交点 |
| `Fcc_SEGMENTCROSS(Vector A, Vector B, Vector C, Vector D)` | Bool | 線分 AB と CD が接するかどうか |
| `Fcc_CIRCLEHITS(Vector A, Vector B, Vector Centro, Double Raio)` | Int | 直線と円または球の交点の数 |
| `Fcc_LINECIRCLE(Vector A, Vector B, Vector Centro, Double Raio)` | Matrix | 直線と円または球の交点(1行に1つ) |
| `Fcc_CIRCLEAREA(Double Raio)` | Double | 円の面積 |
| `Fcc_CIRCLELENGTH(Double Raio)` | Double | 円周の長さ |
| `Fcc_SECTORAREA(Double Raio, Double Angulo)` | Double | 扇形の面積 |
| `Fcc_ELLIPSEAREA(Double SemieixoA, Double SemieixoB)` | Double | 楕円の面積 |
| `Fcc_TRAPAREA(Double BaseMaior, Double BaseMenor, Double Altura)` | Double | 台形の面積 |
| `Fcc_HERON(Double A, Double B, Double C)` | Double | 3辺から求める三角形の面積 |
| `Fcc_TRIANGLEAREA(Vector A, Vector B, Vector C)` | Double | 頂点から求める三角形の面積 |
| `Fcc_POLYGONAREA(Matrix Vertices)` | Double | 単純多角形の面積(1行に1頂点) |
| `Fcc_POLYGONLENGTH(Matrix Vertices)` | Double | 多角形の周囲の長さ |
| `Fcc_POLYGONCENTER(Matrix Vertices)` | Vector | 多角形の重心 |
| `Fcc_INPOLYGON(Matrix Vertices, Vector Ponto)` | Bool | 点が多角形の内部または辺上にあるかどうか |
| `Fcc_SPHEREAREA(Double Raio)` | Double | 球の表面積 |
| `Fcc_SPHEREVOLUME(Double Raio)` | Double | 球の体積 |
| `Fcc_CYLINDERAREA(Double Raio, Double Altura)` | Double | 円柱の全表面積 |
| `Fcc_CYLINDERVOLUME(Double Raio, Double Altura)` | Double | 円柱の体積 |
| `Fcc_CONEAREA(Double Raio, Double Altura)` | Double | 円錐の全表面積 |
| `Fcc_CONEVOLUME(Double Raio, Double Altura)` | Double | 円錐の体積 |
| `Fcc_BOXAREA(Double A, Double B, Double C)` | Double | 直方体の表面積 |
| `Fcc_BOXVOLUME(Double A, Double B, Double C)` | Double | 直方体の体積 |
| `Fcc_PYRAMIDVOLUME(Double AreaBase, Double Altura)` | Double | 角錐の体積 |
| `Fcc_TETRAVOLUME(Vector A, Vector B, Vector C, Vector D)` | Double | 四面体の体積 |
| `Fcc_TORUSVOLUME(Double RaioMaior, Double RaioTubo)` | Double | トーラスの体積 |
| `Fcc_POLAR2CART(Double R, Double Teta)` | Vector | 極座標から直交座標へ |
| `Fcc_CART2POLAR(Double X, Double Y)` | Vector | 直交座標から極座標へ |
| `Fcc_SPHERE2CART(Double R, Double Polar, Double Azimute)` | Vector | 球座標から直交座標へ。極角は z 軸から測る |
| `Fcc_CART2SPHERE(Double X, Double Y, Double Z)` | Vector | 直交座標から球座標へ |
| `Fcc_CYL2CART(Double R, Double Teta, Double Z)` | Vector | 円柱座標から直交座標へ |
| `Fcc_CART2CYL(Double X, Double Y, Double Z)` | Vector | 直交座標から円柱座標へ |
| `Fcc_ROT2(Double Angulo)` | Matrix | 平面の回転 |
| `Fcc_ROTX(Double Angulo)` | Matrix | x 軸まわりの回転 |
| `Fcc_ROTY(Double Angulo)` | Matrix | y 軸まわりの回転 |
| `Fcc_ROTZ(Double Angulo)` | Matrix | z 軸まわりの回転 |
| `Fcc_ROTAXIS(Vector Eixo, Double Angulo)` | Matrix | 任意の軸まわりの回転 |
| `Fcc_ROTEULER(Double Guinada, Double Arfagem, Double Rolagem)` | Matrix | 回転 Rz Ry Rx |
| `Fcc_SCALEMATRIX(Double X, Double Y, Double Z)` | Matrix | 軸ごとの拡大縮小 |
| `Fcc_AFFINE(Matrix Matriz, Vector Translacao)` | Matrix | 4x4 変換:3x3 行列の後に平行移動 |
| `Fcc_TRANSFORM(Matrix Matriz, Vector Ponto)` | Vector | 2x2、3x3、4x4 の変換を適用する |
| `Fcc_QUATAXIS(Vector Eixo, Double Angulo)` | Vector | 回転の四元数 [w, x, y, z] |
| `Fcc_QUATMUL(Vector P, Vector Q)` | Vector | 四元数の積:先に Q、次に P |
| `Fcc_QUATROTATE(Vector Quaternion, Vector Ponto)` | Vector | 点を回転する |

## AKUNIT

計量単位. [仕様と制限（ポルトガル語）](../libraries/AKUNIT.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_UNITCONVERT(Double Valor, Str De, Str Para)` | Double | 同じ量の単位どうしを変換する |
| `Fcc_UNITCOMPATIBLE(Str A, Str B)` | Bool | 単位が同じ量を表すかどうか |
| `Fcc_UNITVALID(Str Unidade)` | Bool | 単位が認識されるかどうか |
| `Fcc_UNITFACTOR(Str Unidade)` | Double | 単位の SI での値 |
| `Fcc_UNITDIMENSION(Str Unidade)` | Str | m*kg*s^-2 のような SI 基本単位 |
| `Fcc_UNITERR()` | Str | 直前の無効な単位の理由 |

## AKPHYS

物理学. [仕様と制限（ポルトガル語）](../libraries/AKPHYS.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_PHYSCONST(Str Nome)` | Double | CODATA 2022 の定数:c, G, h, hbar, k, e, NA, R, F, eps0, mu0, sigma, wien, me, mp, mn, u, a0, Rinf, alpha, g, atm |
| `Fcc_POSITIONAT(Double X0, Double V0, Double A, Double T)` | Double | 等加速度運動の位置 |
| `Fcc_VELOCITYAT(Double V0, Double A, Double T)` | Double | 等加速度運動の速度 |
| `Fcc_TORRICELLI(Double V0, Double A, Double Deslocamento)` | Double | 変位後の速さ |
| `Fcc_LAUNCHRANGE(Double V, Double Angulo, Double G)` | Double | 空気抵抗なしの投射の到達距離 |
| `Fcc_LAUNCHHEIGHT(Double V, Double Angulo, Double G)` | Double | 投射の最高点 |
| `Fcc_LAUNCHTIME(Double V, Double Angulo, Double G)` | Double | 投射の飛行時間 |
| `Fcc_LAUNCHAT(Double V, Double Angulo, Double G, Double T)` | Vector | 投射の位置 [x, y] |
| `Fcc_FORCE(Double Massa, Double Aceleracao)` | Double | 合力。重力加速度なら重さ |
| `Fcc_FRICTION(Double Coeficiente, Double Normal)` | Double | 摩擦力 |
| `Fcc_INCLINE(Double Angulo, Double Atrito, Double G)` | Double | 斜面上の加速度 |
| `Fcc_MOMENTUM(Double Massa, Double Velocidade)` | Double | 運動量 |
| `Fcc_SPRINGFORCE(Double K, Double Deformacao)` | Double | ばねの力 |
| `Fcc_DRAG(Double Densidade, Double Velocidade, Double Coeficiente, Double Area)` | Double | 二乗則の抗力 |
| `Fcc_TERMINALSPEED(Double Massa, Double G, Double Densidade, Double Coeficiente, Double Area)` | Double | 終端速度 |
| `Fcc_ELASTIC(Double M1, Double V1, Double M2, Double V2)` | Vector | 弾性衝突後の速度 |
| `Fcc_INELASTIC(Double M1, Double V1, Double M2, Double V2)` | Double | 完全非弾性衝突後の速度 |
| `Fcc_KINETIC(Double Massa, Double Velocidade)` | Double | 運動エネルギー |
| `Fcc_POTENTIAL(Double Massa, Double G, Double Altura)` | Double | 重力による位置エネルギー |
| `Fcc_SPRINGENERGY(Double K, Double Deformacao)` | Double | 弾性エネルギー |
| `Fcc_MASSENERGY(Double Massa)` | Double | 静止エネルギー |
| `Fcc_WORK(Double Forca, Double Deslocamento, Double Angulo)` | Double | 仕事 |
| `Fcc_POWER(Double Trabalho, Double Tempo)` | Double | 平均仕事率 |
| `Fcc_GRAVITY(Double M1, Double M2, Double Distancia)` | Double | 万有引力 |
| `Fcc_GRAVFIELD(Double Massa, Double Distancia)` | Double | 重力場 |
| `Fcc_GRAVENERGY(Double M1, Double M2, Double Distancia)` | Double | 2つの質量の間の位置エネルギー |
| `Fcc_CENTRIPETAL(Double Velocidade, Double Raio)` | Double | 向心加速度 |
| `Fcc_ANGULARSPEED(Double Periodo)` | Double | 角速度 |
| `Fcc_SPRINGPERIOD(Double Massa, Double K)` | Double | 振動子の周期 |
| `Fcc_PENDULUMPERIOD(Double Comprimento, Double G)` | Double | 微小振動での振り子の周期 |
| `Fcc_HYDROSTATIC(Double P0, Double Densidade, Double G, Double Profundidade)` | Double | 液体中の圧力 |
| `Fcc_BUOYANCY(Double Densidade, Double Volume, Double G)` | Double | 浮力 |
| `Fcc_IDEALGAS(Double Mols, Double Temperatura, Double Volume)` | Double | 理想気体の圧力 |
| `Fcc_HEAT(Double Massa, Double CalorEspecifico, Double Variacao)` | Double | 顕熱 |
| `Fcc_EXPANSION(Double Comprimento, Double Coeficiente, Double Variacao)` | Double | 熱膨張後の長さ |
| `Fcc_CARNOT(Double Quente, Double Fria)` | Double | 絶対温度間の最大効率 |
| `Fcc_CONDUCTION(Double Condutividade, Double Area, Double Variacao, Double Espessura)` | Double | 熱流量 |
| `Fcc_RADIATION(Double Emissividade, Double Area, Double Temperatura)` | Double | 放射パワー |
| `Fcc_GASSPEED(Double Temperatura, Double MassaMolar)` | Double | 二乗平均速度 |
| `Fcc_ADIABATIC(Double P1, Double V1, Double V2, Double Gama)` | Double | 断熱変化後の圧力 |
| `Fcc_ISOTHERMALWORK(Double Mols, Double Temperatura, Double V1, Double V2)` | Double | 等温変化で気体がする仕事 |
| `Fcc_ENTROPY(Double Calor, Double Temperatura)` | Double | エントロピー変化 |
| `Fcc_COULOMB(Double Q1, Double Q2, Double Distancia)` | Double | 電気力。反発が正 |
| `Fcc_ELECTRICFIELD(Double Carga, Double Distancia)` | Double | 電場 |
| `Fcc_ELECTRICPOTENTIAL(Double Carga, Double Distancia)` | Double | 電位 |
| `Fcc_OHM(Double Resistencia, Double Corrente)` | Double | 電圧 |
| `Fcc_JOULE(Double Resistencia, Double Corrente)` | Double | 消費電力 |
| `Fcc_RSERIES(Vector Resistencias)` | Double | 直列抵抗 |
| `Fcc_RPARALLEL(Vector Resistencias)` | Double | 並列抵抗 |
| `Fcc_CAPENERGY(Double Capacitancia, Double Tensao)` | Double | コンデンサーのエネルギー |
| `Fcc_PLATECAP(Double Permissividade, Double Area, Double Distancia)` | Double | 平行板の静電容量 |
| `Fcc_CAPCHARGE(Double R, Double C, Double Tensao, Double T)` | Double | 充電中のコンデンサーの電圧 |
| `Fcc_WIREFIELD(Double Corrente, Double Distancia)` | Double | 直線電流の磁場 |
| `Fcc_SOLENOIDFIELD(Double EspirasPorMetro, Double Corrente)` | Double | ソレノイドの磁場 |
| `Fcc_FARADAY(Double Espiras, Double VariacaoFluxo, Double Tempo)` | Double | 誘導起電力 |
| `Fcc_LORENTZ(Double Carga, Vector E, Vector V, Vector B)` | Vector | 電荷が受ける力 |
| `Fcc_PHOTON(Double Frequencia)` | Double | 光子のエネルギー |
| `Fcc_WAVELENGTH(Double Velocidade, Double Frequencia)` | Double | 波長 |
| `Fcc_LORENTZFACTOR(Double Velocidade)` | Double | ローレンツ因子 |

## AKASTRO

天文学. [仕様と制限（ポルトガル語）](../libraries/AKASTRO.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_BODYGM(Str Corpo)` | Double | 重力パラメーター:sol、mercurio、venus、terra、lua、marte、jupiter、saturno、urano、netuno |
| `Fcc_BODYMASS(Str Corpo)` | Double | 質量 |
| `Fcc_BODYRADIUS(Str Corpo)` | Double | 平均半径 |
| `Fcc_BODYAXIS(Str Corpo)` | Double | 軌道長半径 |
| `Fcc_PARALLAX(Double Segundos)` | Double | 年周視差(秒角)から求めた距離(パーセク) |
| `Fcc_MAGDIST(Double Aparente, Double Absoluta)` | Double | 等級から求めた距離(パーセク) |
| `Fcc_ABSMAG(Double Aparente, Double Parsecs)` | Double | 絶対等級 |
| `Fcc_REDSHIFTSPEED(Double Z)` | Double | 相対論的な視線速度 |
| `Fcc_ORBITPERIOD(Double Semieixo, Double GM)` | Double | 公転周期 |
| `Fcc_ORBITSPEED(Double Raio, Double GM)` | Double | 円軌道の速度 |
| `Fcc_ESCAPESPEED(Double Raio, Double GM)` | Double | 脱出速度 |
| `Fcc_VISVIVA(Double Raio, Double Semieixo, Double GM)` | Double | 軌道上の一点での速度 |
| `Fcc_ORBITAXIS(Double Periodo, Double GM)` | Double | 周期から求めた軌道長半径 |
| `Fcc_PERIAPSIS(Double Semieixo, Double Excentricidade)` | Double | 近点距離 |
| `Fcc_APOAPSIS(Double Semieixo, Double Excentricidade)` | Double | 遠点距離 |
| `Fcc_SYNODIC(Double T1, Double T2)` | Double | 会合周期 |
| `Fcc_HILL(Double Semieixo, Double Excentricidade, Double Massa, Double MassaCentral)` | Double | ヒル球の半径 |
| `Fcc_ROCHE(Double Raio, Double Densidade, Double DensidadeSatelite)` | Double | 剛体衛星のロッシュ限界 |
| `Fcc_SCHWARZSCHILD(Double Massa)` | Double | シュワルツシルト半径 |
| `Fcc_KEPLER(Double AnomaliaMedia, Double Excentricidade)` | Double | 離心近点角 |
| `Fcc_TRUEANOMALY(Double AnomaliaExcentrica, Double Excentricidade)` | Double | 真近点角 |
| `Fcc_MEANANOMALY(Double Tempo, Double Periodo)` | Double | 近点通過からの平均近点角 |
| `Fcc_ORBITRADIUS(Double Semieixo, Double Excentricidade, Double AnomaliaVerdadeira)` | Double | 焦点までの距離 |
| `Fcc_HOHMANN(Double R1, Double R2, Double GM)` | Vector | 2回の速度変化と遷移時間 |
| `Fcc_ORBITSTATE(Vector Elementos, Double GM)` | Vector | [a, e, i, 昇交点, 引数, 近点角] から求めた位置と速度 |
| `Fcc_ORBITELEMENTS(Vector Estado, Double GM)` | Vector | 位置と速度から求めた軌道要素 |
| `Fcc_JULIANDATE(Double SegundosUnix)` | Double | ユリウス日 |
| `Fcc_SIDEREAL(Double DataJuliana, Double Longitude)` | Double | 地方平均恒星時(ラジアン) |
| `Fcc_EQ2ECL(Double Ascensao, Double Declinacao)` | Vector | 赤道座標から黄道座標へ(J2000) |
| `Fcc_ECL2EQ(Double Longitude, Double Latitude)` | Vector | 黄道座標から赤道座標へ(J2000) |
| `Fcc_EQ2GAL(Double Ascensao, Double Declinacao)` | Vector | 赤道座標から銀河座標へ |
| `Fcc_GAL2EQ(Double Longitude, Double Latitude)` | Vector | 銀河座標から赤道座標へ |
| `Fcc_EQ2HOR(Double Ascensao, Double Declinacao, Double Latitude, Double TempoSideral)` | Vector | 北から東へ測った方位角と高度 |
| `Fcc_HOR2EQ(Double Azimute, Double Altura, Double Latitude, Double TempoSideral)` | Vector | 赤経と赤緯 |
| `Fcc_SKYDIST(Double A1, Double D1, Double A2, Double D2)` | Double | 角距離 |
| `Fcc_HMS2RAD(Double Horas, Double Minutos, Double Segundos)` | Double | 赤経をラジアンにする |
| `Fcc_DMS2RAD(Double Graus, Double Minutos, Double Segundos)` | Double | 角度をラジアンにする。符号は度のもの |

## AKOPT

最適化. [仕様と制限（ポルトガル語）](../libraries/AKOPT.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_MINIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | ブレント法による区間内の最小値 |
| `Fcc_MAXIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | ブレント法による区間内の最大値 |
| `Fcc_GOLDEN(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | 黄金分割法による区間内の最小値 |
| `Fcc_MINIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | 導関数なしのネルダー・ミード法による最小値 |
| `Fcc_MAXIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | 導関数なしのネルダー・ミード法による最大値 |
| `Fcc_GRADMIN(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | 数値勾配を使う BFGS 法による最小値 |
| `Fcc_GRADMINWITH(FBACK Double(Vector) Funcao, FBACK Vector(Vector) Gradiente, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | プログラムが与える勾配を使う BFGS 法による最小値 |
| `Fcc_GRADIENT(FBACK Double(Vector) Funcao, Vector Ponto)` | Vector | 数値勾配 |
| `Fcc_OPTCONVERGED()` | Bool | 直前の探索が許容誤差に達したかどうか |
| `Fcc_OPTITER()` | Int | 直前の探索の反復回数 |
| `Fcc_OPTVALUE()` | Double | 見つかった点での関数値 |
| `Fcc_OPTSTATUS()` | Str | 直前の探索が終わった理由 |

## AKODE

微分方程式. [仕様と制限（ポルトガル語）](../libraries/AKODE.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_ODEEULER(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | オイラー法による T1 での解 |
| `Fcc_ODEHEUN(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | 改良オイラー法による T1 での解 |
| `Fcc_ODERK4(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | 4次ルンゲ・クッタ法による T1 での解 |
| `Fcc_ODEEULERSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | オイラー法で連立系を解く |
| `Fcc_ODEHEUNSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | 改良オイラー法で連立系を解く |
| `Fcc_ODERK4SYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | 4次ルンゲ・クッタ法で連立系を解く |
| `Fcc_ODEPATH(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Matrix | ルンゲ・クッタ法による軌跡。各行に t と状態 |
| `Fcc_ODEADAPT(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Double Tolerancia, Int Limite)` | Vector | 自動刻み幅で連立系を解く(Dormand-Prince 5(4)) |
| `Fcc_ODESTEPS()` | Int | 直前の解で採用したステップ数 |
| `Fcc_ODEREFUSED()` | Int | 直前の適応解でやり直したステップ数 |

## AKFFT

フーリエ変換. [仕様と制限（ポルトガル語）](../libraries/AKFFT.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_FFT(Vector Sinal)` | Matrix | 最大4096サンプルの実信号のスペクトル |
| `Fcc_FFTCOMPLEX(Matrix Sinal)` | Matrix | 2列で表した複素信号のスペクトル |
| `Fcc_IFFT(Matrix Espectro)` | Matrix | 逆変換(2列) |
| `Fcc_IFFTREAL(Matrix Espectro)` | Vector | スペクトルから得た実信号 |
| `Fcc_DFT(Vector Sinal)` | Matrix | 定義どおりに計算したスペクトル |
| `Fcc_MAGNITUDE(Matrix Espectro)` | Vector | 各周波数の大きさ |
| `Fcc_PHASE(Matrix Espectro)` | Vector | 各周波数の位相(ラジアン) |
| `Fcc_POWERSPECTRUM(Matrix Espectro)` | Vector | 大きさの2乗を N で割った値 |
| `Fcc_FFTFREQ(Int Amostras, Double Taxa)` | Vector | スペクトル各行の周波数 |
| `Fcc_FFTSHIFT(Matrix Espectro)` | Matrix | 周波数0を中央に移す |
| `Fcc_FFTBIN(Matrix Espectro, Int Indice)` | Complex | その周波数の Complex 値 |
| `Fcc_FFTSETBIN(Matrix Espectro, Int Indice, Complex Valor)` | Void | その周波数の値を変更する |

## AKSIGNAL

信号とフィルター. [仕様と制限（ポルトガル語）](../libraries/AKSIGNAL.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_SINEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | 正弦波 |
| `Fcc_SQUAREWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | 方形波 |
| `Fcc_SAWWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | のこぎり波 |
| `Fcc_TRIANGLEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | 三角波 |
| `Fcc_CHIRP(Int Amostras, Double F0, Double F1, Double Taxa)` | Vector | 周波数が F0 から F1 へ上がる正弦波 |
| `Fcc_SAMPLE(FBACK Double(Double) Funcao, Double T0, Double Taxa, Int Amostras)` | Vector | プログラムの関数の標本 |
| `Fcc_PEAK(Vector Sinal)` | Double | 絶対値の最大 |
| `Fcc_NORMALIZE(Vector Sinal)` | Vector | ピークを1にした信号 |
| `Fcc_REMOVEMEAN(Vector Sinal)` | Vector | 平均を0にした信号 |
| `Fcc_ENERGY(Vector Sinal)` | Double | 2乗和 |
| `Fcc_RMS(Vector Sinal)` | Double | 2乗平均の平方根 |
| `Fcc_CONVOLVE(Vector X, Vector Y)` | Vector | 完全な畳み込み |
| `Fcc_CORRELATE(Vector X, Vector Y)` | Vector | 完全な相互相関。遅れ0は Y の長さ−1 の位置 |
| `Fcc_WINDOW(Str Nome, Int Amostras)` | Vector | 窓関数 rect、hann、hamming、blackman |
| `Fcc_FIRLOW(Int Coeficientes, Double Corte, Double Taxa)` | Vector | FIR ローパスフィルター |
| `Fcc_FIRHIGH(Int Coeficientes, Double Corte, Double Taxa)` | Vector | FIR ハイパスフィルター |
| `Fcc_FIRBAND(Int Coeficientes, Double Inicio, Double Fim, Double Taxa)` | Vector | FIR バンドパスフィルター |
| `Fcc_FILTERFIR(Vector B, Vector Sinal)` | Vector | FIR フィルターを適用する |
| `Fcc_FILTERIIR(Vector B, Vector A, Vector Sinal)` | Vector | IIR フィルターを適用する |
| `Fcc_BIQUADLOW(Double Corte, Double Taxa, Double Q)` | Matrix | 2次ローパスの係数 |
| `Fcc_BIQUADHIGH(Double Corte, Double Taxa, Double Q)` | Matrix | 2次ハイパスの係数 |
| `Fcc_FILTERBIQUAD(Matrix Coeficientes, Vector Sinal)` | Vector | 2次フィルターを適用する |
| `Fcc_MOVINGAVG(Vector Sinal, Int Janela)` | Vector | 中心移動平均 |
| `Fcc_MEDIANFILTER(Vector Sinal, Int Janela)` | Vector | 中心移動中央値 |
| `Fcc_RESAMPLE(Vector Sinal, Int Amostras)` | Vector | 線形補間でサンプル数を変える |
| `Fcc_DECIMATE(Vector Sinal, Int Fator)` | Vector | Fator 個ごとに1サンプルを残す |

## AKPIXEL

画像. [仕様と制限（ポルトガル語）](../libraries/AKPIXEL.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_RGB(Int R, Int G, Int B)` | Int | 不透明色 0xRRGGBBAA |
| `Fcc_RGBA(Int R, Int G, Int B, Int A)` | Int | 透明度付きの色 |
| `Fcc_COLORCHANNEL(Int Cor, Int Canal)` | Int | 色のチャンネル:0 R、1 G、2 B、3 A |
| `Fcc_IMGNEW(Int Largura, Int Altura, Int Cor)` | Image | 1色で塗りつぶした画像 |
| `Fcc_IMGCOPY(Image Imagem)` | Image | 独立した複製 |
| `Fcc_IMGWIDTH(Image Imagem)` | Int | 幅 |
| `Fcc_IMGHEIGHT(Image Imagem)` | Int | 高さ |
| `Fcc_IMGPIXEL(Image Imagem, Int X, Int Y)` | Int | 画素の色 |
| `Fcc_IMGSET(Image Imagem, Int X, Int Y, Int Cor)` | Void | 画素を変更する |
| `Fcc_IMGGRAY(Image Imagem)` | Image | グレースケール(BT.601) |
| `Fcc_IMGINVERT(Image Imagem)` | Image | ネガ反転 |
| `Fcc_IMGBRIGHT(Image Imagem, Double Soma)` | Image | 明るさ |
| `Fcc_IMGCONTRAST(Image Imagem, Double Fator)` | Image | コントラスト |
| `Fcc_IMGTHRESHOLD(Image Imagem, Int Limite)` | Image | 白黒2値化 |
| `Fcc_IMGCROP(Image Imagem, Int X, Int Y, Int Largura, Int Altura)` | Image | 切り抜き |
| `Fcc_IMGRESIZE(Image Imagem, Int Largura, Int Altura)` | Image | 補間または面積平均で大きさを変える |
| `Fcc_IMGNEAREST(Image Imagem, Int Largura, Int Altura)` | Image | 最近傍の画素で大きさを変える |
| `Fcc_IMGROTATE(Image Imagem, Int Quartos)` | Image | 時計回りに90度単位で回転する |
| `Fcc_IMGTURN(Image Imagem, Double Angulo, Int Fundo)` | Image | 任意の角度(ラジアン)で時計回りに回転する |
| `Fcc_IMGFLIPH(Image Imagem)` | Image | 左右反転 |
| `Fcc_IMGFLIPV(Image Imagem)` | Image | 上下反転 |
| `Fcc_IMGFILTER(Image Imagem, Matrix Nucleo)` | Image | 奇数サイズのカーネルを適用する |
| `Fcc_IMGBLUR(Image Imagem, Double Desvio)` | Image | ガウスぼかし |
| `Fcc_IMGSHARPEN(Image Imagem)` | Image | 鮮鋭化 |
| `Fcc_IMGEDGES(Image Imagem)` | Image | 輪郭(Sobel) |
| `Fcc_IMGMATRIX(Image Imagem, Int Canal)` | Matrix | チャンネルを Matrix として得る |
| `Fcc_IMGFROMMATRIX(Matrix Valores)` | Image | グレースケール画像 |
| `Fcc_IMGERR()` | Str | 直前の失敗理由 |
| `Fcc_IMGLOAD(Str Caminho)` | Image | PNG、JPEG、BMP、PPM、PGM を読む。失敗は NULL |
| `Fcc_IMGSAVE(Image Imagem, Str Caminho)` | Bool | 拡張子に応じて PNG、JPEG、BMP、PPM を保存する |

## AKQUALY

テストと品質レポート. [仕様と制限（ポルトガル語）](../libraries/AKQUALY.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_SUITE(Str Nome)` | Qualy | 独立したテストスイートを作成 |
| `Fcc_CHECK(Qualy Suite, Str Nome, Bool Condicao, Str Mensagem)` | Bool | ケースを記録し条件を返す |
| `Fcc_TEST(Qualy Suite, Str Nome, FBACK Bool() Caso)` | Bool | Bool コールバックを実行して結果を記録 |
| `Fcc_TESTWITH(Qualy Suite, Str Nome, FBACK Bool() Antes, FBACK Bool() Caso, FBACK Bool() Depois)` | Bool | 準備、テスト、後処理を実行 |
| `Fcc_SKIP(Qualy Suite, Str Nome, Str Motivo)` | Void | 理由付きでスキップを記録 |
| `Fcc_TESTCOUNT(Qualy Suite)` | Int | 記録済みケース数 |
| `Fcc_TESTPASSED(Qualy Suite)` | Int | 成功したケース数 |
| `Fcc_TESTFAILED(Qualy Suite)` | Int | 失敗したケース数 |
| `Fcc_TESTSKIPPED(Qualy Suite)` | Int | スキップされたケース数 |
| `Fcc_TESTEXIT(Qualy Suite)` | Int | 成功があり失敗がなければゼロ、それ以外は1 |
| `Fcc_TESTDURATION(Qualy Suite)` | Int | 合計所要時間（ナノ秒） |
| `Fcc_ASSERTEQUALINT(Int Obtido, Int Esperado)` | Bool | 整数の完全一致を確認 |
| `Fcc_ASSERTNOTEQUALINT(Int Obtido, Int Esperado)` | Bool | 整数の不一致を確認 |
| `Fcc_ASSERTEQUALSTR(Str Obtido, Str Esperado)` | Bool | 文字列の完全一致を確認 |
| `Fcc_ASSERTNOTEQUALSTR(Str Obtido, Str Esperado)` | Bool | 文字列の不一致を確認 |
| `Fcc_ASSERTTRUE(Bool Condicao)` | Bool | 条件が真であることを確認 |
| `Fcc_ASSERTFALSE(Bool Condicao)` | Bool | 条件が偽であることを確認 |
| `Fcc_ASSERTNEAR(Double Obtido, Double Esperado, Double Tolerancia)` | Bool | 有限値を絶対許容誤差で比較 |
| `Fcc_ASSERTCONTAINS(Str Texto, Str Procurado)` | Bool | 部分文字列の存在を確認 |
| `Fcc_REPORTJSON(Qualy Suite, Str Arquivo)` | Bool | JSON レポートを原子的に書き込む |
| `Fcc_REPORTJUNIT(Qualy Suite, Str Arquivo)` | Bool | JUnit XML レポートを原子的に書き込む |
| `Fcc_QUALYERR()` | Str | 直前の書き込み失敗の理由 |

## AKREGEX

正規表現. [仕様と制限（ポルトガル語）](../libraries/AKREGEX.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_REGEXVALID(Str Expressao)` | Bool | 式が有効かどうか |
| `Fcc_REGEXERR()` | Str | 直前の無効な式の位置と理由 |
| `Fcc_REGEXTEST(Str Expressao, Str Texto)` | Bool | 式がテキスト中に現れるかどうか |
| `Fcc_REGEXMATCH(Str Expressao, Str Texto)` | Bool | 式がテキスト全体に一致するかどうか |
| `Fcc_REGEXFIND(Str Expressao, Str Texto, Int Inicio)` | Int | 最初に一致した位置、または -1 |
| `Fcc_REGEXGROUPS(Str Expressao, Str Texto)` | StrList | 一致全体とそのグループ、または NULL |
| `Fcc_REGEXALL(Str Expressao, Str Texto)` | StrList | すべての一致 |
| `Fcc_REGEXREPLACE(Str Expressao, Str Texto, Str Novo)` | Str | 一致を置き換える。$1 は最初のグループ、$$ はドル記号 |

## AKCRYPTO

暗号技術. [仕様と制限（ポルトガル語）](../libraries/AKCRYPTO.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_SHA256(Str Texto)` | Str | テキストの SHA-256(16進) |
| `Fcc_SHA512(Str Texto)` | Str | テキストの SHA-512(16進) |
| `Fcc_SHA256HEX(Str Hex)` | Str | 16進で表したバイト列の SHA-256 |
| `Fcc_SHA256FILE(Str Caminho)` | Str | ファイルの SHA-256。失敗時は空のテキスト |
| `Fcc_HMACSHA256(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-256 |
| `Fcc_HMACSHA512(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-512 |
| `Fcc_RANDOMHEX(Int Bytes)` | Str | 安全な乱数バイト列(16進) |
| `Fcc_PBKDF2(Str Senha, Str SalHex, Int Iteracoes, Int Bytes)` | Str | PBKDF2-HMAC-SHA-256 で導出した鍵 |
| `Fcc_SCRYPT(Str Senha, Str SalHex, Int N, Int R, Int P, Int Bytes)` | Str | scrypt で導出した鍵 |
| `Fcc_HKDF(Str ChaveHex, Str SalHex, Str Contexto, Int Bytes)` | Str | HKDF-SHA-256 で導出した鍵 |
| `Fcc_AESENCRYPT(Str ChaveHex, Str Texto, Str Contexto)` | Str | ランダムな nonce による AES-GCM。nonce、データ、認証タグを16進で返す |
| `Fcc_AESVERIFY(Str ChaveHex, Str Cifrado, Str Contexto)` | Bool | 鍵、データ、コンテキストが合うかどうか |
| `Fcc_AESDECRYPT(Str ChaveHex, Str Cifrado, Str Contexto)` | Str | 元のテキスト。認証に失敗するとプログラムを停止する |
| `Fcc_HASHEQUAL(Str A, Str B)` | Bool | ダイジェストを一定時間で比較する |
| `Fcc_CRYPTOERR()` | Str | 直前の失敗理由 |

## AKDB

データベース. [仕様と制限（ポルトガル語）](../libraries/AKDB.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_DBOPEN(Str Banco, Str Conexao, Int Milissegundos)` | Database | sqlite、postgresql、mysql、mariadb、mongodb、redis を開く。失敗時は NULL |
| `Fcc_DBCLOSE(Database Banco)` | Void | 接続を閉じ、未確定のトランザクションを取り消す |
| `Fcc_DBAVAILABLE(Str Banco)` | Bool | データベースのクライアントが導入済みかどうか |
| `Fcc_DBERR()` | Str | 直前の失敗理由 |
| `Fcc_DBEXEC(Database Banco, Str Sql, Json Parametros)` | Int | SQL コマンドを実行し、変更した行数を返す。失敗は -1 |
| `Fcc_DBQUERY(Database Banco, Str Sql, Json Parametros)` | DbResult | SQL 問い合わせを実行する。失敗は NULL |
| `Fcc_DBCOMMAND(Database Banco, Json Comando)` | Json | MongoDB はオブジェクト、Redis は配列で渡すコマンド。失敗は NULL |
| `Fcc_DBBEGIN(Database Banco)` | Bool | トランザクションを開始する |
| `Fcc_DBCOMMIT(Database Banco)` | Bool | トランザクションを確定する |
| `Fcc_DBROLLBACK(Database Banco)` | Bool | トランザクションを取り消す |
| `Fcc_DBROWS(DbResult Resultado)` | Int | 行数 |
| `Fcc_DBCOLS(DbResult Resultado)` | Int | 列数 |
| `Fcc_DBCOLNAME(DbResult Resultado, Int Coluna)` | Str | 列の名前 |
| `Fcc_DBCOLUMN(DbResult Resultado, Str Nome)` | Int | その名前の列の位置、または -1 |
| `Fcc_DBISNULL(DbResult Resultado, Int Linha, Int Coluna)` | Bool | セルが NULL かどうか |
| `Fcc_DBTEXT(DbResult Resultado, Int Linha, Int Coluna)` | Str | セルをテキストとして得る |
| `Fcc_DBINT(DbResult Resultado, Int Linha, Int Coluna)` | Int | 整数のセル |
| `Fcc_DBDOUBLE(DbResult Resultado, Int Linha, Int Coluna)` | Double | 数値のセル |
| `Fcc_DBJSON(DbResult Resultado)` | Json | 1行につき1オブジェクトの配列 |

## AKNET

ネットワークと HTTP. [仕様と制限（ポルトガル語）](../libraries/AKNET.md).

| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_NETERR()` | Str | 直前の失敗理由 |
| `Fcc_TCPCONNECT(Str Servidor, Int Porta, Int Milissegundos)` | Socket | IPv4 または IPv6 で接続する。失敗は NULL |
| `Fcc_TCPLISTEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | サーバーを開く。ポート 0 は空きポートを選ぶ |
| `Fcc_TCPACCEPT(Socket Servidor)` | Socket | クライアントを待つ。失敗は NULL |
| `Fcc_NETSEND(Socket Conexao, Str Texto)` | Bool | テキスト全体を送る |
| `Fcc_NETRECV(Socket Conexao, Int Limite)` | Str | 届いた分を受け取る。終端または失敗時は空のテキスト |
| `Fcc_NETRECVLINE(Socket Conexao, Int Limite)` | Str | 改行を除いた1行を受け取る |
| `Fcc_NETSENDBYTES(Socket Conexao, Int[] Bytes, Int Quantidade)` | Bool | Int 配列の先頭バイトを送る |
| `Fcc_NETRECVBYTES(Socket Conexao, Int[] Bytes)` | Int | Int 配列にバイトを受け取る。個数、終端は 0、失敗は -1 |
| `Fcc_NETEOF(Socket Conexao)` | Bool | 相手側が終了したかどうか |
| `Fcc_NETTIMEOUT(Socket Socket, Int Milissegundos)` | Void | 制限時間を変更する |
| `Fcc_NETPORT(Socket Socket)` | Int | ローカルポート |
| `Fcc_NETPEER(Socket Socket)` | Str | 相手側のアドレスとポート |
| `Fcc_NETCLOSE(Socket Socket)` | Void | ソケットを閉じる |
| `Fcc_UDPOPEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | UDP ソケットを開く。ポート 0 は空きポートを選ぶ |
| `Fcc_UDPSEND(Socket Socket, Str Servidor, Int Porta, Str Texto)` | Bool | データグラムを送る |
| `Fcc_UDPRECV(Socket Socket)` | Str | データグラムを受け取る。失敗がなければ Fcc_NETERR は空、Fcc_NETPEER が送信元 |
| `Fcc_DNSLOOKUP(Str Nome)` | StrList | 名前に対応するアドレス、または NULL |
| `Fcc_ISIPV4(Str Texto)` | Bool | IPv4 アドレスかどうか |
| `Fcc_ISIPV6(Str Texto)` | Bool | IPv6 アドレスかどうか |
| `Fcc_HTTPREQUEST(Str Metodo, Str Url, Json Cabecalhos, Str Corpo, Int Milissegundos)` | HttpResponse | HTTP または HTTPS の要求。失敗は NULL |
| `Fcc_HTTPGET(Str Url, Int Milissegundos)` | HttpResponse | 独自ヘッダーなしの GET |
| `Fcc_HTTPSTATUS(HttpResponse Resposta)` | Int | 応答のコード |
| `Fcc_HTTPSIZE(HttpResponse Resposta)` | Int | 本文のバイト数 |
| `Fcc_HTTPBODY(HttpResponse Resposta)` | Str | 本文をテキストとして得る |
| `Fcc_HTTPJSON(HttpResponse Resposta)` | Json | 本文を Json として得る。無効なら NULL |
| `Fcc_HTTPHEADER(HttpResponse Resposta, Str Nome)` | Str | 応答のヘッダー、または空のテキスト |
| `Fcc_HTTPSAVE(HttpResponse Resposta, Str Caminho)` | Bool | 本文を保存する。バイナリも可 |
| `Fcc_HTTPLIMIT(Int Bytes)` | Void | 以後の応答の最大サイズ。初期値は 16 MiB |
| `Fcc_HTTPREDIRECTS(Int Quantidade)` | Void | 以後の要求で追うリダイレクト数。初期値は 0 |
| `Fcc_HTTPCA(Str Caminho)` | Void | 受け入れる認証局の PEM ファイル。空ならシステムのもの |
| `Fcc_URLENCODE(Str Texto)` | Str | URL 用に符号化したテキスト |
