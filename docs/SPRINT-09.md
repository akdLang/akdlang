# akdLang · Sprint 09 · Expansão do ecossistema

## IMPORT no editor

O TECH-006 está resolvido. O editor e o depurador trabalham com programas de vários arquivos.

- A validação ao vivo resolve `IMPORT` e `IMPORT_LIB` a partir da pasta do arquivo, usando o texto da tela, mesmo antes de salvar.
- Um arquivo sem `Fcc_MAIN` aberto no editor não é mais um erro. Um arquivo de `LIB` também é aceito.
- Um erro dentro de um arquivo importado aparece na linha do `IMPORT` que leva a ele, com o arquivo e a linha de origem.
- `IMPORT` e `IMPORT_LIB` completam nomes de arquivos. As funções e os tipos importados aparecem nas sugestões.
- O depurador para em arquivos importados e mostra o arquivo certo.

O comando `akdlangc --check-editor arquivo.akdl` lê o texto da entrada padrão e atende o editor.

**Limitação.** A interface real do VS Code não foi testada. Os testes usam os módulos da extensão em uma simulação, como nas sprints anteriores.
