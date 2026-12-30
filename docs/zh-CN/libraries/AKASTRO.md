# AKASTRO

[🇺🇸 English](../../en/libraries/AKASTRO.md) · [🇧🇷 Português (Brasil)](../../libraries/AKASTRO.md) · [🇪🇸 Español](../../es-ES/libraries/AKASTRO.md) · [🇫🇷 Français](../../fr-FR/libraries/AKASTRO.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKASTRO.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKASTRO.md) · [🇨🇳 简体中文](AKASTRO.md)

天文学和轨道力学。复用 AKGEOMATH 及 AKPHYS 的常量 G。

**单位。** 使用国际单位制（SI）及弧度。视差以角秒计，`PARALLAX` 和 `MAGDIST` 所返回的距离使用秒差距。

**假设和限制**

- 二体模型，不考虑摄动、阻力及辐射压力。
- **仅限椭圆轨道**，偏心率为 0 至小于 1。`VISVIVA` 也接受双曲线轨道，半长轴为负值。
- 采用 J2000 赤道坐标。**不含岁差、章动和光行差**；从 2000 年起，这些影响合计每年约为 50 角秒。
- 采用格林尼治平恒星时（IAU 1982），以 UTC 代替 UT1。两者相差最多 0.9 秒。
- 地平坐标不包含大气折射。方位角从北向东方向起算。
- `BODYAXIS` 提供 J2000 平均半长轴。适用于计算轨道周期，不适用于星历表。
- `HOHMANN` 假设同一平面内的圆形轨道。`ROCHE` 为刚性卫星的极限。
- `REDSHIFTSPEED` 使用相对论多普勒效应，不考虑空间膨胀。

**轨道根数。** `[a, e, i, nodo, argumento do periastro, anomalia verdadeira]`，依次为半长轴、偏心率、倾角、升交点赤经、近心点幅角及真近点角。倾角为零时，升交点赤经为 0；圆轨道的近心点幅角为 0。

请勿用于导航、发射或预报物体之间的接近事件。

[可执行示例](../../../examples/libraries/akastro.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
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
<!-- fim -->
