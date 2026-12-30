# AKASTRO

[🇺🇸 English](AKASTRO.md) · [🇧🇷 Português (Brasil)](../../libraries/AKASTRO.md) · [🇪🇸 Español](../../es-ES/libraries/AKASTRO.md) · [🇫🇷 Français](../../fr-FR/libraries/AKASTRO.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKASTRO.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKASTRO.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKASTRO.md)

Astronomy and orbital mechanics using AKGEOMATH and the gravitational constant G from AKPHYS.

**Units.** SI and radians. Parallax is in arcseconds, and distances in `PARALLAX` and `MAGDIST` are in parsecs.

**Assumptions and limitations**

- Two bodies, without perturbations, drag or radiation pressure.
- **Elliptical orbits only**, with eccentricity from 0 to less than 1. `VISVIVA` also accepts hyperbolas, with a negative semi-major axis.
- Coordinates are equatorial J2000. **There is no precession, nutation or aberration**, which amounts to about 50 arcseconds per year from 2000.
- Sidereal time is Greenwich mean sidereal time (IAU 1982), using UTC instead of UT1. The difference is at most 0.9 s.
- Horizontal coordinates do not include refraction. Azimuth is measured from north toward east.
- `BODYAXIS` provides J2000 mean semi-major axes. They are suitable for periods, not ephemerides.
- `HOHMANN` assumes coplanar circular orbits. `ROCHE` is the limit for a rigid satellite.
- `REDSHIFTSPEED` uses the relativistic Doppler effect, without accounting for the expansion of space.

**Orbital elements.** `[a, e, i, nodo, argumento do periastro, anomalia verdadeira]` (a, e, i, ascending node, argument of periapsis, true anomaly). Without inclination, the node is 0. In a circular orbit, the argument is 0.

Do not use this library for navigation, launch operations or predicting close approaches between objects.

[Executable example](../../../examples/libraries/akastro.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_BODYGM(Str Corpo)` | Double | Gravitational parameter: sol, mercurio, venus, terra, lua, marte, jupiter, saturno, urano or netuno |
| `Fcc_BODYMASS(Str Corpo)` | Double | Mass |
| `Fcc_BODYRADIUS(Str Corpo)` | Double | Mean radius |
| `Fcc_BODYAXIS(Str Corpo)` | Double | Semi-major axis of the orbit |
| `Fcc_PARALLAX(Double Segundos)` | Double | Distance in parsecs from the parallax in arcseconds |
| `Fcc_MAGDIST(Double Aparente, Double Absoluta)` | Double | Distance in parsecs from the magnitudes |
| `Fcc_ABSMAG(Double Aparente, Double Parsecs)` | Double | Absolute magnitude |
| `Fcc_REDSHIFTSPEED(Double Z)` | Double | Relativistic radial velocity |
| `Fcc_ORBITPERIOD(Double Semieixo, Double GM)` | Double | Orbital period |
| `Fcc_ORBITSPEED(Double Raio, Double GM)` | Double | Speed of the circular orbit |
| `Fcc_ESCAPESPEED(Double Raio, Double GM)` | Double | Escape speed |
| `Fcc_VISVIVA(Double Raio, Double Semieixo, Double GM)` | Double | Speed at a point of the orbit |
| `Fcc_ORBITAXIS(Double Periodo, Double GM)` | Double | Semi-major axis from the period |
| `Fcc_PERIAPSIS(Double Semieixo, Double Excentricidade)` | Double | Shortest distance |
| `Fcc_APOAPSIS(Double Semieixo, Double Excentricidade)` | Double | Longest distance |
| `Fcc_SYNODIC(Double T1, Double T2)` | Double | Synodic period |
| `Fcc_HILL(Double Semieixo, Double Excentricidade, Double Massa, Double MassaCentral)` | Double | Radius of the Hill sphere |
| `Fcc_ROCHE(Double Raio, Double Densidade, Double DensidadeSatelite)` | Double | Roche limit of the rigid satellite |
| `Fcc_SCHWARZSCHILD(Double Massa)` | Double | Schwarzschild radius |
| `Fcc_KEPLER(Double AnomaliaMedia, Double Excentricidade)` | Double | Eccentric anomaly |
| `Fcc_TRUEANOMALY(Double AnomaliaExcentrica, Double Excentricidade)` | Double | True anomaly |
| `Fcc_MEANANOMALY(Double Tempo, Double Periodo)` | Double | Mean anomaly since periapsis |
| `Fcc_ORBITRADIUS(Double Semieixo, Double Excentricidade, Double AnomaliaVerdadeira)` | Double | Distance to the focus |
| `Fcc_HOHMANN(Double R1, Double R2, Double GM)` | Vector | Two changes of speed and the time of the transfer |
| `Fcc_ORBITSTATE(Vector Elementos, Double GM)` | Vector | Position and velocity from [a, e, i, node, argument, anomaly] |
| `Fcc_ORBITELEMENTS(Vector Estado, Double GM)` | Vector | Orbital elements from the position and velocity |
| `Fcc_JULIANDATE(Double SegundosUnix)` | Double | Julian date |
| `Fcc_SIDEREAL(Double DataJuliana, Double Longitude)` | Double | Local mean sidereal time in radians |
| `Fcc_EQ2ECL(Double Ascensao, Double Declinacao)` | Vector | Equatorial to ecliptic J2000 |
| `Fcc_ECL2EQ(Double Longitude, Double Latitude)` | Vector | Ecliptic to equatorial J2000 |
| `Fcc_EQ2GAL(Double Ascensao, Double Declinacao)` | Vector | Equatorial to galactic |
| `Fcc_GAL2EQ(Double Longitude, Double Latitude)` | Vector | Galactic to equatorial |
| `Fcc_EQ2HOR(Double Ascensao, Double Declinacao, Double Latitude, Double TempoSideral)` | Vector | Azimuth, from north to east, and altitude |
| `Fcc_HOR2EQ(Double Azimute, Double Altura, Double Latitude, Double TempoSideral)` | Vector | Right ascension and declination |
| `Fcc_SKYDIST(Double A1, Double D1, Double A2, Double D2)` | Double | Angular separation |
| `Fcc_HMS2RAD(Double Horas, Double Minutos, Double Segundos)` | Double | Right ascension in radians |
| `Fcc_DMS2RAD(Double Graus, Double Minutos, Double Segundos)` | Double | Angle in radians. The sign is that of the degrees |
