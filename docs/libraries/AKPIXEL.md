# AKPIXEL

[🇺🇸 English](../en/libraries/AKPIXEL.md) · [🇧🇷 Português (Brasil)](AKPIXEL.md) · [🇪🇸 Español](../es-ES/libraries/AKPIXEL.md) · [🇫🇷 Français](../fr-FR/libraries/AKPIXEL.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKPIXEL.md) · [🇯🇵 日本語](../ja-JP/libraries/AKPIXEL.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKPIXEL.md)

Imagens RGBA de 8 bits por canal, com origem no canto superior esquerdo.

- Uma cor é um Int `0xRRGGBBAA`, que `RGB` e `RGBA` montam.
- Cada transformação devolve outra imagem. Só `IMGSET` altera a recebida.
- `IMGRESIZE` interpola ao ampliar e calcula a média da área ao reduzir. `IMGNEAREST` repete pixels.
- `IMGROTATE` gira quartos de volta sem perda. `IMGTURN` gira qualquer ângulo, no sentido horário e com o mesmo tamanho.
- `IMGFILTER` aceita núcleos ímpares de até 63 × 63.
- `IMGMATRIX` e `IMGFROMMATRIX` ligam a imagem à AKTRIX, até 8.192 pixels.

| Formato | Leitura | Gravação | Componente |
|---|---|---|---|
| PNG | Todos os tipos, convertidos para 8 bits | RGBA | `libpng16.so.16` |
| JPEG | RGB e cinza | Qualidade 92, sem transparência | `libturbojpeg.so.0` |
| BMP | 24 e 32 bits sem compressão | 24 bits | Nenhum |
| PPM e PGM | Binários de 8 bits | PPM | Nenhum |

`IMGLOAD` reconhece o formato pelo conteúdo, e `IMGSAVE`, pela extensão. Em caso de falha, devolvem `NULL` ou `FALSE`, com o motivo em `IMGERR`.

**Limites.** 32.768 pixels por lado e 67.108.864 pixels por imagem, dentro dos 256 MiB somados dos objetos. A orientação EXIF e os perfis de cor são ignorados.

[Exemplo executável](../../examples/libraries/akpixel.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_RGB(Int R, Int G, Int B)` | Int | Cor opaca 0xRRGGBBAA |
| `Fcc_RGBA(Int R, Int G, Int B, Int A)` | Int | Cor com transparência |
| `Fcc_COLORCHANNEL(Int Cor, Int Canal)` | Int | Canal da cor: 0 R, 1 G, 2 B, 3 A |
| `Fcc_IMGNEW(Int Largura, Int Altura, Int Cor)` | Image | Imagem preenchida com uma cor |
| `Fcc_IMGCOPY(Image Imagem)` | Image | Cópia independente |
| `Fcc_IMGWIDTH(Image Imagem)` | Int | Largura |
| `Fcc_IMGHEIGHT(Image Imagem)` | Int | Altura |
| `Fcc_IMGPIXEL(Image Imagem, Int X, Int Y)` | Int | Cor do pixel |
| `Fcc_IMGSET(Image Imagem, Int X, Int Y, Int Cor)` | Void | Altera o pixel |
| `Fcc_IMGGRAY(Image Imagem)` | Image | Tons de cinza (BT.601) |
| `Fcc_IMGINVERT(Image Imagem)` | Image | Negativo |
| `Fcc_IMGBRIGHT(Image Imagem, Double Soma)` | Image | Brilho |
| `Fcc_IMGCONTRAST(Image Imagem, Double Fator)` | Image | Contraste |
| `Fcc_IMGTHRESHOLD(Image Imagem, Int Limite)` | Image | Preto e branco |
| `Fcc_IMGCROP(Image Imagem, Int X, Int Y, Int Largura, Int Altura)` | Image | Recorte |
| `Fcc_IMGRESIZE(Image Imagem, Int Largura, Int Altura)` | Image | Redimensiona com interpolação ou média de área |
| `Fcc_IMGNEAREST(Image Imagem, Int Largura, Int Altura)` | Image | Redimensiona pelo pixel mais próximo |
| `Fcc_IMGROTATE(Image Imagem, Int Quartos)` | Image | Gira quartos de volta no sentido horário |
| `Fcc_IMGTURN(Image Imagem, Double Angulo, Int Fundo)` | Image | Gira qualquer ângulo em radianos, no sentido horário |
| `Fcc_IMGFLIPH(Image Imagem)` | Image | Espelha na horizontal |
| `Fcc_IMGFLIPV(Image Imagem)` | Image | Espelha na vertical |
| `Fcc_IMGFILTER(Image Imagem, Matrix Nucleo)` | Image | Aplica um núcleo de dimensões ímpares |
| `Fcc_IMGBLUR(Image Imagem, Double Desvio)` | Image | Desfoque gaussiano |
| `Fcc_IMGSHARPEN(Image Imagem)` | Image | Nitidez |
| `Fcc_IMGEDGES(Image Imagem)` | Image | Bordas (Sobel) |
| `Fcc_IMGMATRIX(Image Imagem, Int Canal)` | Matrix | Canal como Matrix |
| `Fcc_IMGFROMMATRIX(Matrix Valores)` | Image | Imagem em tons de cinza |
| `Fcc_IMGERR()` | Str | Motivo da última falha |
| `Fcc_IMGLOAD(Str Caminho)` | Image | Lê PNG, JPEG, BMP, PPM ou PGM, ou devolve NULL |
| `Fcc_IMGSAVE(Image Imagem, Str Caminho)` | Bool | Grava PNG, JPEG, BMP ou PPM, conforme a extensão |
<!-- fim -->
