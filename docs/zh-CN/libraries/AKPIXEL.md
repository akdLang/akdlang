# AKPIXEL

[🇺🇸 English](../../en/libraries/AKPIXEL.md) · [🇧🇷 Português (Brasil)](../../libraries/AKPIXEL.md) · [🇪🇸 Español](../../es-ES/libraries/AKPIXEL.md) · [🇫🇷 Français](../../fr-FR/libraries/AKPIXEL.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKPIXEL.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKPIXEL.md) · [🇨🇳 简体中文](AKPIXEL.md)

每通道 8 位的 RGBA 图像，原点位于左上角。

- 颜色表示为 Int `0xRRGGBBAA`，由 `RGB` 和 `RGBA` 构造。
- 每次变换均返回新图像。只有 `IMGSET` 修改传入的图像。
- `IMGRESIZE` 放大时使用插值，缩小时使用区域平均值。`IMGNEAREST` 使用最近邻方法重复像素。
- `IMGROTATE` 以 90 度的整数倍进行无损旋转。`IMGTURN` 按任意角度顺时针旋转，图像尺寸不变。
- `IMGFILTER` 接受最大 63 × 63 的奇数尺寸卷积核。
- `IMGMATRIX` 和 `IMGFROMMATRIX` 将图像连接到 AKTRIX，可处理最多 8192 个像素。

| 格式 | 读取 | 写入 | 组件 |
|---|---|---|---|
| PNG | 所有类型，转换为 8 位 | RGBA | `libpng16.so.16` |
| JPEG | RGB 和灰度 | 质量 92，不含透明度 | `libturbojpeg.so.0` |
| BMP | 24 位和 32 位未压缩图像 | 24 位 | 无 |
| PPM 和 PGM | 8 位二进制格式 | PPM | 无 |

`IMGLOAD` 根据内容识别格式，`IMGSAVE` 根据文件扩展名选择格式。失败时分别返回 `NULL` 或 `FALSE`，原因由 `IMGERR` 给出。

**限制。** 每个边长最多 32,768 像素，每张图像最多 67,108,864 像素，并须满足所有对象总共 256 MiB 的容量限制。忽略 EXIF 方向和颜色配置文件。

[可执行示例](../../../examples/libraries/akpixel.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_RGB(Int R, Int G, Int B)` | Int | 不透明颜色 0xRRGGBBAA |
| `Fcc_RGBA(Int R, Int G, Int B, Int A)` | Int | 带透明度的颜色 |
| `Fcc_COLORCHANNEL(Int Cor, Int Canal)` | Int | 颜色通道:0 R、1 G、2 B、3 A |
| `Fcc_IMGNEW(Int Largura, Int Altura, Int Cor)` | Image | 用单色填充的图像 |
| `Fcc_IMGCOPY(Image Imagem)` | Image | 独立副本 |
| `Fcc_IMGWIDTH(Image Imagem)` | Int | 宽度 |
| `Fcc_IMGHEIGHT(Image Imagem)` | Int | 高度 |
| `Fcc_IMGPIXEL(Image Imagem, Int X, Int Y)` | Int | 像素颜色 |
| `Fcc_IMGSET(Image Imagem, Int X, Int Y, Int Cor)` | Void | 修改像素 |
| `Fcc_IMGGRAY(Image Imagem)` | Image | 灰度(BT.601) |
| `Fcc_IMGINVERT(Image Imagem)` | Image | 反色 |
| `Fcc_IMGBRIGHT(Image Imagem, Double Soma)` | Image | 亮度 |
| `Fcc_IMGCONTRAST(Image Imagem, Double Fator)` | Image | 对比度 |
| `Fcc_IMGTHRESHOLD(Image Imagem, Int Limite)` | Image | 黑白二值化 |
| `Fcc_IMGCROP(Image Imagem, Int X, Int Y, Int Largura, Int Altura)` | Image | 裁剪 |
| `Fcc_IMGRESIZE(Image Imagem, Int Largura, Int Altura)` | Image | 用插值或面积平均调整大小 |
| `Fcc_IMGNEAREST(Image Imagem, Int Largura, Int Altura)` | Image | 按最近像素调整大小 |
| `Fcc_IMGROTATE(Image Imagem, Int Quartos)` | Image | 按四分之一圈顺时针旋转 |
| `Fcc_IMGTURN(Image Imagem, Double Angulo, Int Fundo)` | Image | 按任意弧度顺时针旋转 |
| `Fcc_IMGFLIPH(Image Imagem)` | Image | 水平翻转 |
| `Fcc_IMGFLIPV(Image Imagem)` | Image | 垂直翻转 |
| `Fcc_IMGFILTER(Image Imagem, Matrix Nucleo)` | Image | 应用奇数尺寸的卷积核 |
| `Fcc_IMGBLUR(Image Imagem, Double Desvio)` | Image | 高斯模糊 |
| `Fcc_IMGSHARPEN(Image Imagem)` | Image | 锐化 |
| `Fcc_IMGEDGES(Image Imagem)` | Image | 边缘(Sobel) |
| `Fcc_IMGMATRIX(Image Imagem, Int Canal)` | Matrix | 以 Matrix 返回通道 |
| `Fcc_IMGFROMMATRIX(Matrix Valores)` | Image | 灰度图像 |
| `Fcc_IMGERR()` | Str | 最近一次失败的原因 |
| `Fcc_IMGLOAD(Str Caminho)` | Image | 读取 PNG、JPEG、BMP、PPM 或 PGM,失败返回 NULL |
| `Fcc_IMGSAVE(Image Imagem, Str Caminho)` | Bool | 按扩展名保存为 PNG、JPEG、BMP 或 PPM |
<!-- fim -->
