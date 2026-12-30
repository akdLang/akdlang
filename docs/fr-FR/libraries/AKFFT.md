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

## Exemples détaillés

Les indices commencent à zéro. N est le nombre d’échantillons (1–4096) ; x est un signal réel, z un signal complexe, X le spectre, et a et b ses composantes réelle et imaginaire. Les spectres comportent N lignes et deux colonnes. Les transformées et les calculs spectraux exigent des entrées finies ; les résultats non finis sont rejetés. Les amplitudes des exemples sont sans dimension ; la fréquence d’échantillonnage est en Hz et la phase en radians. Les six décimales relèvent du format d’affichage, non d’une garantie de précision.

### Fcc_FFT

$$
X_k=\sum_{n=0}^{N-1}x_n e^{-2\pi i kn/N},\quad x=(1,2,3,4)\Longrightarrow X_1=-2+2i
$$

Transformée directe ; les parties réelle puis imaginaire de la deuxième ligne sont affichées.

Résultat attendu:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[4] = {1,2,3,4};
    Matrix $VT_R[1][1];
    $VT_R = Fcc_FFT($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[1][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1][1], 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
2.000000
```

### Fcc_FFTCOMPLEX

$$
X_k=\sum_{n=0}^{N-1}z_n e^{-2\pi i kn/N},\quad z=(1+i,2-i)\Longrightarrow X_0=3,\ X_1=-1+2i
$$

Transformée directe complexe ; les deux lignes sont affichées, partie réelle puis imaginaire.

Résultat attendu:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[2][2] = {{1,1},{2,-1}};
    Matrix $VT_R[1][1];
    $VT_R = Fcc_FFTCOMPLEX($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[0][1], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1][1], 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
0.000000
-1.000000
2.000000
```

### Fcc_IFFT

$$
z_n=\frac1N\sum_{k=0}^{N-1}X_k e^{2\pi i kn/N},\quad X=(3,-1+2i)\Longrightarrow z_1=2-i
$$

Transformée inverse normalisée par N ; le deuxième échantillon est affiché.

Résultat attendu:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[2][2] = {{3,0},{-1,2}};
    Matrix $VT_R[1][1];
    $VT_R = Fcc_IFFT($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[1][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1][1], 6) \L;
    ret 0;
::EFcc
```
```output
2.000000
-1.000000
```

### Fcc_IFFTREAL

$$
x_n=\frac1N\sum_{k=0}^{N-1}X_k e^{2\pi i kn/N},\quad X_{(-k)\bmod N}=\overline{X_k},\quad X=(3,-1)\Longrightarrow x=(1,2)
$$

La transformée inverse pour les signaux réels exige une symétrie conjuguée, vérifiée avec une tolérance de 10⁻⁹ fois le module maximal.

Résultat attendu:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[2][2] = {{3,0},{-1,0}};
    Vector $VT_R = Fcc_IFFTREAL($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000
2.000000
```

### Fcc_DFT

$$
X_k=\sum_{n=0}^{N-1}x_n e^{-2\pi i kn/N},\quad x=(1,2,3,4)\Longrightarrow X_1=-2+2i
$$

Calcul direct de la même transformée ; utile comme référence pour les signaux courts.

Résultat attendu:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[4] = {1,2,3,4};
    Matrix $VT_R[1][1];
    $VT_R = Fcc_DFT($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[1][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1][1], 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
2.000000
```

### Fcc_MAGNITUDE

$$
M_k=|X_k|=\sqrt{a_k^2+b_k^2},\quad X_0=3+4i\Longrightarrow M_0=5
$$

Module de la première composante spectrale.

Résultat attendu:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[1][2] = {{3,4}};
    Vector $VT_R = Fcc_MAGNITUDE($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) \L;
    ret 0;
::EFcc
```
```output
5.000000
```

### Fcc_PHASE

$$
\phi_k=\operatorname{atan2}(b_k,a_k),\quad X_0=i\Longrightarrow\phi_0=\frac{\pi}{2}\approx1.570796
$$

Phase de la première composante spectrale ; la phase d’une composante de module nul n’a pas de sens mathématique.

Résultat attendu:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[1][2] = {{0,1}};
    Vector $VT_R = Fcc_PHASE($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) \L;
    ret 0;
::EFcc
```
```output
1.570796
```

### Fcc_POWERSPECTRUM

$$
P_k=\frac{|X_k|^2}{N},\quad N=2,\ X_0=3+4i\Longrightarrow P_0=\frac{9+16}{2}=12.5
$$

Puissance de la première composante spectrale ; cette normalisation n’est pas une densité spectrale de puissance.

Résultat attendu:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[2][2] = {{3,4},{0,1}};
    Vector $VT_R = Fcc_POWERSPECTRUM($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) \L;
    ret 0;
::EFcc
```
```output
12.500000
```

### Fcc_FFTFREQ

$$
f_k=\frac{f_s}{N}\begin{cases}k&k<\lceil N/2\rceil\\{}k-N&k\ge\lceil N/2\rceil\end{cases},\quad N=4,\ f_s=8\Longrightarrow f=(0,2,-4,-2)
$$

La fréquence d’échantillonnage doit être finie et positive ; pour N pair, la fréquence de Nyquist est négative.

Résultat attendu:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_R = Fcc_FFTFREQ(4,8.0);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[3], 6) \L;
    ret 0;
::EFcc
```
```output
0.000000
2.000000
-4.000000
-2.000000
```

### Fcc_FFTSHIFT

$$
Y_{(k+\lfloor N/2\rfloor)\bmod N}=X_k,\quad X=(10,20,30,40)\Longrightarrow Y=(30,40,10,20)
$$

Décalage circulaire des lignes de floor(N/2), qui place la composante continue au centre.

Résultat attendu:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[4][2] = {{10,0},{20,0},{30,0},{40,0}};
    Matrix $VT_R[1][1];
    $VT_R = Fcc_FFTSHIFT($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[2][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[3][0], 6) \L;
    ret 0;
::EFcc
```
```output
30.000000
40.000000
10.000000
20.000000
```

### Fcc_FFTBIN

$$
X_k=a_k+ib_k,\quad (a_1,b_1)=(3,4)\Longrightarrow X_1=3+4i
$$

Lecture de la deuxième composante spectrale ; ses parties sont affichées séparément. Un indice hors limites est rejeté.

Résultat attendu:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[2][2] = {{1,0},{3,4}};
    Complex $VR_Z = Fcc_FFTBIN($VT_X,1);
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
4.000000
```

### Fcc_FFTSETBIN

$$
X'_j=\begin{cases}z&j=k\\X_j&j\ne k\end{cases},\quad X=(1,3+4i),\ k=1,\ z=5-2i\Longrightarrow X'=(1,5-2i)
$$

Modifie sur place la deuxième composante spectrale ; la première reste inchangée. Un indice hors limites est rejeté.

Résultat attendu:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[2][2] = {{1,0},{3,4}};
    Fcc_FFTSETBIN($VT_X,1,Fcc_COMPLEX(5.0,-2.0));
    Psh >> Fcc_FMTFIXED($VT_X[0][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_X[1][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_X[1][1], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000
5.000000
-2.000000
```
