# Licenciamento

**Situação:** o responsável escolheu a [Apache 2.0 com a exceção do LLVM](../LICENSE) em 2026-12-24. Ela vale para todo o repositório, inclusive documentação e exemplos. O titular do copyright é Thiago Alan. Este documento não é parecer jurídico.

## O que é distribuído

| Componente | Onde fica | Licença | Obrigação ao distribuir |
|---|---|---|---|
| Compilador, runtime e bibliotecas AK* | `akdlangc` e todo programa compilado | Apache 2.0 com a exceção do LLVM | Texto da licença e avisos de copyright. Nenhuma para as partes dentro de um programa compilado |
| glibc | Dentro do `akdlangc` e dos programas estáticos | LGPL 2.1 ou posterior | Aviso, texto da licença, fonte e meio de religar com outra versão |
| GMP 6.3 | Dentro do runtime, estático e dinâmico | LGPL 3 ou posterior, ou GPL 2 ou posterior | O mesmo |
| libstdc++ e libgcc | Dentro do `akdlangc` e, a libgcc, dos programas | GPL 3 com a exceção de biblioteca de runtime do GCC | Nenhuma sobre o programa resultante |

PCRE2, OpenSSL, libcurl, SQLite, libpq, MariaDB Connector/C, libmongoc, hiredis, libpng e libjpeg-turbo **não são distribuídos**. O programa os carrega do sistema quando usa a biblioteca. A lista, com licenças, está em [Dependências na execução](libraries/README.md#dependências-na-execução).

As ferramentas de build e de teste (GCC, Python, Node.js e servidores de banco) também não são distribuídas.

## Pontos de atenção

1. **Programas dos usuários levam glibc e GMP dentro.** Quem distribuir um programa fechado feito em akdLang precisa cumprir a LGPL, inclusive permitir a religação com outra versão dessas bibliotecas. O [manual](en/licensing.md) avisa.
2. **Os programas também levam o runtime da akdLang.** A exceção dispensa quem distribui o programa de incluir a licença e os avisos da akdLang. O texto é o do LLVM, sem mudanças, com o identificador SPDX `Apache-2.0 WITH LLVM-exception`. O segundo parágrafo dela também permite combinar a akdLang com código GPL 2. A exceção não alcança a glibc nem a GMP.
3. **O pacote beta.1 foi construído no Ubuntu 24.04**, e o campo `Built-Using` identifica as versões exatas de glibc e GMP. Consulte o [guia de fontes e religação](../licenses/GMP-BUILD.txt). Antes da distribuição pública do binário, confira e disponibilize o código-fonte correspondente, os avisos e as licenças exatas. A documentação por si só não comprova o cumprimento dessas condições.

## Opções avaliadas

| Licença | O que permite | Consequência principal |
|---|---|---|
| **Apache 2.0** | Uso livre, inclusive em produto fechado | Inclui concessão de patentes. Não combina com código GPL 2 "somente" |
| **MIT** | O mesmo, com texto mínimo | Sem cláusula de patentes |
| **MPL 2.0** | Uso livre, mas mudanças nos arquivos da akdLang continuam abertas | Um pouco mais de controle para quem distribui |
| **GPL 3 com exceção de runtime** | Compilador e derivados sempre abertos | Exige redigir a exceção. Sem ela, todo programa compilado teria de ser GPL |
| **Proprietária** | Só o que o titular autorizar | Inviabiliza o uso normal do PPA, voltado a software livre |

**Recomendação técnica:** Apache 2.0. Não impõe licença aos programas dos usuários, trata patentes e é compatível com os componentes acima.

## Decisões do responsável

- [x] Licença do código, da documentação e dos exemplos: Apache 2.0 com a exceção do LLVM.
- [x] Titular do copyright: Thiago Alan, 2026.
- [ ] Confirmar se há instituição com direitos ou regras sobre o projeto. Não há registro disso no repositório.
- [x] Programas compilados dispensados do aviso, pela exceção do LLVM.
