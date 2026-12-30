# Linha de comando

[🇺🇸 English](../en/cli.md) · [🇧🇷 Português (Brasil)](../pt-BR/cli.md) · [🇪🇸 Español](../es-ES/cli.md) · [🇫🇷 Français](../fr-FR/cli.md) · [🇩🇪 Deutsch](../de-DE/cli.md) · [🇯🇵 日本語](../ja-JP/cli.md) · [🇨🇳 简体中文](../zh-CN/cli.md)

Use `akdlang` nas operações comuns; `akdlangc` continua sendo a entrada compatível do compilador. Após a compilação do código-fonte, o repositório local disponibiliza `./akdlang`, e o pacote Debian instala ambos os comandos.

| Comando | O que faz |
|---|---|
| `akdlang prog.akdl -o prog` | Compila e grava o executável `prog` |
| `akdlang prog.akdl` | O mesmo, com o nome do arquivo-fonte |
| `akdlang exec prog.akdl [arguments]` | Compila e executa, sem deixar arquivos |
| `akdlang --check prog.akdl` | Procura o primeiro erro, sem gravar arquivos |
| `akdlang --check-all prog.akdl` | Exibe até 20 erros |
| `akdlang --debug prog.akdl -o prog` | Compila para o depurador do VS Code |
| `akdlang --libs` | Lista as bibliotecas |
| `akdlang --version` | Exibe a edição e a versão |
| `akdlang --help` | Exibe a ajuda |
| `akdlang config set language pt-BR` | Salva o idioma das mensagens |
| `akdlang config get language` | Exibe o idioma em uso |
| `akdlang config reset language` | Retorna ao idioma da instalação |
| `akdlang --lang pt-BR …` | Usa o idioma somente neste comando |

Com o pacote candidato alpha.2 ou após compilar o código-fonte atual, `akdlang --version` informa:

```text
akdLang SE 1.0.0-alpha.2
Standard Edition
Academic Knowledge Development Language
Target: x86_64-linux
```

A versão anterior, alpha.1, exibe `SV` / Standard Version. Em um terminal interativo, o nome e a versão são roxos, e a edição é cinza-claro. A saída redirecionada e `NO_COLOR` permanecem em texto simples.

## Códigos de saída

| Código | Significado |
|---|---|
| 0 | Sucesso |
| 1 | Erro no programa ou em um arquivo |
| 2 | Comando inválido |

Com `exec`, o código de saída é o do seu programa. Se um sinal o encerrou, o código é 128 mais o número do sinal.

## Para ferramentas

Os erros de compilação também são apresentados em uma linha que começa com `AKD_DIAG`, seguida de JSON: `line`, `offset`, `length`, `token` e `message`. Este último contém um texto técnico estável. Nos sete idiomas, `id` é o identificador da mensagem e `text` é a tradução. Os erros em tempo de execução são exibidos como `AKD_RUNTIME file:line: message`.
