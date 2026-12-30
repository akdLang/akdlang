# AKSIGNAL

[🇺🇸 English](../../en/libraries/AKSIGNAL.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSIGNAL.md) · [🇪🇸 Español](AKSIGNAL.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSIGNAL.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSIGNAL.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSIGNAL.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSIGNAL.md)

Señales digitales como Vector, con hasta 8.192 muestras. Las frecuencias de muestreo se expresan en muestras por segundo.

- `CONVOLVE` y `CORRELATE` devuelven el resultado completo, con N + M - 1 muestras.
- `FIRLOW`, `FIRHIGH` y `FIRBAND` calculan los coeficientes, con ventana de Hamming, y `FILTERFIR` los aplica. La cantidad de coeficientes es impar. La señal filtrada se retrasa (N - 1)/2 muestras.
- `BIQUADLOW` y `BIQUADHIGH` devuelven una sección de segundo orden y `FILTERBIQUAD` la aplica. Q = 0,7071 da la respuesta de Butterworth.
- `FILTERIIR` admite cualesquiera coeficientes. Un filtro inestable termina con error cuando supera el intervalo de Double.
- `RESAMPLE` interpola linealmente y no filtra. Antes de reducir la frecuencia de muestreo con `RESAMPLE` o `DECIMATE`, utilice un filtro paso bajo.
- `SAMPLE` muestrea una función del programa.

**Limitaciones.** El audio y las señales largas deben tratarse en bloques.

[Ejemplo ejecutable](../../../examples/libraries/aksignal.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_SINEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Onda sinusoidal |
| `Fcc_SQUAREWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Onda cuadrada |
| `Fcc_SAWWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Onda de diente de sierra |
| `Fcc_TRIANGLEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Onda triangular |
| `Fcc_CHIRP(Int Amostras, Double F0, Double F1, Double Taxa)` | Vector | Senoidal con frecuencia creciente de F0 a F1 |
| `Fcc_SAMPLE(FBACK Double(Double) Funcao, Double T0, Double Taxa, Int Amostras)` | Vector | Muestras de una función del programa |
| `Fcc_PEAK(Vector Sinal)` | Double | Mayor valor absoluto |
| `Fcc_NORMALIZE(Vector Sinal)` | Vector | Señal con pico 1 |
| `Fcc_REMOVEMEAN(Vector Sinal)` | Vector | Señal con media cero |
| `Fcc_ENERGY(Vector Sinal)` | Double | Suma de los cuadrados |
| `Fcc_RMS(Vector Sinal)` | Double | Raíz de la media de los cuadrados |
| `Fcc_CONVOLVE(Vector X, Vector Y)` | Vector | Convolución completa |
| `Fcc_CORRELATE(Vector X, Vector Y)` | Vector | Correlación cruzada completa. El retardo 0 está en la posición N de Y menos 1 |
| `Fcc_WINDOW(Str Nome, Int Amostras)` | Vector | Ventana rect, hann, hamming o blackman |
| `Fcc_FIRLOW(Int Coeficientes, Double Corte, Double Taxa)` | Vector | Filtro FIR paso bajo |
| `Fcc_FIRHIGH(Int Coeficientes, Double Corte, Double Taxa)` | Vector | Filtro FIR paso alto |
| `Fcc_FIRBAND(Int Coeficientes, Double Inicio, Double Fim, Double Taxa)` | Vector | Filtro FIR paso banda |
| `Fcc_FILTERFIR(Vector B, Vector Sinal)` | Vector | Aplica el filtro FIR |
| `Fcc_FILTERIIR(Vector B, Vector A, Vector Sinal)` | Vector | Aplica el filtro IIR |
| `Fcc_BIQUADLOW(Double Corte, Double Taxa, Double Q)` | Matrix | Coeficientes de segundo orden paso bajo |
| `Fcc_BIQUADHIGH(Double Corte, Double Taxa, Double Q)` | Matrix | Coeficientes de segundo orden paso alto |
| `Fcc_FILTERBIQUAD(Matrix Coeficientes, Vector Sinal)` | Vector | Aplica el filtro de segundo orden |
| `Fcc_MOVINGAVG(Vector Sinal, Int Janela)` | Vector | Media móvil centrada |
| `Fcc_MEDIANFILTER(Vector Sinal, Int Janela)` | Vector | Mediana móvil centrada |
| `Fcc_RESAMPLE(Vector Sinal, Int Amostras)` | Vector | Nueva cantidad de muestras por interpolación lineal |
| `Fcc_DECIMATE(Vector Sinal, Int Fator)` | Vector | Conserva una muestra de cada Fator |
<!-- fim -->
