# ライセンス

[🇺🇸 English](../en/licensing.md) · [🇧🇷 Português (Brasil)](../pt-BR/licensing.md) · [🇪🇸 Español](../es-ES/licensing.md) · [🇫🇷 Français](../fr-FR/licensing.md) · [🇩🇪 Deutsch](../de-DE/licensing.md) · [🇯🇵 日本語](../ja-JP/licensing.md) · [🇨🇳 简体中文](../zh-CN/licensing.md)

Copyright 2026 Thiago Alan. akdLang は、ドキュメントやサンプルを含めて [LLVM 例外条項付き Apache License 2.0](../../LICENSE) の下で提供されています。商用製品を含め、利用、変更、配布ができます。このページは概要であり、法的助言ではありません。

## 作成したプログラム

自分が記述したコードは自分のものであり、自分で選んだライセンスを適用できます。実行ファイルには他の部分も組み込まれているため、**プログラムを他者に配布する場合** には次の条件を守る必要があります。

| 実行ファイルに含まれる部分 | ライセンス | 必要な対応 |
|---|---|---|
| akdLang ランタイム | LLVM 例外条項付き Apache 2.0 | なし。コンパイラがプログラムに組み込む部分は例外条項の対象となる |
| GNU C Library | LGPL 2.1 以降 | 通知とライセンスを含め、利用者が他のバージョンのライブラリを使用できるようにする |
| GNU MP library | LGPL 3 以降または GPL 2 以降 | 同上 |
| GCC ランタイム | ランタイム例外条項付き GPL 3 | なし |

自分だけで使用するプログラムにこれらの義務はありません。ライセンスのテキストは [licenses](../../licenses) にあります。

データベース、HTTP、画像、暗号、正規表現のライブラリは実行ファイルに含まれていません。システムから動的に読み込まれます。
