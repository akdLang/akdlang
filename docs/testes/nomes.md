# Nomes de função · Prefixo `Fcc_` exclusivo · Evidências

O compilador aceitava `Int Fcc_Fcc()`. A regra nova está no [README](../../README.md) e rejeita um nome cuja primeira parte depois de `Fcc_` seja `Fcc` ou `EFcc`, em maiúsculas ou minúsculas.

Base `dcc49bf`, com 7.820 verificações em 385 cenários. A compilação isolada de `294009e834193e675d0fac3dd0722923ae98e137` produziu as [capturas](evidencias/nomes.jsonl) de CT-7927 a CT-7943, no [CEN-391](cenarios/CEN-391.md). O [catálogo](README.md#nomes-de-função) passa a 7.837 verificações em 386 cenários. Os identificadores CEN-386 a CEN-390 e CT-7821 a CT-7926 estão reservados para a entrega do FBACK. Consulte a [rastreabilidade](evidencias/rastreabilidade.tsv).

Os casos conferem oito nomes rejeitados, seis aceitos, uma função VOID com parâmetro, a chamada de um nome não declarado e o diagnóstico AKD202 no editor. Os valores esperados derivam da regra, em [qa/names.py](../../qa/names.py). Nenhum teste ou valor esperado anterior mudou. A suíte ampliada também passou com `AKDLANG_GC_STRESS=1`.

**Compatibilidade:** um programa que declare uma função com esse tipo de nome precisa renomeá-la. Nenhum programa do repositório usava um.

| Cobertura | Base | Nomes |
|---|---:|---:|
| akdlangc.cpp, linhas | 100,00% | 100,00% |
| akdlangc.cpp, branches | 64,43% | 64,49% |
| runtime.c, linhas | 98,82% | 98,82% |
| runtime.c, branches | 88,87% | 88,87% |
