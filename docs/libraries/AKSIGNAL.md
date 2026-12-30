# AKSIGNAL

[🇺🇸 English](../en/libraries/AKSIGNAL.md) · [🇧🇷 Português (Brasil)](AKSIGNAL.md) · [🇪🇸 Español](../es-ES/libraries/AKSIGNAL.md) · [🇫🇷 Français](../fr-FR/libraries/AKSIGNAL.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKSIGNAL.md) · [🇯🇵 日本語](../ja-JP/libraries/AKSIGNAL.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKSIGNAL.md)

Sinais digitais como Vector, com até 8.192 amostras. As taxas são em amostras por segundo.

- `CONVOLVE` e `CORRELATE` devolvem o resultado completo, com N + M - 1 amostras.
- `FIRLOW`, `FIRHIGH` e `FIRBAND` calculam os coeficientes, com janela de Hamming, e `FILTERFIR` aplica. A quantidade de coeficientes é ímpar. O sinal filtrado atrasa (N - 1)/2 amostras.
- `BIQUADLOW` e `BIQUADHIGH` devolvem uma seção de segunda ordem, e `FILTERBIQUAD` aplica. Q = 0,7071 dá a resposta de Butterworth.
- `FILTERIIR` aceita quaisquer coeficientes. Um filtro instável termina com erro quando passa do intervalo de Double.
- `RESAMPLE` interpola em linha reta e não filtra. Antes de reduzir a taxa com `RESAMPLE` ou `DECIMATE`, use um passa-baixas.
- `SAMPLE` amostra uma função do programa.

**Limitações.** Áudio e sinais longos precisam ser tratados em blocos.

[Exemplo executável](../../examples/libraries/aksignal.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_SINEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Onda senoidal |
| `Fcc_SQUAREWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Onda quadrada |
| `Fcc_SAWWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Onda dente de serra |
| `Fcc_TRIANGLEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Onda triangular |
| `Fcc_CHIRP(Int Amostras, Double F0, Double F1, Double Taxa)` | Vector | Senoide com frequência crescente de F0 a F1 |
| `Fcc_SAMPLE(FBACK Double(Double) Funcao, Double T0, Double Taxa, Int Amostras)` | Vector | Amostras de uma função do programa |
| `Fcc_PEAK(Vector Sinal)` | Double | Maior valor absoluto |
| `Fcc_NORMALIZE(Vector Sinal)` | Vector | Sinal com pico 1 |
| `Fcc_REMOVEMEAN(Vector Sinal)` | Vector | Sinal com média zero |
| `Fcc_ENERGY(Vector Sinal)` | Double | Soma dos quadrados |
| `Fcc_RMS(Vector Sinal)` | Double | Raiz da média dos quadrados |
| `Fcc_CONVOLVE(Vector X, Vector Y)` | Vector | Convolução completa |
| `Fcc_CORRELATE(Vector X, Vector Y)` | Vector | Correlação cruzada completa. O atraso 0 fica na posição N de Y menos 1 |
| `Fcc_WINDOW(Str Nome, Int Amostras)` | Vector | Janela rect, hann, hamming ou blackman |
| `Fcc_FIRLOW(Int Coeficientes, Double Corte, Double Taxa)` | Vector | Filtro FIR passa-baixas |
| `Fcc_FIRHIGH(Int Coeficientes, Double Corte, Double Taxa)` | Vector | Filtro FIR passa-altas |
| `Fcc_FIRBAND(Int Coeficientes, Double Inicio, Double Fim, Double Taxa)` | Vector | Filtro FIR passa-faixa |
| `Fcc_FILTERFIR(Vector B, Vector Sinal)` | Vector | Aplica o filtro FIR |
| `Fcc_FILTERIIR(Vector B, Vector A, Vector Sinal)` | Vector | Aplica o filtro IIR |
| `Fcc_BIQUADLOW(Double Corte, Double Taxa, Double Q)` | Matrix | Coeficientes de segunda ordem passa-baixas |
| `Fcc_BIQUADHIGH(Double Corte, Double Taxa, Double Q)` | Matrix | Coeficientes de segunda ordem passa-altas |
| `Fcc_FILTERBIQUAD(Matrix Coeficientes, Vector Sinal)` | Vector | Aplica o filtro de segunda ordem |
| `Fcc_MOVINGAVG(Vector Sinal, Int Janela)` | Vector | Média móvel centrada |
| `Fcc_MEDIANFILTER(Vector Sinal, Int Janela)` | Vector | Mediana móvel centrada |
| `Fcc_RESAMPLE(Vector Sinal, Int Amostras)` | Vector | Nova quantidade de amostras por interpolação linear |
| `Fcc_DECIMATE(Vector Sinal, Int Fator)` | Vector | Mantém uma amostra a cada Fator |
<!-- fim -->
