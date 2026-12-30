# Visual Studio Code 向け akdLang

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

`.akdl` ファイルに対応する構文ハイライト、スニペット、コード補完、シグネチャヘルプ、ホバーによるドキュメント表示、定義への移動、クイックフィックス付きライブ診断、およびブレークポイント、ステップ実行、ローカル変数を表示するデバッグ機能を提供します。

コンパイラのリリースに合った VSIX をインストールしてください（alpha.2 では拡張機能 0.9.102 を使用します）。[公式インストールドキュメント](../docs/ja-JP/install.md)を参照してください。

Linux x86-64 上の akdLang コンパイラ `akdlangc` が必要です。`akdlang` パッケージをインストールするか、設定 `akdlang.compilerPath` にそのパスを指定してください。

- **Run File** と **Debug File** はエディタのタイトルバーにあります。
- `Scn` では、実行中に Debug Console へ `input 42` と入力するか、**Send Input to Scn** を使用します。
- **Select Message Language** では 🇺🇸 English · 🇧🇷 Português (Brasil) · 🇪🇸 Español · 🇫🇷 Français · 🇩🇪 Deutsch · 🇯🇵 日本語 · 🇨🇳 简体中文 を選択できます。既定値はコンパイラの言語（`akdlang config get language`）です。コマンド名は VS Code 自体の表示言語に従います。

## 新しいソースファイルを作成

空の `.akdl` ファイルを作成して **Ctrl+Space** を押すと、完全な `main` のひな型または Hello World プログラムを選択できます。あるいは `main` または `hello` と入力し、Enter または Tab でスニペットを確定します。`Int Fcc_M` と入力してもメイン関数のひな型が候補に表示されます。カーソルは編集可能な本体へ移動し、Tab でプレースホルダー間を移動できます。選択しない限り挿入されません。

初期スニペットには `void`、`namespace`、`var`、`readint` もあります。既存の `if`、`for`、`while`、`class`、`ref` スニペットでプログラムの残りを組み立てられます。`Void` は `Int`、`Float`、`Double`、`Str` と同じ型ハイライトの分類を使用し、実際の色は選択されている VS Code テーマによって決まります。

## 診断とクイックフィックス

ステータスバーの言語フラグをクリックするか、**akdLang: Select Message Language** を実行すると、診断、ホバーによるドキュメント表示、修正項目のタイトルの言語を変更できます。**Same as the compiler** を選ぶとコンパイラに保存された言語に従い、VS Code がフォーカスを取り戻した際に拡張機能が更新します。フォールバックは英語です。この設定ではソースコードのキーワードは翻訳されません。

下線が表示された診断で **Ctrl+.** を押し、akdLang のアクションを選択します。例えば、セミコロンの欠落、Psh/Scn 演算子の誤り、ライブラリのインポート漏れを修正できます。コンパイラが引数の有効性を確認した場合は、呼び出しに REF を挿入する提案もできます。AKD302（関数の重複または予約済み関数）では、開始括弧ではなく関数名に下線が表示されます。明示的な名前変更アクションは、その宣言だけをファイルとインポート先のモジュールで未使用の名前に変更します。呼び出し箇所は自分で確認してください。MAIN に似た関数が 2 つ存在して実際のエントリーポイントがない場合、明示的なエントリーポイントのアクションが提示されることがあります。これらの意味解析に基づく修正は自動適用されません。VS Code または Copilot の **Fix** は、akdLang の Quick Fix とは別の機能です。

コンパイラは信頼済みのワークスペースでのみ実行されます。信頼するまで自動選択の言語は英語となり、実行、ビルド、デバッグは拒否されます。

## ライセンス

Copyright 2026 Thiago Alan. Apache License 2.0（LLVM 例外付き）。
