# AKASTRO

[🇺🇸 English](../../en/libraries/AKASTRO.md) · [🇧🇷 Português (Brasil)](../../libraries/AKASTRO.md) · [🇪🇸 Español](../../es-ES/libraries/AKASTRO.md) · [🇫🇷 Français](AKASTRO.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKASTRO.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKASTRO.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKASTRO.md)

Astronomie et mécanique orbitale. Réutilise AKGEOMATH et la constante G d’AKPHYS.

**Unités.** SI et radians. La parallaxe est exprimée en secondes d’arc et les distances de `PARALLAX` et `MAGDIST`, en parsecs.

**Hypothèses et limites**

- Deux corps, sans perturbations, sans traînée ni pression de radiation.
- **Orbites elliptiques uniquement**, avec une excentricité comprise entre 0 inclus et 1 exclu. `VISVIVA` accepte aussi les hyperboles, avec un demi-grand axe négatif.
- Les coordonnées sont équatoriales J2000. **Aucune précession, nutation ni aberration** n’est prise en compte, ce qui représente environ 50 secondes d’arc par an à partir de 2000.
- Le temps sidéral est le temps sidéral moyen de Greenwich (IAU 1982), avec UTC au lieu de UT1. L’écart atteint au plus 0,9 s.
- Les coordonnées horizontales ne tiennent pas compte de la réfraction. L’azimut va du nord vers l’est.
- `BODYAXIS` fournit les demi-grands axes moyens de J2000. Ils servent au calcul de périodes, et non d’éphémérides.
- `HOHMANN` suppose des orbites circulaires dans le même plan. `ROCHE` est la limite du satellite rigide.
- `REDSHIFTSPEED` utilise l’effet Doppler relativiste, sans expansion de l’espace.

**Éléments orbitaux.** `[a, e, i, nodo, argumento do periastro, anomalia verdadeira]` : demi-grand axe, excentricité, inclinaison, nœud, argument du périastre et anomalie vraie. Sans inclinaison, le nœud est fixé à 0. En orbite circulaire, l’argument vaut 0.

Ne pas utiliser pour la navigation, le lancement ou la prévision du rapprochement d’objets.

[Exemple exécutable](../../../examples/libraries/akastro.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_BODYGM(Str Corpo)` | Double | Paramètre gravitationnel : sol, mercurio, venus, terra, lua, marte, jupiter, saturno, urano ou netuno |
| `Fcc_BODYMASS(Str Corpo)` | Double | Masse |
| `Fcc_BODYRADIUS(Str Corpo)` | Double | Rayon moyen |
| `Fcc_BODYAXIS(Str Corpo)` | Double | Demi-grand axe de l'orbite |
| `Fcc_PARALLAX(Double Segundos)` | Double | Distance en parsecs par la parallaxe en secondes d'arc |
| `Fcc_MAGDIST(Double Aparente, Double Absoluta)` | Double | Distance en parsecs par les magnitudes |
| `Fcc_ABSMAG(Double Aparente, Double Parsecs)` | Double | Magnitude absolue |
| `Fcc_REDSHIFTSPEED(Double Z)` | Double | Vitesse radiale relativiste |
| `Fcc_ORBITPERIOD(Double Semieixo, Double GM)` | Double | Période orbitale |
| `Fcc_ORBITSPEED(Double Raio, Double GM)` | Double | Vitesse de l'orbite circulaire |
| `Fcc_ESCAPESPEED(Double Raio, Double GM)` | Double | Vitesse de libération |
| `Fcc_VISVIVA(Double Raio, Double Semieixo, Double GM)` | Double | Vitesse en un point de l'orbite |
| `Fcc_ORBITAXIS(Double Periodo, Double GM)` | Double | Demi-grand axe par la période |
| `Fcc_PERIAPSIS(Double Semieixo, Double Excentricidade)` | Double | Plus petite distance |
| `Fcc_APOAPSIS(Double Semieixo, Double Excentricidade)` | Double | Plus grande distance |
| `Fcc_SYNODIC(Double T1, Double T2)` | Double | Période synodique |
| `Fcc_HILL(Double Semieixo, Double Excentricidade, Double Massa, Double MassaCentral)` | Double | Rayon de la sphère de Hill |
| `Fcc_ROCHE(Double Raio, Double Densidade, Double DensidadeSatelite)` | Double | Limite de Roche du satellite rigide |
| `Fcc_SCHWARZSCHILD(Double Massa)` | Double | Rayon de Schwarzschild |
| `Fcc_KEPLER(Double AnomaliaMedia, Double Excentricidade)` | Double | Anomalie excentrique |
| `Fcc_TRUEANOMALY(Double AnomaliaExcentrica, Double Excentricidade)` | Double | Anomalie vraie |
| `Fcc_MEANANOMALY(Double Tempo, Double Periodo)` | Double | Anomalie moyenne depuis le périastre |
| `Fcc_ORBITRADIUS(Double Semieixo, Double Excentricidade, Double AnomaliaVerdadeira)` | Double | Distance au foyer |
| `Fcc_HOHMANN(Double R1, Double R2, Double GM)` | Vector | Deux variations de vitesse et la durée du transfert |
| `Fcc_ORBITSTATE(Vector Elementos, Double GM)` | Vector | Position et vitesse à partir de [a, e, i, nœud, argument, anomalie] |
| `Fcc_ORBITELEMENTS(Vector Estado, Double GM)` | Vector | Éléments orbitaux à partir de la position et de la vitesse |
| `Fcc_JULIANDATE(Double SegundosUnix)` | Double | Date julienne |
| `Fcc_SIDEREAL(Double DataJuliana, Double Longitude)` | Double | Temps sidéral moyen local en radians |
| `Fcc_EQ2ECL(Double Ascensao, Double Declinacao)` | Vector | Équatoriales vers écliptiques J2000 |
| `Fcc_ECL2EQ(Double Longitude, Double Latitude)` | Vector | Écliptiques vers équatoriales J2000 |
| `Fcc_EQ2GAL(Double Ascensao, Double Declinacao)` | Vector | Équatoriales vers galactiques |
| `Fcc_GAL2EQ(Double Longitude, Double Latitude)` | Vector | Galactiques vers équatoriales |
| `Fcc_EQ2HOR(Double Ascensao, Double Declinacao, Double Latitude, Double TempoSideral)` | Vector | Azimut, du nord vers l'est, et hauteur |
| `Fcc_HOR2EQ(Double Azimute, Double Altura, Double Latitude, Double TempoSideral)` | Vector | Ascension droite et déclinaison |
| `Fcc_SKYDIST(Double A1, Double D1, Double A2, Double D2)` | Double | Séparation angulaire |
| `Fcc_HMS2RAD(Double Horas, Double Minutos, Double Segundos)` | Double | Ascension droite en radians |
| `Fcc_DMS2RAD(Double Graus, Double Minutos, Double Segundos)` | Double | Angle en radians. Le signe est celui des degrés |
<!-- fim -->
