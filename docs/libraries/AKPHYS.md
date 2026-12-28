# AKPHYS

Classical physics formulas and CODATA 2022 constants. SI and radians; use AKUNIT for conversion. PHYSCONST accepts c G h hbar e k NA R F eps0 mu0 me mp mn u alpha sigma a0 Rinf wien g atm.

Model assumptions: constant gravity with no air for basic projectile formulas, quadratic drag with constant coefficient for DRAG/TERMINALSPEED, small-angle pendulum, one-dimensional collisions, ideal gases, emitted rather than net radiation, infinite wire and long solenoid in vacuum. Except rest energy and Lorentz factor, formulas are nonrelativistic. Nonphysical mass, resistance or distance and nonfinite results are errors.

[Runnable example](../../examples/libraries/akphys.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_PHYSCONST(Str Nome)` | Double | CODATA 2022 constant: c, G, h, hbar, k, e, NA, R, F, eps0, mu0, sigma, wien, me, mp, mn, u, a0, Rinf, alpha, g or atm |
| `Fcc_POSITIONAT(Double X0, Double V0, Double A, Double T)` | Double | Position in uniformly accelerated motion |
| `Fcc_VELOCITYAT(Double V0, Double A, Double T)` | Double | Velocity in uniformly accelerated motion |
| `Fcc_TORRICELLI(Double V0, Double A, Double Deslocamento)` | Double | Speed after the displacement |
| `Fcc_LAUNCHRANGE(Double V, Double Angulo, Double G)` | Double | Range of the launch without drag |
| `Fcc_LAUNCHHEIGHT(Double V, Double Angulo, Double G)` | Double | Maximum height of the launch |
| `Fcc_LAUNCHTIME(Double V, Double Angulo, Double G)` | Double | Flight time of the launch |
| `Fcc_LAUNCHAT(Double V, Double Angulo, Double G, Double T)` | Vector | Position [x, y] of the launch |
| `Fcc_FORCE(Double Massa, Double Aceleracao)` | Double | Net force, or weight with gravity |
| `Fcc_FRICTION(Double Coeficiente, Double Normal)` | Double | Friction force |
| `Fcc_INCLINE(Double Angulo, Double Atrito, Double G)` | Double | Acceleration on the inclined plane |
| `Fcc_MOMENTUM(Double Massa, Double Velocidade)` | Double | Momentum |
| `Fcc_SPRINGFORCE(Double K, Double Deformacao)` | Double | Force of the spring |
| `Fcc_DRAG(Double Densidade, Double Velocidade, Double Coeficiente, Double Area)` | Double | Quadratic drag |
| `Fcc_TERMINALSPEED(Double Massa, Double G, Double Densidade, Double Coeficiente, Double Area)` | Double | Terminal speed |
| `Fcc_ELASTIC(Double M1, Double V1, Double M2, Double V2)` | Vector | Velocities after the elastic collision |
| `Fcc_INELASTIC(Double M1, Double V1, Double M2, Double V2)` | Double | Velocity after the perfectly inelastic collision |
| `Fcc_KINETIC(Double Massa, Double Velocidade)` | Double | Kinetic energy |
| `Fcc_POTENTIAL(Double Massa, Double G, Double Altura)` | Double | Gravitational potential energy |
| `Fcc_SPRINGENERGY(Double K, Double Deformacao)` | Double | Elastic energy |
| `Fcc_MASSENERGY(Double Massa)` | Double | Rest energy |
| `Fcc_WORK(Double Forca, Double Deslocamento, Double Angulo)` | Double | Work |
| `Fcc_POWER(Double Trabalho, Double Tempo)` | Double | Average power |
| `Fcc_GRAVITY(Double M1, Double M2, Double Distancia)` | Double | Gravitational force |
| `Fcc_GRAVFIELD(Double Massa, Double Distancia)` | Double | Gravitational field |
| `Fcc_GRAVENERGY(Double M1, Double M2, Double Distancia)` | Double | Potential energy between two masses |
| `Fcc_CENTRIPETAL(Double Velocidade, Double Raio)` | Double | Centripetal acceleration |
| `Fcc_ANGULARSPEED(Double Periodo)` | Double | Angular speed |
| `Fcc_SPRINGPERIOD(Double Massa, Double K)` | Double | Period of the oscillator |
| `Fcc_PENDULUMPERIOD(Double Comprimento, Double G)` | Double | Period of the pendulum in small oscillations |
| `Fcc_HYDROSTATIC(Double P0, Double Densidade, Double G, Double Profundidade)` | Double | Pressure in the liquid |
| `Fcc_BUOYANCY(Double Densidade, Double Volume, Double G)` | Double | Buoyancy |
| `Fcc_IDEALGAS(Double Mols, Double Temperatura, Double Volume)` | Double | Pressure of the ideal gas |
| `Fcc_HEAT(Double Massa, Double CalorEspecifico, Double Variacao)` | Double | Sensible heat |
| `Fcc_EXPANSION(Double Comprimento, Double Coeficiente, Double Variacao)` | Double | Length after the expansion |
| `Fcc_CARNOT(Double Quente, Double Fria)` | Double | Maximum efficiency between absolute temperatures |
| `Fcc_CONDUCTION(Double Condutividade, Double Area, Double Variacao, Double Espessura)` | Double | Heat flow |
| `Fcc_RADIATION(Double Emissividade, Double Area, Double Temperatura)` | Double | Radiated power |
| `Fcc_GASSPEED(Double Temperatura, Double MassaMolar)` | Double | Root mean square speed |
| `Fcc_ADIABATIC(Double P1, Double V1, Double V2, Double Gama)` | Double | Pressure after the adiabatic process |
| `Fcc_ISOTHERMALWORK(Double Mols, Double Temperatura, Double V1, Double V2)` | Double | Work of the gas in the isothermal process |
| `Fcc_ENTROPY(Double Calor, Double Temperatura)` | Double | Change of entropy |
| `Fcc_COULOMB(Double Q1, Double Q2, Double Distancia)` | Double | Electric force. Positive in repulsion |
| `Fcc_ELECTRICFIELD(Double Carga, Double Distancia)` | Double | Electric field |
| `Fcc_ELECTRICPOTENTIAL(Double Carga, Double Distancia)` | Double | Electric potential |
| `Fcc_OHM(Double Resistencia, Double Corrente)` | Double | Voltage |
| `Fcc_JOULE(Double Resistencia, Double Corrente)` | Double | Dissipated power |
| `Fcc_RSERIES(Vector Resistencias)` | Double | Resistance in series |
| `Fcc_RPARALLEL(Vector Resistencias)` | Double | Resistance in parallel |
| `Fcc_CAPENERGY(Double Capacitancia, Double Tensao)` | Double | Energy of the capacitor |
| `Fcc_PLATECAP(Double Permissividade, Double Area, Double Distancia)` | Double | Capacitance of parallel plates |
| `Fcc_CAPCHARGE(Double R, Double C, Double Tensao, Double T)` | Double | Voltage of the charging capacitor |
| `Fcc_WIREFIELD(Double Corrente, Double Distancia)` | Double | Magnetic field of the straight wire |
| `Fcc_SOLENOIDFIELD(Double EspirasPorMetro, Double Corrente)` | Double | Magnetic field of the solenoid |
| `Fcc_FARADAY(Double Espiras, Double VariacaoFluxo, Double Tempo)` | Double | Induced electromotive force |
| `Fcc_LORENTZ(Double Carga, Vector E, Vector V, Vector B)` | Vector | Force on the charge |
| `Fcc_PHOTON(Double Frequencia)` | Double | Energy of the photon |
| `Fcc_WAVELENGTH(Double Velocidade, Double Frequencia)` | Double | Wavelength |
| `Fcc_LORENTZFACTOR(Double Velocidade)` | Double | Lorentz factor |
<!-- fim -->
