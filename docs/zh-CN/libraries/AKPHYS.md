# AKPHYS

[🇺🇸 English](../../en/libraries/AKPHYS.md) · [🇧🇷 Português (Brasil)](../../libraries/AKPHYS.md) · [🇪🇸 Español](../../es-ES/libraries/AKPHYS.md) · [🇫🇷 Français](../../fr-FR/libraries/AKPHYS.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKPHYS.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKPHYS.md) · [🇨🇳 简体中文](AKPHYS.md)

经典物理公式及 CODATA 2022 常量。

- 全部使用国际单位制（SI）及弧度。使用 AKUNIT 进行单位转换。
- `PHYSCONST` 接受 `c G h hbar e k NA R F eps0 mu0 me mp mn u alpha sigma a0 Rinf wien g atm`。

**假设**

- 抛射运动不考虑空气影响，初始及结束高度相同，重力加速度恒定。
- `DRAG` 和 `TERMINALSPEED` 使用阻力系数恒定的平方阻力模型。
- `PENDULUMPERIOD` 适用于小振幅振荡。
- `ELASTIC` 和 `INELASTIC` 为一维碰撞。
- 使用理想气体模型。`RADIATION` 计算发出的功率，不计从环境中吸收的功率。
- `WIREFIELD` 表示无限长导线，`SOLENOIDFIELD` 表示长螺线管，两者均位于真空中。
- 除静能和 Lorentz 因子外，公式均为非相对论公式。

**错误。** 质量、电阻或距离不具备物理意义，以及非有限的结果。

[可执行示例](../../../examples/libraries/akphys.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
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
<!-- fim -->
