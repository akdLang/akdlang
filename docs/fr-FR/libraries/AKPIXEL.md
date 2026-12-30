# AKPIXEL

[🇺🇸 English](../../en/libraries/AKPIXEL.md) · [🇧🇷 Português (Brasil)](../../libraries/AKPIXEL.md) · [🇪🇸 Español](../../es-ES/libraries/AKPIXEL.md) · [🇫🇷 Français](AKPIXEL.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKPIXEL.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKPIXEL.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKPIXEL.md)

Images RGBA de 8 bits par canal, avec l’origine dans le coin supérieur gauche.

- Une couleur est un Int `0xRRGGBBAA`, construit par `RGB` et `RGBA`.
- Chaque transformation renvoie une autre image. Seule `IMGSET` modifie l’image reçue.
- `IMGRESIZE` interpole lors d’un agrandissement et calcule la moyenne de surface lors d’une réduction. `IMGNEAREST` répète les pixels.
- `IMGROTATE` effectue des quarts de tour sans perte. `IMGTURN` effectue une rotation selon un angle quelconque, dans le sens horaire et avec la même taille.
- `IMGFILTER` accepte des noyaux de dimensions impaires jusqu’à 63 × 63.
- `IMGMATRIX` et `IMGFROMMATRIX` relient l’image à AKTRIX, jusqu’à 8 192 pixels.

| Format | Lecture | Écriture | Composant |
|---|---|---|---|
| PNG | Tous les types, convertis en 8 bits | RGBA | `libpng16.so.16` |
| JPEG | RGB et niveaux de gris | Qualité 92, sans transparence | `libturbojpeg.so.0` |
| BMP | 24 et 32 bits sans compression | 24 bits | Aucun |
| PPM et PGM | Binaires de 8 bits | PPM | Aucun |

`IMGLOAD` reconnaît le format d’après le contenu, et `IMGSAVE` d’après l’extension. En cas d’échec, elles renvoient `NULL` ou `FALSE`, avec la raison dans `IMGERR`.

**Limites.** 32 768 pixels par côté et 67 108 864 pixels par image, dans la limite des 256 Mio cumulés des objets. L’orientation EXIF et les profils de couleur sont ignorés.

[Exemple exécutable](../../../examples/libraries/akpixel.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_RGB(Int R, Int G, Int B)` | Int | Couleur opaque 0xRRGGBBAA |
| `Fcc_RGBA(Int R, Int G, Int B, Int A)` | Int | Couleur avec transparence |
| `Fcc_COLORCHANNEL(Int Cor, Int Canal)` | Int | Canal de la couleur : 0 R, 1 G, 2 B, 3 A |
| `Fcc_IMGNEW(Int Largura, Int Altura, Int Cor)` | Image | Image remplie d'une couleur |
| `Fcc_IMGCOPY(Image Imagem)` | Image | Copie indépendante |
| `Fcc_IMGWIDTH(Image Imagem)` | Int | Largeur |
| `Fcc_IMGHEIGHT(Image Imagem)` | Int | Hauteur |
| `Fcc_IMGPIXEL(Image Imagem, Int X, Int Y)` | Int | Couleur du pixel |
| `Fcc_IMGSET(Image Imagem, Int X, Int Y, Int Cor)` | Void | Modifie le pixel |
| `Fcc_IMGGRAY(Image Imagem)` | Image | Niveaux de gris (BT.601) |
| `Fcc_IMGINVERT(Image Imagem)` | Image | Négatif |
| `Fcc_IMGBRIGHT(Image Imagem, Double Soma)` | Image | Luminosité |
| `Fcc_IMGCONTRAST(Image Imagem, Double Fator)` | Image | Contraste |
| `Fcc_IMGTHRESHOLD(Image Imagem, Int Limite)` | Image | Noir et blanc |
| `Fcc_IMGCROP(Image Imagem, Int X, Int Y, Int Largura, Int Altura)` | Image | Rognage |
| `Fcc_IMGRESIZE(Image Imagem, Int Largura, Int Altura)` | Image | Redimensionne avec interpolation ou moyenne de surface |
| `Fcc_IMGNEAREST(Image Imagem, Int Largura, Int Altura)` | Image | Redimensionne par le pixel le plus proche |
| `Fcc_IMGROTATE(Image Imagem, Int Quartos)` | Image | Tourne par quarts de tour dans le sens horaire |
| `Fcc_IMGTURN(Image Imagem, Double Angulo, Int Fundo)` | Image | Tourne de n'importe quel angle en radians, dans le sens horaire |
| `Fcc_IMGFLIPH(Image Imagem)` | Image | Miroir horizontal |
| `Fcc_IMGFLIPV(Image Imagem)` | Image | Miroir vertical |
| `Fcc_IMGFILTER(Image Imagem, Matrix Nucleo)` | Image | Applique un noyau de dimensions impaires |
| `Fcc_IMGBLUR(Image Imagem, Double Desvio)` | Image | Flou gaussien |
| `Fcc_IMGSHARPEN(Image Imagem)` | Image | Netteté |
| `Fcc_IMGEDGES(Image Imagem)` | Image | Contours (Sobel) |
| `Fcc_IMGMATRIX(Image Imagem, Int Canal)` | Matrix | Canal en Matrix |
| `Fcc_IMGFROMMATRIX(Matrix Valores)` | Image | Image en niveaux de gris |
| `Fcc_IMGERR()` | Str | Motif du dernier échec |
| `Fcc_IMGLOAD(Str Caminho)` | Image | Lit PNG, JPEG, BMP, PPM ou PGM, ou renvoie NULL |
| `Fcc_IMGSAVE(Image Imagem, Str Caminho)` | Bool | Écrit PNG, JPEG, BMP ou PPM, selon l'extension |
<!-- fim -->
