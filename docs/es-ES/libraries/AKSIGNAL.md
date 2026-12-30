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

## Ejemplos resueltos

### Fcc_SINEWAVE

$$
x_n=A\sin(2\pi fn/f_s),\quad A=2,\ f=1,\ f_s=4,\ n=0,1,2,3,\quad x=(0,2,0,-2)
$$

Genere cuatro muestras de una senoide de 1 Hz a 4 muestras/s, con amplitud 2.

Salida esperada:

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

Muestree la función en los instantes 1, 1,5 y 2 segundos, a 2 muestras/s.

Salida esperada:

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

El pico es el mayor valor absoluto de una muestra, no su índice.

Salida esperada:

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

Divida esta señal no nula por su pico para obtener un pico igual a 1.

Salida esperada:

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

Reste la media aritmética a cada muestra; la media resultante es cero.

Salida esperada:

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

Calcule la energía discreta de la señal como la suma de cuadrados, sin multiplicar por el intervalo de muestreo.

Salida esperada:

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

El valor eficaz es la raíz cuadrada de la media de los cuadrados de las muestras.

Salida esperada:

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

La convolución completa usa cero fuera del intervalo de índices de cada entrada y devuelve 2+2−1 = 3 muestras.

Salida esperada:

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
