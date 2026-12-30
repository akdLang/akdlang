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

## Exemples détaillés

### Fcc_SINEWAVE

$$
x_n=A\sin(2\pi fn/f_s),\quad A=2,\ f=1,\ f_s=4,\ n=0,1,2,3,\quad x=(0,2,0,-2)
$$

Générez quatre échantillons d'une sinusoïde de 1 Hz à 4 échantillons/s, d'amplitude 2.

Résultat attendu :

```akdlang
CALL_LIB AKSIGNAL;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_SINEWAVE(4, 1, 4, 2);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) >> " " >> Fcc_FMTFIXED($VT_R[3], 6) \L;
    ret 0;
::EFcc
```
```output
0.000000 2.000000 0.000000 -2.000000
```

### Fcc_SAMPLE

$$
g(t)=t^2,\quad t_n=1+n/2,\quad (g(1),g(1.5),g(2))=(1,2.25,4)
$$

Échantillonnez la fonction aux instants 1, 1,5 et 2 secondes, à 2 échantillons/s.

Résultat attendu :

```akdlang
CALL_LIB AKSIGNAL;
CALL_LIB AKFORMAT;

Double Fcc_VALUE(Double $VR_T) ::
    ret $VR_T * $VR_T;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_SAMPLE(Fcc_VALUE, 1, 2, 3);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 2.250000 4.000000
```

### Fcc_PEAK

$$
x=(-2,1,4),\quad \max_i|x_i|=\max(2,1,4)=4
$$

La valeur de crête est la plus grande valeur absolue des échantillons, et non son indice.

Résultat attendu :

```akdlang
CALL_LIB AKSIGNAL;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {-2, 1, 4};
    Psh >> Fcc_FMTFIXED(Fcc_PEAK($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
4.000000
```

### Fcc_NORMALIZE

$$
x=(-2,1,4),\quad y_i=x_i/\max_j|x_j|,\quad y=(-0.5,0.25,1)
$$

Divisez ce signal non nul par sa valeur de crête pour obtenir une crête égale à 1.

Résultat attendu :

```akdlang
CALL_LIB AKSIGNAL;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {-2, 1, 4};
    Vector $VT_R[1];
    $VT_R = Fcc_NORMALIZE($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
-0.500000 0.250000 1.000000
```

### Fcc_REMOVEMEAN

$$
x=(1,2,6),\quad \bar{x}=(1+2+6)/3=3,\quad y=x-\bar{x}=(-2,-1,3)
$$

Soustrayez la moyenne arithmétique de chaque échantillon ; la moyenne obtenue est nulle.

Résultat attendu :

```akdlang
CALL_LIB AKSIGNAL;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 6};
    Vector $VT_R[1];
    $VT_R = Fcc_REMOVEMEAN($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000 -1.000000 3.000000
```

### Fcc_ENERGY

$$
x=(-2,1,4),\quad E=\sum_i x_i^2=4+1+16=21
$$

Calculez l'énergie discrète du signal par la somme des carrés, sans multiplication par l'intervalle d'échantillonnage.

Résultat attendu :

```akdlang
CALL_LIB AKSIGNAL;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {-2, 1, 4};
    Psh >> Fcc_FMTFIXED(Fcc_ENERGY($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
21.000000
```

### Fcc_RMS

$$
x=(-2,1,4),\quad x_{\rm RMS}=\sqrt{\frac{4+1+16}{3}}=\sqrt7\approx2.645751
$$

La valeur efficace est la racine carrée de la moyenne des carrés des échantillons.

Résultat attendu :

```akdlang
CALL_LIB AKSIGNAL;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {-2, 1, 4};
    Psh >> Fcc_FMTFIXED(Fcc_RMS($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
2.645751
```

### Fcc_CONVOLVE

$$
x=(1,2),\ h=(3,4),\quad y_k=\sum_i x_i h_{k-i},\quad y=(3,4+6,8)=(3,10,8)
$$

La convolution complète utilise zéro hors des indices de chaque entrée et renvoie 2+2−1 = 3 échantillons.

Résultat attendu :

```akdlang
CALL_LIB AKSIGNAL;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {1, 2};
    Vector $VT_H[2] = {3, 4};
    Vector $VT_R[1];
    $VT_R = Fcc_CONVOLVE($VT_X, $VT_H);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
3.000000 10.000000 8.000000
```
