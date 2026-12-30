# AKPIXEL

[🇺🇸 English](AKPIXEL.md) · [🇧🇷 Português (Brasil)](../../libraries/AKPIXEL.md) · [🇪🇸 Español](../../es-ES/libraries/AKPIXEL.md) · [🇫🇷 Français](../../fr-FR/libraries/AKPIXEL.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKPIXEL.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKPIXEL.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKPIXEL.md)

RGBA images with 8 bits per channel, with the origin at the upper-left corner.

- A color is an Int `0xRRGGBBAA`, assembled by `RGB` and `RGBA`.
- Each transformation returns a new image. Only `IMGSET` modifies the input image.
- `IMGRESIZE` interpolates when enlarging and computes an area average when shrinking. `IMGNEAREST` repeats pixels.
- `IMGROTATE` rotates by quarter-turns without loss. `IMGTURN` rotates by any angle, clockwise and with the same size.
- `IMGFILTER` accepts odd-sized kernels up to 63 × 63.
- `IMGMATRIX` and `IMGFROMMATRIX` connect the image to AKTRIX, up to 8,192 pixels.

| Format | Reading | Writing | Component |
|---|---|---|---|
| PNG | All types, converted to 8 bits | RGBA | `libpng16.so.16` |
| JPEG | RGB and grayscale | Quality 92, without transparency | `libturbojpeg.so.0` |
| BMP | Uncompressed 24-bit and 32-bit | 24-bit | None |
| PPM and PGM | 8-bit binary | PPM | None |

`IMGLOAD` recognizes the format from the content, and `IMGSAVE` from the extension. On failure, they return `NULL` or `FALSE`, with the reason in `IMGERR`.

**Limits.** 32,768 pixels per side and 67,108,864 pixels per image, within the combined limit of 256 MiB for objects. EXIF orientation and color profiles are ignored.

[Executable example](../../../examples/libraries/akpixel.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_RGB(Int R, Int G, Int B)` | Int | Opaque color 0xRRGGBBAA |
| `Fcc_RGBA(Int R, Int G, Int B, Int A)` | Int | Color with transparency |
| `Fcc_COLORCHANNEL(Int Cor, Int Canal)` | Int | Channel of the color: 0 R, 1 G, 2 B, 3 A |
| `Fcc_IMGNEW(Int Largura, Int Altura, Int Cor)` | Image | Image filled with one color |
| `Fcc_IMGCOPY(Image Imagem)` | Image | Independent copy |
| `Fcc_IMGWIDTH(Image Imagem)` | Int | Width |
| `Fcc_IMGHEIGHT(Image Imagem)` | Int | Height |
| `Fcc_IMGPIXEL(Image Imagem, Int X, Int Y)` | Int | Color of the pixel |
| `Fcc_IMGSET(Image Imagem, Int X, Int Y, Int Cor)` | Void | Changes the pixel |
| `Fcc_IMGGRAY(Image Imagem)` | Image | Shades of gray (BT.601) |
| `Fcc_IMGINVERT(Image Imagem)` | Image | Negative |
| `Fcc_IMGBRIGHT(Image Imagem, Double Soma)` | Image | Brightness |
| `Fcc_IMGCONTRAST(Image Imagem, Double Fator)` | Image | Contrast |
| `Fcc_IMGTHRESHOLD(Image Imagem, Int Limite)` | Image | Black and white |
| `Fcc_IMGCROP(Image Imagem, Int X, Int Y, Int Largura, Int Altura)` | Image | Crop |
| `Fcc_IMGRESIZE(Image Imagem, Int Largura, Int Altura)` | Image | Resizes with interpolation or area average |
| `Fcc_IMGNEAREST(Image Imagem, Int Largura, Int Altura)` | Image | Resizes by the nearest pixel |
| `Fcc_IMGROTATE(Image Imagem, Int Quartos)` | Image | Turns by quarters, clockwise |
| `Fcc_IMGTURN(Image Imagem, Double Angulo, Int Fundo)` | Image | Turns by any angle in radians, clockwise |
| `Fcc_IMGFLIPH(Image Imagem)` | Image | Mirrors horizontally |
| `Fcc_IMGFLIPV(Image Imagem)` | Image | Mirrors vertically |
| `Fcc_IMGFILTER(Image Imagem, Matrix Nucleo)` | Image | Applies a kernel of odd dimensions |
| `Fcc_IMGBLUR(Image Imagem, Double Desvio)` | Image | Gaussian blur |
| `Fcc_IMGSHARPEN(Image Imagem)` | Image | Sharpness |
| `Fcc_IMGEDGES(Image Imagem)` | Image | Edges (Sobel) |
| `Fcc_IMGMATRIX(Image Imagem, Int Canal)` | Matrix | Channel as Matrix |
| `Fcc_IMGFROMMATRIX(Matrix Valores)` | Image | Image in shades of gray |
| `Fcc_IMGERR()` | Str | Reason of the last failure |
| `Fcc_IMGLOAD(Str Caminho)` | Image | Reads PNG, JPEG, BMP, PPM or PGM, or returns NULL |
| `Fcc_IMGSAVE(Image Imagem, Str Caminho)` | Bool | Writes PNG, JPEG, BMP or PPM, by the extension |
