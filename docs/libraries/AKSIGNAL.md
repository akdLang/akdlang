# AKSIGNAL

Digital signals as Vector, up to 8192 samples; rate in samples per second. CONVOLVE/CORRELATE return N+M−1 samples. FIRLOW/FIRHIGH/FIRBAND use Hamming windows, odd coefficient counts; FILTERFIR delays (N−1)/2 samples. BIQUADLOW/BIQUADHIGH return second-order sections (Q=0.7071 for Butterworth); FILTERBIQUAD applies them. FILTERIIR accepts arbitrary coefficients; instability outside Double range is fatal. RESAMPLE uses linear interpolation without filtering; low-pass before downsampling or DECIMATE. SAMPLE samples a user function. Long signals must be processed in blocks.

[Runnable example](../../examples/libraries/aksignal.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_SINEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Sine wave |
| `Fcc_SQUAREWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Square wave |
| `Fcc_SAWWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Sawtooth wave |
| `Fcc_TRIANGLEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Triangle wave |
| `Fcc_CHIRP(Int Amostras, Double F0, Double F1, Double Taxa)` | Vector | Sine wave with a frequency that rises from F0 to F1 |
| `Fcc_SAMPLE(FBACK Double(Double) Funcao, Double T0, Double Taxa, Int Amostras)` | Vector | Samples of a function of the program |
| `Fcc_PEAK(Vector Sinal)` | Double | Highest absolute value |
| `Fcc_NORMALIZE(Vector Sinal)` | Vector | Signal with peak 1 |
| `Fcc_REMOVEMEAN(Vector Sinal)` | Vector | Signal with zero mean |
| `Fcc_ENERGY(Vector Sinal)` | Double | Sum of the squares |
| `Fcc_RMS(Vector Sinal)` | Double | Root of the mean of the squares |
| `Fcc_CONVOLVE(Vector X, Vector Y)` | Vector | Full convolution |
| `Fcc_CORRELATE(Vector X, Vector Y)` | Vector | Full cross-correlation. Lag 0 is at the position N of Y minus 1 |
| `Fcc_WINDOW(Str Nome, Int Amostras)` | Vector | Window rect, hann, hamming or blackman |
| `Fcc_FIRLOW(Int Coeficientes, Double Corte, Double Taxa)` | Vector | Low-pass FIR filter |
| `Fcc_FIRHIGH(Int Coeficientes, Double Corte, Double Taxa)` | Vector | High-pass FIR filter |
| `Fcc_FIRBAND(Int Coeficientes, Double Inicio, Double Fim, Double Taxa)` | Vector | Band-pass FIR filter |
| `Fcc_FILTERFIR(Vector B, Vector Sinal)` | Vector | Applies the FIR filter |
| `Fcc_FILTERIIR(Vector B, Vector A, Vector Sinal)` | Vector | Applies the IIR filter |
| `Fcc_BIQUADLOW(Double Corte, Double Taxa, Double Q)` | Matrix | Second-order low-pass coefficients |
| `Fcc_BIQUADHIGH(Double Corte, Double Taxa, Double Q)` | Matrix | Second-order high-pass coefficients |
| `Fcc_FILTERBIQUAD(Matrix Coeficientes, Vector Sinal)` | Vector | Applies the second-order filter |
| `Fcc_MOVINGAVG(Vector Sinal, Int Janela)` | Vector | Centered moving average |
| `Fcc_MEDIANFILTER(Vector Sinal, Int Janela)` | Vector | Centered moving median |
| `Fcc_RESAMPLE(Vector Sinal, Int Amostras)` | Vector | New number of samples by linear interpolation |
| `Fcc_DECIMATE(Vector Sinal, Int Fator)` | Vector | Keeps one sample in every Fator |
<!-- fim -->
