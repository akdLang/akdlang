# Política de contribuição e garantia de qualidade da akdLang

A estabilidade, a precisão matemática e a integridade da akdLang são requisitos de aceite durante todo o desenvolvimento. **Todo PR para `develop` ou `main` deve cumprir esta política antes do merge**, inclusive quando a alteração for apenas documental.


## Estratégia Alpha/Beta — decisão do responsável (2026-12-23)

Durante a Alpha, priorizar a conclusão do escopo funcional. Novos testes devem cobrir o contrato essencial, casos negativos e fronteiras relevantes; não exigir campanhas combinatórias adicionais por funcionalidade. Preservar a regressão existente e executar o workflow obrigatório. Falhas críticas ou altas bloqueiam a integração; demais lacunas não bloqueantes devem ser registradas. Na Beta, congelar o escopo e executar uma entrega dedicada de testes extensivos: tipos, fronteiras, memória, GC, sanitizers, fuzzing, segurança, desempenho, precisão, aplicações reais e documentação. Esta decisão reduz a expansão de testes novos durante a Alpha, sem desativar verificações existentes nem dispensar os requisitos de integração e revisão abaixo.

## Requisitos de aprovação

- Execute a suíte obrigatória completa na revisão de integração atual. Exija 100% de aprovação, zero falhas, zero testes ignorados e zero regressões conhecidas.
- Documente cada cenário e caso novo ou alterado, anexe evidências verificáveis e confira a referência ao código executado.
- Obtenha revisão técnica independente da última alteração. O revisor deve avaliar o código, os testes, a precisão, as evidências e a cobertura. Resolva as discussões antes do merge.
- Não integre um PR com verificação ausente, pendente, cancelada, ignorada ou reprovada. Uma execução anterior não aprova commits posteriores.

A referência inicial é o [commit f1d559d](https://github.com/thiagoalanjs/akade-lang/commit/f1d559dfd6da08997be9591f62eabd07331f6bee), com [137 cenários e 2.486 verificações](docs/testes/README.md). A suíte deve crescer com a linguagem. As contagens abaixo são pisos, e a referência para cada PR inclui os casos adicionados depois dessa revisão.

| Verificações | Piso | Escopo |
|---|---:|---|
| Funcionais | 40 | Compilação, execução, entradas, arquivos e erros |
| Ampliadas | 2.330 | Compilador, runtime, bibliotecas matemáticas, precisão e casos negativos |
| Editor | 69 | Diagnósticos, ferramentas, integração simulada e snippets |
| Memória | 38 | Alocações, limites, GC normal e estresse |
| Sanitizers | 9 | Grupos do harness C com ASan, UBSan e LeakSanitizer |

A suíte ampliada também roda com `AKDLANG_GC_STRESS=1`. Essa repetição e as medições de cobertura não aumentam o total de casos. Os sanitizers não instrumentam diretamente o código de máquina emitido pelo compilador, GMP ou libc.

## Funcionalidades e integridade da suíte

Inclua casos positivos, negativos, de fronteira e de exceção conforme aplicabilidade. Explique ao revisor quais categorias não se aplicam e por quê. Para operações matemáticas, confira precisão, tolerâncias, estabilidade, convergência e não convergência, extremos, NaN, infinito, overflow e underflow. Use resultados analíticos ou referências independentes e registre a origem dos valores esperados.

É proibido remover, desabilitar ou alterar testes apenas para obter aprovação. Uma mudança legítima requer justificativa técnica, documentação e revisão do código e do oráculo. Não substitua o esperado pela saída obtida sem validação independente. Preserve os IDs e o histórico. Se uma alteração legítima mudar a identidade de uma verificação, documente a correspondência e submeta a atualização da validação à mesma revisão.

## Como a revisão técnica acontece

O projeto tem hoje um responsável e agentes de IA. Cada PR para `develop` ou `main` segue estes passos:

1. **CI:** o workflow obrigatório passa na revisão que será integrada.
2. **Revisão cruzada por IA:** um agente diferente do que escreveu o código revisa a última alteração. O PR registra qual revisão foi feita e o que ela encontrou.
3. **Aprovação do responsável:** só ele autoriza o merge, por escrito no PR.

**Revisão por IA não é revisão humana independente** e não pode ser apresentada como tal. A exigência de uma revisão humana independente, descrita acima, continua valendo. Quando ela não acontecer, o responsável precisa registrar a exceção no PR, com a revisão autorizada, como no [PR 60](https://github.com/thiagoalanjs/akade-lang/pull/60#issuecomment-8045767455).

**Situação:** aprovada pelo responsável em 2026-12-24. Vale a partir do PR 69.

## Documentação e evidências

Siga os [critérios por caso](docs/testes/aceite.md). Cada combinação parametrizada precisa de ID de cenário e de caso, nome, objetivo, componente, pré-condições, entrada, fonte, parâmetros matemáticos, passos de reprodução, saída esperada, saída obtida, tolerância, status, referência ao teste, commit executado e evidência. Identifique um vazio intencional com o valor literal e a razão, por exemplo `stdin = ""` quando os dados estão no programa. Indique **não se aplica** com motivo quando necessário. Um campo ausente precisa ser corrigido antes da aprovação.

Atualize as fichas, os índices, a [matriz de rastreabilidade](docs/testes/evidencias/rastreabilidade.tsv), os logs e as capturas afetadas. Preserve a revisão original de resultados históricos. Recalcule os hashes dos arquivos de evidência na pasta correspondente e confira com `sha256sum -c SHA256SUMS`. Nunca fabrique uma evidência ou apresente uma saída histórica como execução atual.

## Integração contínua e reprodução

O [workflow de qualidade](.github/workflows/qualidade.yml) executa o job **akdLang QA** em PRs para `develop` e `main`, incluindo aberturas, novos commits e reaberturas. O job usa o SHA de integração do evento. O arquivo `revisao.txt` identifica a base, a ponta do PR e o commit realmente testado. Confira os três ao revisar o artefato.

Para reproduzir a campanha local, use Linux x86-64, Bash, GCC/G++, binutils, gcov, libgmp-dev, Python 3.12 e Node.js. Na raiz do repositório, com a referência da base atualizada, execute os comandos abaixo.

```bash
git fetch origin develop
destino="$(mktemp -d)/evidencias"
bash .github/qa/executar.sh origin/develop "$destino"
```

Em um PR para `main`, troque `develop` por `main` nos dois comandos.

O comando testa o HEAD registrado no Git. Salve alterações em um commit antes de validar. O diretório de saída deve ser novo. A compilação e a medição usam cópias temporárias, sem aproveitar os relatórios antigos de `qa-results`.

No Actions, baixe o artefato da tentativa correta e confira `sha256sum -c SHA256SUMS` após extrair. O pacote contém os logs disponíveis, resultados JSON e JUnit, capturas dos runners Python, identificação do binário, cobertura e comparação. Em capturas JSONL, bytes são representados em hexadecimal. O catálogo versionado preserva as referências dos demais grupos. Para novas evidências, arquive os dados de entrada, o oráculo e os resultados reais antes da expiração do artefato. Uma execução interrompida pode deixar apenas um pacote parcial.

## Cobertura e revisão

Compare as linhas executadas e os branches tomados pelo menos uma vez em `akdlangc.cpp` e `runtime.c`. O job recompila a base e o PR no mesmo ambiente. O campo `quedas` de `comparacao.json` identifica reduções. Para cada redução, inclua um relatório em `docs/testes/cobertura/*.md` com a chave exata da métrica, os valores, a análise das linhas ou decisões afetadas, o risco e a justificativa técnica. Recupere a cobertura quando possível. A presença do relatório é verificada pelo job. A validade da justificativa deve ser aprovada pelo revisor.

A aprovação integral não demonstra cobertura funcional completa. O revisor deve verificar lacunas, regressões conhecidas, mudanças de oráculo, omissões e qualquer alteração no próprio workflow ou nos mecanismos de validação.

## Proteção da develop e da main

O administrador deve exigir PR, aprovação independente da última mudança e verificação obrigatória **akdLang QA** do GitHub Actions em base atualizada. Invalide aprovações antigas, exija resolução das discussões, impeça pushes diretos não autorizados, force pushes e exclusão da branch. Aplique a regra também a administradores, sem exceções de contorno. Restrinja alterações nessas regras e exija revisão dos arquivos de CI. Confirme o bloqueio na configuração efetiva da branch.

O workflow e o checklist sozinhos não impõem a proteção no servidor. Enquanto o GitHub não oferecer a proteção de branch para este repositório, **só faça o merge se o responsável registrar a exceção no PR**, com a proteção que falta e a revisão autorizada. A exceção não dispensa o CI aprovado, a revisão cruzada por IA nem a autorização do responsável. Assim que a proteção estiver disponível, esta exceção deixa de valer: ative a proteção antes de qualquer merge. A política também requer uma pessoa elegível para revisar o trabalho do autor; sem ela, vale a exceção descrita em [Como a revisão técnica acontece](#como-a-revisão-técnica-acontece).

**Situação em 2026-12-24:** a `develop` e a `main` não estão protegidas. O GitHub só oferece a proteção no plano Pro ou em repositório público.

## Definition of Done

Uma implementação só está concluída quando o código foi implementado e revisado, os testes foram automatizados e documentados, a campanha obrigatória passou integralmente, as evidências estão disponíveis, todos os critérios de aceite foram conferidos e o PR está autorizado para merge.
