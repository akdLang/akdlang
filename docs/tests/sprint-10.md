# Sprint 10 · Evidências

Compilação isolada de `6a4f66d`, com 8.951 verificações antes desta entrega. As [capturas](evidence/sprint-10.jsonl) vão de CT-8952 a CT-8977. O [catálogo](README.md#sprint-10) passa a 8.977 verificações em 446 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-445](scenarios/CEN-445.md) · AKMATH | 17 | Arredondamento com casas decimais |
| [CEN-446](scenarios/CEN-446.md) · Idiomas e comando | 9 | Catálogos, escolha do idioma, mensagens, exec e códigos de saída |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 100,00% | 100,00% |
| akdlangc.cpp branches | 79,22% | 79,48% |
| runtime.c linhas | 99,37% | 99,38% |
| runtime.c branches | 97,06% | 97,09% |

O portão também executa os [testes de idiomas e comando](../../qa/test-idiomas.py), com 475 verificações, as [nove aplicações](../../applications/testar.py), com 145, e os [programas da documentação](../../qa/test-docs.py), com 20. Eles não entram na contagem do catálogo, exceto os grupos de idiomas, que rodam com ASan e UBSan.

A campanha completa rodou em `65f8ce1`. O commit catalogado só separa um teste em grupo próprio, em `qa/test-falhas.c`, e por isso apenas a parte dos sanitizers foi repetida nele.
