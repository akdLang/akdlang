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
