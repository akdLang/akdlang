# AKPIXEL

[🇺🇸 English](../../en/libraries/AKPIXEL.md) · [🇧🇷 Português (Brasil)](../../libraries/AKPIXEL.md) · [🇪🇸 Español](../../es-ES/libraries/AKPIXEL.md) · [🇫🇷 Français](../../fr-FR/libraries/AKPIXEL.md) · [🇩🇪 Deutsch](AKPIXEL.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKPIXEL.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKPIXEL.md)

RGBA-Bilder mit 8 Bit pro Kanal, mit Ursprung in der linken oberen Ecke.

- Eine Farbe ist ein Int `0xRRGGBBAA`, den `RGB` und `RGBA` zusammensetzen.
- Jede Transformation gibt ein anderes Bild zurück. Nur `IMGSET` ändert das übergebene Bild.
- `IMGRESIZE` interpoliert beim Vergrößern und berechnet ein Flächenmittel beim Verkleinern. `IMGNEAREST` wiederholt Pixel.
- `IMGROTATE` dreht verlustfrei um Vierteldrehungen. `IMGTURN` dreht um einen beliebigen Winkel im Uhrzeigersinn bei gleicher Größe.
- `IMGFILTER` akzeptiert Filterkerne ungerader Größe bis 63 × 63.
- `IMGMATRIX` und `IMGFROMMATRIX` verbinden das Bild mit AKTRIX, bis zu 8.192 Pixel.

| Format | Lesen | Schreiben | Komponente |
|---|---|---|---|
| PNG | Alle Typen, nach 8 Bit konvertiert | RGBA | `libpng16.so.16` |
| JPEG | RGB und Graustufen | Qualität 92, ohne Transparenz | `libturbojpeg.so.0` |
| BMP | 24 und 32 Bit ohne Kompression | 24 Bit | Keine |
| PPM und PGM | Binäre 8-Bit-Formate | PPM | Keine |

`IMGLOAD` erkennt das Format anhand des Inhalts, `IMGSAVE` anhand der Erweiterung. Bei Fehlschlag geben sie `NULL` oder `FALSE` zurück, mit Begründung in `IMGERR`.

**Grenzen.** 32.768 Pixel pro Seite und 67.108.864 Pixel pro Bild, innerhalb des gemeinsamen Limits von 256 MiB für Objekte. EXIF-Ausrichtung und Farbprofile werden ignoriert.

[Ausführbares Beispiel](../../../examples/libraries/akpixel.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_RGB(Int R, Int G, Int B)` | Int | Deckende Farbe 0xRRGGBBAA |
| `Fcc_RGBA(Int R, Int G, Int B, Int A)` | Int | Farbe mit Transparenz |
| `Fcc_COLORCHANNEL(Int Cor, Int Canal)` | Int | Kanal der Farbe: 0 R, 1 G, 2 B, 3 A |
| `Fcc_IMGNEW(Int Largura, Int Altura, Int Cor)` | Image | Mit einer Farbe gefülltes Bild |
| `Fcc_IMGCOPY(Image Imagem)` | Image | Unabhängige Kopie |
| `Fcc_IMGWIDTH(Image Imagem)` | Int | Breite |
| `Fcc_IMGHEIGHT(Image Imagem)` | Int | Höhe |
| `Fcc_IMGPIXEL(Image Imagem, Int X, Int Y)` | Int | Farbe des Pixels |
| `Fcc_IMGSET(Image Imagem, Int X, Int Y, Int Cor)` | Void | Ändert das Pixel |
| `Fcc_IMGGRAY(Image Imagem)` | Image | Graustufen (BT.601) |
| `Fcc_IMGINVERT(Image Imagem)` | Image | Negativ |
| `Fcc_IMGBRIGHT(Image Imagem, Double Soma)` | Image | Helligkeit |
| `Fcc_IMGCONTRAST(Image Imagem, Double Fator)` | Image | Kontrast |
| `Fcc_IMGTHRESHOLD(Image Imagem, Int Limite)` | Image | Schwarzweiß |
| `Fcc_IMGCROP(Image Imagem, Int X, Int Y, Int Largura, Int Altura)` | Image | Zuschnitt |
| `Fcc_IMGRESIZE(Image Imagem, Int Largura, Int Altura)` | Image | Ändert die Größe durch Interpolation oder Flächenmittel |
| `Fcc_IMGNEAREST(Image Imagem, Int Largura, Int Altura)` | Image | Ändert die Größe nach dem nächsten Pixel |
| `Fcc_IMGROTATE(Image Imagem, Int Quartos)` | Image | Dreht um Vierteldrehungen im Uhrzeigersinn |
| `Fcc_IMGTURN(Image Imagem, Double Angulo, Int Fundo)` | Image | Dreht um einen beliebigen Winkel im Bogenmaß im Uhrzeigersinn |
| `Fcc_IMGFLIPH(Image Imagem)` | Image | Spiegelt horizontal |
| `Fcc_IMGFLIPV(Image Imagem)` | Image | Spiegelt vertikal |
| `Fcc_IMGFILTER(Image Imagem, Matrix Nucleo)` | Image | Wendet einen Kern mit ungeraden Maßen an |
| `Fcc_IMGBLUR(Image Imagem, Double Desvio)` | Image | Gaußscher Weichzeichner |
| `Fcc_IMGSHARPEN(Image Imagem)` | Image | Schärfe |
| `Fcc_IMGEDGES(Image Imagem)` | Image | Kanten (Sobel) |
| `Fcc_IMGMATRIX(Image Imagem, Int Canal)` | Matrix | Kanal als Matrix |
| `Fcc_IMGFROMMATRIX(Matrix Valores)` | Image | Bild in Graustufen |
| `Fcc_IMGERR()` | Str | Grund des letzten Fehlers |
| `Fcc_IMGLOAD(Str Caminho)` | Image | Liest PNG, JPEG, BMP, PPM oder PGM oder liefert NULL |
| `Fcc_IMGSAVE(Image Imagem, Str Caminho)` | Bool | Schreibt PNG, JPEG, BMP oder PPM je nach Dateiendung |
