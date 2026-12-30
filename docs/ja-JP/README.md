# akdLang Standard Edition ドキュメント

[🇺🇸 English](../en/README.md) · [🇧🇷 Português (Brasil)](../pt-BR/README.md) · [🇪🇸 Español](../es-ES/README.md) · [🇫🇷 Français](../fr-FR/README.md) · [🇩🇪 Deutsch](../de-DE/README.md) · [🇯🇵 日本語](../ja-JP/README.md) · [🇨🇳 简体中文](../zh-CN/README.md)

英語版は参照用の原本です。この日本語版ではユーザーマニュアルと API 一覧、診断メッセージを提供します。個別のライブラリの詳細仕様や開発記録には、まだポルトガル語の原文があります。翻訳については、技術面および母語話者によるレビューがまだ必要です。

Linux x86-64 向けの **Academic Knowledge Development Language (SE)** です。現在のソースバージョンは `1.0.0-alpha.2` です。機能凍結後のベータテスト中であり、ベータ版パッケージはまだ公開されていません。このリビジョンでは `akdlang` コマンドと拡張子 `.akdl` のソースファイルを使います。ユーザーマニュアルの参照言語は英語です。[技術記録](../README.md) の大半はポルトガル語です。

## プログラミングを始める

[クラスとインスタンスコールバック](objects.md)

- [インストール](install.md)：テスト済みリリース候補パッケージ、ソースからのビルド、クリーンな環境での検証
- [Alpha.2 リリース候補のリリースノート（ポルトガル語）](../RELEASE-1.0.0-alpha.2.md)
- [はじめの一歩](first-steps.md)：最初のプログラム、関数、ベクトルと行列
- [言語リファレンス](language.md)：型、演算子、制御フロー、モジュール、構造体とメモリ
- [サンプル（原文）](../../examples/README.md) と [9 種類のアプリケーション（原文）](../../applications/README.md)

## リファレンスとツール

- [コマンドライン](cli.md)
- [標準ライブラリ API](libraries.md)：31 ライブラリ、700 関数
- [AKMATH：対数（計算例）](akmath-logarithms.md)
- [ドキュメント作成基準（英語）](../DOCUMENTATION-STANDARD.md) と [エコシステムのロードマップ（英語）](../ECOSYSTEM.md)
- [デバッグと VS Code](debugging.md)
- [エラーとメッセージ](errors.md) と [メッセージの言語](languages.md)
- [品質とテスト（原文）](../../QA.md)：[AKQUALY（ポルトガル語）](../libraries/AKQUALY.md) を含みます

## 配布と制限事項

- [既知の制限事項](limitations.md)
- [ライセンス](licensing.md)
- [開発への参加（原文）](../../CONTRIBUTING.md)

このマニュアルのコード例は `qa/test-docs.py` でコンパイル、実行されます。相対リンクと自動生成リファレンスもチェックされます。
