# Nomes de função · Prefixo `Fcc_` exclusivo · Evidências

O compilador aceitava `Int Fcc_Fcc()`. A regra está no [README](../../README.md) e rejeita um nome cuja primeira parte depois de `Fcc_` seja `Fcc` ou `EFcc`, em maiúsculas ou minúsculas. Os `_` extras logo depois do prefixo não contam, então `Fcc__Fcc` também é rejeitado.

A compilação isolada de `58b843768ee1080758c7875d495f177e41a824c0` produziu as [capturas](evidencias/nomes.jsonl) de CT-7927 a CT-7947, no [CEN-391](cenarios/CEN-391.md). O [catálogo](README.md#nomes-de-função) passa a 7.947 verificações em 391 cenários. Consulte a [rastreabilidade](evidencias/rastreabilidade.tsv).

Os casos conferem onze nomes rejeitados, sete aceitos, uma função VOID com parâmetro, a chamada de um nome não declarado e o diagnóstico AKD202 no editor. Os valores esperados derivam da regra, em [qa/names.py](../../qa/names.py). A suíte ampliada também passou com `AKDLANG_GC_STRESS=1`.

**Mudança de valor esperado.** A primeira versão da regra não tratava os `_` extras, e o CT-7939 registrava `Fcc__Fcc` como aceito. A regra foi ampliada por decisão do responsável pela linguagem, e o CT-7939 passa a esperar a rejeição. Os casos CT-7944 a CT-7947 são novos. Nenhum outro valor esperado mudou.

A cobertura compara com a `develop` em `f770ae1`.

**Compatibilidade:** um programa que declare uma função com esse tipo de nome precisa renomeá-la. Nenhum programa do repositório usava um.

| Cobertura | Base | Nomes |
|---|---:|---:|
| akdlangc.cpp, linhas | 100,00% | 100,00% |
| akdlangc.cpp, branches | 64,68% | 64,69% |
| runtime.c, linhas | 98,82% | 98,82% |
| runtime.c, branches | 88,87% | 88,87% |
