# AKREGEX

[🇺🇸 English](../../en/libraries/AKREGEX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKREGEX.md) · [🇪🇸 Español](../../es-ES/libraries/AKREGEX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKREGEX.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKREGEX.md) · [🇯🇵 日本語](AKREGEX.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKREGEX.md)

Unicode 対応の PCRE2 による正規表現。

- `REGEXTEST` はテキスト内の任意の位置で検索します。`REGEXMATCH` はテキスト全体の一致を必要とします。
- `REGEXGROUPS` は一致した部分とグループを返します。マッチしなかったグループは空になります。
- `REGEXREPLACE` は一致した箇所をすべて置換します。置換文字列では `$1` が番号付きグループ、`${nome}` が名前付きグループ、`$$` がドル記号を表します。
- akdLang ではバックスラッシュを 2 つ記述します。`"\\d+"`。

**制限。** 正規表現が 1,000,000 ステップを超えるとエラーで停止し、処理量が爆発的に増える正規表現から保護します。

**依存関係：** `libpcre2-8.so.0`。

[実行可能なサンプル](../../../examples/libraries/akregex.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_REGEXVALID(Str Expressao)` | Bool | 式が有効かどうか |
| `Fcc_REGEXERR()` | Str | 直前の無効な式の位置と理由 |
| `Fcc_REGEXTEST(Str Expressao, Str Texto)` | Bool | 式がテキスト中に現れるかどうか |
| `Fcc_REGEXMATCH(Str Expressao, Str Texto)` | Bool | 式がテキスト全体に一致するかどうか |
| `Fcc_REGEXFIND(Str Expressao, Str Texto, Int Inicio)` | Int | 最初に一致した位置、または -1 |
| `Fcc_REGEXGROUPS(Str Expressao, Str Texto)` | StrList | 一致全体とそのグループ、または NULL |
| `Fcc_REGEXALL(Str Expressao, Str Texto)` | StrList | すべての一致 |
| `Fcc_REGEXREPLACE(Str Expressao, Str Texto, Str Novo)` | Str | 一致を置き換える。$1 は最初のグループ、$$ はドル記号 |
<!-- fim -->
