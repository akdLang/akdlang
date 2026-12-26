# Installation

You need Linux on x86-64. The package is tested on Ubuntu 24.04.

Download the three files of the [release v1.0.0-alpha.1](https://github.com/thiagoalanjs/akade-lang/releases/tag/v1.0.0-alpha.1) to the same folder. The repository is private for now, so you need access to it. There is no PPA yet.

## From the package

Check the files, then install:

```bash
sha256sum -c SHA256SUMS
```

```bash
sudo apt install ./akdlang_1.0.0-alpha.1_amd64.deb
```

The installer asks for the language of the messages. English is already selected. An installation without questions also uses English:

```bash
sudo DEBIAN_FRONTEND=noninteractive apt install -y ./akdlang_1.0.0-alpha.1_amd64.deb
```

SQLite comes with the package. The libraries for HTTP, images, cryptography and regular expressions are recommended packages, which `apt` installs by default. The clients of the other databases are only suggested: install the one that you use. **No database server is installed.**

| Library | Needs |
|---|---|
| AKDB with SQLite | `libsqlite3-0`, always installed |
| AKDB with other databases | `libpq5`, `libmariadb3`, `libmongoc-1.0-0t64` or `libhiredis1.1.0` |
| AKNET, for HTTP | `libcurl4t64` |
| AKREGEX | `libpcre2-8-0` |
| AKCRYPTO | `libssl3t64` |
| AKPIXEL, for PNG and JPEG | `libpng16-16t64`, `libturbojpeg` |

Check the installation:

```bash
akdlang --version
```

## From the source

On Ubuntu 24.04, open a terminal in your repository checkout and install the build dependencies. Rebuild after pulling changes; a compiler already present in your PATH or checkout may be older than the source.

```bash
sudo apt install build-essential python3 libgmp-dev
./build.sh
./akdlang --version
```

The source compiler identifies itself as `akdLang SE` (Standard Edition). The previously published alpha package may still report `akdLang SV` (Standard Version). The source candidate is `1.0.0-alpha.2`; the published package remains `1.0.0-alpha.1` until a new release is approved.

The package language selector always presents its akdLang question and banner in English; the seven choices retain their native names. The selected language controls akdLang diagnostics, not the operating system. The surrounding package manager interface follows the operating system locale.

This writes `akdlangc` in the same folder. Run programs with `./akdlang exec program.akdl`; the installed package exposes `akdlang` on PATH. The `akdlangc` binary itself needs no wrapper to run. The official `akdlang` launcher invokes that binary. To build the package itself, install `debhelper` and `po-debconf` and run `./empacotar.sh`.

## Update and removal

An update keeps the language that you chose.

```bash
sudo apt remove akdlang
```

`apt purge akdlang` also removes `/etc/akdlang`. Your own choice, in `~/.config/akdlang`, is never touched by the package.
