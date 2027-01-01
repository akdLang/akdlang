# akdLang SE 1.0.0-beta.1 — ベータ版受け入れテスト用リリース

[🇺🇸 English](RELEASE-1.0.0-beta.1.md) · [🇧🇷 Português (Brasil)](RELEASE-1.0.0-beta.1.pt-BR.md) · [🇪🇸 Español](RELEASE-1.0.0-beta.1.es-ES.md) · [🇫🇷 Français](RELEASE-1.0.0-beta.1.fr-FR.md) · [🇩🇪 Deutsch](RELEASE-1.0.0-beta.1.de-DE.md) · [🇯🇵 日本語](RELEASE-1.0.0-beta.1.ja-JP.md) · [🇨🇳 简体中文](RELEASE-1.0.0-beta.1.zh-CN.md)

**状態：** 2026 年 12 月 31 日に、ベータ版受け入れテスト用の [プレリリース](https://github.com/akdLang/akdlang/releases/tag/v1.0.0-beta.1) として公開されました。サポート対象は Linux x86-64 の Ubuntu 24.04 LTS のままです。他のディストリビューションは引き続き実験的な対象です。

## 機能の凍結

言語の機能は既存の開発ベースに固定します。クラスとインターフェース、名前空間、例外、List と Map、および31の標準ライブラリが対象です。安定版まではバグ修正、セキュリティ修正、ドキュメント、テスト、配布作業のみを行います。新しい言語機能やライブラリAPIの追加は予定していません。

## 受け入れ基準

メモリとGCのストレステスト、Sanitizer、エディター、ドキュメント、アプリケーション、クリーン環境でのパッケージインストールを含むQuality Gate全体を、回帰なしで通過する必要があります。パッケージとエディター拡張機能は、テストしたものと同一のソースリビジョンから生成します。インストール、更新、削除、言語選択、および代表的な実用アプリケーションを独立に検証します。未対応のディストリビューションと既知の制限を記録します。ベータ版は本番環境向けではありません。

## 成果物と公開

リリースには `akdlang_1.0.0-beta.1_amd64.deb`、`akdlang-0.9.201.vsix`、`SHA256SUMS`、`SOURCE_COMMIT`、`RELEASE_PROVENANCE.md` が含まれています。マニフェスト、バージョン、ソースリビジョンを確認してください。安定版ではなく、PPA やデジタル署名の存在を示すものではありません。

[インストールガイド](ja-JP/install.md) · [既知の制限事項](ja-JP/limitations.md)
