# AKPHYS

[🇺🇸 English](../../en/libraries/AKPHYS.md) · [🇧🇷 Português (Brasil)](../../libraries/AKPHYS.md) · [🇪🇸 Español](AKPHYS.md) · [🇫🇷 Français](../../fr-FR/libraries/AKPHYS.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKPHYS.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKPHYS.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKPHYS.md)

Fórmulas de física clásica y constantes de CODATA 2022.

- Todo en unidades del SI y radianes. Utilice AKUNIT para convertir.
- `PHYSCONST` admite `c G h hbar e k NA R F eps0 mu0 me mp mn u alpha sigma a0 Rinf wien g atm`.

**Hipótesis**

- Lanzamientos sin aire, con salida y llegada a la misma altura y gravedad constante.
- `DRAG` y `TERMINALSPEED` utilizan arrastre cuadrático con coeficiente constante.
- `PENDULUMPERIOD` es válido para pequeñas oscilaciones.
- `ELASTIC` e `INELASTIC` son colisiones en una dimensión.
- Gases ideales. `RADIATION` es la potencia emitida, sin la absorbida del ambiente.
- `WIREFIELD` es un hilo infinito y `SOLENOIDFIELD`, un solenoide largo, ambos en el vacío.
- Salvo la energía en reposo y el factor de Lorentz, las fórmulas no son relativistas.

**Errores.** Masa, resistencia o distancia sin sentido físico y resultado no finito.

[Ejemplo ejecutable](../../../examples/libraries/akphys.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_PHYSCONST(Str Nome)` | Double | Constante CODATA 2022: c, G, h, hbar, k, e, NA, R, F, eps0, mu0, sigma, wien, me, mp, mn, u, a0, Rinf, alpha, g o atm |
| `Fcc_POSITIONAT(Double X0, Double V0, Double A, Double T)` | Double | Posición en el movimiento uniformemente acelerado |
| `Fcc_VELOCITYAT(Double V0, Double A, Double T)` | Double | Velocidad en el movimiento uniformemente acelerado |
| `Fcc_TORRICELLI(Double V0, Double A, Double Deslocamento)` | Double | Velocidad después del desplazamiento |
| `Fcc_LAUNCHRANGE(Double V, Double Angulo, Double G)` | Double | Alcance del lanzamiento sin rozamiento |
| `Fcc_LAUNCHHEIGHT(Double V, Double Angulo, Double G)` | Double | Altura máxima del lanzamiento |
| `Fcc_LAUNCHTIME(Double V, Double Angulo, Double G)` | Double | Tiempo de vuelo del lanzamiento |
| `Fcc_LAUNCHAT(Double V, Double Angulo, Double G, Double T)` | Vector | Posición [x, y] del lanzamiento |
| `Fcc_FORCE(Double Massa, Double Aceleracao)` | Double | Fuerza resultante, o peso con la gravedad |
| `Fcc_FRICTION(Double Coeficiente, Double Normal)` | Double | Fuerza de rozamiento |
| `Fcc_INCLINE(Double Angulo, Double Atrito, Double G)` | Double | Aceleración en el plano inclinado |
| `Fcc_MOMENTUM(Double Massa, Double Velocidade)` | Double | Cantidad de movimiento |
| `Fcc_SPRINGFORCE(Double K, Double Deformacao)` | Double | Fuerza del muelle |
| `Fcc_DRAG(Double Densidade, Double Velocidade, Double Coeficiente, Double Area)` | Double | Resistencia cuadrática |
| `Fcc_TERMINALSPEED(Double Massa, Double G, Double Densidade, Double Coeficiente, Double Area)` | Double | Velocidad terminal |
| `Fcc_ELASTIC(Double M1, Double V1, Double M2, Double V2)` | Vector | Velocidades después del choque elástico |
| `Fcc_INELASTIC(Double M1, Double V1, Double M2, Double V2)` | Double | Velocidad después del choque totalmente inelástico |
| `Fcc_KINETIC(Double Massa, Double Velocidade)` | Double | Energía cinética |
| `Fcc_POTENTIAL(Double Massa, Double G, Double Altura)` | Double | Energía potencial gravitatoria |
| `Fcc_SPRINGENERGY(Double K, Double Deformacao)` | Double | Energía elástica |
| `Fcc_MASSENERGY(Double Massa)` | Double | Energía en reposo |
| `Fcc_WORK(Double Forca, Double Deslocamento, Double Angulo)` | Double | Trabajo |
| `Fcc_POWER(Double Trabalho, Double Tempo)` | Double | Potencia media |
| `Fcc_GRAVITY(Double M1, Double M2, Double Distancia)` | Double | Fuerza gravitatoria |
| `Fcc_GRAVFIELD(Double Massa, Double Distancia)` | Double | Campo gravitatorio |
| `Fcc_GRAVENERGY(Double M1, Double M2, Double Distancia)` | Double | Energía potencial entre dos masas |
| `Fcc_CENTRIPETAL(Double Velocidade, Double Raio)` | Double | Aceleración centrípeta |
| `Fcc_ANGULARSPEED(Double Periodo)` | Double | Velocidad angular |
| `Fcc_SPRINGPERIOD(Double Massa, Double K)` | Double | Período del oscilador |
| `Fcc_PENDULUMPERIOD(Double Comprimento, Double G)` | Double | Período del péndulo en oscilaciones pequeñas |
| `Fcc_HYDROSTATIC(Double P0, Double Densidade, Double G, Double Profundidade)` | Double | Presión en el líquido |
| `Fcc_BUOYANCY(Double Densidade, Double Volume, Double G)` | Double | Empuje |
| `Fcc_IDEALGAS(Double Mols, Double Temperatura, Double Volume)` | Double | Presión del gas ideal |
| `Fcc_HEAT(Double Massa, Double CalorEspecifico, Double Variacao)` | Double | Calor sensible |
| `Fcc_EXPANSION(Double Comprimento, Double Coeficiente, Double Variacao)` | Double | Longitud después de la dilatación |
| `Fcc_CARNOT(Double Quente, Double Fria)` | Double | Rendimiento máximo entre temperaturas absolutas |
| `Fcc_CONDUCTION(Double Condutividade, Double Area, Double Variacao, Double Espessura)` | Double | Flujo de calor |
| `Fcc_RADIATION(Double Emissividade, Double Area, Double Temperatura)` | Double | Potencia radiada |
| `Fcc_GASSPEED(Double Temperatura, Double MassaMolar)` | Double | Velocidad cuadrática media |
| `Fcc_ADIABATIC(Double P1, Double V1, Double V2, Double Gama)` | Double | Presión después de la transformación adiabática |
| `Fcc_ISOTHERMALWORK(Double Mols, Double Temperatura, Double V1, Double V2)` | Double | Trabajo del gas en la transformación isotérmica |
| `Fcc_ENTROPY(Double Calor, Double Temperatura)` | Double | Variación de entropía |
| `Fcc_COULOMB(Double Q1, Double Q2, Double Distancia)` | Double | Fuerza eléctrica. Positiva en la repulsión |
| `Fcc_ELECTRICFIELD(Double Carga, Double Distancia)` | Double | Campo eléctrico |
| `Fcc_ELECTRICPOTENTIAL(Double Carga, Double Distancia)` | Double | Potencial eléctrico |
| `Fcc_OHM(Double Resistencia, Double Corrente)` | Double | Tensión |
| `Fcc_JOULE(Double Resistencia, Double Corrente)` | Double | Potencia disipada |
| `Fcc_RSERIES(Vector Resistencias)` | Double | Resistencia en serie |
| `Fcc_RPARALLEL(Vector Resistencias)` | Double | Resistencia en paralelo |
| `Fcc_CAPENERGY(Double Capacitancia, Double Tensao)` | Double | Energía del condensador |
| `Fcc_PLATECAP(Double Permissividade, Double Area, Double Distancia)` | Double | Capacitancia de placas paralelas |
| `Fcc_CAPCHARGE(Double R, Double C, Double Tensao, Double T)` | Double | Tensión del condensador en carga |
| `Fcc_WIREFIELD(Double Corrente, Double Distancia)` | Double | Campo magnético del hilo recto |
| `Fcc_SOLENOIDFIELD(Double EspirasPorMetro, Double Corrente)` | Double | Campo magnético del solenoide |
| `Fcc_FARADAY(Double Espiras, Double VariacaoFluxo, Double Tempo)` | Double | Fuerza electromotriz inducida |
| `Fcc_LORENTZ(Double Carga, Vector E, Vector V, Vector B)` | Vector | Fuerza sobre la carga |
| `Fcc_PHOTON(Double Frequencia)` | Double | Energía del fotón |
| `Fcc_WAVELENGTH(Double Velocidade, Double Frequencia)` | Double | Longitud de onda |
| `Fcc_LORENTZFACTOR(Double Velocidade)` | Double | Factor de Lorentz |
<!-- fim -->
