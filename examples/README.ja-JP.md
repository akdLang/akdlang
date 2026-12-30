# サンプル

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

新しくビルドしたコンパイラ（`./build.sh`）を使用し、リポジトリのルートから次のコマンドを実行してください。インストール済みのコマンドを使用する場合は `./akdlang` を置き換えてください。

| テーマ | サンプル |
|---|---|
| 基本的な文と算術演算 | [calculo.akdl](calculo.akdl), [fatorial.akdl](fatorial.akdl) |
| 制御フローと配列 | [controle-fluxo.akdl](controle-fluxo.akdl), [arrays-dinamicos.akdl](arrays-dinamicos.akdl) |
| 型と構造体 | [struct.akdl](struct.akdl), [live-struct.akdl](live-struct.akdl), [definition.akdl](definition.akdl) |
| 公開属性を持つクラス | [oop/pessoa.akdl](oop/pessoa.akdl) |
| オブジェクト：`NEW`、共有参照、`NULL` | [oop/objetos.akdl](oop/objetos.akdl) |
| メソッド、`this`、コンストラクタ | [oop/metodos.akdl](oop/metodos.akdl) |
| 継承：`EXTENDS` と `SUPER` | [oop/heranca.akdl](oop/heranca.akdl) |
| ポリモーフィズム：`VIRT`、`OVRD`、`ABSTRACT`、`FINAL` | [oop/polimorfismo.akdl](oop/polimorfismo.akdl) |
| 参照とコールバック | [ref.akdl](ref.akdl), [fback.akdl](fback.akdl) |
| 数値計算法 | [matrizes.akdl](matrizes.akdl), [gauss-seidel.akdl](gauss-seidel.akdl), [lagrange.akdl](lagrange.akdl) |
| 標準ライブラリのサンプル | [libraries/](libraries/) |
| モジュールと独自ライブラリ | [import.akdl](import.akdl), [biblioteca.akdl](biblioteca.akdl), [モジュールファイル](modules/) |
| 品質とテスト | [quality/akqualy.akdl](quality/akqualy.akdl) |

```bash
./akdlang exec examples/fatorial.akdl
./akdlang examples/quality/akqualy.akdl -o teste-akqualy
./teste-akqualy
```

AKQUALY のサンプルは JSON と JUnit のレポートを出力します。より大きなプロジェクトについては、[AKQUALY の仕様](../docs/ja-JP/libraries/AKQUALY.md)と[完全なアプリケーション](../applications/README.ja-JP.md)を参照してください。
