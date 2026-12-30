# AKPIXEL

[🇺🇸 English](../../en/libraries/AKPIXEL.md) · [🇧🇷 Português (Brasil)](../../libraries/AKPIXEL.md) · [🇪🇸 Español](AKPIXEL.md) · [🇫🇷 Français](../../fr-FR/libraries/AKPIXEL.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKPIXEL.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKPIXEL.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKPIXEL.md)

Imágenes RGBA de 8 bits por canal, con origen en la esquina superior izquierda.

- Un color es un Int `0xRRGGBBAA`, que componen `RGB` y `RGBA`.
- Cada transformación devuelve otra imagen. Solo `IMGSET` modifica la recibida.
- `IMGRESIZE` interpola al ampliar y calcula la media del área al reducir. `IMGNEAREST` repite píxeles.
- `IMGROTATE` gira cuartos de vuelta sin pérdida. `IMGTURN` gira cualquier ángulo, en sentido horario y con el mismo tamaño.
- `IMGFILTER` admite núcleos impares de hasta 63 × 63.
- `IMGMATRIX` e `IMGFROMMATRIX` enlazan la imagen a AKTRIX, hasta 8.192 píxeles.

| Formato | Lectura | Escritura | Componente |
|---|---|---|---|
| PNG | Todos los tipos, convertidos a 8 bits | RGBA | `libpng16.so.16` |
| JPEG | RGB y gris | Calidad 92, sin transparencia | `libturbojpeg.so.0` |
| BMP | 24 y 32 bits sin compresión | 24 bits | Ninguno |
| PPM y PGM | Binarios de 8 bits | PPM | Ninguno |

`IMGLOAD` reconoce el formato por el contenido, e `IMGSAVE`, por la extensión. Si hay un fallo, devuelven `NULL` o `FALSE`, con el motivo en `IMGERR`.

**Límites.** 32.768 píxeles por lado y 67.108.864 píxeles por imagen, dentro de los 256 MiB sumados de los objetos. Se ignoran la orientación EXIF y los perfiles de color.

[Ejemplo ejecutable](../../../examples/libraries/akpixel.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_RGB(Int R, Int G, Int B)` | Int | Color opaco 0xRRGGBBAA |
| `Fcc_RGBA(Int R, Int G, Int B, Int A)` | Int | Color con transparencia |
| `Fcc_COLORCHANNEL(Int Cor, Int Canal)` | Int | Canal del color: 0 R, 1 G, 2 B, 3 A |
| `Fcc_IMGNEW(Int Largura, Int Altura, Int Cor)` | Image | Imagen rellena con un color |
| `Fcc_IMGCOPY(Image Imagem)` | Image | Copia independiente |
| `Fcc_IMGWIDTH(Image Imagem)` | Int | Ancho |
| `Fcc_IMGHEIGHT(Image Imagem)` | Int | Alto |
| `Fcc_IMGPIXEL(Image Imagem, Int X, Int Y)` | Int | Color del píxel |
| `Fcc_IMGSET(Image Imagem, Int X, Int Y, Int Cor)` | Void | Cambia el píxel |
| `Fcc_IMGGRAY(Image Imagem)` | Image | Tonos de gris (BT.601) |
| `Fcc_IMGINVERT(Image Imagem)` | Image | Negativo |
| `Fcc_IMGBRIGHT(Image Imagem, Double Soma)` | Image | Brillo |
| `Fcc_IMGCONTRAST(Image Imagem, Double Fator)` | Image | Contraste |
| `Fcc_IMGTHRESHOLD(Image Imagem, Int Limite)` | Image | Blanco y negro |
| `Fcc_IMGCROP(Image Imagem, Int X, Int Y, Int Largura, Int Altura)` | Image | Recorte |
| `Fcc_IMGRESIZE(Image Imagem, Int Largura, Int Altura)` | Image | Cambia el tamaño con interpolación o media de área |
| `Fcc_IMGNEAREST(Image Imagem, Int Largura, Int Altura)` | Image | Cambia el tamaño por el píxel más próximo |
| `Fcc_IMGROTATE(Image Imagem, Int Quartos)` | Image | Gira cuartos de vuelta en sentido horario |
| `Fcc_IMGTURN(Image Imagem, Double Angulo, Int Fundo)` | Image | Gira cualquier ángulo en radianes, en sentido horario |
| `Fcc_IMGFLIPH(Image Imagem)` | Image | Refleja en horizontal |
| `Fcc_IMGFLIPV(Image Imagem)` | Image | Refleja en vertical |
| `Fcc_IMGFILTER(Image Imagem, Matrix Nucleo)` | Image | Aplica un núcleo de dimensiones impares |
| `Fcc_IMGBLUR(Image Imagem, Double Desvio)` | Image | Desenfoque gaussiano |
| `Fcc_IMGSHARPEN(Image Imagem)` | Image | Nitidez |
| `Fcc_IMGEDGES(Image Imagem)` | Image | Bordes (Sobel) |
| `Fcc_IMGMATRIX(Image Imagem, Int Canal)` | Matrix | Canal como Matrix |
| `Fcc_IMGFROMMATRIX(Matrix Valores)` | Image | Imagen en tonos de gris |
| `Fcc_IMGERR()` | Str | Motivo del último fallo |
| `Fcc_IMGLOAD(Str Caminho)` | Image | Lee PNG, JPEG, BMP, PPM o PGM, o devuelve NULL |
| `Fcc_IMGSAVE(Image Imagem, Str Caminho)` | Bool | Guarda PNG, JPEG, BMP o PPM, según la extensión |
<!-- fim -->
