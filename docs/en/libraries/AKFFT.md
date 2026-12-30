# AKFFT

[🇺🇸 English](AKFFT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFFT.md) · [🇪🇸 Español](../../es-ES/libraries/AKFFT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKFFT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKFFT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKFFT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKFFT.md)

Discrete Fourier transform.

- **Up to 4,096 samples**, of any count, not only powers of 2. The limit comes from Matrix, which has up to 8,192 elements.
- A spectrum is a Matrix with one row per frequency and two columns for the real and imaginary parts. `FFTBIN` and `FFTSETBIN` exchange a row for a Complex from AKCOMPLEX.
- The forward transform does not divide by N, and the inverse does. `IFFTREAL(FFT(x))` returns x.
- `FFTFREQ` gives the frequency of each row. Those in the second half are negative.
- `IFFTREAL` rejects a spectrum that is not that of a real signal.
- `DFT` computes the direct transform from its definition and can be used for verification.

**Accuracy.** Relative error is near 1e-15 for powers of 2 and 1e-14 for other sizes.

[Executable example](../../../examples/libraries/akfft.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_FFT(Vector Sinal)` | Matrix | Spectrum of a real signal of up to 4096 samples |
| `Fcc_FFTCOMPLEX(Matrix Sinal)` | Matrix | Spectrum of a complex signal of two columns |
| `Fcc_IFFT(Matrix Espectro)` | Matrix | Inverse transform, with two columns |
| `Fcc_IFFTREAL(Matrix Espectro)` | Vector | Real signal of the spectrum |
| `Fcc_DFT(Vector Sinal)` | Matrix | Spectrum by the definition |
| `Fcc_MAGNITUDE(Matrix Espectro)` | Vector | Magnitude of each frequency |
| `Fcc_PHASE(Matrix Espectro)` | Vector | Phase of each frequency in radians |
| `Fcc_POWERSPECTRUM(Matrix Espectro)` | Vector | Square of the magnitude divided by N |
| `Fcc_FFTFREQ(Int Amostras, Double Taxa)` | Vector | Frequency of each row of the spectrum |
| `Fcc_FFTSHIFT(Matrix Espectro)` | Matrix | Puts the zero frequency in the center |
| `Fcc_FFTBIN(Matrix Espectro, Int Indice)` | Complex | Complex value of the frequency |
| `Fcc_FFTSETBIN(Matrix Espectro, Int Indice, Complex Valor)` | Void | Changes the value of the frequency |
