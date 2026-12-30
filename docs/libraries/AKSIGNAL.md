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

## Exemplos resolvidos

### Fcc_SINEWAVE

$$
x_n=A\sin(2\pi fn/f_s),\quad A=2,\ f=1,\ f_s=4,\ n=0,1,2,3,\quad x=(0,2,0,-2)
$$

Gere quatro amostras de uma senoide de 1 Hz a 4 amostras/s, com amplitude 2.

Saída esperada:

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

Amostre a função nos instantes 1, 1,5 e 2 segundos, à taxa de 2 amostras/s.

Saída esperada:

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

O pico é o maior valor absoluto de uma amostra, não seu índice.

Saída esperada:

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

Divida este sinal não nulo pelo pico para obter um pico igual a 1.

Saída esperada:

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

Subtraia a média aritmética de cada amostra; a média resultante é zero.

Saída esperada:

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

Calcule a energia discreta do sinal pela soma dos quadrados, sem multiplicar pelo intervalo de amostragem.

Saída esperada:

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

O valor eficaz é a raiz quadrada da média dos quadrados das amostras.

Saída esperada:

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

A convolução completa usa zero fora dos índices de cada entrada e retorna 2+2−1 = 3 amostras.

Saída esperada:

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
