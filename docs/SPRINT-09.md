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

## Bibliotecas

As [bibliotecas](bibliotecas/README.md) têm uma página cada, com contrato, limites, exemplo e todas as funções.

A assinatura, a documentação e o editor vêm da mesma tabela, `bibliotecas/libs.def` ou, para as que usam componentes do sistema, `bibliotecas/libs_nativas.def`. `python3 qa/catalogo.py` atualiza `qa/catalog.json` e as páginas a partir dela, e os testes conferem a sincronia.

### Decisões

- **A gramática não mudou.** Os tipos novos são nomes que só existem em um arquivo que importa a biblioteca deles. Um programa antigo com o mesmo nome continua válido.
- **As funções novas da AKFILE não reservam o nome.** Um programa que já tinha uma `Fcc_RENAME` própria, por exemplo, continua usando a dele.
- **Objetos são rastreados pelo coletor existente**, com limite próprio de 256 MiB somados.
- **As marcas de underflow** de AKSOLVER e AKFLUX atravessam as funções novas. Um objeto não guarda marcas, então criar um a partir de um valor com underflow, dentro de um método numérico, é erro.
- **Matrix e Vector continuam com até 8.192 elementos.** É um contrato homologado. Ampliá-lo está no [backlog](backlog-tecnico.md).
- **glibc 2.35** continua suficiente para os programas que usam componentes do sistema. Um teste confere.
