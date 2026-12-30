# akdLang SE 1.0.0-alpha.2 — リリース候補

[🇺🇸 English](RELEASE-1.0.0-alpha.2.md) · [🇧🇷 Português (Brasil)](RELEASE-1.0.0-alpha.2.pt-BR.md) · [🇪🇸 Español](RELEASE-1.0.0-alpha.2.es-ES.md) · [🇫🇷 Français](RELEASE-1.0.0-alpha.2.fr-FR.md) · [🇩🇪 Deutsch](RELEASE-1.0.0-alpha.2.de-DE.md) · [🇯🇵 日本語](RELEASE-1.0.0-alpha.2.ja-JP.md) · [🇨🇳 简体中文](RELEASE-1.0.0-alpha.2.zh-CN.md)

**状態:** プレリリースの候補版で、受け入れテスト中。直近の公開版は alpha.1。  
**対象環境:** Linux x86-64 / Ubuntu 24.04 LTS (amd64).

## alpha.1 からの変更点

- **Standard Edition (SE)** が Standard Version (SV) に代わり、`--version` に対象環境が含まれます。
- 正式な CLI は `akdlang` です。`akdlangc` との互換性は維持されます。ソースファイルとモジュールは `.akdl` のみ受け付けます。
- 複数のローカルスカラー変数を宣言でき、任意の初期化式は左から右へ評価されます。[文法と例（ポルトガル語の原文）](DECLARACOES-MULTIPLAS.md) を参照してください。
- AKQUALY：ネイティブのテストスイート、アサーション、JSON/JUnit レポート。
- VS Code 拡張機能 0.9.102 は、更新された文法とライブラリカタログを認識します。
- インストーラーは、80×24 の端末でも SE のバージョンと英語の言語選択プロンプトを表示します。
- 正式なリポジトリ： [akdLang/akdlang](https://github.com/akdLang/akdlang).

## 受け入れチェックリスト

CI の成功した実行で生成された成果物を使用し、Ubuntu 24.04 amd64 のクリーンインストール環境で一般ユーザーとして確認してください。

| 確認項目 | 期待結果 |
|---|---|
| `SHA256SUMS` を検証 | 2 つの成果物とも正常 |
| `apt install ./akdlang_1.0.0-alpha.2_amd64.deb` でインストール | エラーなし。言語選択プロンプトは英語 |
| `akdlang --version` | SE 1.0.0-alpha.2, Target: x86_64-linux |
| `dpkg-query -W akdlang` | 1.0.0~alpha.2 |
| [インストールガイド](ja-JP/install.md) の hello を実行およびコンパイル | どちらの実行も 42 を出力 |
| hello のコピーの拡張子を .akd に変更して実行を試みる | 終了コード 2、ソースファイル拡張子に関する診断 |
| `akdlang config set language pt-BR` | 以降の診断はポルトガル語 |
| `akdlang exec /usr/share/doc/akdlang/examples/libraries/akdb.akdl` | SQLite が別個のサーバーなしで動作 |
| 対応する VSIX を VS Code にインストール | .akdl、AKQUALY、複数宣言が認識される |
| 削除、再インストール、完全削除（purge） | パッケージが削除される。purge はシステム設定を削除するが、ユーザー設定とプロジェクトは保持される |

Ubuntu のバージョン、アーキテクチャ、正確なソースリビジョン、実行結果を記録してください。インストーラーと VS Code のスクリーンショットを添付し、失敗時はコマンドの出力を記録してください。

## 公開

PR の Quality Gate とクリーン環境での受け入れテストに合格した後にのみ、管理者がリリースを承認します。main の最終リビジョンからビルドし、[公開手順（ポルトガル語の原文）](PUBLICACAO.md) に従ってください。alpha.1 のバイナリを再利用したり、以前のパッケージのバージョン表記を変更したりしないでください。PPA や署名済みリリースがあるとはしていません。
