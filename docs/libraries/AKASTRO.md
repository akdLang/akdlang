# AKASTRO

[🇺🇸 English](../en/libraries/AKASTRO.md) · [🇧🇷 Português (Brasil)](AKASTRO.md) · [🇪🇸 Español](../es-ES/libraries/AKASTRO.md) · [🇫🇷 Français](../fr-FR/libraries/AKASTRO.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKASTRO.md) · [🇯🇵 日本語](../ja-JP/libraries/AKASTRO.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKASTRO.md)

Astronomia e mecânica orbital. Reutiliza a AKGEOMATH e a constante G da AKPHYS.

**Unidades.** SI e radianos. A paralaxe é em segundos de arco e as distâncias de `PARALLAX` e `MAGDIST`, em parsecs.

**Hipóteses e limitações**

- Dois corpos, sem perturbações, sem arrasto e sem pressão de radiação.
- **Só órbitas elípticas**, com excentricidade de 0 a menos de 1. `VISVIVA` também aceita hipérboles, com semieixo negativo.
- As coordenadas são equatoriais J2000. **Não há precessão, nutação nem aberração**, o que soma cerca de 50 segundos de arco por ano a partir de 2000.
- O tempo sideral é o médio de Greenwich (IAU 1982), com UTC no lugar de UT1. A diferença é de até 0,9 s.
- As coordenadas horizontais não têm refração. O azimute vai do norte para o leste.
- `BODYAXIS` traz semieixos médios de J2000. Eles servem para períodos, não para efemérides.
- `HOHMANN` supõe órbitas circulares no mesmo plano. `ROCHE` é o limite do satélite rígido.
- `REDSHIFTSPEED` usa o efeito Doppler relativístico, sem expansão do espaço.

**Elementos orbitais.** `[a, e, i, nodo, argumento do periastro, anomalia verdadeira]`. Sem inclinação, o nodo é 0. Em órbita circular, o argumento é 0.

Não use para navegação, lançamento ou previsão de aproximação entre objetos.

[Exemplo executável](../../examples/libraries/akastro.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_BODYGM(Str Corpo)` | Double | Parâmetro gravitacional: sol, mercurio, venus, terra, lua, marte, jupiter, saturno, urano ou netuno |
| `Fcc_BODYMASS(Str Corpo)` | Double | Massa |
| `Fcc_BODYRADIUS(Str Corpo)` | Double | Raio médio |
| `Fcc_BODYAXIS(Str Corpo)` | Double | Semieixo maior da órbita |
| `Fcc_PARALLAX(Double Segundos)` | Double | Distância em parsecs pela paralaxe em segundos de arco |
| `Fcc_MAGDIST(Double Aparente, Double Absoluta)` | Double | Distância em parsecs pelas magnitudes |
| `Fcc_ABSMAG(Double Aparente, Double Parsecs)` | Double | Magnitude absoluta |
| `Fcc_REDSHIFTSPEED(Double Z)` | Double | Velocidade radial relativística |
| `Fcc_ORBITPERIOD(Double Semieixo, Double GM)` | Double | Período orbital |
| `Fcc_ORBITSPEED(Double Raio, Double GM)` | Double | Velocidade da órbita circular |
| `Fcc_ESCAPESPEED(Double Raio, Double GM)` | Double | Velocidade de escape |
| `Fcc_VISVIVA(Double Raio, Double Semieixo, Double GM)` | Double | Velocidade em um ponto da órbita |
| `Fcc_ORBITAXIS(Double Periodo, Double GM)` | Double | Semieixo maior pelo período |
| `Fcc_PERIAPSIS(Double Semieixo, Double Excentricidade)` | Double | Menor distância |
| `Fcc_APOAPSIS(Double Semieixo, Double Excentricidade)` | Double | Maior distância |
| `Fcc_SYNODIC(Double T1, Double T2)` | Double | Período sinódico |
| `Fcc_HILL(Double Semieixo, Double Excentricidade, Double Massa, Double MassaCentral)` | Double | Raio da esfera de Hill |
| `Fcc_ROCHE(Double Raio, Double Densidade, Double DensidadeSatelite)` | Double | Limite de Roche do satélite rígido |
| `Fcc_SCHWARZSCHILD(Double Massa)` | Double | Raio de Schwarzschild |
| `Fcc_KEPLER(Double AnomaliaMedia, Double Excentricidade)` | Double | Anomalia excêntrica |
| `Fcc_TRUEANOMALY(Double AnomaliaExcentrica, Double Excentricidade)` | Double | Anomalia verdadeira |
| `Fcc_MEANANOMALY(Double Tempo, Double Periodo)` | Double | Anomalia média desde o periastro |
| `Fcc_ORBITRADIUS(Double Semieixo, Double Excentricidade, Double AnomaliaVerdadeira)` | Double | Distância ao foco |
| `Fcc_HOHMANN(Double R1, Double R2, Double GM)` | Vector | Duas variações de velocidade e o tempo da transferência |
| `Fcc_ORBITSTATE(Vector Elementos, Double GM)` | Vector | Posição e velocidade a partir de [a, e, i, nodo, argumento, anomalia] |
| `Fcc_ORBITELEMENTS(Vector Estado, Double GM)` | Vector | Elementos orbitais a partir da posição e velocidade |
| `Fcc_JULIANDATE(Double SegundosUnix)` | Double | Data juliana |
| `Fcc_SIDEREAL(Double DataJuliana, Double Longitude)` | Double | Tempo sideral médio local em radianos |
| `Fcc_EQ2ECL(Double Ascensao, Double Declinacao)` | Vector | Equatoriais para eclípticas J2000 |
| `Fcc_ECL2EQ(Double Longitude, Double Latitude)` | Vector | Eclípticas para equatoriais J2000 |
| `Fcc_EQ2GAL(Double Ascensao, Double Declinacao)` | Vector | Equatoriais para galácticas |
| `Fcc_GAL2EQ(Double Longitude, Double Latitude)` | Vector | Galácticas para equatoriais |
| `Fcc_EQ2HOR(Double Ascensao, Double Declinacao, Double Latitude, Double TempoSideral)` | Vector | Azimute, do norte para leste, e altura |
| `Fcc_HOR2EQ(Double Azimute, Double Altura, Double Latitude, Double TempoSideral)` | Vector | Ascensão reta e declinação |
| `Fcc_SKYDIST(Double A1, Double D1, Double A2, Double D2)` | Double | Separação angular |
| `Fcc_HMS2RAD(Double Horas, Double Minutos, Double Segundos)` | Double | Ascensão reta em radianos |
| `Fcc_DMS2RAD(Double Graus, Double Minutos, Double Segundos)` | Double | Ângulo em radianos. O sinal é o dos graus |
<!-- fim -->
