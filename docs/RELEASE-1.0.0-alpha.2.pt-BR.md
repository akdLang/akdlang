# akdLang SE 1.0.0-alpha.2 — versão candidata

[🇺🇸 English](RELEASE-1.0.0-alpha.2.md) · [🇧🇷 Português (Brasil)](RELEASE-1.0.0-alpha.2.pt-BR.md) · [🇪🇸 Español](RELEASE-1.0.0-alpha.2.es-ES.md) · [🇫🇷 Français](RELEASE-1.0.0-alpha.2.fr-FR.md) · [🇩🇪 Deutsch](RELEASE-1.0.0-alpha.2.de-DE.md) · [🇯🇵 日本語](RELEASE-1.0.0-alpha.2.ja-JP.md) · [🇨🇳 简体中文](RELEASE-1.0.0-alpha.2.zh-CN.md)

**Estado:** versão preliminar candidata, em testes de aceitação. Última versão publicada: alpha.1.  
**Plataforma-alvo:** Linux x86-64 / Ubuntu 24.04 LTS (amd64).

## Alterações desde alpha.1

- **Standard Edition (SE)** substitui Standard Version (SV); `--version` inclui a plataforma-alvo.
- CLI oficial: `akdlang`; `akdlangc` permanece compatível. Somente arquivos-fonte e módulos `.akdl` são aceitos.
- Múltiplas declarações de variáveis escalares locais com inicializadores opcionais avaliados da esquerda para a direita; consulte [gramática e exemplos (original em português)](DECLARACOES-MULTIPLAS.md).
- AKQUALY: suítes de testes nativas, asserções e relatórios JSON/JUnit.
- A extensão VS Code 0.9.102 reconhece a gramática e o catálogo de bibliotecas atualizados.
- O instalador apresenta a versão SE e a seleção de idioma em inglês, inclusive em um terminal de 80×24.
- Repositório canônico: [akdLang/akdlang](https://github.com/akdLang/akdlang).

## Lista de verificação de aceitação

Execute em uma instalação limpa do Ubuntu 24.04 amd64, com um usuário comum, usando os artefatos da execução de CI bem-sucedida.

| Verificação | Resultado esperado |
|---|---|
| Verificar `SHA256SUMS` | Ambos os artefatos OK |
| Instalar com `apt install ./akdlang_1.0.0-alpha.2_amd64.deb` | Sem erro; seleção de idioma em inglês |
| `akdlang --version` | SE 1.0.0-alpha.2, Target: x86_64-linux |
| `dpkg-query -W akdlang` | 1.0.0~alpha.2 |
| Executar e compilar o hello do [guia de instalação](pt-BR/install.md) | Ambas as execuções imprimem 42 |
| Renomear uma cópia do hello para .akd e tentar executá-la | Código de saída 2, diagnóstico da extensão do arquivo |
| `akdlang config set language pt-BR` | Diagnósticos subsequentes em português |
| `akdlang exec /usr/share/doc/akdlang/examples/libraries/akdb.akdl` | SQLite funciona sem servidor separado |
| Instalar o VSIX correspondente no VS Code | .akdl reconhecida; AKQUALY e múltiplas declarações reconhecidas |
| Remover, reinstalar e purgar | Pacote removido; purge remove a configuração do sistema, preservando configurações e projetos do usuário |

Registre a versão do Ubuntu, a arquitetura, a revisão exata do código-fonte e os resultados da execução. Inclua capturas de tela do instalador e do VS Code e registre a saída dos comandos em caso de falhas.

## Publicação

O responsável aprova a versão somente após a aprovação do Quality Gate do PR e dos testes de aceitação em uma máquina limpa. Compile a partir da revisão final da main e siga o [procedimento de publicação (original em português)](PUBLICACAO.md). Não reutilize os binários da alpha.1 nem altere a identificação de um pacote anterior. Não há declaração de PPA ou versão assinada.
