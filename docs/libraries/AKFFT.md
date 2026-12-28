# AKFFT

Discrete Fourier transform, up to 4096 samples, including non-powers of two. The matrix limit is 8192 elements. A spectrum has one row per frequency, with real and imaginary columns; FFTBIN / FFTSETBIN exchange Complex values. Forward transform is unnormalized; inverse divides by N. IFFTREAL(FFT(x)) returns x; IFFTREAL rejects non-real spectra. FFTFREQ gives frequency bins (negative in the second half); DFT is the direct reference definition.

Relative error is approximately 1e-15 for powers of two and 1e-14 otherwise.

[Runnable example](../../examples/libraries/akfft.akdl) · [All libraries](README.md)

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
| `Fcc_FFTSETBIN(Matrix Espectro, Int Indice, Complex Valor)` | VOID | Changes the value of the frequency |
<!-- fim -->
