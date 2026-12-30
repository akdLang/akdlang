# AKPHYS

[🇺🇸 English](../../en/libraries/AKPHYS.md) · [🇧🇷 Português (Brasil)](../../libraries/AKPHYS.md) · [🇪🇸 Español](../../es-ES/libraries/AKPHYS.md) · [🇫🇷 Français](../../fr-FR/libraries/AKPHYS.md) · [🇩🇪 Deutsch](AKPHYS.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKPHYS.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKPHYS.md)

Formeln der klassischen Physik und Konstanten aus CODATA 2022.

- Alle Größen in SI-Einheiten und Bogenmaß. Verwenden Sie AKUNIT zur Konvertierung.
- `PHYSCONST` akzeptiert `c G h hbar e k NA R F eps0 mu0 me mp mn u alpha sigma a0 Rinf wien g atm`.

**Annahmen**

- Wurfbewegungen ohne Luftwiderstand, mit gleicher Abwurf- und Ankunftshöhe und konstanter Schwerkraft.
- `DRAG` und `TERMINALSPEED` verwenden quadratischen Strömungswiderstand mit konstantem Koeffizienten.
- `PENDULUMPERIOD` gilt bei kleinen Schwingungen.
- `ELASTIC` und `INELASTIC` betreffen eindimensionale Stöße.
- Ideale Gase. `RADIATION` liefert die emittierte Leistung ohne die aus der Umgebung absorbierte.
- `WIREFIELD` bezeichnet einen unendlich langen Draht, `SOLENOIDFIELD` eine lange Spule, beide im Vakuum.
- Abgesehen von Ruheenergie und Lorentzfaktor sind die Formeln nicht relativistisch.

**Fehler.** Physikalisch unzulässige Masse, Widerstand oder Entfernung sowie nichtendliches Ergebnis.

[Ausführbares Beispiel](../../../examples/libraries/akphys.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_PHYSCONST(Str Nome)` | Double | CODATA-2022-Konstante: c, G, h, hbar, k, e, NA, R, F, eps0, mu0, sigma, wien, me, mp, mn, u, a0, Rinf, alpha, g oder atm |
| `Fcc_POSITIONAT(Double X0, Double V0, Double A, Double T)` | Double | Ort bei gleichmäßig beschleunigter Bewegung |
| `Fcc_VELOCITYAT(Double V0, Double A, Double T)` | Double | Geschwindigkeit bei gleichmäßig beschleunigter Bewegung |
| `Fcc_TORRICELLI(Double V0, Double A, Double Deslocamento)` | Double | Geschwindigkeit nach der Strecke |
| `Fcc_LAUNCHRANGE(Double V, Double Angulo, Double G)` | Double | Wurfweite ohne Luftwiderstand |
| `Fcc_LAUNCHHEIGHT(Double V, Double Angulo, Double G)` | Double | Maximale Wurfhöhe |
| `Fcc_LAUNCHTIME(Double V, Double Angulo, Double G)` | Double | Flugdauer des Wurfs |
| `Fcc_LAUNCHAT(Double V, Double Angulo, Double G, Double T)` | Vector | Position [x, y] des Wurfs |
| `Fcc_FORCE(Double Massa, Double Aceleracao)` | Double | Resultierende Kraft oder Gewichtskraft mit der Schwerkraft |
| `Fcc_FRICTION(Double Coeficiente, Double Normal)` | Double | Reibungskraft |
| `Fcc_INCLINE(Double Angulo, Double Atrito, Double G)` | Double | Beschleunigung auf der schiefen Ebene |
| `Fcc_MOMENTUM(Double Massa, Double Velocidade)` | Double | Impuls |
| `Fcc_SPRINGFORCE(Double K, Double Deformacao)` | Double | Federkraft |
| `Fcc_DRAG(Double Densidade, Double Velocidade, Double Coeficiente, Double Area)` | Double | Quadratischer Luftwiderstand |
| `Fcc_TERMINALSPEED(Double Massa, Double G, Double Densidade, Double Coeficiente, Double Area)` | Double | Endgeschwindigkeit |
| `Fcc_ELASTIC(Double M1, Double V1, Double M2, Double V2)` | Vector | Geschwindigkeiten nach dem elastischen Stoß |
| `Fcc_INELASTIC(Double M1, Double V1, Double M2, Double V2)` | Double | Geschwindigkeit nach dem vollkommen unelastischen Stoß |
| `Fcc_KINETIC(Double Massa, Double Velocidade)` | Double | Kinetische Energie |
| `Fcc_POTENTIAL(Double Massa, Double G, Double Altura)` | Double | Potentielle Energie |
| `Fcc_SPRINGENERGY(Double K, Double Deformacao)` | Double | Federenergie |
| `Fcc_MASSENERGY(Double Massa)` | Double | Ruheenergie |
| `Fcc_WORK(Double Forca, Double Deslocamento, Double Angulo)` | Double | Arbeit |
| `Fcc_POWER(Double Trabalho, Double Tempo)` | Double | Mittlere Leistung |
| `Fcc_GRAVITY(Double M1, Double M2, Double Distancia)` | Double | Gravitationskraft |
| `Fcc_GRAVFIELD(Double Massa, Double Distancia)` | Double | Gravitationsfeld |
| `Fcc_GRAVENERGY(Double M1, Double M2, Double Distancia)` | Double | Potentielle Energie zwischen zwei Massen |
| `Fcc_CENTRIPETAL(Double Velocidade, Double Raio)` | Double | Zentripetalbeschleunigung |
| `Fcc_ANGULARSPEED(Double Periodo)` | Double | Winkelgeschwindigkeit |
| `Fcc_SPRINGPERIOD(Double Massa, Double K)` | Double | Periode des Oszillators |
| `Fcc_PENDULUMPERIOD(Double Comprimento, Double G)` | Double | Periode des Pendels bei kleinen Ausschlägen |
| `Fcc_HYDROSTATIC(Double P0, Double Densidade, Double G, Double Profundidade)` | Double | Druck in der Flüssigkeit |
| `Fcc_BUOYANCY(Double Densidade, Double Volume, Double G)` | Double | Auftrieb |
| `Fcc_IDEALGAS(Double Mols, Double Temperatura, Double Volume)` | Double | Druck des idealen Gases |
| `Fcc_HEAT(Double Massa, Double CalorEspecifico, Double Variacao)` | Double | Fühlbare Wärme |
| `Fcc_EXPANSION(Double Comprimento, Double Coeficiente, Double Variacao)` | Double | Länge nach der Ausdehnung |
| `Fcc_CARNOT(Double Quente, Double Fria)` | Double | Maximaler Wirkungsgrad zwischen absoluten Temperaturen |
| `Fcc_CONDUCTION(Double Condutividade, Double Area, Double Variacao, Double Espessura)` | Double | Wärmestrom |
| `Fcc_RADIATION(Double Emissividade, Double Area, Double Temperatura)` | Double | Strahlungsleistung |
| `Fcc_GASSPEED(Double Temperatura, Double MassaMolar)` | Double | Quadratisch gemittelte Geschwindigkeit |
| `Fcc_ADIABATIC(Double P1, Double V1, Double V2, Double Gama)` | Double | Druck nach der adiabatischen Zustandsänderung |
| `Fcc_ISOTHERMALWORK(Double Mols, Double Temperatura, Double V1, Double V2)` | Double | Arbeit des Gases bei der isothermen Zustandsänderung |
| `Fcc_ENTROPY(Double Calor, Double Temperatura)` | Double | Entropieänderung |
| `Fcc_COULOMB(Double Q1, Double Q2, Double Distancia)` | Double | Elektrische Kraft. Positiv bei Abstoßung |
| `Fcc_ELECTRICFIELD(Double Carga, Double Distancia)` | Double | Elektrisches Feld |
| `Fcc_ELECTRICPOTENTIAL(Double Carga, Double Distancia)` | Double | Elektrisches Potential |
| `Fcc_OHM(Double Resistencia, Double Corrente)` | Double | Spannung |
| `Fcc_JOULE(Double Resistencia, Double Corrente)` | Double | Verlustleistung |
| `Fcc_RSERIES(Vector Resistencias)` | Double | Reihenwiderstand |
| `Fcc_RPARALLEL(Vector Resistencias)` | Double | Parallelwiderstand |
| `Fcc_CAPENERGY(Double Capacitancia, Double Tensao)` | Double | Energie des Kondensators |
| `Fcc_PLATECAP(Double Permissividade, Double Area, Double Distancia)` | Double | Kapazität paralleler Platten |
| `Fcc_CAPCHARGE(Double R, Double C, Double Tensao, Double T)` | Double | Spannung des ladenden Kondensators |
| `Fcc_WIREFIELD(Double Corrente, Double Distancia)` | Double | Magnetfeld des geraden Leiters |
| `Fcc_SOLENOIDFIELD(Double EspirasPorMetro, Double Corrente)` | Double | Magnetfeld der Zylinderspule |
| `Fcc_FARADAY(Double Espiras, Double VariacaoFluxo, Double Tempo)` | Double | Induzierte elektromotorische Kraft |
| `Fcc_LORENTZ(Double Carga, Vector E, Vector V, Vector B)` | Vector | Kraft auf die Ladung |
| `Fcc_PHOTON(Double Frequencia)` | Double | Energie des Photons |
| `Fcc_WAVELENGTH(Double Velocidade, Double Frequencia)` | Double | Wellenlänge |
| `Fcc_LORENTZFACTOR(Double Velocidade)` | Double | Lorentzfaktor |
