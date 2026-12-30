# AKODE

[🇺🇸 English](../../en/libraries/AKODE.md) · [🇧🇷 Português (Brasil)](../../libraries/AKODE.md) · [🇪🇸 Español](../../es-ES/libraries/AKODE.md) · [🇫🇷 Français](../../fr-FR/libraries/AKODE.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKODE.md) · [🇯🇵 日本語](AKODE.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKODE.md)

初期値問題、y' = f(t, y)。

| 手法 | 単一方程式 | 方程式系 | 次数 |
|---|---|---|---:|
| オイラー法 | `ODEEULER` | `ODEEULERSYS` | 1 |
| 改良オイラー法（Heun 法） | `ODEHEUN` | `ODEHEUNSYS` | 2 |
| 古典的ルンゲ＝クッタ法 | `ODERK4` | `ODERK4SYS` | 4 |
| 適応ステップ幅の Dormand-Prince 法 | – | `ODEADAPT` | 5 |

- 終了時刻は開始時刻より前でもかまいません。
- `ODEPATH` は第 1 列に時刻を持つ軌跡全体を返します。Matrix は最大 8,192 要素なので、(ステップ数 + 1) × (成分数 + 1) はこの値を超えられません。
- `ODEADAPT` の許容誤差は max(1, |y|) に対するステップごとの誤差です。累積誤差はこれより大きくなることがあります。
- `ODESTEPS` は受理されたステップ数、`ODEREFUSED` はやり直したステップ数を返します。

**制限事項。** 手法は陽的です。スティッフな問題（硬い方程式）は極めて小さなステップ幅を必要とし、制限に達して停止することがあります。

**エラー。** 解が Double の表現範囲外、ステップ幅が時刻を表現できる精度よりも小さい場合、ステップ数の制限に到達、導関数の次元が異なる場合。

[実行可能なサンプル](../../../examples/libraries/akode.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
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
<!-- fim -->
