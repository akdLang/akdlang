# インストール

[🇺🇸 English](../en/install.md) · [🇧🇷 Português (Brasil)](../pt-BR/install.md) · [🇪🇸 Español](../es-ES/install.md) · [🇫🇷 Français](../fr-FR/install.md) · [🇩🇪 Deutsch](../de-DE/install.md) · [🇯🇵 日本語](../ja-JP/install.md) · [🇨🇳 简体中文](../zh-CN/install.md)

akdLang Standard Edition は Linux x86-64 向けのネイティブコンパイラです。Debian パッケージは Ubuntu 24.04 LTS（amd64）でテストされています。このパッケージを使うために、C/C++ コンパイラや開発用ソースのチェックアウトは不要です。

## バージョンを選択する

- **SE 1.0.0-alpha.2 リリース候補：** 対応する PR の成功した [GitHub Actions](https://github.com/akdLang/akdlang/actions) 実行から release-candidate アーティファクトを入手するか、後述の手順に従ってソースからパッケージをビルドしてください。正式に公開されたリリースではなく、プレリリース候補です。
- **以前に公開されたバージョン：** [v1.0.0-alpha.1](https://github.com/akdLang/akdlang/releases/tag/v1.0.0-alpha.1)（SV）。パッケージと拡張機能のバージョンが異なります。2 つのバージョンを混在させないでください。

リポジトリは非公開です。ファイルをダウンロードするにはアクセス権限が必要です。PPA はまだ公開されていません。

## alpha.2 リリース候補をインストールする

release-candidate アーカイブを展開するか、次のリリースファイルを同じフォルダーに置いてください。

- `akdlang_1.0.0-alpha.2_amd64.deb`
- `akdlang-0.9.102.vsix`（任意の VS Code 拡張機能）
- `SHA256SUMS`（両ファイルのチェックサム）

マニフェストを検証する際は両ファイルをフォルダーに置いてください。そのフォルダーでターミナルを開きます。

```bash
uname -m
sha256sum -c SHA256SUMS
sudo apt update
sudo apt install ./akdlang_1.0.0-alpha.2_amd64.deb
```

アーキテクチャーが `x86_64` であり、両方のチェックサムが OK であることを確認してからインストールします。ローカルでパッケージをビルドした場合は `dist/` の下にあるファイル名（`-alpha.2` ではなく `~alpha.2`）を使用し、生成されたマニフェストを検証してください。

インストーラーは英語で診断メッセージの言語を尋ねます。既定では英語が選択されています。無人インストールでも英語が使用されます。

```bash
sudo DEBIAN_FRONTEND=noninteractive apt install -y ./akdlang_1.0.0-alpha.2_amd64.deb
```

7 つの選択肢はそれぞれの言語の名称で表示されます。選択した言語は akdLang の診断メッセージのみを変更し、オペレーティングシステムの言語は変更しません。周囲のパッケージマネージャーのインターフェースはシステムのロケールに従います。

## インストールを検証する

```bash
command -v akdlang
command -v akdlangc
akdlang --version
akdlang config get language
dpkg-query -W akdlang
```

両コマンドとも `/usr/bin/` の中にあるはずです。alpha.2 のバージョン表示は以下のとおりです。

```text
akdLang SE 1.0.0-alpha.2
Standard Edition
Academic Knowledge Development Language
Target: x86_64-linux
```

`hello.akdl` として保存します。

```akdlang
Int Fcc_MAIN() ::
    Int $VR_A = 20, $VR_B = 22, $VR_TOTAL = $VR_A + $VR_B;
    Psh >> $VR_TOTAL \L;
    ret 0;
::EFcc
```
```output
42
```

```bash
akdlang exec hello.akdl
akdlang hello.akdl -o hello
./hello
```

両方の実行結果は `42` になるはずです。拡張子が `.akdl` のソースファイルのみがサポートされています。旧拡張子が拒否されることを確認します。

```bash
cp hello.akdl legado.akd
akdlang --lang pt-BR exec legado.akd
echo $?
```

想定される診断は `o arquivo fonte deve usar a extensão .akdl`、終了コードは `2` です。データベースサーバーを実行せずに SQLite を検証するには、次のコマンドを使用します。

```bash
akdlang exec /usr/share/doc/akdlang/examples/libraries/akdb.akdl
```

想定される結果は 2 行の商品（`café` と `d'água`）です。あとでメッセージの言語を変更するには、次のコマンドを使用します。

```bash
akdlang config set language pt-BR
akdlang config get language
```

VS Code がインストールされている場合は、対応する拡張機能を使用します。

```bash
code --install-extension akdlang-0.9.102.vsix
```

[デバッグとエディターの設定](debugging.md) も参照してください。

## 依存関係

SQLite はパッケージに付属しています。HTTP、画像、暗号、正規表現用のライブラリは推奨パッケージであり、原則として `apt` がインストールします。他のデータベースのクライアントは提案パッケージにすぎないため、利用するものをインストールしてください。**データベースサーバーはインストールされません。**

| ライブラリ | 必要なもの |
|---|---|
| AKDB（SQLite） | `libsqlite3-0`、常にインストールされる |
| AKDB（その他のデータベース） | `libpq5`、`libmariadb3`、`libmongoc-1.0-0t64` または `libhiredis1.1.0` |
| AKNET（HTTP） | `libcurl4t64` |
| AKREGEX | `libpcre2-8-0` |
| AKCRYPTO | `libssl3t64` |
| AKPIXEL（PNG および JPEG） | `libpng16-16t64`、`libturbojpeg` |

## ソースからビルドする

Ubuntu 24.04 で、必要に応じて非公開リポジトリにアクセスできるよう GitHub で認証します。

```bash
sudo apt update
sudo apt install git build-essential binutils python3 libgmp-dev
git clone https://github.com/akdLang/akdlang.git
cd akdlang
./build.sh
./akdlang --version
```

同じフォルダーに `akdlangc` が生成されます。プログラムは `./akdlang exec program.akdl` で実行してください。変更を取得した後は再ビルドしてください。PATH 上または作業ディレクトリに既にあるコンパイラはソースより古い場合があります。

代わりに実際の Debian パッケージをビルドしてインストールするには、次の手順に従います。

```bash
sudo apt install debhelper po-debconf fakeroot
./empacotar.sh
(cd dist && sha256sum -c SHA256SUMS)
sudo apt install ./dist/akdlang_1.0.0~alpha.2_amd64.deb
```

Docker を使用できる環境で Ubuntu のクリーンインストールを自動テストするには、`sh qa/test-pacote.sh dist/akdlang_1.0.0~alpha.2_amd64.deb` を実行します。[リリース手順（ポルトガル語）](../PUBLICACAO.md) を参照してください。

## 更新と削除

以前の alpha 版からアップグレードするには、`sudo apt install ./akdlang_1.0.0-alpha.2_amd64.deb` で新しいローカルパッケージをインストールしてください。更新しても選択済みの言語は保持されます。

```bash
sudo apt remove akdlang
```

これによりコンパイラとインストールされたパッケージファイルが削除されますが、システム設定は残ります。システム設定も削除するには、次のコマンドを実行します。

```bash
sudo apt purge akdlang
```

purge は `/etc/akdlang` を削除しますが、プロジェクト、コンパイル済みプログラム、VS Code 拡張機能、`~/.config/akdlang` のユーザー設定は変更しません。再インストール時に言語の設定を完全に初期状態にするには、新規ユーザーアカウントを使うか、従来のユーザー設定を別途バックアップしてください。
