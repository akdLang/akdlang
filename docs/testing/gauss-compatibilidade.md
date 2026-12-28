# Fcc_SOLVE · Auditoria do PR #7

## Contrato e resultado

A develop 7175fd4 já aceitava AKTRIX com ou sem AKSOLVER. Na primeira revisão do PR (69f1390), o uso de um único núcleo com área temporária long double e corte relativo alterou o comportamento dos programas existentes. Em 96fb1c2 o compilador preserva a operação 8 quando AKTRIX está presente em qualquer ordem. A operação 15 é selecionada para AKSOLVER sem AKTRIX. O teste C de GC passou a chamar 15 para continuar exercitando o solucionador com validação, mantendo as mil iterações e todas as asserções. A ficha CT-2525 preserva a medição histórica.

Para A = [[1,1],[1,1+δ]] e b = [0,−δ], det(A) = δ e x = [1,−1] para δ não nulo. Para δ = 0 há infinitas soluções. Na última linha da tabela A = 10⁻³⁰⁰ I e b = [10⁻³⁰⁰,−10⁻³⁰⁰]. OK representa a saída [1,−1]. Todas as recusas retornaram código 2.

| Entrada | develop AKTRIX | PR inicial AKTRIX | AKTRIX corrigida | AKSOLVER sozinha |
|---|---|---|---|---|
| δ = 0 | singular | indeterminado | singular | indeterminado |
| δ = 2⁻⁵² | OK | pivô pequeno | OK | pivô pequeno |
| δ = 2⁻⁴⁸ | OK | pivô pequeno | OK | pivô pequeno |
| δ = 2⁻⁴⁷ | OK | OK | OK | OK |
| δ = 2⁻³⁰ | OK | OK | OK | OK |
| diagonal minúscula | OK | OK | OK | OK |

Com n = 2 o corte vale 16 ε vezes a escala da coluna. Nos dois casos recusados, a subtração das linhas produz um pivô pequeno em relação aos coeficientes originais. A solução escolhida é recuperável, mas outras pequenas perturbações podem alterar muito o resultado. A AKSOLVER faz uma recusa conservadora. A AKTRIX permite assumir esse risco e mantém a aritmética e os diagnósticos anteriores, inclusive o risco de estouro intermediário. A política relativa não rejeita a diagonal apenas pela magnitude.

[16 verificações de importação e limite](cenarios/CEN-143.md) e [2 verificações densas](cenarios/CEN-144.md) cobrem as duas bibliotecas. A matriz densa de teste inverte a ordem das linhas de 91 I + J, com J composto de uns. Antes da permutação, os autovalores são 91 e 181, logo a matriz é invertível. Todos os 90 componentes e resíduos foram verificados. O máximo absoluto do resíduo foi 8,63 × 10⁻¹² na AKTRIX e zero na AKSOLVER.

## Tempo por chamada em microssegundos

Linux x86-64, GCC 13.3, CPU lógica 2. Medianas de 11 lotes de 100 chamadas após um lote de aquecimento por variante, em ordem rotativa. Cada lote inicia um processo com A = 91 I + J de ordem 90 e b constante 181. Inclui inicialização, construção, alocação e GC amortizados. Exclui compilação. O benchmark mede tempo de parede e não substitui a validação matemática. A tabela usa recompilação com o mesmo ambiente, pois o binário versionado da base tem hash diferente do recompilado.

| Operação | develop | PR inicial | AKTRIX corrigida | Variação sobre develop | AKSOLVER sozinha |
|---|---:|---:|---:|---:|---:|
| DET | 162,092 | 1010,164 | 188,798 | +16,5% | indisponível |
| INV | 570,713 | 4592,879 | 585,258 | +2,5% | indisponível |
| SOLVE | 167,527 | 871,025 | 194,122 | +15,9% | 859,555 |

Separar os núcleos removeu as conversões repetidas entre Double e long double de DET e INV. A diferença residual de desempenho da AKTRIX aparece nas duas campanhas, mesmo com o laço Double original restaurado. A causa exata permanece sem isolamento. Na AKSOLVER, precisão estendida, classificação de posto e avaliação do resíduo custam em conjunto cerca de 5,13 vezes o tempo de SOLVE na base. Os resultados descrevem este ambiente e esta carga.

### Reprodução

Da raiz do repositório, em Linux com CPU 2 disponível, GCC, GMP e Python 3, execute em diretório temporário novo.

```bash
set -eu
dir=$(mktemp -d)
cp docs/testes/benchmark-gauss.py "$dir/bench.py"
mkdir "$dir/solver"
for spec in base:7175fd4 pr:69f1390 final:96fb1c2; do
  mkdir "$dir/${spec%:*}"
  git archive "${spec#*:}" | tar xf - -C "$dir/${spec%:*}"
done
cd "$dir"
taskset -c 2 python3 bench.py
for rev in base pr final; do (cd "$rev" && ./build.sh); done
taskset -c 2 python3 bench.py
```

[Saídas e tempos com binários versionados](evidencias/benchmark-versionado.txt) · [Saídas e tempos após recompilação](evidencias/benchmark-recompilado.txt). O rótulo solver usa o compilador final com AKSOLVER. Os demais usam AKTRIX. Os diagnósticos registram a primeira linha.
