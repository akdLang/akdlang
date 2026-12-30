# AKSIGNAL

[🇺🇸 English](../../en/libraries/AKSIGNAL.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSIGNAL.md) · [🇪🇸 Español](../../es-ES/libraries/AKSIGNAL.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSIGNAL.md) · [🇩🇪 Deutsch](AKSIGNAL.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSIGNAL.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSIGNAL.md)

Digitale Signale als Vector mit bis zu 8.192 Abtastwerten. Die Raten werden in Abtastwerten pro Sekunde angegeben.

- `CONVOLVE` und `CORRELATE` geben das vollständige Ergebnis mit N + M - 1 Abtastwerten zurück.
- `FIRLOW`, `FIRHIGH` und `FIRBAND` berechnen die Koeffizienten mit Hamming-Fenster; `FILTERFIR` wendet sie an. Die Anzahl der Koeffizienten ist ungerade. Das gefilterte Signal ist um (N - 1)/2 Abtastwerte verzögert.
- `BIQUADLOW` und `BIQUADHIGH` geben eine Sektion zweiter Ordnung zurück, die `FILTERBIQUAD` anwendet. Q = 0,7071 ergibt die Butterworth-Charakteristik.
- `FILTERIIR` akzeptiert beliebige Koeffizienten. Ein instabiles Filter beendet das Programm mit einem Fehler, wenn der Double-Wertebereich überschritten wird.
- `RESAMPLE` interpoliert linear und filtert nicht. Verwenden Sie vor einer Verringerung der Abtastrate mit `RESAMPLE` oder `DECIMATE` einen Tiefpass.
- `SAMPLE` tastet eine Funktion des Programms ab.

**Einschränkungen.** Audio und lange Signale müssen blockweise verarbeitet werden.

[Ausführbares Beispiel](../../../examples/libraries/aksignal.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_SINEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Sinuswelle |
| `Fcc_SQUAREWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Rechteckwelle |
| `Fcc_SAWWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Sägezahnwelle |
| `Fcc_TRIANGLEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Dreieckwelle |
| `Fcc_CHIRP(Int Amostras, Double F0, Double F1, Double Taxa)` | Vector | Sinuswelle mit von F0 bis F1 steigender Frequenz |
| `Fcc_SAMPLE(FBACK Double(Double) Funcao, Double T0, Double Taxa, Int Amostras)` | Vector | Abtastwerte einer Funktion des Programms |
| `Fcc_PEAK(Vector Sinal)` | Double | Größter Absolutwert |
| `Fcc_NORMALIZE(Vector Sinal)` | Vector | Signal mit Spitzenwert 1 |
| `Fcc_REMOVEMEAN(Vector Sinal)` | Vector | Signal mit Mittelwert null |
| `Fcc_ENERGY(Vector Sinal)` | Double | Summe der Quadrate |
| `Fcc_RMS(Vector Sinal)` | Double | Wurzel aus dem Mittel der Quadrate |
| `Fcc_CONVOLVE(Vector X, Vector Y)` | Vector | Vollständige Faltung |
| `Fcc_CORRELATE(Vector X, Vector Y)` | Vector | Vollständige Kreuzkorrelation. Verschiebung 0 liegt an der Position N von Y minus 1 |
| `Fcc_WINDOW(Str Nome, Int Amostras)` | Vector | Fenster rect, hann, hamming oder blackman |
| `Fcc_FIRLOW(Int Coeficientes, Double Corte, Double Taxa)` | Vector | FIR-Tiefpassfilter |
| `Fcc_FIRHIGH(Int Coeficientes, Double Corte, Double Taxa)` | Vector | FIR-Hochpassfilter |
| `Fcc_FIRBAND(Int Coeficientes, Double Inicio, Double Fim, Double Taxa)` | Vector | FIR-Bandpassfilter |
| `Fcc_FILTERFIR(Vector B, Vector Sinal)` | Vector | Wendet den FIR-Filter an |
| `Fcc_FILTERIIR(Vector B, Vector A, Vector Sinal)` | Vector | Wendet den IIR-Filter an |
| `Fcc_BIQUADLOW(Double Corte, Double Taxa, Double Q)` | Matrix | Tiefpasskoeffizienten zweiter Ordnung |
| `Fcc_BIQUADHIGH(Double Corte, Double Taxa, Double Q)` | Matrix | Hochpasskoeffizienten zweiter Ordnung |
| `Fcc_FILTERBIQUAD(Matrix Coeficientes, Vector Sinal)` | Vector | Wendet den Filter zweiter Ordnung an |
| `Fcc_MOVINGAVG(Vector Sinal, Int Janela)` | Vector | Zentrierter gleitender Mittelwert |
| `Fcc_MEDIANFILTER(Vector Sinal, Int Janela)` | Vector | Zentrierter gleitender Median |
| `Fcc_RESAMPLE(Vector Sinal, Int Amostras)` | Vector | Neue Anzahl von Abtastwerten durch lineare Interpolation |
| `Fcc_DECIMATE(Vector Sinal, Int Fator)` | Vector | Behält jeden Fator-ten Abtastwert |
