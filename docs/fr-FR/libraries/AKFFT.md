# AKFFT

[🇺🇸 English](../../en/libraries/AKFFT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFFT.md) · [🇪🇸 Español](../../es-ES/libraries/AKFFT.md) · [🇫🇷 Français](AKFFT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKFFT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKFFT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKFFT.md)

Transformée de Fourier discrète.

- **Jusqu’à 4 096 échantillons**, en nombre quelconque, pas seulement les puissances de 2. La limite provient de Matrix, qui comporte jusqu’à 8 192 éléments.
- Un spectre est une Matrix comportant une ligne par fréquence et deux colonnes, réelle et imaginaire. `FFTBIN` et `FFTSETBIN` échangent une ligne contre un Complex d’AKCOMPLEX.
- La transformée directe ne divise pas par N, et l’inverse divise par N. `IFFTREAL(FFT(x))` renvoie x.
- `FFTFREQ` donne la fréquence de chaque ligne. Les fréquences de la seconde moitié sont négatives.
- `IFFTREAL` refuse un spectre qui ne correspond pas à un signal réel.
- `DFT` calcule d’après la définition et sert à la vérification.

**Précision.** L’erreur relative est proche de 1e-15 pour les puissances de 2 et de 1e-14 pour les autres tailles.

[Exemple exécutable](../../../examples/libraries/akfft.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_FFT(Vector Sinal)` | Matrix | Spectre d'un signal réel de 4096 échantillons au plus |
| `Fcc_FFTCOMPLEX(Matrix Sinal)` | Matrix | Spectre d'un signal complexe à deux colonnes |
| `Fcc_IFFT(Matrix Espectro)` | Matrix | Transformée inverse, avec deux colonnes |
| `Fcc_IFFTREAL(Matrix Espectro)` | Vector | Signal réel du spectre |
| `Fcc_DFT(Vector Sinal)` | Matrix | Spectre par la définition |
| `Fcc_MAGNITUDE(Matrix Espectro)` | Vector | Amplitude de chaque fréquence |
| `Fcc_PHASE(Matrix Espectro)` | Vector | Phase de chaque fréquence en radians |
| `Fcc_POWERSPECTRUM(Matrix Espectro)` | Vector | Carré de l'amplitude divisé par N |
| `Fcc_FFTFREQ(Int Amostras, Double Taxa)` | Vector | Fréquence de chaque ligne du spectre |
| `Fcc_FFTSHIFT(Matrix Espectro)` | Matrix | Place la fréquence zéro au centre |
| `Fcc_FFTBIN(Matrix Espectro, Int Indice)` | Complex | Valeur Complex de la fréquence |
| `Fcc_FFTSETBIN(Matrix Espectro, Int Indice, Complex Valor)` | Void | Modifie la valeur de la fréquence |
<!-- fim -->
