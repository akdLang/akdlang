# AKPHYS

[🇺🇸 English](../../en/libraries/AKPHYS.md) · [🇧🇷 Português (Brasil)](../../libraries/AKPHYS.md) · [🇪🇸 Español](../../es-ES/libraries/AKPHYS.md) · [🇫🇷 Français](../../fr-FR/libraries/AKPHYS.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKPHYS.md) · [🇯🇵 日本語](AKPHYS.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKPHYS.md)

古典物理学の公式と CODATA 2022 の定数。

- すべて SI 単位系とラジアンを使用します。単位変換には AKUNIT を使用してください。
- `PHYSCONST` は `c G h hbar e k NA R F eps0 mu0 me mp mn u alpha sigma a0 Rinf wien g atm` を受け付けます。

**仮定**

- 投射運動では空気抵抗がなく、出発点と到達点の高さが同一で、重力加速度が一定であると仮定します。
- `DRAG` と `TERMINALSPEED` は係数一定の二乗抵抗を使用します。
- `PENDULUMPERIOD` は小振幅の振動に適用します。
- `ELASTIC` と `INELASTIC` は一次元の衝突を扱います。
- 理想気体を仮定します。`RADIATION` は放射される電力であり、周囲から吸収する成分を含みません。
- `WIREFIELD` は無限長の導線、`SOLENOIDFIELD` は長いソレノイドを仮定し、いずれも真空中です。
- 静止エネルギーとローレンツ因子を除き、公式は非相対論的です。

**エラー。** 物理的に意味のない質量、抵抗、距離、非有限の結果。

[実行可能なサンプル](../../../examples/libraries/akphys.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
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
| `Fcc_GASSPEED(Double Temperatura, Double MassaMolar)` | Double | 二乗平均平方根速度 |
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
<!-- fim -->
