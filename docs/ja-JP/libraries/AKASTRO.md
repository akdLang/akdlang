# AKASTRO

[🇺🇸 English](../../en/libraries/AKASTRO.md) · [🇧🇷 Português (Brasil)](../../libraries/AKASTRO.md) · [🇪🇸 Español](../../es-ES/libraries/AKASTRO.md) · [🇫🇷 Français](../../fr-FR/libraries/AKASTRO.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKASTRO.md) · [🇯🇵 日本語](AKASTRO.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKASTRO.md)

天文学と軌道力学。AKGEOMATH と AKPHYS の定数 G を再利用します。

**単位。** SI 単位系とラジアン。視差は秒角単位、`PARALLAX` と `MAGDIST` の距離はパーセクです。

**仮定と制限事項**

- 二体問題を扱い、摂動、抵抗、放射圧は考慮しません。
- **楕円軌道のみ** を扱います（離心率は 0 以上 1 未満）。ただし `VISVIVA` は軌道長半径が負の双曲線軌道も受け付けます。
- 座標は J2000 赤道座標です。**歳差、章動、光行差を考慮していません。** 2000 年から毎年約 50 秒角の差が生じます。
- 恒星時はグリニッジ平均恒星時（IAU 1982）であり、UT1 の代わりに UTC を使用します。差は最大 0.9 秒です。
- 地平座標では大気差を考慮しません。方位角は北から東向きに測ります。
- `BODYAXIS` は J2000 の平均軌道長半径を返します。公転周期用であり、位置の暦表用ではありません。
- `HOHMANN` は同一平面上の円軌道を仮定します。`ROCHE` は剛体衛星のロッシュ限界です。
- `REDSHIFTSPEED` は空間膨張を考慮しない相対論的ドップラー効果を使用します。

**軌道要素。** `[a, e, i, nodo, argumento do periastro, anomalia verdadeira]`（軌道長半径、離心率、軌道傾斜角、昇交点、近点引数、真近点離角）。傾斜がない場合は昇交点が 0、円軌道では近点引数が 0 です。

航法、打ち上げ、物体どうしの接近予測には使用しないでください。

[実行可能なサンプル](../../../examples/libraries/akastro.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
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
| `Fcc_HOHMANN(Double R1, Double R2, Double GM)` | Vector | 2 回の速度変化と軌道遷移時間 |
| `Fcc_ORBITSTATE(Vector Elementos, Double GM)` | Vector | [a, e, i, 昇交点, 近点引数, 真近点離角] から求めた位置と速度 |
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
<!-- fim -->
