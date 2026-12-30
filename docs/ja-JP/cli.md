# コマンドライン

[🇺🇸 English](../en/cli.md) · [🇧🇷 Português (Brasil)](../pt-BR/cli.md) · [🇪🇸 Español](../es-ES/cli.md) · [🇫🇷 Français](../fr-FR/cli.md) · [🇩🇪 Deutsch](../de-DE/cli.md) · [🇯🇵 日本語](../ja-JP/cli.md) · [🇨🇳 简体中文](../zh-CN/cli.md)

通常は `akdlang` を使います。`akdlangc` は互換性を保つためのコンパイラのエントリーポイントとして残っています。ソースをビルドすると `./akdlang` が用意され、Debian パッケージでは両方のコマンドがインストールされます。

| コマンド | 説明 |
|---|---|
| `akdlang prog.akdl -o prog` | コンパイルして実行ファイル `prog` を生成する |
| `akdlang prog.akdl` | 同様にコンパイルし、ソースと同じ基底名の実行ファイルを生成する |
| `akdlang exec prog.akdl [arguments]` | コンパイルして実行する。ファイルは残さない |
| `akdlang --check prog.akdl` | 最初のエラーを調べる。出力ファイルは生成しない |
| `akdlang --check-all prog.akdl` | 最大 20 件のエラーを表示する |
| `akdlang --debug prog.akdl -o prog` | VS Code のデバッガー用にコンパイルする |
| `akdlang --libs` | ライブラリを一覧表示する |
| `akdlang --version` | エディションとバージョンを表示する |
| `akdlang --help` | ヘルプを表示する |
| `akdlang config set language pt-BR` | メッセージの言語を保存する |
| `akdlang config get language` | 使用中の言語を表示する |
| `akdlang config reset language` | インストール時の言語に戻す |
| `akdlang --lang pt-BR …` | このコマンドの実行時だけ指定言語を使用する |

alpha.2 のリリース候補パッケージ、または現在のソースを新たにビルドした場合、`akdlang --version` は次のように表示します。

```text
akdLang SE 1.0.0-alpha.2
Standard Edition
Academic Knowledge Development Language
Target: x86_64-linux
```

以前の alpha.1 リリースでは `SV` / Standard Version と表示されます。対話型ターミナルでは名称とバージョンが紫色、エディションが明るい灰色で表示されます。リダイレクトした出力と `NO_COLOR` 指定時の出力は装飾されないテキストのままです。

## 終了コード

| コード | 意味 |
|---|---|
| 0 | 正常終了 |
| 1 | プログラムまたはファイルのエラー |
| 2 | 不正なコマンド |

`exec` の終了コードはプログラム自体のものです。シグナルで終了した場合は、128 にシグナル番号を加えた値です。

## ツール向け

コンパイルエラーは `AKD_DIAG` で始まる行としても出力され、その後に JSON 形式の `line`、`offset`、`length`、`token`、`message`（変更されない技術的なテキスト）が続きます。7 言語では `id` がメッセージの識別子、`text` が翻訳です。実行時のエラーは `AKD_RUNTIME file:line: message` という形式で出力されます。
