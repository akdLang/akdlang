# AKFFT

[🇺🇸 English](../../en/libraries/AKFFT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFFT.md) · [🇪🇸 Español](AKFFT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKFFT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKFFT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKFFT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKFFT.md)

Transformada discreta de Fourier.

- **Hasta 4.096 muestras**, de cualquier cantidad, no solo potencias de 2. El límite procede de Matrix, que tiene hasta 8.192 elementos.
- Un espectro es una Matrix con una fila por frecuencia y dos columnas, real e imaginaria. `FFTBIN` y `FFTSETBIN` intercambian una fila con un Complex de AKCOMPLEX.
- La transformada directa no divide por N y la inversa sí. `IFFTREAL(FFT(x))` devuelve x.
- `FFTFREQ` da la frecuencia de cada fila. Las de la segunda mitad son negativas.
- `IFFTREAL` rechaza un espectro que no sea de una señal real.
- `DFT` calcula por definición y sirve para comprobar.

**Precisión.** El error relativo está cerca de 1e-15 en potencias de 2 y de 1e-14 en los demás tamaños.

[Ejemplo ejecutable](../../../examples/libraries/akfft.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_FFT(Vector Sinal)` | Matrix | Espectro de una señal real de hasta 4096 muestras |
| `Fcc_FFTCOMPLEX(Matrix Sinal)` | Matrix | Espectro de una señal compleja de dos columnas |
| `Fcc_IFFT(Matrix Espectro)` | Matrix | Transformada inversa, con dos columnas |
| `Fcc_IFFTREAL(Matrix Espectro)` | Vector | Señal real del espectro |
| `Fcc_DFT(Vector Sinal)` | Matrix | Espectro por la definición |
| `Fcc_MAGNITUDE(Matrix Espectro)` | Vector | Magnitud de cada frecuencia |
| `Fcc_PHASE(Matrix Espectro)` | Vector | Fase de cada frecuencia en radianes |
| `Fcc_POWERSPECTRUM(Matrix Espectro)` | Vector | Cuadrado de la magnitud dividido por N |
| `Fcc_FFTFREQ(Int Amostras, Double Taxa)` | Vector | Frecuencia de cada fila del espectro |
| `Fcc_FFTSHIFT(Matrix Espectro)` | Matrix | Pone la frecuencia cero en el centro |
| `Fcc_FFTBIN(Matrix Espectro, Int Indice)` | Complex | Valor Complex de la frecuencia |
| `Fcc_FFTSETBIN(Matrix Espectro, Int Indice, Complex Valor)` | Void | Cambia el valor de la frecuencia |
<!-- fim -->
