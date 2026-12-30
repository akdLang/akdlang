# AKFFT

[🇺🇸 English](../../en/libraries/AKFFT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFFT.md) · [🇪🇸 Español](../../es-ES/libraries/AKFFT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKFFT.md) · [🇩🇪 Deutsch](AKFFT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKFFT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKFFT.md)

Diskrete Fourier-Transformation.

- **Bis zu 4.096 Abtastwerte**, beliebiger Anzahl, nicht nur Zweierpotenzen. Die Grenze ergibt sich aus Matrix mit bis zu 8.192 Elementen.
- Ein Spektrum ist eine Matrix mit einer Zeile pro Frequenz und zwei Spalten, Real- und Imaginärteil. `FFTBIN` und `FFTSETBIN` tauschen eine Zeile gegen einen Complex-Wert aus AKCOMPLEX aus.
- Die Vorwärtstransformation teilt nicht durch N, die Rücktransformation schon. `IFFTREAL(FFT(x))` gibt x zurück.
- `FFTFREQ` gibt die Frequenz jeder Zeile an. Die der zweiten Hälfte sind negativ.
- `IFFTREAL` lehnt ein Spektrum ab, das keinem reellen Signal entspricht.
- `DFT` berechnet nach der Definition und dient zur Kontrolle.

**Genauigkeit.** Der relative Fehler liegt bei etwa 1e-15 für Zweierpotenzen und 1e-14 bei anderen Größen.

[Ausführbares Beispiel](../../../examples/libraries/akfft.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_FFT(Vector Sinal)` | Matrix | Spektrum eines reellen Signals mit bis zu 4096 Abtastwerten |
| `Fcc_FFTCOMPLEX(Matrix Sinal)` | Matrix | Spektrum eines komplexen Signals mit zwei Spalten |
| `Fcc_IFFT(Matrix Espectro)` | Matrix | Inverse Transformation mit zwei Spalten |
| `Fcc_IFFTREAL(Matrix Espectro)` | Vector | Reelles Signal des Spektrums |
| `Fcc_DFT(Vector Sinal)` | Matrix | Spektrum nach der Definition |
| `Fcc_MAGNITUDE(Matrix Espectro)` | Vector | Betrag jeder Frequenz |
| `Fcc_PHASE(Matrix Espectro)` | Vector | Phase jeder Frequenz im Bogenmaß |
| `Fcc_POWERSPECTRUM(Matrix Espectro)` | Vector | Quadrat des Betrags geteilt durch N |
| `Fcc_FFTFREQ(Int Amostras, Double Taxa)` | Vector | Frequenz jeder Zeile des Spektrums |
| `Fcc_FFTSHIFT(Matrix Espectro)` | Matrix | Setzt die Frequenz null in die Mitte |
| `Fcc_FFTBIN(Matrix Espectro, Int Indice)` | Complex | Complex-Wert der Frequenz |
| `Fcc_FFTSETBIN(Matrix Espectro, Int Indice, Complex Valor)` | Void | Ändert den Wert der Frequenz |
