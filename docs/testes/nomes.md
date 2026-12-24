# Nomes de função · Prefixo `Fcc_` exclusivo · Evidências

O compilador aceitava `Int Fcc_Fcc()`. A regra nova está no [README](../../README.md) e rejeita um nome cuja primeira parte depois de `Fcc_` seja `Fcc` ou `EFcc`, em maiúsculas ou minúsculas.

Base `03b7d02`, com 7.926 verificações em 390 cenários. A compilação isolada de `1883f444afb04e3710c55f383ed415b401736fe5` produziu as [capturas](evidencias/nomes.jsonl) de CT-7927 a CT-7943, no [CEN-391](cenarios/CEN-391.md). O [catálogo](README.md#nomes-de-função) passa a 7.943 verificações em 391 cenários. Consulte a [rastreabilidade](evidencias/rastreabilidade.tsv).

Os casos conferem oito nomes rejeitados, seis aceitos, uma função VOID com parâmetro, a chamada de um nome não declarado e o diagnóstico AKD202 no editor. Os valores esperados derivam da regra, em [qa/names.py](../../qa/names.py). Nenhum teste ou valor esperado anterior mudou. A suíte ampliada também passou com `AKDLANG_GC_STRESS=1`.

**Compatibilidade:** um programa que declare uma função com esse tipo de nome precisa renomeá-la. Nenhum programa do repositório usava um.

| Cobertura | Base | Nomes |
|---|---:|---:|
| akdlangc.cpp, linhas | 100,00% | 100,00% |
| akdlangc.cpp, branches | 64,62% | 64,68% |
| runtime.c, linhas | 98,82% | 98,82% |
| runtime.c, branches | 88,87% | 88,87% |
