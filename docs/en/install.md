# Installation

akdLang Standard Edition is a native compiler for Linux x86-64. The Debian package is tested on Ubuntu 24.04 LTS (amd64). You do not need a C/C++ compiler or a development checkout to use the package.

## Choose your version

- **SE 1.0.0-alpha.2 candidate:** use the release-candidate artifact from a successful [GitHub Actions](https://github.com/thiagoalanjs/akdlang/actions) run for the corresponding PR, or build the package from source below. This is a pre-release candidate, not an official published release.
- **Older published version:** [v1.0.0-alpha.1](https://github.com/thiagoalanjs/akdlang/releases/tag/v1.0.0-alpha.1) (SV). Its package and extension have different version numbers. Do not mix the two versions.

The repository is private: you need access to download the files. No PPA has been published.

## Install the alpha.2 candidate

Extract the release-candidate archive, or put the equivalent release assets in one folder:

- `akdlang_1.0.0-alpha.2_amd64.deb`
- `akdlang-0.9.102.vsix` (optional VS Code extension)
- `SHA256SUMS` (checksums for both files)

Keep both files in the folder when checking the manifest. Open a terminal there:

```bash
uname -m
sha256sum -c SHA256SUMS
sudo apt update
sudo apt install ./akdlang_1.0.0-alpha.2_amd64.deb
```

The architecture must be `x86_64` and both checksums must report OK before you install. If you built the package locally, use the filename under `dist/` (with `~alpha.2` instead of `-alpha.2`) and check its generated manifest.

The installer asks for the diagnostic language in English; English is selected by default. An unattended installation also uses English:

```bash
sudo DEBIAN_FRONTEND=noninteractive apt install -y ./akdlang_1.0.0-alpha.2_amd64.deb
```

The seven choices retain their native names. The selected language controls akdLang diagnostics, not the operating system. The surrounding package manager interface follows the system locale.

## Verify the installation

```bash
command -v akdlang
command -v akdlangc
akdlang --version
akdlang config get language
dpkg-query -W akdlang
```

Both commands should resolve to `/usr/bin/`. The alpha.2 version is:

```text
akdLang SE 1.0.0-alpha.2
Standard Edition
Academic Knowledge Development Language
Target: x86_64-linux
```

Save as `hello.akdl`:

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

Both executions should print `42`. Only `.akdl` source files are supported. Test that the legacy extension is refused:

```bash
cp hello.akdl legado.akd
akdlang --lang pt-BR exec legado.akd
echo $?
```

Expected diagnostic: `o arquivo fonte deve usar a extensão .akdl` and exit code `2`. To verify SQLite without running a database server:

```bash
akdlang exec /usr/share/doc/akdlang/examples/bibliotecas/akdb.akdl
```

Expected: two product rows (`café` and `d'água`). To change the messages later:

```bash
akdlang config set language pt-BR
akdlang config get language
```

For VS Code (if installed), use the matching extension:

```bash
code --install-extension akdlang-0.9.102.vsix
```

See [debugging and editor setup](debugging.md).

## Dependencies

SQLite comes with the package. The libraries for HTTP, images, cryptography and regular expressions are recommended packages, which `apt` installs by default. The clients of the other databases are only suggested: install the one that you use. **No database server is installed.**

| Library | Needs |
|---|---|
| AKDB with SQLite | `libsqlite3-0`, always installed |
| AKDB with other databases | `libpq5`, `libmariadb3`, `libmongoc-1.0-0t64` or `libhiredis1.1.0` |
| AKNET, for HTTP | `libcurl4t64` |
| AKREGEX | `libpcre2-8-0` |
| AKCRYPTO | `libssl3t64` |
| AKPIXEL, for PNG and JPEG | `libpng16-16t64`, `libturbojpeg` |

## Build from source

On Ubuntu 24.04, authenticate with GitHub for access to the private repository if necessary.

```bash
sudo apt update
sudo apt install git build-essential binutils python3 libgmp-dev
git clone https://github.com/thiagoalanjs/akdlang.git
cd akdlang
./build.sh
./akdlang --version
```

This writes `akdlangc` in the same folder. **This is a local build, not an installation.** Running `akdlang --version` without `./` may report `command not found` or invoke an older installation from PATH. Run programs with `./akdlang exec program.akdl`. Rebuild after pulling changes; a compiler already present in your PATH or checkout may be older than the source.

To install the compiler system-wide from this checkout, build and install the actual Debian package. `./empacotar.sh` rebuilds the compiler, so a prior `./build.sh` is optional:

```bash
sudo apt install debhelper po-debconf fakeroot
./empacotar.sh
(cd dist && sha256sum -c SHA256SUMS)
sudo apt install ./dist/akdlang_1.0.0~alpha.2_amd64.deb
command -v akdlang
akdlang --version
```

Expected command location: `/usr/bin/akdlang`. Run `akdlang exec program.akdl` from any directory after installation.

For automated clean Ubuntu testing with Docker available, run `sh qa/test-pacote.sh dist/akdlang_1.0.0~alpha.2_amd64.deb`. See the [release procedure](../PUBLICACAO.md).

## Update and removal

Install the newer local package with `sudo apt install ./akdlang_1.0.0-alpha.2_amd64.deb` to upgrade a previous alpha. An update preserves the chosen language.

```bash
sudo apt remove akdlang
```

This removes the compiler and installed package files, but keeps system configuration. To remove system configuration as well:

```bash
sudo apt purge akdlang
```

Purge removes `/etc/akdlang` but leaves projects, compiled programs, the VS Code extension and the user's configuration in `~/.config/akdlang` untouched. For a completely fresh language preference on reinstall, use a fresh user account (or back up the old user configuration separately).
