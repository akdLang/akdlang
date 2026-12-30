# AKASTRO

[🇺🇸 English](../../en/libraries/AKASTRO.md) · [🇧🇷 Português (Brasil)](../../libraries/AKASTRO.md) · [🇪🇸 Español](../../es-ES/libraries/AKASTRO.md) · [🇫🇷 Français](../../fr-FR/libraries/AKASTRO.md) · [🇩🇪 Deutsch](AKASTRO.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKASTRO.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKASTRO.md)

Astronomie und Bahnmechanik. Verwendet AKGEOMATH sowie die Konstante G aus AKPHYS.

**Einheiten.** SI-Einheiten und Bogenmaß. Die Parallaxe wird in Bogensekunden angegeben, die Entfernungen von `PARALLAX` und `MAGDIST` in Parsec.

**Annahmen und Einschränkungen**

- Zwei Körper, ohne Störungen, ohne Luftwiderstand und ohne Strahlungsdruck.
- **Nur elliptische Umlaufbahnen**, mit Exzentrizität von 0 (einschließlich) bis 1 (ausschließlich). `VISVIVA` akzeptiert ebenfalls Hyperbeln mit negativem Wert für die große Halbachse.
- Die Koordinaten sind äquatorial J2000. **Präzession, Nutation und Aberration werden nicht berücksichtigt**, was sich ab 2000 auf etwa 50 Bogensekunden pro Jahr summiert.
- Die Sternzeit ist die mittlere Greenwich-Sternzeit (IAU 1982), mit UTC anstelle von UT1. Die Differenz beträgt bis zu 0,9 s.
- Die Horizontkoordinaten berücksichtigen keine Refraktion. Der Azimut wird von Norden nach Osten gemessen.
- `BODYAXIS` liefert die mittleren Halbachsen von J2000. Sie sind für Umlaufzeiten gedacht, nicht für Ephemeriden.
- `HOHMANN` setzt kreisförmige Bahnen in derselben Ebene voraus. `ROCHE` gibt die Grenze für einen starren Satelliten an.
- `REDSHIFTSPEED` verwendet den relativistischen Dopplereffekt ohne Expansion des Raums.

**Bahnelemente.** `[a, e, i, nodo, argumento do periastro, anomalia verdadeira]` (große Halbachse, Exzentrizität, Inklination, Knoten, Periapsisargument, wahre Anomalie). Ohne Inklination ist der Knoten 0. Bei kreisförmiger Umlaufbahn ist das Argument 0.

Nicht zur Navigation, zum Start von Raumfahrzeugen oder zur Vorhersage von Annäherungen zwischen Objekten verwenden.

[Ausführbares Beispiel](../../../examples/libraries/akastro.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_BODYGM(Str Corpo)` | Double | Gravitationsparameter: sol, mercurio, venus, terra, lua, marte, jupiter, saturno, urano oder netuno |
| `Fcc_BODYMASS(Str Corpo)` | Double | Masse |
| `Fcc_BODYRADIUS(Str Corpo)` | Double | Mittlerer Radius |
| `Fcc_BODYAXIS(Str Corpo)` | Double | Große Halbachse der Bahn |
| `Fcc_PARALLAX(Double Segundos)` | Double | Entfernung in Parsec aus der Parallaxe in Bogensekunden |
| `Fcc_MAGDIST(Double Aparente, Double Absoluta)` | Double | Entfernung in Parsec aus den Helligkeiten |
| `Fcc_ABSMAG(Double Aparente, Double Parsecs)` | Double | Absolute Helligkeit |
| `Fcc_REDSHIFTSPEED(Double Z)` | Double | Relativistische Radialgeschwindigkeit |
| `Fcc_ORBITPERIOD(Double Semieixo, Double GM)` | Double | Umlaufzeit |
| `Fcc_ORBITSPEED(Double Raio, Double GM)` | Double | Geschwindigkeit der Kreisbahn |
| `Fcc_ESCAPESPEED(Double Raio, Double GM)` | Double | Fluchtgeschwindigkeit |
| `Fcc_VISVIVA(Double Raio, Double Semieixo, Double GM)` | Double | Geschwindigkeit an einem Punkt der Bahn |
| `Fcc_ORBITAXIS(Double Periodo, Double GM)` | Double | Große Halbachse aus der Umlaufzeit |
| `Fcc_PERIAPSIS(Double Semieixo, Double Excentricidade)` | Double | Kleinster Abstand |
| `Fcc_APOAPSIS(Double Semieixo, Double Excentricidade)` | Double | Größter Abstand |
| `Fcc_SYNODIC(Double T1, Double T2)` | Double | Synodische Periode |
| `Fcc_HILL(Double Semieixo, Double Excentricidade, Double Massa, Double MassaCentral)` | Double | Radius der Hill-Sphäre |
| `Fcc_ROCHE(Double Raio, Double Densidade, Double DensidadeSatelite)` | Double | Roche-Grenze des starren Satelliten |
| `Fcc_SCHWARZSCHILD(Double Massa)` | Double | Schwarzschild-Radius |
| `Fcc_KEPLER(Double AnomaliaMedia, Double Excentricidade)` | Double | Exzentrische Anomalie |
| `Fcc_TRUEANOMALY(Double AnomaliaExcentrica, Double Excentricidade)` | Double | Wahre Anomalie |
| `Fcc_MEANANOMALY(Double Tempo, Double Periodo)` | Double | Mittlere Anomalie seit dem Periapsisdurchgang |
| `Fcc_ORBITRADIUS(Double Semieixo, Double Excentricidade, Double AnomaliaVerdadeira)` | Double | Abstand zum Brennpunkt |
| `Fcc_HOHMANN(Double R1, Double R2, Double GM)` | Vector | Zwei Geschwindigkeitsänderungen und die Transferzeit |
| `Fcc_ORBITSTATE(Vector Elementos, Double GM)` | Vector | Ort und Geschwindigkeit aus [a, e, i, Knoten, Argument, Anomalie] |
| `Fcc_ORBITELEMENTS(Vector Estado, Double GM)` | Vector | Bahnelemente aus Ort und Geschwindigkeit |
| `Fcc_JULIANDATE(Double SegundosUnix)` | Double | Julianisches Datum |
| `Fcc_SIDEREAL(Double DataJuliana, Double Longitude)` | Double | Mittlere lokale Sternzeit im Bogenmaß |
| `Fcc_EQ2ECL(Double Ascensao, Double Declinacao)` | Vector | Äquatorial in ekliptikal J2000 |
| `Fcc_ECL2EQ(Double Longitude, Double Latitude)` | Vector | Ekliptikal in äquatorial J2000 |
| `Fcc_EQ2GAL(Double Ascensao, Double Declinacao)` | Vector | Äquatorial in galaktisch |
| `Fcc_GAL2EQ(Double Longitude, Double Latitude)` | Vector | Galaktisch in äquatorial |
| `Fcc_EQ2HOR(Double Ascensao, Double Declinacao, Double Latitude, Double TempoSideral)` | Vector | Azimut, von Nord nach Ost, und Höhe |
| `Fcc_HOR2EQ(Double Azimute, Double Altura, Double Latitude, Double TempoSideral)` | Vector | Rektaszension und Deklination |
| `Fcc_SKYDIST(Double A1, Double D1, Double A2, Double D2)` | Double | Winkelabstand |
| `Fcc_HMS2RAD(Double Horas, Double Minutos, Double Segundos)` | Double | Rektaszension im Bogenmaß |
| `Fcc_DMS2RAD(Double Graus, Double Minutos, Double Segundos)` | Double | Winkel im Bogenmaß. Das Vorzeichen ist das der Grade |
