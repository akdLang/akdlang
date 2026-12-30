# Organização do compilador

O ponto de entrada continua em `akdlangc.cpp`. Ele processa a linha de comando,
lê o arquivo principal e escolhe o modo de saída. `pipeline.cpp` coordena as
passagens. O objeto `Compiler` mantém os tokens, os símbolos, o estado da
análise e o emissor durante uma compilação. Os métodos definidos nos arquivos
de implementação usam esse estado compartilhado.

| Diretório | Responsabilidade |
| --- | --- |
| frontend | Tokens, análise léxica, expressões e instruções |
| semantic | Tipos, declarações, assinaturas, metadados e resolução de nomes |
| modules | Importações, visibilidade e registro de bibliotecas |
| backend | Emissão x86-64, armazenamento, conversões, chamadas e arquivo ELF |
| diagnostics | Mensagens localizadas, saída estruturada e depuração |

Nos modos --check-all e --check-editor, uma instrução simples com erro é
desfeita e a análise continua. `Asm::checkpoint` guarda apenas os tamanhos do
emissor e `declared` os nomes das variáveis, sem copiar o programa. Isso exige
que uma instrução simples só acrescente ao emissor, só marque rótulos criados
por ela e só declare variáveis por `declare()`.

A análise e a emissão continuam intercaladas. A ordem de avaliação, o layout
dos tipos, a ABI e a representação em memória permanecem os mesmos.

## Compilação

Execute os comandos na raiz do repositório. `./build.sh` mantém a compilação
conjunta de produção. Os scripts de cobertura e sanitização usam a mesma
lista de implementações incluídas no início de `akdlangc.cpp`.

Para desenvolvimento, `make -f compiler/Makefile -j2` gera
`.build/compiler/akdlangc`. Cada implementação é uma unidade de tradução
separada com AKD_SEPARATE. O Make acompanha os cabeçalhos por arquivos .d.
Alterar uma implementação recompila seu objeto e refaz a ligação. Alterar
compiler.hpp pode recompilar vários objetos. A imagem dos runtimes é incluída
apenas pelo escritor de ELF.

Ao adicionar um arquivo .cpp, inclua-o também na lista de produção. Mantenha
os cabeçalhos necessários em cada implementação. O relatório agregado exige
uma entrada gcov por implementação e soma os contadores de arquivos .cpp e
.hpp do compilador. A chave histórica akdlangc.cpp na comparação da CI
representa o conjunto. arquivos.txt apresenta as métricas de cada módulo.

## Validação de refatorações

Para comparar duas versões construídas com a mesma ferramenta e o mesmo
runtime, execute `python3 qa/compare-compilers.py CAMINHO_BASE CAMINHO_NOVO`.
O teste usa todos os arquivos .akdl em examples e uma entrada inválida. Para
cada arquivo compara código de retorno, stdout, stderr, presença e SHA-256
dos artefatos nos modos padrão, --debug e --check-all. Não executa os binários
gerados. Depois compara os diagnósticos do modo do editor em 3.000 programas
com erros gerados por mutação de examples e tests, com semente fixa. Um terceiro
argumento muda essa quantidade. A suíte de regressão e a campanha de QA verificam a execução.
