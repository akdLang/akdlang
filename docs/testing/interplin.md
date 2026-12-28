# AKFLUX · Interpolação linear

Revisão executada `ce76c7491690255fda27b0c7d24bb8749cad6c22`, Linux x86-64, GCC 13.3.0, Python 3.12.3. A base b0291d2 contém 3.281 verificações e 230 cenários. O [catálogo](README.md#interpolação-linear) acrescenta 732 programas e um grupo C com sanitizers, de CT-3282 a CT-4014. O teste de ferramentas conserva as asserções dos 117 símbolos anteriores e confere separadamente o novo registro.

## Reprodução

```sh
./build.sh
python3 qa/suite.py --seed 20261215 --report /tmp/il-normal
AKADE_GC_STRESS=1 python3 qa/suite.py --seed 20261215 --report /tmp/il-gc
./testar-memoria-sanitizada.sh
./testar-ferramentas.sh
bash .github/qa/executar.sh b0291d2 /tmp/il-gate
```

Use um destino inexistente para o gate com a revisão que inclui as fichas. O compilador da base não reconhece a função. Na execução anterior das primeiras 729 entradas, 728 falharam e uma rejeição de dimensão vazia já passou. Com o candidato, 3.830/3.830 programas da suíte ampliada e 34/34 verificações instrumentadas passaram. [Capturas](evidencias/interplin.txt) · [Rastreabilidade](evidencias/rastreabilidade.tsv).

## Precisão

A semente 20261215 produz 100 consultas por família, de CEN-231 a CEN-236. Fraction calcula a razão exata a partir dos operandos representados e Decimal confere a forma afim com 2.200 dígitos. Todos os 600 resultados nativos coincidiram com a referência arredondada para binary64. O limite da asserção é 4 ULP e o valor deve permanecer no intervalo das ordenadas. [Comparação adicional com numpy.interp 1.26.4](evidencias/interplin-numpy.csv). O NumPy é informativo, pode perder precisão ou exceder a faixa em escalas extremas e não é dependência do gate.

CEN-237 a CEN-242 verificam nós, sinais, pesos extremos, cancelamento, fronteiras, entradas inválidas, propriedades e os sete caminhos de callback, incluindo dependências descartadas. O teste C faz mil ciclos com coletas, marcas seletivas, flags anteriores e contadores de memória. A solução distingue perda sinalizada de erro de aproximação. Consulte o [contrato](../../AKFLUX.md#interpolação-linear).

## Medições locais

```sh
cc -O2 -std=c11 -static qa/benchmark-interplin.c -lgmp -lm -o /tmp/bench
taskset -c "$(python3 -c 'import os; print(min(os.sched_getaffinity(0)))')" /tmp/bench
git show b0291d2:akadec > /tmp/base-il
chmod +x /tmp/base-il
python3 qa/benchmark-provenance.py /tmp/base-il ./akadec
```

[Núcleo C e referência](evidencias/interplin-bench.csv). Três aquecimentos, 30 rodadas alternadas em uma CPU, y=2x+1, consultas sequenciais e pseudoaleatórias. C valida os vetores e interpola com a diferença de ordenadas. C-search mede essa referência sem a validação. A diferença entre as duas colunas C estima o custo da validação. Os tempos medem o núcleo, sem a ponte AOT. O checksum foi verificado em todas as rodadas. Zero novas alocações do GC durante as consultas.

| n | Ordem | AKFLUX mediana ns | p95 ns | Milhões/s | C ns | C-search ns | GC bytes |
|---:|---|---:|---:|---:|---:|---:|---:|
| 2 | seq | 84.91 | 92.24 | 11.777 | 8.38 | 7.19 | 64 |
| 2 | random | 72.17 | 76.75 | 13.857 | 7.10 | 6.44 | 64 |
| 8 | seq | 70.03 | 71.77 | 14.281 | 16.96 | 8.13 | 160 |
| 8 | random | 69.73 | 70.62 | 14.341 | 17.69 | 9.03 | 160 |
| 16 | seq | 86.57 | 87.73 | 11.552 | 34.23 | 9.11 | 288 |
| 16 | random | 86.02 | 92.50 | 11.625 | 33.98 | 9.77 | 288 |
| 64 | seq | 128.00 | 138.15 | 7.813 | 73.67 | 11.49 | 1056 |
| 64 | random | 126.35 | 131.99 | 7.915 | 73.60 | 11.40 | 1056 |
| 256 | seq | 270.61 | 273.49 | 3.695 | 217.37 | 16.07 | 4128 |
| 256 | random | 272.92 | 279.63 | 3.664 | 219.07 | 16.22 | 4128 |
| 1024 | seq | 819.53 | 835.93 | 1.220 | 767.43 | 18.71 | 16416 |
| 1024 | random | 823.20 | 839.59 | 1.215 | 769.47 | 18.55 | 16416 |
| 4096 | seq | 3020.42 | 3115.46 | 0.331 | 2968.47 | 21.85 | 65568 |
| 4096 | random | 2990.19 | 3004.13 | 0.334 | 2936.57 | 23.18 | 65568 |
| 8192 | seq | 5891.07 | 5951.51 | 0.170 | 5832.37 | 23.61 | 131104 |
| 8192 | random | 5891.81 | 6076.42 | 0.170 | 5846.62 | 27.66 | 131104 |

[Campanha histórica AOT](evidencias/interplin-pairs.csv) com ELF e pico de memória. Comparação b0291d2 e ce76c74 em microssegundos por chamada. Variações locais não demonstram mudança sistemática de desempenho. TECH-005 e TECH-006 permanecem pendentes.

| Carga | Base | Candidato | Variação |
|---|---:|---:|---:|
| scalar | 0.15756 | 0.15811 | +0.34% |
| deriv | 0.22011 | 0.21940 | -0.32% |
| simpson4 | 0.38093 | 0.38235 | +0.37% |
| trapezoid128 | 4.59978 | 4.60446 | +0.10% |
| nested | 0.68757 | 0.68720 | -0.05% |
| isolated | 1.10936 | 1.08868 | -1.86% |
| vector | 0.43651 | 0.44496 | +1.93% |
