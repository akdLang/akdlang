# Depuração e extensão do VS Code

[🇺🇸 English](../en/debugging.md) · [🇧🇷 Português (Brasil)](../pt-BR/debugging.md) · [🇪🇸 Español](../es-ES/debugging.md) · [🇫🇷 Français](../fr-FR/debugging.md) · [🇩🇪 Deutsch](../de-DE/debugging.md) · [🇯🇵 日本語](../ja-JP/debugging.md) · [🇨🇳 简体中文](../zh-CN/debugging.md)

Instale o VSIX correspondente ao seu compilador; para a versão candidata alpha.2, obtenha-o junto ao pacote Debian conforme o [guia de instalação](install.md). Também é possível compilá-lo com `extension/empacotar.sh`:

```bash
code --install-extension akdlang-0.9.102.vsix
```

A extensão alpha.1 (`0.9.101`) é mais antiga. Reinstale o VSIX correspondente após atualizar o compilador e execute **Developer: Reload Window** no VS Code.

A extensão procura o executável compatível do compilador `akdlangc` no `PATH`. Para usar o compilador recém-gerado na raiz do repositório, defina `akdlang.compilerPath` no arquivo `.vscode/settings.json` da área de trabalho:

```json
{
  "akdlang.compilerPath": "./akdlangc"
}
```

Se o VS Code não localizar o arquivo pelo caminho configurado na área de trabalho, use o caminho absoluto do compilador recém-compilado. Recarregue a janela do VS Code após alterá-lo. Recompile e reinstale a extensão quando o catálogo mudar.

## Enquanto você escreve

- Realce de sintaxe, trechos de código, preenchimento automático e parâmetros de cada função.
- Erros são sublinhados enquanto você digita, com uma explicação. **Ctrl+.** oferece uma correção para os casos comuns.
- Passe o mouse sobre um nome para ver sua descrição. **F12** leva à sua definição, inclusive em arquivos importados.

## Executar e depurar

**Run File** e **Debug File** ficam no canto superior direito do editor. Para depurar:

1. Clique à esquerda de um número de linha ou pressione **F9**, para definir um breakpoint.
2. Escolha **akdLang: Debug File**. O programa para na primeira instrução.
3. **F5** continua, **F10** executa uma linha, **F11** entra em uma função e **Shift+F11** sai dela.
4. As variáveis locais aparecem em **Variables**.

Se o programa lê com `Scn`, digite `input 42` no Debug Console durante a execução, ou use **akdLang: Send Input to Scn**.

## Idioma das mensagens

Clique na bandeira na barra de status ou use **akdLang: Select Message Language**. Os nomes dos comandos seguem o idioma do próprio VS Code.

## Limites

- Linux x86-64, em uma área de trabalho confiável.
- A pilha mostra apenas a função atual, e não é possível alterar variáveis enquanto o programa está pausado.
- Para parar dentro de um arquivo importado, a configuração de execução precisa de `"modules": true`, que é o padrão.
