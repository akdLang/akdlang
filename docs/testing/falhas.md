# Falhas simuladas · Evidências

Compilação isolada de `1842ba0`, com 8.906 verificações antes desta entrega. As [capturas](evidencias/falhas.jsonl) vão de CT-8907 a CT-8951. O [catálogo](README.md#falhas-simuladas) passa a 8.951 verificações em 444 cenários. Consulte a [rastreabilidade](evidencias/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-440](cenarios/CEN-440.md) · Runtime | 10 | Falhas de memória, entrada, arquivos e limites numéricos |
| [CEN-441](cenarios/CEN-441.md) · Bibliotecas | 8 | Falhas em textos, datas, arquivos e dados |
| [CEN-442](cenarios/CEN-442.md) · Bibliotecas | 8 | Domínios e limites de ciência e sinais |
| [CEN-443](cenarios/CEN-443.md) · Bibliotecas | 12 | Falhas de rede, bancos, criptografia e componentes |
| [CEN-444](cenarios/CEN-444.md) · Compilador | 7 | Programas inválidos, arquivos e falta de memória |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 100,00% | 100,00% |
| akdlangc.cpp branches | 65,15% | 79,22% |
| runtime.c linhas | 98,82% | 99,37% |
| runtime.c branches | 88,92% | 97,06% |

A cobertura e uma segunda campanha completa, também com 8.951 aprovações, são da revisão `194638c`.

Cada verificação é um grupo de `qa/test-falhas*.c`, `qa/test-falhas-compilador.cpp` ou `qa/test-comando.py`. O número entre parênteses é a quantidade de conferências do grupo. O teste substitui chamadas do sistema, como `malloc`, `write` e `connect`, para que falhem no ponto escolhido. Depois confere a mensagem, o código de saída ou o resultado. Um grupo só emite PASS quando todas as conferências passam.

Os grupos rodam com ASan e UBSan. O LeakSanitizer fica desligado só neles, porque uma falha encerra o processo no meio do trabalho. Os testes anteriores continuam com ele ligado.

[Cobertura por arquivo, o que ficou abaixo da meta, AKNET, AKDB e defeitos encontrados](cobertura/sprint-10.1.md)
