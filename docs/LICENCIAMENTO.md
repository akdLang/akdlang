# Licenciamento

**Situação:** a akdLang não tem licença própria. Sem ela, ninguém além do titular pode copiar, modificar ou distribuir o código. **A publicação pública (PPA e GitHub Releases) está bloqueada até o responsável escolher.** Este documento ajuda na escolha e não é parecer jurídico.

## O que é distribuído

| Componente | Onde fica | Licença | Obrigação ao distribuir |
|---|---|---|---|
| Compilador, runtime e bibliotecas AK* | `akdlangc` e todo programa compilado | **Não definida** | Depende da escolha |
| glibc | Dentro do `akdlangc` e dos programas estáticos | LGPL 2.1 ou posterior | Aviso, texto da licença, fonte e meio de religar com outra versão |
| GMP 6.3 | Dentro do runtime, estático e dinâmico | LGPL 3 ou posterior, ou GPL 2 ou posterior | O mesmo |
| libstdc++ e libgcc | Dentro do `akdlangc` e, a libgcc, dos programas | GPL 3 com a exceção de biblioteca de runtime do GCC | Nenhuma sobre o programa resultante |

PCRE2, OpenSSL, libcurl, SQLite, libpq, MariaDB Connector/C, libmongoc, hiredis, libpng e libjpeg-turbo **não são distribuídos**. O programa os carrega do sistema quando usa a biblioteca. A lista, com licenças, está em [Dependências na execução](bibliotecas/README.md#dependências-na-execução).

As ferramentas de build e de teste (GCC, Python, Node.js e servidores de banco) também não são distribuídas.

## Dois pontos que valem para qualquer escolha

1. **Programas dos usuários levam glibc e GMP dentro.** Quem distribuir um programa fechado feito em akdLang precisa cumprir a LGPL, inclusive permitir a religação com outra versão dessas bibliotecas. O manual deve avisar.
2. **`licenses/` descreve pacotes do Debian**, mas o binário atual é construído no Ubuntu 24.04. O pacote `.deb` precisa citar as versões realmente usadas no build.

## Opções

| Licença | O que permite | Consequência principal |
|---|---|---|
| **Apache 2.0** | Uso livre, inclusive em produto fechado | Inclui concessão de patentes. Não combina com código GPL 2 "somente" |
| **MIT** | O mesmo, com texto mínimo | Sem cláusula de patentes |
| **MPL 2.0** | Uso livre, mas mudanças nos arquivos da akdLang continuam abertas | Um pouco mais de controle para quem distribui |
| **GPL 3 com exceção de runtime** | Compilador e derivados sempre abertos | Exige redigir a exceção. Sem ela, todo programa compilado teria de ser GPL |
| **Proprietária** | Só o que o titular autorizar | Inviabiliza o uso normal do PPA, voltado a software livre |

**Recomendação técnica:** Apache 2.0. Não impõe licença aos programas dos usuários, trata patentes e é compatível com os componentes acima.

## Decisões do responsável

- [ ] Escolher a licença do código.
- [ ] Confirmar o titular do copyright (nome e ano).
- [ ] Confirmar se há instituição com direitos ou regras sobre o projeto. Não há registro disso no repositório.
- [ ] Definir se documentação e exemplos seguem a mesma licença.

Depois da decisão, o trabalho é pequeno: criar `LICENSE`, preencher `debian/copyright` e indicar a licença na extensão.
