# Cobertura da Sprint 10.1

Base: `f226810`. As duas medições usam `medir-cobertura.sh`, na mesma máquina, com os mesmos servidores locais.

**Resultado:** todos os arquivos C têm pelo menos 95% de branches. Todos têm pelo menos 95% de linhas, exceto `runtime_native.c`, com 32 de 34. O compilador tem 100% de linhas, mas fica em 91,35% de branches sem os de exceção, abaixo da meta de 95%.

| Arquivo | Linhas antes | Linhas agora | Branches antes | Branches agora | Sem throw |
|---|---:|---:|---:|---:|---:|
| akdlangc.cpp | 100,00% | 100,00% (1453/1453) | 65,15% | 75,42% (6865/9102) | 87,35% → 91,35% (6002/6570) |
| runtime.c | 98,82% | 99,37% (1264/1272) | 88,92% | 97,06% (2182/2248) | igual ao bruto |
| runtime_native.c | 94,12% | 94,12% (32/34) | 80,00% | 100,00% (20/20) | igual ao bruto |
| char_utf8.h | 100,00% | 100,00% (28/28) | 90,74% | 98,15% (53/54) | igual ao bruto |
| bibliotecas.c | 88,55% | 99,24% (130/131) | 53,85% | 95,38% (124/130) | igual ao bruto |
| nativas.c | 94,44% | 100,00% (18/18) | 100,00% | 100,00% (12/12) | igual ao bruto |
| akastro.c | 100,00% | 100,00% (86/86) | 74,04% | 100,00% (208/208) | igual ao bruto |
| akconvert.c | 100,00% | 100,00% (68/68) | 85,00% | 99,38% (159/160) | igual ao bruto |
| akcrypto.c | 100,00% | 100,00% (109/109) | 74,55% | 100,00% (110/110) | igual ao bruto |
| akcsv.c | 100,00% | 100,00% (128/128) | 83,87% | 98,92% (184/186) | igual ao bruto |
| akdb.c | 97,49% | 99,54% (437/439) | 76,75% | 96,18% (604/628) | igual ao bruto |
| akfft.c | 100,00% | 100,00% (76/76) | 92,50% | 100,00% (80/80) | igual ao bruto |
| akfile.c | 96,00% | 100,00% (75/75) | 69,67% | 97,54% (119/122) | igual ao bruto |
| akformat.c | 100,00% | 100,00% (45/45) | 93,48% | 100,00% (46/46) | igual ao bruto |
| akgeomath.c | 100,00% | 100,00% (163/163) | 79,93% | 100,00% (274/274) | igual ao bruto |
| akjson.c | 100,00% | 100,00% (294/294) | 90,31% | 99,52% (411/413) | igual ao bruto |
| aknet.c | 98,51% | 100,00% (268/268) | 72,09% | 97,55% (318/326) | igual ao bruto |
| akode.c | 98,89% | 100,00% (90/90) | 87,50% | 99,04% (103/104) | igual ao bruto |
| akopt.c | 100,00% | 100,00% (142/142) | 86,84% | 97,32% (218/224) | igual ao bruto |
| akphys.c | 100,00% | 100,00% (73/73) | 71,04% | 100,00% (328/328) | igual ao bruto |
| akpixel.c | 100,00% | 100,00% (107/107) | 86,84% | 99,47% (189/190) | igual ao bruto |
| akpixel-arquivos.c | 100,00% | 100,00% (96/96) | 77,78% | 97,78% (176/180) | igual ao bruto |
| akregex.c | 98,80% | 98,80% (82/83) | 82,86% | 97,14% (68/70) | igual ao bruto |
| aksignal.c | 100,00% | 100,00% (98/98) | 90,51% | 100,00% (158/158) | igual ao bruto |
| akstr.c | 100,00% | 100,00% (178/178) | 83,68% | 99,31% (286/288) | igual ao bruto |
| aksys.c | 100,00% | 100,00% (38/38) | 76,32% | 97,37% (37/38) | igual ao bruto |
| aktime.c | 100,00% | 100,00% (104/104) | 76,19% | 98,94% (187/189) | igual ao bruto |
| akunit.c | 98,21% | 100,00% (56/56) | 89,62% | 97,17% (103/106) | igual ao bruto |

"Sem throw" retira do total só os branches que o gcov marca como exceção. Eles existem apenas em C++. Um arquivo que está nos dois runtimes é contado no runtime estático. A coluna atual sai de `qa/cobertura-arquivos.py`. A base por biblioteca foi medida no início da sprint, antes de qualquer teste novo, com a mesma leitura do gcov.

## Mudanças na forma de medir

- `medir-cobertura.sh` executa também `qa/test-falhas.sh`. São testes a mais. As opções de compilação, os totais e o validador continuam iguais, e nenhum código foi excluído.
- A tabela por arquivo é uma saída nova. Ela não participa da comparação do validador.

## O que não chegou a 95%

### runtime_native.c, linhas

Faltam 2 linhas, e as duas são a chave final de `native_fail` e `ak_native_int`. As funções terminam em `fail`, que encerra o processo, e por isso a chave nunca é alcançada. Todos os branches do arquivo são executados.

### akdlangc.cpp, branches

Restam 568 branches não executados depois de retirar os de exceção. Uma leitura do grafo do gcov separa esse resto em dois grupos. Ela serve só para explicar e não substitui os números da tabela.

| Grupo | Executados | Faltam |
|---|---:|---:|
| Decisões do programa | 5.853 de 6.043 (96,86%) | 190 |
| Limpeza durante uma exceção | 147 de 525 (28,00%) | 378 |

- **Limpeza:** comparações como `is("Int")||is("Str")` criam um texto temporário em cada chamada. O C++ gera o código que os destrói se uma delas lançar exceção. Os textos são curtos e não usam memória dinâmica, e a comparação não lança exceção. Esse código não tem como executar.
- **Decisões:** são conferências internas que só falhariam com defeito no próprio compilador, como rótulo duplicado ou pilha de marcas desbalanceada, a proteção de variáveis estáticas contra outra thread e condições compostas em linhas densas.
- **Exceções (throw):** 862 de 2.530 são executados. O teste recusa a memória em cada ponto de alocação que os programas alcançam. Os demais partem de chamadas que não alocaram memória em nenhum programa do teste.

**Alternativa medida, não aplicada:** receber `string_view` em `is` e `take` elimina os temporários. Numa cópia do projeto, o compilador foi a 95,42% sem throw e 79,22% no bruto, com 100% das linhas e todos os testes aprovados. É uma mudança no produto, e depende de decisão do responsável.

## O que resta nos arquivos C

| Trecho | Por que não executa |
|---|---|
| `return` ou chave depois de `fail` | `fail` encerra o processo |
| Verificação de `long double` não finito em AKSOLVER e AKFLUX | Os operandos são Double, e o resultado cabe em `long double` |
| Limite de metadados do coletor | Exige mais objetos do que a memória endereçável |
| Alinhamento e dimensão de LU | O compilador e o chamador já os garantem |
| Marcas em array de Double, em `bibliotecas.c` | Nenhuma biblioteca recebe esse tipo hoje |
| Limite de passo de 1e30 em AKOPT | São 60 tentativas, e o passo chega no máximo a 2^60 |

Os demais são combinações isoladas em condições compostas.

## AKNET e AKDB

| Componente | Testado de verdade | Simulado | Fora do teste |
|---|---|---|---|
| AKNET, TCP e UDP | Conexão, envio, leitura, prazo e fechamento em 127.0.0.1 | Falhas de `socket`, `poll`, `accept`, `getaddrinfo` e leitura interrompida; endereço IPv6 | Rede externa, perda de pacotes, IPv6 real |
| AKNET, HTTP e HTTPS | Servidores locais da suíte, com certificado de teste | Erros da libcurl, excesso de dados e de redirecionamentos | Sites da internet e proxies |
| AKDB, SQLite | Biblioteca real, com arquivo local | Componente ausente ou incompleto | Disco com defeito |
| AKDB, PostgreSQL, MariaDB e Redis | Servidores locais iniciados pela suíte | Respostas raras de cada cliente: conexão perdida, falta de memória, resultado inesperado | Queda real do servidor no meio do comando, réplicas, outras versões |
| AKDB, MongoDB | Servidor `mongod` 8.0.40 local, com um só membro | Respostas raras da libmongoc | Troca de servidor primário, vários membros |

## Defeitos encontrados

Cada correção está em commit separado, com teste.

| Defeito | Efeito |
|---|---|
| AKOPT, `GRADMIN` e `GRADMINWITH` | Com função descontínua, podiam devolver um ponto pior que o inicial |
| AKNET, limite de leitura | A mensagem dizia 67108864 bytes, e o limite é 16777216 |
| AKDB, `DBERR` | Voltava vazio quando o cliente do banco não descrevia a falha |
| AKDB, 30 opções do PostgreSQL | Escrita uma posição além do vetor, que perdia a primeira opção |
| Compilador, erro léxico | O diagnóstico lia memória já liberada |
| Compilador, falta de memória | Num literal numérico, aparecia como valor fora do intervalo |
| Compilador, `--debug` com disco cheio | Terminava com sucesso e deixava o mapa incompleto |
