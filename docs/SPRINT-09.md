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

As [30 bibliotecas](libraries/README.md) têm uma página cada, com contrato, limites, exemplo e todas as funções.

A assinatura, a documentação e o editor vêm da mesma tabela, `libraries/libs.def` ou, para as que usam componentes do sistema, `libraries/libs_nativas.def`. `python3 qa/catalogo.py` atualiza `qa/catalog.json` e as páginas a partir dela, e os testes conferem a sincronia.

### Decisões

- **A gramática não mudou.** Os tipos novos são nomes que só existem em um arquivo que importa a biblioteca deles. Um programa antigo com o mesmo nome continua válido.
- **As funções novas da AKFILE não reservam o nome.** Um programa que já tinha uma `Fcc_RENAME` própria, por exemplo, continua usando a dele.
- **Objetos são rastreados pelo coletor existente**, com limite próprio de 256 MiB somados (4 GiB por padrão desde 2026-12-30).
- **As marcas de underflow** de AKSOLVER e AKFLUX atravessam as funções novas. Um objeto não guarda marcas, então criar um a partir de um valor com underflow, dentro de um método numérico, é erro.
- **Matrix e Vector continuam com até 8.192 elementos.** É um contrato homologado. Ampliá-lo está no [backlog](backlog-tecnico.md).
- **glibc 2.35** continua suficiente para os programas que usam componentes do sistema. Um teste confere.

## Dependências

Regra adotada: um componente só é carregado, com `dlopen`, na primeira função que precisa dele. Nada é copiado para o repositório nem ligado ao programa.

| Critério | Avaliação |
|---|---|
| Licenças | Todas permitem o uso por programas de qualquer licença. O MariaDB Connector/C é LGPL 2.1 e fica em um arquivo separado, que o usuário pode trocar |
| Linux x86-64 | Todos têm pacote oficial no Ubuntu 24.04 |
| Programa compilado | Quem não usa essas bibliotecas continua estático. Quem usa depende da glibc e só do componente que chamar |
| Ausência | O programa informa o arquivo e o pacote. Testado para cada componente |
| ABI | `qa/abi-nativas.c` compara constantes e estruturas com os cabeçalhos oficiais. Execução manual |
| Atualizações de segurança | Vêm do sistema, sem recompilar o programa |

A lista por biblioteca, com pacote e licença, está em [Dependências na execução](libraries/README.md#dependências-na-execução).

| Componente | Versão testada |
|---|---|
| PCRE2 | 10.42 |
| OpenSSL | 3.0.13 |
| libcurl | 8.5.0 |
| SQLite | 3.45.1 |
| libpq e PostgreSQL | 16.16 |
| MariaDB Connector/C e MariaDB | 10.11.14 |
| libmongoc e MongoDB | 1.26.0 e 8.0.40 |
| hiredis e Redis | 1.2.0 e 7.0.15 |
| libpng | 1.6.43 |
| libjpeg-turbo | 2.1.5 |

O MySQL usa o mesmo cliente do MariaDB. **Um servidor MySQL da Oracle não foi testado.**

### Testes de integração

`qa/libraries/servidores.py` inicia servidores reais em portas livres de `127.0.0.1`, com dados temporários e senhas sorteadas a cada execução, e os encerra no fim. Nenhum teste usa serviços públicos, e nenhuma senha vai para as evidências. Um servidor ausente reprova os casos dele, não os ignora.

Para reproduzir no Ubuntu 24.04, instale os pacotes do passo "Preparar dependências" do [workflow](../.github/workflows/qualidade.yml). O `mongod` não está no Ubuntu. Indique o caminho dele em `AKD_MONGOD`.

## `int` do C em IMPORT_LIB

Uma função de `.so` pode ser declarada com o protótipo C. Assim, `int` tem 32 bits e o retorno negativo chega certo. [Contrato](SPRINT-08.md#bibliotecas-compiladas).

```akdl
LIB CONTAS ::
    Int Fcc_SOMA(Int $VR_A, Int $VR_B) = "int soma(int a, int b)";
::ELIB
```

O TECH-007 foi avaliado item a item. As bibliotecas da Sprint são escritas em C dentro do runtime e não dependem dos demais, que ficam no [backlog](backlog-tecnico.md#tech-007--extensões-de-import_lib-para-bibliotecas-compiladas).

## Limitações conhecidas

- Sinais até 8.192 amostras e espectros até 4.096, por causa do limite de Matrix e Vector.
- AKASTRO só atende órbitas elípticas e não aplica precessão.
- AKNET atende uma conexão por vez. O Redis é acessado sem TLS.
- O resultado de uma consulta fica inteiro na memória.
- IPv6 foi implementado, mas o ambiente de teste não tem IPv6. Só o diagnóstico foi conferido.
- Os sanitizers cobrem o runtime em C, não o código emitido pelo compilador nem os componentes do sistema.
