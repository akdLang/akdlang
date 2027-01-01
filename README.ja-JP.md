<p align="center"><img src="docs/assets/akdlang-logo.png" alt=".akdLang logo" width="240"></p>

<h1 align="center">akdLang Standard Edition</h1>
<p align="center"><strong>Academic Knowledge Development Language</strong><br>SE · ネイティブコンパイラ · Linux x86-64</p>

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

[ドキュメント](docs/ja-JP/README.md) · [クイックスタート](#クイックスタート) · [ライブラリ](docs/ja-JP/libraries.md) · [アプリケーション](applications/README.ja-JP.md) · [品質（原文）](QA.md)

[エコシステムのロードマップ](docs/ECOSYSTEM.ja-JP.md) · [セキュリティポリシー](SECURITY.ja-JP.md)

## 概要

akdLang は、科学技術計算、工学、教育を目的として設計された静的型付けのプログラミング言語で、手続き型とオブジェクト指向の両方をサポートします。コンパイラは、ユーザーのプログラムを C、アセンブラ、リンカを経由させることなく、ネイティブの x86-64 実行ファイルを直接生成します。コンパイラは C++ で、ランタイムとネイティブライブラリの実装は C で記述されています。

- **31 の標準ライブラリ、700 の関数：** 数値計算法、厳密演算、行列、統計、物理、信号、画像、ファイル、データベース、ネットワーク、ソフトウェアテスト。
- **言語機能：** 関数、モジュール、コールバック、`REF`、`STRUCT`、`LIVE STRUCT`、自動メモリ管理。
- **開発ツール：** [VS Code 拡張機能とデバッガ](extension/README.ja-JP.md)、コマンドラインの診断メッセージ、ネイティブテストと JSON/JUnit レポート用の [AKQUALY](docs/ja-JP/libraries/AKQUALY.md)。
- **7 言語の診断メッセージ：** English、Português、Español、Français、Deutsch、日本語、简体中文。プログラミング言語の構文はすべての言語で共通です。

## リリース状況

| 項目 | 状態 |
|---|---|
| エディション | Standard Edition (SE) |
| 現在のソースバージョン | `1.0.0-beta.1` |
| 開発段階 | ベータ：機能を凍結し、修正、テスト、ドキュメント、パッケージングのみを行います。 |
| 最新のプレリリース | [v1.0.0-beta.1](https://github.com/akdLang/akdlang/releases/tag/v1.0.0-beta.1) |
| ベータ版の受け入れテスト | テスト用に公開済み。[インストールガイド](docs/ja-JP/install.md)を参照 |
| 対象プラットフォーム | Linux x86-64、Ubuntu 24.04 向けパッケージ |

リリース順序は `1.0.0-alpha.1` → `1.0.0-alpha.2` → `1.0.0-beta.1` → `1.0.0-rc.1` → `1.0.0` のままです。**まだ本番環境での使用には適していません。** [既知の制限事項](docs/ja-JP/limitations.md)を参照してください。

## クイックスタート

公式コマンドは `akdlang` です。既存のビルド統合向けに、コンパイラのバイナリ `akdlangc` も引き続き使用できます。対応するソースファイルは拡張子 `.akdl` のみです。

クリーンな環境では、[インストールガイド](docs/ja-JP/install.md)に従って、テスト済みの Debian パッケージをインストールし、チェックサムを検証してメッセージの言語を選択してください。パッケージは [beta.1 プレリリース](https://github.com/akdLang/akdlang/releases/tag/v1.0.0-beta.1) からダウンロードします。

ソースコードからコンパイラをビルドする場合は、次の手順を実行します（リポジトリへのアクセスが必要です）。

```bash
sudo apt update
sudo apt install git build-essential binutils python3 libgmp-dev
git clone https://github.com/akdLang/akdlang.git
cd akdlang
./build.sh
./akdlang --version
```

`root.akdl` として保存します。

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SQRT(2), 6) \L;
    ret 0;
::EFcc
```

```bash
./akdlang exec root.akdl
./akdlang root.akdl -o root
./root
```

期待される出力：`1.414214`。Debian パッケージによるインストールについては、[インストールガイド](docs/ja-JP/install.md)を参照してください。

## プロジェクトを見てみる

| 分野 | 参照先 |
|---|---|
| 入門 | [はじめの一歩](docs/ja-JP/first-steps.md) · [言語リファレンス](docs/ja-JP/language.md) |
| 標準ライブラリ | [API リファレンス](docs/ja-JP/libraries.md) · [ライブラリの詳細仕様](docs/ja-JP/libraries/README.md) |
| 実践プロジェクト | [サンプル](examples/README.ja-JP.md) · [9 種類の完全なアプリケーション](applications/README.ja-JP.md) |
| 開発ツール | [コマンドライン](docs/ja-JP/cli.md) · [デバッグ](docs/ja-JP/debugging.md) · [診断メッセージ](docs/ja-JP/errors.md) |
| 品質 | [テストガイドと過去のレポート（原文）](QA.md) · [開発への参加（原文）](CONTRIBUTING.md) |
| プロジェクトの内部構成 | [リポジトリの構成と技術記録（原文）](docs/README.md) |

## ライセンス

Copyright 2026 Thiago Alan. [Apache 2.0（LLVM 例外付き）](LICENSE)。コンパイルされたプログラムには、独自のライセンスが適用されるコンポーネントも含まれます。配布する前に [ライセンス情報](docs/ja-JP/licensing.md)を参照してください。
