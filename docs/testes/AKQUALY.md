# AKQUALY — validação inicial (PR em revisão)

Base: `dc0bc2e855a0feba75440e0541bae5b7403274ed` (main). A execução local ocorreu sobre a base com as alterações propostas, antes do commit remoto. O manifesto identifica os arquivos executados. O SHA definitivo da integração deve vir do artefato do Actions; estas evidências não substituem o Quality Gate.

## Reprodução

```sh
./build.sh
python3 qa/test-akqualy.py ./akdlangc
AKDLANG_GC_STRESS=1 python3 qa/test-akqualy.py ./akdlangc
./testar-regressao.sh
python3 qa/test-idiomas.py ./akdlangc
./testar-ferramentas.sh
python3 qa/test-docs.py ./akdlangc
```

Pré-condições: Linux x86-64, dependências de build da akdLang e Python 3 para a auditoria externa de JSON/XML. Cada programa é compilado numa pasta temporária isolada, com stdin vazio (os dados estão no fonte). A suíte e a execução binária são escritas em akdLang; o Python apenas executa, verifica retornos e lê os relatórios. Oráculos definidos no teste, não derivados do resultado. Para comparações exatas não se aplica tolerância; as tolerâncias numéricas abaixo são explícitas.

| ID | Caso em qa/test-akqualy.py | Objetivo / entrada | Resultado esperado e observado |
|---|---|---|---|
| QLY-01 | assertions | Inteiros maiores que 2^53, textos Unicode, Bool, igualdade, desigualdade e ocorrência; diferença 0,125 com tolerâncias 0,125 e 0,0625; tolerância negativa | Asserções corretas, rc 0 |
| QLY-02 | counts | Suítes independentes, alias; registrar skip, pass, fail | Contadores 3/1/1/1; rc 1; alias compartilhado; outra suíte vazia |
| QLY-03 | hooks | Seis combinações de callbacks antes/caso/depois | Ordem exata de execução; seis razões verificadas no JSON; rc 1 |
| QLY-04 | reports | UTF-8, caracteres XML especiais, caminho inexistente e regravação | JSON/XML parseáveis, contadores e escape corretos; erro mantido e limpo; rc 1 |
| QLY-05 | forward | FBACK Bool() transmitido por função | Callback invocado, rc 0 |
| QLY-06 | duplicate | Nome de caso repetido | rc 2 e diagnóstico de duplicidade |
| QLY-07 | empty | Nome de suíte vazio | rc 2 e diagnóstico |
| QLY-08 | skip-empty | Skip sem motivo | rc 2 e diagnóstico |
| QLY-09 | long-name | Nome de 257 bytes | rc 2 e diagnóstico |
| QLY-10 | long-reason | Motivo de 1025 bytes | rc 2 e diagnóstico |
| QLY-11 | bad-callback | FBACK Int() em vez de Bool() | Compilação rejeitada |
| QLY-12 | no-import | Uso de Qualy sem CALL_LIB | Compilação rejeitada |
| QLY-13 | capacity | 1024 callbacks com alocação de Str, depois 1025º caso | 1024 aprovados; rc 2 no excesso |

## Evidências locais

- [Execução normal](evidencias/akqualy/normal.txt): 28/28 verificações.
- [GC sob estresse](evidencias/akqualy/gc-stress.txt): 28/28 das mesmas verificações.
- [Manifesto de fontes](evidencias/akqualy/fontes.sha256) e [SHA-256 dos logs](evidencias/akqualy/SHA256SUMS).
- Regressão: 40/40; idiomas/CLI: 476/476; ferramentas: 84/84 diagnósticos, 59/59 integração, 30/30 snippets; documentação: 21/21.
- Campanha ampliada local não concluída: a cópia de trabalho parcial não incluía dados históricos em docs/CORE-003-BOOL-LEGADO.json. A campanha completa, sanitizers, cobertura e revisão independente permanecem obrigatórios no PR.

Os logs adicionais `akqualy.log` e `akqualy-stress.log` são coletados na campanha CI de qualidade, sem modificar ou recontar os resultados históricos. Não há homologação definitiva até o Quality Gate e revisão independente.

## Correção de integração após o PR #76

O coletor histórico de exemplos exige os 21 nomes registrados em
`qa/bibliotecas/exemplos.py` e suas respectivas saídas de referência. A
publicação inicial colocou o exemplo novo nessa pasta, causando
`KeyError: 'akqualy'` antes de executar a campanha ampliada
([execução 121](https://github.com/thiagoalanjs/akade-lang/actions/runs/51871387815)).
O exemplo foi transferido para `examples/qualidade/akqualy.akdl` e passou a
ser executado diretamente pela suíte AKQUALY. Nenhum caso histórico foi
ignorado, removido ou renomeado.

| ID | Caso | Entrada | Resultado esperado |
|---|---|---|---|
| QLY-14 | example | Arquivo de exemplo publicado; 1500+2750 centavos e aproximação de 4 | rc 0, stdout 2/2, JSON e JUnit com 2 aprovações e nenhuma falha/skip |

A evidência da primeira implementação (28/28) acima continua preservada.
As novas evidências, realizadas com a base pós-merge
`b3ea67fc112764757bd30640167b8435c219dcf7` e a correção proposta,
estão em [normal](evidencias/akqualy-integracao/normal.txt) e
[stress](evidencias/akqualy-integracao/gc-stress.txt). 32/32 verificações passaram em modo normal e GC stress. A campanha completa
do Actions segue obrigatória; resultados locais não substituem o gate.


## Registro de recuperação da main

Em 25/12/2026, o mantenedor integrou o PR #77 no commit
`9a34631acfbd313b66d33543df4764eed38154cf` e autorizou a recuperação
excepcional da base. O [run 122](https://github.com/thiagoalanjs/akade-lang/actions/runs/51872506093)
registrou 8.977/8.977 verificações obrigatórias e 32/32 AKQUALY em cada
modo, mas o job ficou reprovado: a medição da cobertura da base
`b3ea67fc112764757bd30640167b8435c219dcf7` ainda encontrou
`KeyError: 'akqualy'`. A comparação de cobertura dessa execução não é uma
referência de homologação válida.

Esta revisão documental aciona uma nova campanha integral sobre a main
corrigida, sem alterar a suíte, os critérios, os oráculos ou o workflow.
O resultado da campanha, a integridade do artefato e a revisão cruzada
permanecem pendentes; a integração excepcional não equivale à aprovação
do Quality Gate ou à homologação definitiva da biblioteca.
