# AKASTRO

[🇺🇸 English](../../en/libraries/AKASTRO.md) · [🇧🇷 Português (Brasil)](../../libraries/AKASTRO.md) · [🇪🇸 Español](AKASTRO.md) · [🇫🇷 Français](../../fr-FR/libraries/AKASTRO.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKASTRO.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKASTRO.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKASTRO.md)

Astronomía y mecánica orbital. Reutiliza AKGEOMATH y la constante G de AKPHYS.

**Unidades.** SI y radianes. El paralaje se expresa en segundos de arco, y las distancias de `PARALLAX` y `MAGDIST`, en pársecs.

**Hipótesis y limitaciones**

- Dos cuerpos, sin perturbaciones, sin arrastre y sin presión de radiación.
- **Solo órbitas elípticas**, con excentricidad de 0 a menos de 1. `VISVIVA` también admite hipérbolas, con semieje negativo.
- Las coordenadas son ecuatoriales J2000. **No hay precesión, nutación ni aberración**, lo que suma unos 50 segundos de arco por año a partir de 2000.
- El tiempo sidéreo es el medio de Greenwich (IAU 1982), con UTC en lugar de UT1. La diferencia es de hasta 0,9 s.
- Las coordenadas horizontales no tienen refracción. El azimut va del norte hacia el este.
- `BODYAXIS` proporciona semiejes medios de J2000. Sirven para períodos, no para efemérides.
- `HOHMANN` supone órbitas circulares en el mismo plano. `ROCHE` es el límite del satélite rígido.
- `REDSHIFTSPEED` utiliza el efecto Doppler relativista, sin expansión del espacio.

**Elementos orbitales.** `[a, e, i, nodo, argumento do periastro, anomalia verdadeira]` (semieje mayor, excentricidad, inclinación, nodo, argumento del periastro y anomalía verdadera). Sin inclinación, el nodo es 0. En órbita circular, el argumento es 0.

No utilice para navegación, lanzamiento o predicción de aproximaciones entre objetos.

[Ejemplo ejecutable](../../../examples/libraries/akastro.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_BODYGM(Str Corpo)` | Double | Parámetro gravitatorio: sol, mercurio, venus, terra, lua, marte, jupiter, saturno, urano o netuno |
| `Fcc_BODYMASS(Str Corpo)` | Double | Masa |
| `Fcc_BODYRADIUS(Str Corpo)` | Double | Radio medio |
| `Fcc_BODYAXIS(Str Corpo)` | Double | Semieje mayor de la órbita |
| `Fcc_PARALLAX(Double Segundos)` | Double | Distancia en pársecs a partir del paralaje en segundos de arco |
| `Fcc_MAGDIST(Double Aparente, Double Absoluta)` | Double | Distancia en pársecs por las magnitudes |
| `Fcc_ABSMAG(Double Aparente, Double Parsecs)` | Double | Magnitud absoluta |
| `Fcc_REDSHIFTSPEED(Double Z)` | Double | Velocidad radial relativista |
| `Fcc_ORBITPERIOD(Double Semieixo, Double GM)` | Double | Período orbital |
| `Fcc_ORBITSPEED(Double Raio, Double GM)` | Double | Velocidad de la órbita circular |
| `Fcc_ESCAPESPEED(Double Raio, Double GM)` | Double | Velocidad de escape |
| `Fcc_VISVIVA(Double Raio, Double Semieixo, Double GM)` | Double | Velocidad en un punto de la órbita |
| `Fcc_ORBITAXIS(Double Periodo, Double GM)` | Double | Semieje mayor por el período |
| `Fcc_PERIAPSIS(Double Semieixo, Double Excentricidade)` | Double | Distancia menor |
| `Fcc_APOAPSIS(Double Semieixo, Double Excentricidade)` | Double | Distancia mayor |
| `Fcc_SYNODIC(Double T1, Double T2)` | Double | Período sinódico |
| `Fcc_HILL(Double Semieixo, Double Excentricidade, Double Massa, Double MassaCentral)` | Double | Radio de la esfera de Hill |
| `Fcc_ROCHE(Double Raio, Double Densidade, Double DensidadeSatelite)` | Double | Límite de Roche del satélite rígido |
| `Fcc_SCHWARZSCHILD(Double Massa)` | Double | Radio de Schwarzschild |
| `Fcc_KEPLER(Double AnomaliaMedia, Double Excentricidade)` | Double | Anomalía excéntrica |
| `Fcc_TRUEANOMALY(Double AnomaliaExcentrica, Double Excentricidade)` | Double | Anomalía verdadera |
| `Fcc_MEANANOMALY(Double Tempo, Double Periodo)` | Double | Anomalía media desde el periastro |
| `Fcc_ORBITRADIUS(Double Semieixo, Double Excentricidade, Double AnomaliaVerdadeira)` | Double | Distancia al foco |
| `Fcc_HOHMANN(Double R1, Double R2, Double GM)` | Vector | Dos variaciones de velocidad y el tiempo de la transferencia |
| `Fcc_ORBITSTATE(Vector Elementos, Double GM)` | Vector | Posición y velocidad a partir de [a, e, i, nodo, argumento, anomalía] |
| `Fcc_ORBITELEMENTS(Vector Estado, Double GM)` | Vector | Elementos orbitales a partir de la posición y velocidad |
| `Fcc_JULIANDATE(Double SegundosUnix)` | Double | Fecha juliana |
| `Fcc_SIDEREAL(Double DataJuliana, Double Longitude)` | Double | Tiempo sidéreo medio local en radianes |
| `Fcc_EQ2ECL(Double Ascensao, Double Declinacao)` | Vector | Ecuatoriales a eclípticas J2000 |
| `Fcc_ECL2EQ(Double Longitude, Double Latitude)` | Vector | Eclípticas a ecuatoriales J2000 |
| `Fcc_EQ2GAL(Double Ascensao, Double Declinacao)` | Vector | Ecuatoriales a galácticas |
| `Fcc_GAL2EQ(Double Longitude, Double Latitude)` | Vector | Galácticas a ecuatoriales |
| `Fcc_EQ2HOR(Double Ascensao, Double Declinacao, Double Latitude, Double TempoSideral)` | Vector | Acimut, de norte a este, y altura |
| `Fcc_HOR2EQ(Double Azimute, Double Altura, Double Latitude, Double TempoSideral)` | Vector | Ascensión recta y declinación |
| `Fcc_SKYDIST(Double A1, Double D1, Double A2, Double D2)` | Double | Separación angular |
| `Fcc_HMS2RAD(Double Horas, Double Minutos, Double Segundos)` | Double | Ascensión recta en radianes |
| `Fcc_DMS2RAD(Double Graus, Double Minutos, Double Segundos)` | Double | Ángulo en radianes. El signo es el de los grados |
<!-- fim -->
