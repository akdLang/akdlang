# AKPHYS

[🇺🇸 English](../../en/libraries/AKPHYS.md) · [🇧🇷 Português (Brasil)](../../libraries/AKPHYS.md) · [🇪🇸 Español](../../es-ES/libraries/AKPHYS.md) · [🇫🇷 Français](AKPHYS.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKPHYS.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKPHYS.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKPHYS.md)

Formules de physique classique et constantes du CODATA 2022.

- Tout est exprimé en unités SI et en radians. Utilisez AKUNIT pour les conversions.
- `PHYSCONST` accepte `c G h hbar e k NA R F eps0 mu0 me mp mn u alpha sigma a0 Rinf wien g atm`.

**Hypothèses**

- Mouvement balistique sans résistance de l’air, avec départ et arrivée à la même hauteur et gravité constante.
- `DRAG` et `TERMINALSPEED` utilisent une traînée quadratique avec coefficient constant.
- `PENDULUMPERIOD` s’applique aux petites oscillations.
- `ELASTIC` et `INELASTIC` représentent des collisions à une dimension.
- Gaz parfaits. `RADIATION` représente la puissance émise, sans celle absorbée depuis l’environnement.
- `WIREFIELD` représente un fil infini et `SOLENOIDFIELD` un solénoïde long, tous deux dans le vide.
- À l’exception de l’énergie au repos et du facteur de Lorentz, les formules ne sont pas relativistes.

**Erreurs.** Masse, résistance ou distance dépourvue de sens physique, et résultat non fini.

[Exemple exécutable](../../../examples/libraries/akphys.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_PHYSCONST(Str Nome)` | Double | Constante CODATA 2022 : c, G, h, hbar, k, e, NA, R, F, eps0, mu0, sigma, wien, me, mp, mn, u, a0, Rinf, alpha, g ou atm |
| `Fcc_POSITIONAT(Double X0, Double V0, Double A, Double T)` | Double | Position en mouvement uniformément accéléré |
| `Fcc_VELOCITYAT(Double V0, Double A, Double T)` | Double | Vitesse en mouvement uniformément accéléré |
| `Fcc_TORRICELLI(Double V0, Double A, Double Deslocamento)` | Double | Vitesse après le déplacement |
| `Fcc_LAUNCHRANGE(Double V, Double Angulo, Double G)` | Double | Portée du tir sans traînée |
| `Fcc_LAUNCHHEIGHT(Double V, Double Angulo, Double G)` | Double | Hauteur maximale du tir |
| `Fcc_LAUNCHTIME(Double V, Double Angulo, Double G)` | Double | Durée de vol du tir |
| `Fcc_LAUNCHAT(Double V, Double Angulo, Double G, Double T)` | Vector | Position [x, y] du tir |
| `Fcc_FORCE(Double Massa, Double Aceleracao)` | Double | Force résultante, ou poids avec la gravité |
| `Fcc_FRICTION(Double Coeficiente, Double Normal)` | Double | Force de frottement |
| `Fcc_INCLINE(Double Angulo, Double Atrito, Double G)` | Double | Accélération sur le plan incliné |
| `Fcc_MOMENTUM(Double Massa, Double Velocidade)` | Double | Quantité de mouvement |
| `Fcc_SPRINGFORCE(Double K, Double Deformacao)` | Double | Force du ressort |
| `Fcc_DRAG(Double Densidade, Double Velocidade, Double Coeficiente, Double Area)` | Double | Traînée quadratique |
| `Fcc_TERMINALSPEED(Double Massa, Double G, Double Densidade, Double Coeficiente, Double Area)` | Double | Vitesse limite |
| `Fcc_ELASTIC(Double M1, Double V1, Double M2, Double V2)` | Vector | Vitesses après le choc élastique |
| `Fcc_INELASTIC(Double M1, Double V1, Double M2, Double V2)` | Double | Vitesse après le choc parfaitement inélastique |
| `Fcc_KINETIC(Double Massa, Double Velocidade)` | Double | Énergie cinétique |
| `Fcc_POTENTIAL(Double Massa, Double G, Double Altura)` | Double | Énergie potentielle de pesanteur |
| `Fcc_SPRINGENERGY(Double K, Double Deformacao)` | Double | Énergie élastique |
| `Fcc_MASSENERGY(Double Massa)` | Double | Énergie au repos |
| `Fcc_WORK(Double Forca, Double Deslocamento, Double Angulo)` | Double | Travail |
| `Fcc_POWER(Double Trabalho, Double Tempo)` | Double | Puissance moyenne |
| `Fcc_GRAVITY(Double M1, Double M2, Double Distancia)` | Double | Force gravitationnelle |
| `Fcc_GRAVFIELD(Double Massa, Double Distancia)` | Double | Champ gravitationnel |
| `Fcc_GRAVENERGY(Double M1, Double M2, Double Distancia)` | Double | Énergie potentielle entre deux masses |
| `Fcc_CENTRIPETAL(Double Velocidade, Double Raio)` | Double | Accélération centripète |
| `Fcc_ANGULARSPEED(Double Periodo)` | Double | Vitesse angulaire |
| `Fcc_SPRINGPERIOD(Double Massa, Double K)` | Double | Période de l'oscillateur |
| `Fcc_PENDULUMPERIOD(Double Comprimento, Double G)` | Double | Période du pendule aux petites oscillations |
| `Fcc_HYDROSTATIC(Double P0, Double Densidade, Double G, Double Profundidade)` | Double | Pression dans le liquide |
| `Fcc_BUOYANCY(Double Densidade, Double Volume, Double G)` | Double | Poussée d'Archimède |
| `Fcc_IDEALGAS(Double Mols, Double Temperatura, Double Volume)` | Double | Pression du gaz parfait |
| `Fcc_HEAT(Double Massa, Double CalorEspecifico, Double Variacao)` | Double | Chaleur sensible |
| `Fcc_EXPANSION(Double Comprimento, Double Coeficiente, Double Variacao)` | Double | Longueur après la dilatation |
| `Fcc_CARNOT(Double Quente, Double Fria)` | Double | Rendement maximal entre températures absolues |
| `Fcc_CONDUCTION(Double Condutividade, Double Area, Double Variacao, Double Espessura)` | Double | Flux de chaleur |
| `Fcc_RADIATION(Double Emissividade, Double Area, Double Temperatura)` | Double | Puissance rayonnée |
| `Fcc_GASSPEED(Double Temperatura, Double MassaMolar)` | Double | Vitesse quadratique moyenne |
| `Fcc_ADIABATIC(Double P1, Double V1, Double V2, Double Gama)` | Double | Pression après la transformation adiabatique |
| `Fcc_ISOTHERMALWORK(Double Mols, Double Temperatura, Double V1, Double V2)` | Double | Travail du gaz dans la transformation isotherme |
| `Fcc_ENTROPY(Double Calor, Double Temperatura)` | Double | Variation d'entropie |
| `Fcc_COULOMB(Double Q1, Double Q2, Double Distancia)` | Double | Force électrique. Positive en répulsion |
| `Fcc_ELECTRICFIELD(Double Carga, Double Distancia)` | Double | Champ électrique |
| `Fcc_ELECTRICPOTENTIAL(Double Carga, Double Distancia)` | Double | Potentiel électrique |
| `Fcc_OHM(Double Resistencia, Double Corrente)` | Double | Tension |
| `Fcc_JOULE(Double Resistencia, Double Corrente)` | Double | Puissance dissipée |
| `Fcc_RSERIES(Vector Resistencias)` | Double | Résistance en série |
| `Fcc_RPARALLEL(Vector Resistencias)` | Double | Résistance en parallèle |
| `Fcc_CAPENERGY(Double Capacitancia, Double Tensao)` | Double | Énergie du condensateur |
| `Fcc_PLATECAP(Double Permissividade, Double Area, Double Distancia)` | Double | Capacité de plaques parallèles |
| `Fcc_CAPCHARGE(Double R, Double C, Double Tensao, Double T)` | Double | Tension du condensateur en charge |
| `Fcc_WIREFIELD(Double Corrente, Double Distancia)` | Double | Champ magnétique du fil droit |
| `Fcc_SOLENOIDFIELD(Double EspirasPorMetro, Double Corrente)` | Double | Champ magnétique du solénoïde |
| `Fcc_FARADAY(Double Espiras, Double VariacaoFluxo, Double Tempo)` | Double | Force électromotrice induite |
| `Fcc_LORENTZ(Double Carga, Vector E, Vector V, Vector B)` | Vector | Force sur la charge |
| `Fcc_PHOTON(Double Frequencia)` | Double | Énergie du photon |
| `Fcc_WAVELENGTH(Double Velocidade, Double Frequencia)` | Double | Longueur d'onde |
| `Fcc_LORENTZFACTOR(Double Velocidade)` | Double | Facteur de Lorentz |
<!-- fim -->
