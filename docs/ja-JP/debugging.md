# デバッグと VS Code 拡張機能

[🇺🇸 English](../en/debugging.md) · [🇧🇷 Português (Brasil)](../pt-BR/debugging.md) · [🇪🇸 Español](../es-ES/debugging.md) · [🇫🇷 Français](../fr-FR/debugging.md) · [🇩🇪 Deutsch](../de-DE/debugging.md) · [🇯🇵 日本語](../ja-JP/debugging.md) · [🇨🇳 简体中文](../zh-CN/debugging.md)

コンパイラに対応する VSIX をインストールしてください。alpha.2 のリリース候補では、[インストールガイド](install.md) に従って Debian パッケージと一緒に入手できます。`extension/empacotar.sh` からビルドすることもできます。

```bash
code --install-extension akdlang-0.9.102.vsix
```

alpha.1 の拡張機能（`0.9.101`）は古いバージョンです。コンパイラのアップグレード後は対応する VSIX を再インストールし、VS Code で **Developer: Reload Window** を実行してください。

拡張機能は `PATH` から互換コンパイラのバイナリ `akdlangc` を検索します。リポジトリのルートでビルドしたばかりのコンパイラを使うには、ワークスペースの `.vscode/settings.json` で `akdlang.compilerPath` を設定します。

```json
{
  "akdlang.compilerPath": "./akdlangc"
}
```

ワークスペースで設定した相対パスから見つからない場合は、ビルドしたコンパイラの絶対パスを指定してください。変更後に VS Code のウィンドウを再読み込みします。カタログが更新されたら拡張機能を再ビルドして再インストールしてください。

## コードの入力中

- 構文の色分け、スニペット、入力補完、各関数のパラメータの表示。
- 入力中のエラーには説明と下線が付きます。よくあるエラーは **Ctrl+.** で修正候補を表示できます。
- 名前にマウスポインターを重ねると詳細が表示されます。**F12** で定義に移動できます。インポートされたファイルの定義も対象です。

## 実行とデバッグ

エディターの右上に **Run File** と **Debug File** があります。デバッグの手順は次のとおりです。

1. 行番号の左をクリックするか **F9** を押してブレークポイントを設定する。
2. **akdLang: Debug File** を選ぶ。プログラムは最初の文で停止する。
3. **F5** で続行、**F10** で 1 行実行、**F11** で関数に入る、**Shift+F11** で関数から出る。
4. ローカル変数は **Variables** に表示される。

`Scn` で入力を読み取るプログラムの場合、実行中にデバッグコンソールで `input 42` と入力するか、**akdLang: Send Input to Scn** を使用します。

## メッセージの言語

ステータスバーの国旗をクリックするか、**akdLang: Select Message Language** を使用します。コマンド名は VS Code 自体の言語設定に従います。

## 制限事項

- Linux x86-64 の信頼済みワークスペースが対象です。
- スタックには現在の関数だけが表示されます。プログラムの停止中に変数を変更することはできません。
- インポートされたファイル内で停止するには、起動構成に `"modules": true` が必要です。これは既定値です。
