# AKPHYS

[🇺🇸 English](../en/libraries/AKPHYS.md) · [🇧🇷 Português (Brasil)](AKPHYS.md) · [🇪🇸 Español](../es-ES/libraries/AKPHYS.md) · [🇫🇷 Français](../fr-FR/libraries/AKPHYS.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKPHYS.md) · [🇯🇵 日本語](../ja-JP/libraries/AKPHYS.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKPHYS.md)

Fórmulas de física clássica e constantes do CODATA 2022.

- Tudo em unidades do SI e radianos. Use a AKUNIT para converter.
- `PHYSCONST` aceita `c G h hbar e k NA R F eps0 mu0 me mp mn u alpha sigma a0 Rinf wien g atm`.

**Hipóteses**

- Lançamentos sem ar, com saída e chegada na mesma altura e gravidade constante.
- `DRAG` e `TERMINALSPEED` usam arrasto quadrático com coeficiente constante.
- `PENDULUMPERIOD` vale para pequenas oscilações.
- `ELASTIC` e `INELASTIC` são colisões em uma dimensão.
- Gases ideais. `RADIATION` é a potência emitida, sem a absorvida do ambiente.
- `WIREFIELD` é um fio infinito, e `SOLENOIDFIELD`, um solenoide longo, ambos no vácuo.
- Fora a energia de repouso e o fator de Lorentz, as fórmulas não são relativísticas.

**Erros.** Massa, resistência ou distância sem sentido físico e resultado não finito.

[Exemplo executável](../../examples/libraries/akphys.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_PHYSCONST(Str Nome)` | Double | Constante CODATA 2022: c, G, h, hbar, k, e, NA, R, F, eps0, mu0, sigma, wien, me, mp, mn, u, a0, Rinf, alpha, g ou atm |
| `Fcc_POSITIONAT(Double X0, Double V0, Double A, Double T)` | Double | Posição no movimento uniformemente variado |
| `Fcc_VELOCITYAT(Double V0, Double A, Double T)` | Double | Velocidade no movimento uniformemente variado |
| `Fcc_TORRICELLI(Double V0, Double A, Double Deslocamento)` | Double | Velocidade depois do deslocamento |
| `Fcc_LAUNCHRANGE(Double V, Double Angulo, Double G)` | Double | Alcance do lançamento sem arrasto |
| `Fcc_LAUNCHHEIGHT(Double V, Double Angulo, Double G)` | Double | Altura máxima do lançamento |
| `Fcc_LAUNCHTIME(Double V, Double Angulo, Double G)` | Double | Tempo de voo do lançamento |
| `Fcc_LAUNCHAT(Double V, Double Angulo, Double G, Double T)` | Vector | Posição [x, y] do lançamento |
| `Fcc_FORCE(Double Massa, Double Aceleracao)` | Double | Força resultante, ou peso com a gravidade |
| `Fcc_FRICTION(Double Coeficiente, Double Normal)` | Double | Força de atrito |
| `Fcc_INCLINE(Double Angulo, Double Atrito, Double G)` | Double | Aceleração no plano inclinado |
| `Fcc_MOMENTUM(Double Massa, Double Velocidade)` | Double | Quantidade de movimento |
| `Fcc_SPRINGFORCE(Double K, Double Deformacao)` | Double | Força da mola |
| `Fcc_DRAG(Double Densidade, Double Velocidade, Double Coeficiente, Double Area)` | Double | Arrasto quadrático |
| `Fcc_TERMINALSPEED(Double Massa, Double G, Double Densidade, Double Coeficiente, Double Area)` | Double | Velocidade terminal |
| `Fcc_ELASTIC(Double M1, Double V1, Double M2, Double V2)` | Vector | Velocidades depois do choque elástico |
| `Fcc_INELASTIC(Double M1, Double V1, Double M2, Double V2)` | Double | Velocidade depois do choque totalmente inelástico |
| `Fcc_KINETIC(Double Massa, Double Velocidade)` | Double | Energia cinética |
| `Fcc_POTENTIAL(Double Massa, Double G, Double Altura)` | Double | Energia potencial gravitacional |
| `Fcc_SPRINGENERGY(Double K, Double Deformacao)` | Double | Energia elástica |
| `Fcc_MASSENERGY(Double Massa)` | Double | Energia de repouso |
| `Fcc_WORK(Double Forca, Double Deslocamento, Double Angulo)` | Double | Trabalho |
| `Fcc_POWER(Double Trabalho, Double Tempo)` | Double | Potência média |
| `Fcc_GRAVITY(Double M1, Double M2, Double Distancia)` | Double | Força gravitacional |
| `Fcc_GRAVFIELD(Double Massa, Double Distancia)` | Double | Campo gravitacional |
| `Fcc_GRAVENERGY(Double M1, Double M2, Double Distancia)` | Double | Energia potencial entre duas massas |
| `Fcc_CENTRIPETAL(Double Velocidade, Double Raio)` | Double | Aceleração centrípeta |
| `Fcc_ANGULARSPEED(Double Periodo)` | Double | Velocidade angular |
| `Fcc_SPRINGPERIOD(Double Massa, Double K)` | Double | Período do oscilador |
| `Fcc_PENDULUMPERIOD(Double Comprimento, Double G)` | Double | Período do pêndulo em pequenas oscilações |
| `Fcc_HYDROSTATIC(Double P0, Double Densidade, Double G, Double Profundidade)` | Double | Pressão no líquido |
| `Fcc_BUOYANCY(Double Densidade, Double Volume, Double G)` | Double | Empuxo |
| `Fcc_IDEALGAS(Double Mols, Double Temperatura, Double Volume)` | Double | Pressão do gás ideal |
| `Fcc_HEAT(Double Massa, Double CalorEspecifico, Double Variacao)` | Double | Calor sensível |
| `Fcc_EXPANSION(Double Comprimento, Double Coeficiente, Double Variacao)` | Double | Comprimento depois da dilatação |
| `Fcc_CARNOT(Double Quente, Double Fria)` | Double | Rendimento máximo entre temperaturas absolutas |
| `Fcc_CONDUCTION(Double Condutividade, Double Area, Double Variacao, Double Espessura)` | Double | Fluxo de calor |
| `Fcc_RADIATION(Double Emissividade, Double Area, Double Temperatura)` | Double | Potência irradiada |
| `Fcc_GASSPEED(Double Temperatura, Double MassaMolar)` | Double | Velocidade média quadrática |
| `Fcc_ADIABATIC(Double P1, Double V1, Double V2, Double Gama)` | Double | Pressão depois da transformação adiabática |
| `Fcc_ISOTHERMALWORK(Double Mols, Double Temperatura, Double V1, Double V2)` | Double | Trabalho do gás na transformação isotérmica |
| `Fcc_ENTROPY(Double Calor, Double Temperatura)` | Double | Variação de entropia |
| `Fcc_COULOMB(Double Q1, Double Q2, Double Distancia)` | Double | Força elétrica. Positiva na repulsão |
| `Fcc_ELECTRICFIELD(Double Carga, Double Distancia)` | Double | Campo elétrico |
| `Fcc_ELECTRICPOTENTIAL(Double Carga, Double Distancia)` | Double | Potencial elétrico |
| `Fcc_OHM(Double Resistencia, Double Corrente)` | Double | Tensão |
| `Fcc_JOULE(Double Resistencia, Double Corrente)` | Double | Potência dissipada |
| `Fcc_RSERIES(Vector Resistencias)` | Double | Resistência em série |
| `Fcc_RPARALLEL(Vector Resistencias)` | Double | Resistência em paralelo |
| `Fcc_CAPENERGY(Double Capacitancia, Double Tensao)` | Double | Energia do capacitor |
| `Fcc_PLATECAP(Double Permissividade, Double Area, Double Distancia)` | Double | Capacitância de placas paralelas |
| `Fcc_CAPCHARGE(Double R, Double C, Double Tensao, Double T)` | Double | Tensão do capacitor em carga |
| `Fcc_WIREFIELD(Double Corrente, Double Distancia)` | Double | Campo magnético do fio reto |
| `Fcc_SOLENOIDFIELD(Double EspirasPorMetro, Double Corrente)` | Double | Campo magnético do solenoide |
| `Fcc_FARADAY(Double Espiras, Double VariacaoFluxo, Double Tempo)` | Double | Força eletromotriz induzida |
| `Fcc_LORENTZ(Double Carga, Vector E, Vector V, Vector B)` | Vector | Força sobre a carga |
| `Fcc_PHOTON(Double Frequencia)` | Double | Energia do fóton |
| `Fcc_WAVELENGTH(Double Velocidade, Double Frequencia)` | Double | Comprimento de onda |
| `Fcc_LORENTZFACTOR(Double Velocidade)` | Double | Fator de Lorentz |
<!-- fim -->
