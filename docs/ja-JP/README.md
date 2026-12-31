# akdLang Standard Edition ドキュメント

[🇺🇸 English](../en/README.md) · [🇧🇷 Português (Brasil)](../pt-BR/README.md) · [🇪🇸 Español](../es-ES/README.md) · [🇫🇷 Français](../fr-FR/README.md) · [🇩🇪 Deutsch](../de-DE/README.md) · [🇯🇵 日本語](../ja-JP/README.md) · [🇨🇳 简体中文](../zh-CN/README.md)

英語版を正式な参照文書とします。ユーザーマニュアル、API リファレンス、診断メッセージ一覧、各ライブラリの詳細仕様を 7 言語で提供しています。翻訳は AI を用いてレビューしていますが、母語話者による承認は受けていません。すべての関数について個別の計算例や実行例がそろっているわけではありません。開発履歴は別に管理しています。

Linux x86-64 向けの **Academic Knowledge Development Language (SE)** です。現在のソースバージョンは `1.0.0-beta.1` です。ベータ版の受け入れテストに向けて機能を凍結し、修正、テスト、ドキュメント、パッケージングのみを予定しています。このリビジョンでは `akdlang` コマンドと拡張子 `.akdl` のソースファイルを使います。ユーザーマニュアルの参照言語は英語です。[技術記録](../README.md) の大半はポルトガル語です。

## プログラミングを始める

[クラスとインスタンスコールバック](objects.md)

- [インストール](install.md)：テスト済みリリース候補パッケージ、ソースからのビルド、クリーンな環境での検証
- [Beta.1 リリース候補のリリースノート](../RELEASE-1.0.0-beta.1.ja-JP.md)
- [Alpha.2 リリース候補のリリースノート](../RELEASE-1.0.0-alpha.2.ja-JP.md)
- [はじめの一歩](first-steps.md)：最初のプログラム、関数、ベクトルと行列
- [言語リファレンス](language.md)：型、演算子、制御フロー、モジュール、構造体とメモリ
- [サンプル](../../examples/README.ja-JP.md) と [9 種類のアプリケーション](../../applications/README.ja-JP.md)

## リファレンスとツール

- [コマンドライン](cli.md)
- [標準ライブラリ API](libraries.md)：31 ライブラリ、700 関数
- [ライブラリの詳細仕様](libraries/README.md)
- [AKMATH：対数（計算例）](akmath-logarithms.md)
- [ドキュメント作成基準（英語）](../DOCUMENTATION-STANDARD.md) と [エコシステムのロードマップ](../ECOSYSTEM.ja-JP.md)
- [デバッグと VS Code](debugging.md) · [VS Code 拡張機能ガイド](../../extension/README.ja-JP.md)
- [エラーとメッセージ](errors.md) と [メッセージの言語](languages.md)
- [品質とテスト（原文）](../../QA.md)：[AKQUALY](libraries/AKQUALY.md) を含みます

## 配布と制限事項

- [既知の制限事項](limitations.md)
- [ライセンス](licensing.md)
- [開発への参加（原文）](../../CONTRIBUTING.md)

このマニュアルのコード例は `qa/test-docs.py` でコンパイル、実行されます。相対リンクと自動生成リファレンスもチェックされます。
