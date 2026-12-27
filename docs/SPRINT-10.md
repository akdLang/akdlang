# Sprint 10 · Finalização da Alpha

akdLang SV 1.0.0-alpha.1 (denominação histórica da entrega; veja a [mudança para Standard Edition](RENOMEACAO.md#standard-edition)). **O desenvolvimento está concluído**, e a versão está no [GitHub Releases](https://github.com/thiagoalanjs/akade-lang/releases/tag/v1.0.0-alpha.1). O PPA e outros itens ainda dependem das [decisões do responsável](#decisões-do-responsável).

## Entregas

| Item | Situação | Onde |
|---|---|---|
| 10.0 Licença | Apache 2.0 com a exceção do LLVM, escolhida pelo responsável em 2026-12-24 | [LICENCIAMENTO](LICENCIAMENTO.md) |
| 10.0 Política de revisão | Aprovada pelo responsável em 2026-12-24 | [CONTRIBUTING](../CONTRIBUTING.md#como-a-revisão-técnica-acontece) |
| 10.1 Auditoria funcional | Concluída. `Fcc_ROUND` incluída, `Fcc_TRUNC` não | [Auditoria](SPRINT-10-COMPLETUDE.md) |
| 10.9 Idiomas | Concluída. Traduções aceitas pelo responsável para a Alpha, **sem revisão por falantes nativos**, que fica para a Beta | [Guia](en/languages.md) |
| 10.3 Linha de comando | Concluída | [Referência](en/cli.md) |
| 10.6A Pacote Debian | Validado em Ubuntu 24.04 limpo | `empacotar.sh`, `qa/test-pacote.sh` |
| 10.2 Aplicações reais | Nove, em akdLang | [Aplicações](../aplicacoes/README.md) |
| 10.4 VS Code | Testada na interface real, com os ícones oficiais da extensão e dos arquivos | [Extensão](../extensao/README.md) |
| 10.5 Documentação | Em inglês, com exemplos executados | [Manual](en/README.md) |
| 10.7 Identidade | Versão centralizada. **Falta o logotipo oficial** | `versao.h` |
| 10.6B PPA e Releases | GitHub Releases publicado em 2026-12-24. **PPA preparado, não publicado** | [Publicação](PUBLICACAO.md) |
| 10.8 Homologação | Ver os resultados abaixo | [Evidências](testes/sprint-10.md) |

**Escopo dos idiomas:** por decisão do responsável em 2026-12-24, só erros e mensagens são traduzidos. A documentação fica em inglês. A especificação da sprint pedia os manuais nos sete idiomas.

## Homologação dos idiomas

Verificação automática. Não equivale a homologação linguística.

| | en-US | pt-BR | es-ES | fr-FR | de-DE | ja-JP | zh-CN |
|---|---|---|---|---|---|---|---|
| 740 mensagens, com os mesmos parâmetros | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 92 textos do editor e 616 funções | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Erros do compilador e dos programas | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Mesmo executável e mesmos resultados | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Escolha e diagnóstico no VS Code real | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Revisão por falante nativo | — | — | — | — | — | — | — |

## Resultados

| Verificação | Antes | Agora |
|---|---:|---:|
| Verificações obrigatórias | 8.951 | **8.977 aprovadas, nenhuma falha** |
| Repetição com o coletor sob estresse | 8.564 | 8.581 aprovadas |
| Grupos com ASan e UBSan | 111 | 120 aprovados |
| `akdlangc.cpp`: linhas · branches | 100% · 79,22% | 100% · 79,48% |
| `runtime.c`: linhas · branches | 99,37% · 97,06% | 99,38% · 97,09% |
| Idiomas e comando | — | 475 aprovadas |
| Aplicações reais | — | 145 aprovadas |
| Programas e links da documentação | — | 20 aprovados |
| Pacote em Ubuntu 24.04 limpo | — | 38 aprovadas |
| Interface real do VS Code | — | 18 aprovadas |
| AKDB com o MySQL 8.4 da Oracle | — | 18 aprovadas |

O pacote tem 1,5 MB, e o compilador, 5,4 MB. Dois builds do mesmo commit, em pastas diferentes, geraram pacotes idênticos. A cobertura de branches do compilador sem os de exceção é de 96%.

## Defeitos encontrados e corrigidos

- `akdlangc exec` terminava com 127, sem mensagem, quando a pasta temporária não permitia execução.
- Falta de memória em `exec` e em `config` não era tratada.
- O manual da AKSYS dizia o contrário do que `Fcc_ARG(0)` e `Fcc_ARGCOUNT()` fazem.

## Riscos e limitações

- As traduções foram feitas por IA. Um termo pode soar estranho para um nativo.
- Os textos de `ERR` agora mudam com o idioma. Um programa deve testar valores, nunca comparar esses textos.
- A suíte antiga confere o texto técnico com `AKDLANG_LANG=C`. As mensagens traduzidas têm testes próprios.
- O pacote foi testado só no Ubuntu 24.04.
- A interface do VS Code é testada na máquina de desenvolvimento, na versão 1.151.1, e não no CI.
- Consulte as [limitações conhecidas](en/limitations.md) e o [backlog da Beta](backlog-tecnico.md).

## Decisões do responsável

- [x] Licença do projeto: Apache 2.0 com a exceção do LLVM.
- [x] Titular do copyright: Thiago Alan.
- [x] Política de revisão. Vale a partir do PR 69. Os PRs 60 a 68 não tiveram revisão cruzada por IA registrada.
- [x] Ícones oficiais: `akade-alpha.png` para a extensão e `akade-file.png` para os arquivos `.akdl` e `.akd`.
- [ ] Logotipo oficial.
- [ ] Nome e e-mail do mantenedor do pacote, conta no Launchpad e nome do publicador da extensão.
- [x] Traduções aceitas como estão na Alpha. A revisão por falantes nativos fica para a Beta.
- [x] Merge em `develop` e, depois, em `main`.
- [x] Publicação no GitHub Releases.
- [ ] Publicação no PPA.
