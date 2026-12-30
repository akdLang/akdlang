# AKOPT

[🇺🇸 English](../../en/libraries/AKOPT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKOPT.md) · [🇪🇸 Español](../../es-ES/libraries/AKOPT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKOPT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKOPT.md) · [🇯🇵 日本語](AKOPT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKOPT.md)

プログラムの関数の最小値・最大値。

| 関数 | 手法 | 用途 |
|---|---|---|
| `MINIMIZE1`、`MAXIMIZE1` | Brent 法 | 1 変数、区間内 |
| `GOLDEN` | 黄金分割法 | 1 変数、収束が予測可能 |
| `MINIMIZE`、`MAXIMIZE` | Nelder-Mead 法 | 勾配なし、約 10 変数まで |
| `GRADMIN` | 数値勾配を使用する BFGS 法 | 滑らかな関数 |
| `GRADMINWITH` | プログラム内の勾配を使用する BFGS 法 | 滑らかな関数、より高い精度 |

- 関数は `Fcc_CUSTO` のような名前、または FBACK パラメータで渡します。
- 最小化・最大化によって求められるのは、いずれも**局所的な極値**です。区間内に複数ある場合、そのいずれかが結果になります。
- **探索ごとに `OPTCONVERGED` を確認してください。** 偽であれば、結果は探索中に見つかった最良点であり、`OPTSTATUS` が停止した理由を返します。
- `GRADMIN` の許容誤差は勾配に対するものです。数値勾配では 1e-7 未満の精度を達成できることはまれです。

**エラー。** 上下限が逆の区間、非正の許容誤差、関数が NaN や無限大を返す場合、または勾配の次元が異なる場合。

[実行可能なサンプル](../../../examples/libraries/akopt.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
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
<!-- fim -->

## 計算例

すべての例は無次元です。探索には正の有限な許容誤差と、1～10,000,000 の反復回数の上限が必要です。スカラー区間は上端が下端より大きくなければなりません。結果を使用する前に収束を確認してください。一般に局所探索法は大域的最適解を保証しません。

### Fcc_MINIMIZE1

$$
f(x)=(x-3)^2+5,\quad \underset{0\le x\le6}{\arg\min}\, f(x)=3
$$

ブレント法で区間 [0, 6] を探索します。正の二次項から、最小値をとる点は 3 と分かります。収束の有無と座標を出力します。

期待される出力：

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MINIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VR_R, 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000
```

### Fcc_MAXIMIZE1

$$
f(x)=5-(x-3)^2,\quad \underset{0\le x\le6}{\arg\max}\, f(x)=3
$$

ブレント法で区間 [0, 6] を探索します。負の二次項から、最大値をとる点は 3 と分かります。収束の有無と座標を出力します。

期待される出力：

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret 5 - ($VR_X - 3)^2;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MAXIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VR_R, 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000
```

### Fcc_GOLDEN

$$
\varphi=\frac{1+\sqrt5}{2},\quad f(x)=(x-3)^2+5,\quad x_* =3
$$

黄金分割法で区間 [0, 6] を縮小し、最小値をとる点 3 に近づけます。収束の有無と座標を出力します。

期待される出力：

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_GOLDEN(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VR_R, 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000
```

### Fcc_MINIMIZE

$$
f(x,y)=(x-3)^2+2(y+1)^2+5,\quad \arg\min f=(3,-1)
$$

初期点 (0, 0) から、ネルダー–ミード法で導関数を使わずに探索します。二つの二次項は (3, −1) でゼロになります。収束の有無と座標を出力します。

期待される出力：

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Vector $VT_X) ::
    ret ($VT_X[0] - 3)^2 + 2*($VT_X[1] + 1)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {0, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_MINIMIZE(Fcc_COST, $VT_X, 1e-7, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VT_R[0], 4) >> " " >> Fcc_FMTFIXED($VT_R[1], 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000 -1.0000
```

### Fcc_MAXIMIZE

$$
f(x,y)=5-(x-3)^2-2(y+1)^2,\quad \arg\max f=(3,-1)
$$

初期点 (0, 0) から、ネルダー–ミード法で凹二次関数を最大化します。二つの二次項は (3, −1) でゼロになります。収束の有無と座標を出力します。

期待される出力：

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Vector $VT_X) ::
    ret 5 - ($VT_X[0] - 3)^2 - 2*($VT_X[1] + 1)^2;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {0, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_MAXIMIZE(Fcc_COST, $VT_X, 1e-7, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VT_R[0], 4) >> " " >> Fcc_FMTFIXED($VT_R[1], 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000 -1.0000
```

### Fcc_GRADMIN

$$
\nabla f=(2(x-3),4(y+1)),\quad \nabla f(3,-1)=(0,0),\quad \nabla^2 f=\operatorname{diag}(2,4)
$$

BFGS 法は勾配を数値的に推定します。ヘッセ行列が正定値なので、(3, −1) が唯一の最小点です。収束の有無と座標を出力します。

期待される出力：

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Vector $VT_X) ::
    ret ($VT_X[0] - 3)^2 + 2*($VT_X[1] + 1)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {0, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_GRADMIN(Fcc_COST, $VT_X, 1e-7, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VT_R[0], 4) >> " " >> Fcc_FMTFIXED($VT_R[1], 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000 -1.0000
```

### Fcc_GRADMINWITH

$$
\nabla f=(2(x-3),4(y+1)),\quad \nabla f(3,-1)=(0,0),\quad \nabla^2 f=\operatorname{diag}(2,4)
$$

BFGS 法に解析的な勾配を渡します。ヘッセ行列が正定値なので、(3, −1) が唯一の最小点です。収束の有無と座標を出力します。

期待される出力：

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Vector $VT_X) ::
    ret ($VT_X[0] - 3)^2 + 2*($VT_X[1] + 1)^2 + 5;
::EFcc

Vector Fcc_GRAD(Vector $VT_X) ::
    Vector $VT_G[2];
    $VT_G[0] = 2*($VT_X[0] - 3);
    $VT_G[1] = 4*($VT_X[1] + 1);
    ret $VT_G;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {0, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_GRADMINWITH(Fcc_COST, Fcc_GRAD, $VT_X, 1e-7, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VT_R[0], 4) >> " " >> Fcc_FMTFIXED($VT_R[1], 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000 -1.0000
```

### Fcc_GRADIENT

$$
\nabla f(0,0)=(2(0-3),4(0+1))=(-6,4)
$$

前述の二次関数について点 (0, 0) で勾配を推定します。偏導関数の厳密値は −6 と 4 です。

期待される出力：

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Vector $VT_X) ::
    ret ($VT_X[0] - 3)^2 + 2*($VT_X[1] + 1)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {0, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_GRADIENT(Fcc_COST, $VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0], 4) >> " " >> Fcc_FMTFIXED($VT_R[1], 4) \L;
    ret 0;
::EFcc
```
```output
-6.0000 4.0000
```

### Fcc_OPTCONVERGED

$$
x_*=3,\quad f(x_*)=5,\quad \varepsilon=10^{-8}
$$

スカラー関数の最小化後に、指定した許容誤差を満たしたか確認します。1 は真を表します。

期待される出力：

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MINIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> (Fcc_OPTCONVERGED()) \L;
    ret 0;
::EFcc
```
```output
1
```

### Fcc_OPTITER

$$
1\le n_{\mathrm{iter}}\le1000
$$

スカラー関数の最小化後に、反復回数が正であり上限を超えていないか確認します。正確な回数は実装に依存します。

期待される出力：

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MINIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> (Fcc_OPTITER() > 0 && Fcc_OPTITER() <= 1000) \L;
    ret 0;
::EFcc
```
```output
1
```

### Fcc_OPTVALUE

$$
f(x_*)=f(3)=(3-3)^2+5=5
$$

スカラー関数の最小化後に、最小点の座標ではなく目的関数の値を取得します。

期待される出力：

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MINIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> (Fcc_FMTFIXED(Fcc_OPTVALUE(), 4)) \L;
    ret 0;
::EFcc
```
```output
5.0000
```

### Fcc_OPTSTATUS

$$
x_*=3,\quad f(x_*)=5
$$

スカラー関数の最小化後に、状態メッセージが空でないことを確認します。文言は設定された言語によって異なる場合があります。

期待される出力：

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MINIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> (Fcc_OPTSTATUS() != "") \L;
    ret 0;
::EFcc
```
```output
1
```
