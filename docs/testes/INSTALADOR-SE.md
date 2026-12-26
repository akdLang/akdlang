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
