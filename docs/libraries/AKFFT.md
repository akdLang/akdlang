# AKFFT

[🇺🇸 English](../en/libraries/AKFFT.md) · [🇧🇷 Português (Brasil)](AKFFT.md) · [🇪🇸 Español](../es-ES/libraries/AKFFT.md) · [🇫🇷 Français](../fr-FR/libraries/AKFFT.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKFFT.md) · [🇯🇵 日本語](../ja-JP/libraries/AKFFT.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKFFT.md)

Transformada discreta de Fourier.

- **Até 4.096 amostras**, de qualquer quantidade, não só potências de 2. O limite vem da Matrix, que tem até 8.192 elementos.
- Um espectro é uma Matrix com uma linha por frequência e duas colunas, real e imaginária. `FFTBIN` e `FFTSETBIN` trocam uma linha por um Complex da AKCOMPLEX.
- A transformada direta não divide por N, e a inversa divide. `IFFTREAL(FFT(x))` devolve x.
- `FFTFREQ` dá a frequência de cada linha. As da segunda metade são negativas.
- `IFFTREAL` recusa um espectro que não seja de sinal real.
- `DFT` calcula pela definição e serve para conferência.

**Precisão.** O erro relativo fica perto de 1e-15 em potências de 2 e 1e-14 nos demais tamanhos.

[Exemplo executável](../../examples/libraries/akfft.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_FFT(Vector Sinal)` | Matrix | Espectro de um sinal real de até 4096 amostras |
| `Fcc_FFTCOMPLEX(Matrix Sinal)` | Matrix | Espectro de um sinal complexo de duas colunas |
| `Fcc_IFFT(Matrix Espectro)` | Matrix | Transformada inversa, com duas colunas |
| `Fcc_IFFTREAL(Matrix Espectro)` | Vector | Sinal real do espectro |
| `Fcc_DFT(Vector Sinal)` | Matrix | Espectro pela definição |
| `Fcc_MAGNITUDE(Matrix Espectro)` | Vector | Magnitude de cada frequência |
| `Fcc_PHASE(Matrix Espectro)` | Vector | Fase de cada frequência em radianos |
| `Fcc_POWERSPECTRUM(Matrix Espectro)` | Vector | Quadrado da magnitude dividido por N |
| `Fcc_FFTFREQ(Int Amostras, Double Taxa)` | Vector | Frequência de cada linha do espectro |
| `Fcc_FFTSHIFT(Matrix Espectro)` | Matrix | Põe a frequência zero no centro |
| `Fcc_FFTBIN(Matrix Espectro, Int Indice)` | Complex | Valor Complex da frequência |
| `Fcc_FFTSETBIN(Matrix Espectro, Int Indice, Complex Valor)` | Void | Altera o valor da frequência |
<!-- fim -->

## Exemplos resolvidos

Os índices começam em zero. N é o número de amostras (1–4096); x é um sinal real, z um sinal complexo, X o espectro, e a e b suas componentes real e imaginária. Os espectros têm N linhas e duas colunas. As transformadas e os cálculos espectrais exigem entradas finitas; resultados não finitos são rejeitados. As amplitudes dos exemplos são adimensionais; a taxa de amostragem está em Hz e a fase em radianos. As seis casas decimais são uma formatação, não uma garantia de precisão.

### Fcc_FFT

$$
X_k=\sum_{n=0}^{N-1}x_n e^{-2\pi i kn/N},\quad x=(1,2,3,4)\Longrightarrow X_1=-2+2i
$$

Transformada direta; exibem-se as partes real e imaginária da segunda linha, nessa ordem.

Saída esperada:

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

Transformada direta complexa; exibem-se ambas as linhas, com a parte real seguida da imaginária.

Saída esperada:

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

Transformada inversa normalizada por N; exibe-se a segunda amostra.

Saída esperada:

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

A inversa para sinais reais exige simetria conjugada, verificada com tolerância de 10⁻⁹ vezes a magnitude máxima.

Saída esperada:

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

Cálculo direto da mesma transformada; útil como referência para sinais pequenos.

Saída esperada:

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

Magnitude da primeira componente espectral.

Saída esperada:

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

Fase da primeira componente espectral; a fase de uma componente de magnitude zero não tem significado matemático.

Saída esperada:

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

Potência da primeira componente espectral; essa normalização não é uma densidade espectral de potência.

Saída esperada:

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

A taxa de amostragem deve ser finita e positiva; para N par, a frequência de Nyquist é negativa.

Saída esperada:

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

Deslocamento circular das linhas de piso(N/2), colocando a componente contínua no centro.

Saída esperada:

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

Leitura da segunda componente espectral; exibem-se suas partes separadamente. Um índice fora do intervalo é rejeitado.

Saída esperada:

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

Altera a segunda componente espectral no próprio espectro; a primeira permanece inalterada. Um índice fora do intervalo é rejeitado.

Saída esperada:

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
