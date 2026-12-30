# AKPIXEL

[🇺🇸 English](../../en/libraries/AKPIXEL.md) · [🇧🇷 Português (Brasil)](../../libraries/AKPIXEL.md) · [🇪🇸 Español](../../es-ES/libraries/AKPIXEL.md) · [🇫🇷 Français](../../fr-FR/libraries/AKPIXEL.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKPIXEL.md) · [🇯🇵 日本語](AKPIXEL.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKPIXEL.md)

各チャンネル 8 ビットの RGBA 画像。原点は左上です。

- 色は Int `0xRRGGBBAA` であり、`RGB` と `RGBA` が構成します。
- 各変換は別の画像を返します。受け取った画像を直接変更するのは `IMGSET` のみです。
- `IMGRESIZE` は拡大時に補間し、縮小時に領域の平均を計算します。`IMGNEAREST` は画素を複製します。
- `IMGROTATE` は 90 度単位の回転を損失なしで行います。`IMGTURN` は任意の角度だけ時計回りに回転し、画像サイズを維持します。
- `IMGFILTER` は縦横が奇数で最大 63 × 63 のカーネルを受け付けます。
- `IMGMATRIX` と `IMGFROMMATRIX` は AKTRIX と画像を相互変換します。最大 8,192 画素です。

| 形式 | 読み込み | 書き込み | コンポーネント |
|---|---|---|---|
| PNG | 全種類を 8 ビットに変換 | RGBA | `libpng16.so.16` |
| JPEG | RGB とグレースケール | 品質 92、透過なし | `libturbojpeg.so.0` |
| BMP | 非圧縮の 24 ビットと 32 ビット | 24 ビット | なし |
| PPM と PGM | 8 ビットのバイナリデータ | PPM | なし |

`IMGLOAD` は内容から形式を識別し、`IMGSAVE` は拡張子から形式を識別します。障害時は `NULL` または `FALSE` を返し、`IMGERR` に理由を格納します。

**制限。** 1 辺が最大 32,768 画素、画像全体で最大 67,108,864 画素です。オブジェクト合計 256 MiB 以内に収める必要があります。EXIF の向きとカラープロファイルは無視されます。

[実行可能なサンプル](../../../examples/libraries/akpixel.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_RGB(Int R, Int G, Int B)` | Int | 不透明色 0xRRGGBBAA |
| `Fcc_RGBA(Int R, Int G, Int B, Int A)` | Int | 透明度付きの色 |
| `Fcc_COLORCHANNEL(Int Cor, Int Canal)` | Int | 色のチャンネル:0 R、1 G、2 B、3 A |
| `Fcc_IMGNEW(Int Largura, Int Altura, Int Cor)` | Image | 1色で塗りつぶした画像 |
| `Fcc_IMGCOPY(Image Imagem)` | Image | 独立した複製 |
| `Fcc_IMGWIDTH(Image Imagem)` | Int | 幅 |
| `Fcc_IMGHEIGHT(Image Imagem)` | Int | 高さ |
| `Fcc_IMGPIXEL(Image Imagem, Int X, Int Y)` | Int | 画素の色 |
| `Fcc_IMGSET(Image Imagem, Int X, Int Y, Int Cor)` | Void | 画素を変更する |
| `Fcc_IMGGRAY(Image Imagem)` | Image | グレースケール(BT.601) |
| `Fcc_IMGINVERT(Image Imagem)` | Image | ネガ反転 |
| `Fcc_IMGBRIGHT(Image Imagem, Double Soma)` | Image | 明るさ |
| `Fcc_IMGCONTRAST(Image Imagem, Double Fator)` | Image | コントラスト |
| `Fcc_IMGTHRESHOLD(Image Imagem, Int Limite)` | Image | 白黒2値化 |
| `Fcc_IMGCROP(Image Imagem, Int X, Int Y, Int Largura, Int Altura)` | Image | 切り抜き |
| `Fcc_IMGRESIZE(Image Imagem, Int Largura, Int Altura)` | Image | 補間または面積平均で大きさを変える |
| `Fcc_IMGNEAREST(Image Imagem, Int Largura, Int Altura)` | Image | 最近傍の画素で大きさを変える |
| `Fcc_IMGROTATE(Image Imagem, Int Quartos)` | Image | 時計回りに90度単位で回転する |
| `Fcc_IMGTURN(Image Imagem, Double Angulo, Int Fundo)` | Image | 任意の角度(ラジアン)で時計回りに回転する |
| `Fcc_IMGFLIPH(Image Imagem)` | Image | 左右反転 |
| `Fcc_IMGFLIPV(Image Imagem)` | Image | 上下反転 |
| `Fcc_IMGFILTER(Image Imagem, Matrix Nucleo)` | Image | 奇数サイズのカーネルを適用する |
| `Fcc_IMGBLUR(Image Imagem, Double Desvio)` | Image | ガウスぼかし |
| `Fcc_IMGSHARPEN(Image Imagem)` | Image | 鮮鋭化 |
| `Fcc_IMGEDGES(Image Imagem)` | Image | 輪郭(Sobel) |
| `Fcc_IMGMATRIX(Image Imagem, Int Canal)` | Matrix | チャンネルを Matrix として得る |
| `Fcc_IMGFROMMATRIX(Matrix Valores)` | Image | グレースケール画像 |
| `Fcc_IMGERR()` | Str | 直前の失敗理由 |
| `Fcc_IMGLOAD(Str Caminho)` | Image | PNG、JPEG、BMP、PPM、PGM を読む。失敗は NULL |
| `Fcc_IMGSAVE(Image Imagem, Str Caminho)` | Bool | 拡張子に応じて PNG、JPEG、BMP、PPM を保存する |
<!-- fim -->
