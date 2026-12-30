# AKFFT

[🇺🇸 English](../../en/libraries/AKFFT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFFT.md) · [🇪🇸 Español](../../es-ES/libraries/AKFFT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKFFT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKFFT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKFFT.md) · [🇨🇳 简体中文](AKFFT.md)

离散傅里叶变换。

- **最多 4096 个采样点**，数量不限于 2 的幂。此限制来自最多可容纳 8192 个元素的 Matrix。
- 频谱为 Matrix，每个频率对应一行，分别具有实部列与虚部列。`FFTBIN` 和 `FFTSETBIN` 在频谱的一行与 AKCOMPLEX 的 Complex 之间转换。
- 正变换不除以 N，逆变换除以 N。`IFFTREAL(FFT(x))` 返回 x。
- `FFTFREQ` 返回每行对应的频率。后半部分对应负频率。
- `IFFTREAL` 拒绝非实信号的频谱。
- `DFT` 按定义计算，用于结果校验。

**精度。** 对于 2 的幂大小，相对误差接近 1e-15；对于其他大小为 1e-14。

[可执行示例](../../../examples/libraries/akfft.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_FFT(Vector Sinal)` | Matrix | 最多 4096 个样本的实信号频谱 |
| `Fcc_FFTCOMPLEX(Matrix Sinal)` | Matrix | 两列复信号的频谱 |
| `Fcc_IFFT(Matrix Espectro)` | Matrix | 逆变换,两列 |
| `Fcc_IFFTREAL(Matrix Espectro)` | Vector | 由频谱得到的实信号 |
| `Fcc_DFT(Vector Sinal)` | Matrix | 按定义计算的频谱 |
| `Fcc_MAGNITUDE(Matrix Espectro)` | Vector | 各频率的幅值 |
| `Fcc_PHASE(Matrix Espectro)` | Vector | 各频率的相位(弧度) |
| `Fcc_POWERSPECTRUM(Matrix Espectro)` | Vector | 幅值平方除以 N |
| `Fcc_FFTFREQ(Int Amostras, Double Taxa)` | Vector | 频谱每行对应的频率 |
| `Fcc_FFTSHIFT(Matrix Espectro)` | Matrix | 将零频移到中心 |
| `Fcc_FFTBIN(Matrix Espectro, Int Indice)` | Complex | 该频率的 Complex 值 |
| `Fcc_FFTSETBIN(Matrix Espectro, Int Indice, Complex Valor)` | Void | 修改该频率的值 |
<!-- fim -->
