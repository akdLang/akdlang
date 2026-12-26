# SE — first language selection

The package question, ASCII banner, description and package-specific title are
English regardless of the host locale. English is the default. The seven
choices keep their own names. Selecting a language affects compiler/runtime
messages, not the host system locale. Historical installer translations are
archived; runtime catalogs remain active.

## Local validation

- Loaded the candidate template into an isolated real debconf database.
- Queried the description, choices and default in en_US, pt_BR, es_ES, fr_FR,
  de_DE, ja_JP and zh_CN UTF-8 locales: 7/7 matched.
- Ran the actual package config script through the debconf readline frontend
  in a Portuguese (Brazil) UTF-8 terminal. English title, ASCII logo, English
  instructions and all seven choices were displayed. Selecting 6 recorded
  `ja-JP 日本語` in the isolated debconf database; script exit 0.
- Shell syntax checks passed.

The Ubuntu package test now installs under pt_BR.UTF-8, requires the English
banner and selector, chooses Japanese, checks the installed setting and checks
Japanese compiler help. The actual Debian package and graphical frontend
are still to be validated in the Ubuntu package workflow; the surrounding
debconf chrome (e.g. Package configuration) remains governed by the host.

## Version and alpha banner

The alpha mark is an ASCII approximation above the version and edition name; no FIGlet
runtime dependency is needed. The package build renders the upstream version
from `versao.h` into the staged template after `dh_installdebconf`. The source
template is not modified.

The render script was verified with the real 1.0.0-alpha.1 and a simulated
1.0.1-beta.2 header, and rejects a missing placeholder. The real staged
debconf selector in pt_BR.UTF-8 displayed the alpha banner and the same
1.0.0-alpha.1 version as the compiler; selecting Japanese persisted in the
isolated database (exit 0). Ubuntu package QA now requires the banner and
version and compares it with the installed compiler.

The command uses the generic placeholder `<your_lang>`, with instructions
to replace it with a language code. The standalone alpha reduces visual clutter.

## Full logo regression gate

The approved ten-line alpha is the installer identity. Do not shorten or
remove it to fit small terminals. On a large graphical terminal (120x40),
the complete logo, version, instructions and all seven languages must fit on
one screen. At 80x24, debconf may display the complete introduction before
the language selection. The test accepts the two-screen flow, but requires
all ten consecutive rows of the logo in one rendered frame before selecting
a language and checking the installed configuration. Readline must also
show all ten rows. The Ubuntu package workflow records both graphical
terminal transcripts as evidence.
