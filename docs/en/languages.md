# Message languages

[🇺🇸 English](../en/languages.md) · [🇧🇷 Português (Brasil)](../pt-BR/languages.md) · [🇪🇸 Español](../es-ES/languages.md) · [🇫🇷 Français](../fr-FR/languages.md) · [🇩🇪 Deutsch](../de-DE/languages.md) · [🇯🇵 日本語](../ja-JP/languages.md) · [🇨🇳 简体中文](../zh-CN/languages.md)

The errors and messages of the compiler, of the compiled programs and of the extension exist in seven languages: `en-US`, `pt-BR`, `es-ES`, `fr-FR`, `de-DE`, `ja-JP` and `zh-CN`.

**The language you program in does not change.** Keywords, types, functions, libraries and the texts in your own code are the same everywhere. The same source generates the same executable and the same results in every language.

## Which language is used

The first one that exists:

1. `--lang`, for one command. The extension also uses this level.
2. The choice of the user: `akdlang config set language de-DE`.
3. The choice made at the installation.
4. English.

The language of the system is never used. `pt_BR` is accepted as `pt-BR`.

A compiled program carries all seven languages and follows the same order on the machine where it runs, so it can answer in the language of whoever runs it.

## In your programs

Functions such as `Fcc_DBERR()` return a text in the chosen language. Show that text to people, but do not compare it in the code: test the value returned by the function, such as `NULL`, `-1` or `FALSE`.

Texts from the operating system, databases and other libraries are shown as they arrive, without translation.

## State of the translations

They were written with the help of artificial intelligence and checked automatically: all the messages exist in the seven languages, with the same parameters. **They have not been reviewed by native speakers yet**; this review is planned for the beta. Corrections are welcome in `locales/`: each language has one file, and `python3 locales/gerar.py --check` checks it.
