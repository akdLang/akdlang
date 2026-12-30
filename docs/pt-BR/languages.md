# Idiomas das mensagens

[🇺🇸 English](../en/languages.md) · [🇧🇷 Português (Brasil)](../pt-BR/languages.md) · [🇪🇸 Español](../es-ES/languages.md) · [🇫🇷 Français](../fr-FR/languages.md) · [🇩🇪 Deutsch](../de-DE/languages.md) · [🇯🇵 日本語](../ja-JP/languages.md) · [🇨🇳 简体中文](../zh-CN/languages.md)

Os diagnósticos e as mensagens do compilador, dos programas compilados e da extensão estão disponíveis em sete idiomas: `en-US`, `pt-BR`, `es-ES`, `fr-FR`, `de-DE`, `ja-JP` e `zh-CN`.

**O idioma em que você programa não muda.** Palavras-chave, tipos, funções, bibliotecas e textos do seu próprio código permanecem os mesmos. O mesmo código-fonte gera o mesmo executável e os mesmos resultados em todos os idiomas.

## Qual idioma é usado

É usada a primeira configuração disponível, nesta ordem:

1. `--lang`, para um único comando. A extensão também utiliza este nível.
2. A escolha do usuário: `akdlang config set language de-DE`.
3. A escolha feita na instalação.
4. Inglês.

O idioma do sistema nunca é usado. `pt_BR` é aceito como `pt-BR`.

Um programa compilado incorpora os sete idiomas e segue a mesma ordem na máquina em que é executado, de modo que possa responder no idioma de quem o executa.

## Em seus programas

Funções como `Fcc_DBERR()` retornam um texto no idioma escolhido. Exiba esse texto para as pessoas, mas não o compare no código: teste o valor retornado pela função, como `NULL`, `-1` ou `FALSE`.

Textos do sistema operacional, de bancos de dados e de outras bibliotecas são exibidos como chegam, sem tradução.

## Estado das traduções

As traduções foram escritas com auxílio de inteligência artificial e verificadas automaticamente: todas as mensagens existem nos sete idiomas, com os mesmos parâmetros. **Ainda não foram revisadas por falantes nativos**; essa revisão está planejada para a beta. Correções são bem-vindas em `locales/`: cada idioma tem um arquivo, e `python3 locales/gerar.py --check` faz sua verificação.
