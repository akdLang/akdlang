# AKPIXEL

8-bit RGBA images with origin at the upper left. Colors are Int 0xRRGGBBAA; RGB/RGBA construct them. Transformations return new images; only IMGSET mutates its argument. IMGRESIZE interpolates enlargement and area-averages reduction; IMGNEAREST repeats pixels. IMGROTATE rotates quarter turns losslessly; IMGTURN rotates clockwise within original dimensions. IMGFILTER supports odd kernels up to 63×63; IMGMATRIX/IMGFROMMATRIX support up to 8192 pixels.

| Format | Read | Write | Dependency |
|---|---|---|---|
| PNG | All types converted to 8-bit | RGBA | libpng16.so.16 |
| JPEG | RGB/grayscale | Quality 92, opaque | libturbojpeg.so.0 |
| BMP | Uncompressed 24/32-bit | 24-bit | None |
| PPM/PGM | Binary 8-bit | PPM | None |

IMGLOAD detects content; IMGSAVE uses file extension. Failure returns NULL or FALSE with IMGERR. Dimensions ≤ 32768 each, ≤ 67108864 pixels, within the shared 256 MiB limit. EXIF orientation and color profiles are ignored.

[Runnable example](../../examples/libraries/akpixel.akdl) · [All libraries](README.md)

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
| `Fcc_IMGSET(Image Imagem, Int X, Int Y, Int Cor)` | VOID | Changes the pixel |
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
<!-- fim -->
