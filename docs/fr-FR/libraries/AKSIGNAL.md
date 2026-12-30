# AKSIGNAL

[🇺🇸 English](../../en/libraries/AKSIGNAL.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSIGNAL.md) · [🇪🇸 Español](../../es-ES/libraries/AKSIGNAL.md) · [🇫🇷 Français](AKSIGNAL.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSIGNAL.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSIGNAL.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSIGNAL.md)

Signaux numériques représentés par Vector, avec jusqu’à 8 192 échantillons. Les fréquences d’échantillonnage sont exprimées en échantillons par seconde.

- `CONVOLVE` et `CORRELATE` renvoient le résultat complet, avec N + M - 1 échantillons.
- `FIRLOW`, `FIRHIGH` et `FIRBAND` calculent les coefficients avec une fenêtre de Hamming, et `FILTERFIR` les applique. Le nombre de coefficients est impair. Le signal filtré est retardé de (N - 1)/2 échantillons.
- `BIQUADLOW` et `BIQUADHIGH` renvoient une section du second ordre, et `FILTERBIQUAD` l’applique. Q = 0,7071 donne la réponse de Butterworth.
- `FILTERIIR` accepte tous les coefficients. Un filtre instable s’arrête avec une erreur lorsqu’il dépasse l’intervalle de Double.
- `RESAMPLE` effectue une interpolation linéaire et ne filtre pas. Avant de réduire la fréquence d’échantillonnage avec `RESAMPLE` ou `DECIMATE`, utilisez un filtre passe-bas.
- `SAMPLE` échantillonne une fonction du programme.

**Limites.** Les sons et les signaux longs doivent être traités par blocs.

[Exemple exécutable](../../../examples/libraries/aksignal.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_SINEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Onde sinusoïdale |
| `Fcc_SQUAREWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Onde carrée |
| `Fcc_SAWWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Onde en dents de scie |
| `Fcc_TRIANGLEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Onde triangulaire |
| `Fcc_CHIRP(Int Amostras, Double F0, Double F1, Double Taxa)` | Vector | Sinusoïde de fréquence croissante de F0 à F1 |
| `Fcc_SAMPLE(FBACK Double(Double) Funcao, Double T0, Double Taxa, Int Amostras)` | Vector | Échantillons d'une fonction du programme |
| `Fcc_PEAK(Vector Sinal)` | Double | Plus grande valeur absolue |
| `Fcc_NORMALIZE(Vector Sinal)` | Vector | Signal de crête 1 |
| `Fcc_REMOVEMEAN(Vector Sinal)` | Vector | Signal de moyenne nulle |
| `Fcc_ENERGY(Vector Sinal)` | Double | Somme des carrés |
| `Fcc_RMS(Vector Sinal)` | Double | Racine de la moyenne des carrés |
| `Fcc_CONVOLVE(Vector X, Vector Y)` | Vector | Convolution complète |
| `Fcc_CORRELATE(Vector X, Vector Y)` | Vector | Corrélation croisée complète. Le décalage 0 est à la position N de Y moins 1 |
| `Fcc_WINDOW(Str Nome, Int Amostras)` | Vector | Fenêtre rect, hann, hamming ou blackman |
| `Fcc_FIRLOW(Int Coeficientes, Double Corte, Double Taxa)` | Vector | Filtre FIR passe-bas |
| `Fcc_FIRHIGH(Int Coeficientes, Double Corte, Double Taxa)` | Vector | Filtre FIR passe-haut |
| `Fcc_FIRBAND(Int Coeficientes, Double Inicio, Double Fim, Double Taxa)` | Vector | Filtre FIR passe-bande |
| `Fcc_FILTERFIR(Vector B, Vector Sinal)` | Vector | Applique le filtre FIR |
| `Fcc_FILTERIIR(Vector B, Vector A, Vector Sinal)` | Vector | Applique le filtre IIR |
| `Fcc_BIQUADLOW(Double Corte, Double Taxa, Double Q)` | Matrix | Coefficients passe-bas du second ordre |
| `Fcc_BIQUADHIGH(Double Corte, Double Taxa, Double Q)` | Matrix | Coefficients passe-haut du second ordre |
| `Fcc_FILTERBIQUAD(Matrix Coeficientes, Vector Sinal)` | Vector | Applique le filtre du second ordre |
| `Fcc_MOVINGAVG(Vector Sinal, Int Janela)` | Vector | Moyenne mobile centrée |
| `Fcc_MEDIANFILTER(Vector Sinal, Int Janela)` | Vector | Médiane mobile centrée |
| `Fcc_RESAMPLE(Vector Sinal, Int Amostras)` | Vector | Nouveau nombre d'échantillons par interpolation linéaire |
| `Fcc_DECIMATE(Vector Sinal, Int Fator)` | Vector | Garde un échantillon sur Fator |
<!-- fim -->
