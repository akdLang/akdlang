# akdLang para Visual Studio Code

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

Realce de sintaxe, snippets, sugestões de código, ajuda de assinatura, documentação ao passar o cursor, navegação para definições, diagnósticos em tempo real com correções rápidas e depuração com pontos de interrupção, execução passo a passo e variáveis locais para arquivos `.akdl`.

Instale o VSIX correspondente à versão do compilador (a alpha.2 usa a extensão 0.9.102). Consulte a [documentação oficial de instalação](../docs/pt-BR/install.md).

A extensão precisa do compilador akdLang, `akdlangc`, no Linux x86-64. Instale o pacote `akdlang` ou informe o caminho na configuração `akdlang.compilerPath`.

- **Run File** e **Debug File** ficam na barra de título do editor.
- Para `Scn`, digite `input 42` no Debug Console durante a execução ou use **Send Input to Scn**.
- **Select Message Language** oferece 🇺🇸 English · 🇧🇷 Português (Brasil) · 🇪🇸 Español · 🇫🇷 Français · 🇩🇪 Deutsch · 🇯🇵 日本語 · 🇨🇳 简体中文. O padrão é o idioma do compilador (`akdlang config get language`). Os nomes dos comandos seguem o idioma do próprio VS Code.

## Iniciar um novo arquivo-fonte

Crie um arquivo `.akdl` vazio e pressione **Ctrl+Space** para escolher uma estrutura completa de `main` ou um programa Hello World. Como alternativa, digite `main` ou `hello` e aceite o snippet com Enter ou Tab. Digitar `Int Fcc_M` também oferece a estrutura da função principal. O cursor vai para o corpo editável; Tab percorre os campos do snippet. Nada é inserido sem sua seleção.

Os snippets iniciais também incluem `void`, `namespace`, `var` e `readint`. Use os snippets existentes `if`, `for`, `while`, `class` e `ref` para construir o restante do programa. `Void` usa a mesma categoria de realce de tipos que `Int`, `Float`, `Double` e `Str`; o tema do VS Code selecionado define a cor efetiva.

## Diagnósticos e correções rápidas

Clique na bandeira na barra de status (ou execute **akdLang: Select Message Language**) para alterar o idioma dos diagnósticos, da documentação ao passar o cursor e dos títulos das correções. Escolha **Same as the compiler** para acompanhar o idioma armazenado no compilador; a extensão atualiza essa informação quando o VS Code recupera o foco. O idioma de fallback é o inglês. Essa configuração não traduz as palavras-chave do código-fonte.

Em um diagnóstico sublinhado, pressione **Ctrl+.** e selecione uma ação da akdLang. Por exemplo, a extensão pode corrigir um ponto e vírgula ausente, um operador Psh/Scn incorreto ou uma importação de biblioteca ausente. Também pode sugerir a inserção de REF em uma chamada quando o compilador confirmar que o argumento se torna válido. Para AKD302 (função duplicada ou reservada), o sublinhado cobre o nome da função, não o parêntese de abertura. A ação explícita de renomear altera apenas essa declaração para um nome livre no arquivo e nos módulos importados; revise os locais de chamada. Se houver duas funções semelhantes a MAIN, mas nenhum ponto de entrada real, pode ser oferecida uma ação explícita para criá-lo. Essas ações semânticas não são aplicadas automaticamente. A ação **Fix** do VS Code ou do Copilot é separada da Quick Fix da akdLang.

O compilador só é executado em um workspace confiável. Até que você confie nele, o idioma automático será o inglês, e os comandos de execução, compilação e depuração serão recusados.

## Licença

Copyright 2026 Thiago Alan. Licença Apache 2.0 com a exceção LLVM.
