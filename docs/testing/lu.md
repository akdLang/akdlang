# LU · precisão, memória e desempenho

A base bd6e6f7 incluía Gauss-Jordan, sem armazenar os multiplicadores para reutilização. A revisão f9d9db3 adiciona três assinaturas ao catálogo consumido pelo IntelliSense, usa o verificador de tipos existente e mantém um ponto de entrada próprio no runtime. [API e exemplo](../../AKSOLVER.md#decomposição-lu) · [63 casos novos](README.md#decomposição-lu).

## Referências e integridade

Os testes extraem os triângulos da matriz pública, impõem diagonal unitária de L, conferem a permutação e comparam PA e LU por produto independente. Nas ordens pequenas, o determinante de referência vem de expansão por cofatores com frações exatas dos coeficientes binários. Prescrevemos x e obtemos b por produto racional convertido para Double. Os resíduos das fichas usam frações das saídas impressas. A matriz densa do teste funcional inverte as linhas de 91 I + J com J de uns. A inversão exige 45 trocas. Os autovalores antes da permutação são 181 e 91 com multiplicidades 1 e 89. Logo o determinante esperado é −181 × 91⁸⁹. A soma de 1 a 90 vale 4095.

Os testes de faixa combinam 18 fatores 2¹⁰⁰⁰ e 18 fatores 2⁻¹⁰⁰⁰ nas duas ordens. O produto exato é 1, mesmo com expoente parcial ±18000. O compilador recusa o literal 5e-324. A divisão de 2⁻¹⁰²² por 2⁵² em tempo de execução permite validar o menor subnormal. Não se aplicam critérios de convergência iterativa.

O GC registra base, espécie e tamanho fora da região pública. A consulta pesquisa primeiro as alocações recentes e depois usa busca binária nos sobreviventes ordenados. Antes de acessar o conteúdo privado, exige a base exata, a espécie GC_LU e o tamanho recalculado com n limitado a 90. A região pública termina após n(n+1) elementos. O bloco contém ainda a matriz de origem, os índices, a paridade e os fatores alinhados. Os índices do programa não alcançam a região privada. O teste C mede 1 fatoração para 1000 vetores, cria outras 1000 fatorações independentes e verifica a recuperação integral pelo GC. O contador existe apenas no harness. Os sanitizers instrumentam o runtime desse harness, não o ELF emitido.

## Cobertura local

| Métrica | bd6e6f7 | f9d9db3 |
|---|---:|---:|
| Compilador · linhas | 95,65% | 95,65% |
| Compilador · branches | 53,83% | 53,86% |
| Runtime · linhas | 95,12% | 95,97% |
| Runtime · branches | 82,07% | 82,41% |

[Saída do gcov](evidencias/lu-cobertura.txt). A base é o resultado ampliado da campanha anterior. ANTES e DEPOIS no log comparam níveis de teste do compilador na mesma revisão.

## Desempenho

Linux x86-64, GCC 13.3, CPU lógica 2. Cada combinação tem um lote de aquecimento e cinco lotes cronometrados com CLOCK_MONOTONIC. Cada célula temporal mostra mediana ± desvio absoluto mediano (MAD). O relógio cerca as chamadas do runtime incluindo alocações e verificações. A preparação das entradas, as asserções externas e a coleta forçada entre vetores ficam fora da medição. Para n pequeno, o custo do relógio é relevante.

Em cada lote, bᵢ = t+i+1 com i de 0 a n−1 e t de 0 a k−1. A densa é (n+1)I + J. A triangular superior zera a parte abaixo da diagonal. A antidiagonal tem n+2 na diagonal invertida e zeros no restante. Os oráculos em long double são, respectivamente, xᵢ = (bᵢ − Σb/(2n+1))/(n+1), substituição regressiva por soma de sufixos e xᵢ = bₙ₋₁₋ᵢ/(n+2). Os erros e resíduos são máximos por componente em cada lote. O resíduo relativo divide |Ax−b|ᵢ por |bᵢ| + Σⱼ |aᵢⱼxⱼ|.

### Fatoração isolada

Tempo por chamada em µs para lotes de 20. Pico de bytes gerenciados pelo GC, incluindo entradas e fatoração. O pico de RSS do processo inteiro foi 1816 KiB na base e 1820 KiB na nova revisão, medido com GNU time. As campanhas têm cargas diferentes. RSS não isola o algoritmo. Os buffers temporários externos ao GC ficam fora da coluna de bytes.

| Ordem | Forma | µs ± MAD | Pico GC (bytes) |
|---:|---|---:|---:|
| 10 | densa | 2.847 ± 0.000 | 4320 |
| 10 | triangular | 2.039 ± 0.001 | 4320 |
| 10 | antidiagonal | 2.990 ± 0.029 | 4320 |
| 30 | densa | 50.447 ± 0.045 | 36800 |
| 30 | triangular | 23.599 ± 0.054 | 36800 |
| 30 | antidiagonal | 26.371 ± 0.064 | 36800 |
| 60 | densa | 342.901 ± 0.745 | 145520 |
| 60 | triangular | 137.173 ± 0.058 | 145520 |
| 60 | antidiagonal | 144.178 ± 0.145 | 145520 |
| 90 | densa | 1146.979 ± 4.887 | 326240 |
| 90 | triangular | 413.407 ± 0.937 | 326240 |
| 90 | antidiagonal | 455.295 ± 1.939 | 326240 |

### Resoluções

Totais em µs. LU total inclui uma fatoração e k resoluções. Reuso começa com fatores prontos. São medições separadas. Pico GC, erro máximo de x e resíduos nas últimas colunas referem-se a LU total. Os arquivos brutos incluem as mesmas métricas para cada método. Campos de erro com zero nas operações sem solução vetorial são marcadores não aplicáveis.

| n | Forma | k | Gauss | Jordan | LU reuso | LU total | GC bytes | Erro x | Res. abs. | Res. rel. |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 10 | densa | 1 | 2.523 ± 0.010 | 3.834 ± 0.000 | 0.832 ± 0.001 | 3.684 ± 0.009 | 4416 | 3.84e-17 | 4.02e-16 | 2.70e-17 |
| 10 | densa | 10 | 25.180 ± 0.030 | 38.266 ± 0.009 | 8.300 ± 0.010 | 11.154 ± 0.000 | 4416 | 7.11e-17 | 7.77e-16 | 2.82e-17 |
| 10 | densa | 100 | 253.065 ± 0.223 | 385.453 ± 0.721 | 83.382 ± 0.028 | 86.256 ± 0.050 | 4416 | 4.42e-16 | 6.22e-15 | 3.53e-17 |
| 10 | densa | 1000 | 2547.500 ± 3.672 | 3885.939 ± 4.247 | 843.717 ± 1.308 | 845.956 ± 0.281 | 4416 | 3.54e-15 | 4.62e-14 | 3.64e-17 |
| 10 | triangular | 1 | 2.574 ± 0.031 | 2.564 ± 0.009 | 0.831 ± 0.020 | 2.863 ± 0.010 | 4416 | 4.11e-17 | 5.55e-16 | 4.67e-17 |
| 10 | triangular | 10 | 25.482 ± 0.028 | 25.552 ± 0.020 | 8.200 ± 0.010 | 10.232 ± 0.020 | 4416 | 9.87e-17 | 1.11e-15 | 4.67e-17 |
| 10 | triangular | 100 | 254.841 ± 0.337 | 255.411 ± 0.161 | 81.831 ± 0.030 | 83.852 ± 0.060 | 4416 | 7.89e-16 | 8.88e-15 | 4.67e-17 |
| 10 | triangular | 1000 | 2558.398 ± 1.873 | 2566.695 ± 3.017 | 834.399 ± 6.398 | 832.945 ± 8.070 | 4416 | 6.84e-15 | 8.53e-14 | 4.67e-17 |
| 10 | antidiagonal | 1 | 3.464 ± 0.129 | 2.433 ± 0.020 | 1.092 ± 0.030 | 4.095 ± 0.030 | 4416 | 3.70e-17 | 4.44e-16 | 3.17e-17 |
| 10 | antidiagonal | 10 | 33.531 ± 0.151 | 23.650 ± 0.202 | 10.365 ± 0.045 | 13.624 ± 0.117 | 4416 | 7.41e-17 | 8.88e-16 | 3.42e-17 |
| 10 | antidiagonal | 100 | 280.571 ± 0.061 | 180.874 ± 0.615 | 81.490 ± 0.210 | 83.583 ± 0.011 | 4416 | 5.92e-16 | 7.11e-15 | 3.66e-17 |
| 10 | antidiagonal | 1000 | 2785.698 ± 5.523 | 1795.229 ± 5.121 | 812.311 ± 1.668 | 811.992 ± 1.600 | 4416 | 4.74e-15 | 5.68e-14 | 3.70e-17 |
| 30 | densa | 1 | 40.109 ± 0.050 | 63.027 ± 0.110 | 6.618 ± 0.020 | 56.809 ± 0.009 | 37056 | 4.74e-17 | 1.48e-15 | 2.67e-17 |
| 30 | densa | 10 | 406.828 ± 1.182 | 634.156 ± 1.040 | 65.891 ± 0.031 | 116.153 ± 0.039 | 37056 | 5.50e-17 | 1.78e-15 | 3.34e-17 |
| 30 | densa | 100 | 4031.361 ± 0.671 | 6326.631 ± 3.093 | 658.916 ± 0.602 | 713.231 ± 4.187 | 37056 | 2.21e-16 | 7.55e-15 | 3.34e-17 |
| 30 | densa | 1000 | 39445.892 ± 73.950 | 61274.406 ± 18.517 | 6401.143 ± 9.233 | 6443.471 ± 7.810 | 37056 | 1.77e-15 | 5.86e-14 | 3.46e-17 |
| 30 | triangular | 1 | 39.849 ± 0.040 | 31.499 ± 0.570 | 6.368 ± 0.000 | 30.478 ± 0.010 | 37056 | 2.25e-17 | 7.22e-16 | 2.00e-17 |
| 30 | triangular | 10 | 398.030 ± 1.222 | 308.370 ± 0.020 | 63.419 ± 0.019 | 87.609 ± 0.068 | 37056 | 5.55e-17 | 1.78e-15 | 3.70e-17 |
| 30 | triangular | 100 | 3932.706 ± 11.935 | 3030.025 ± 3.410 | 624.352 ± 3.987 | 647.361 ± 0.480 | 37056 | 2.22e-16 | 7.11e-15 | 3.78e-17 |
| 30 | triangular | 1000 | 39127.704 ± 86.214 | 30458.550 ± 151.710 | 6224.765 ± 7.466 | 6235.978 ± 8.794 | 37056 | 1.78e-15 | 6.39e-14 | 4.15e-17 |
| 30 | antidiagonal | 1 | 41.421 ± 0.080 | 13.847 ± 0.040 | 6.468 ± 0.010 | 32.621 ± 0.040 | 37056 | 0.00e+00 | 0.00e+00 | 0.00e+00 |
| 30 | antidiagonal | 10 | 413.110 ± 0.052 | 137.950 ± 0.030 | 64.600 ± 0.000 | 90.710 ± 0.052 | 37056 | 0.00e+00 | 0.00e+00 | 0.00e+00 |
| 30 | antidiagonal | 100 | 4054.583 ± 10.750 | 1353.481 ± 0.312 | 641.849 ± 2.124 | 658.552 ± 0.360 | 37056 | 0.00e+00 | 0.00e+00 | 0.00e+00 |
| 30 | antidiagonal | 1000 | 40394.555 ± 27.365 | 13495.360 ± 10.255 | 6250.780 ± 37.030 | 6155.901 ± 23.379 | 37056 | 0.00e+00 | 0.00e+00 | 0.00e+00 |
| 60 | densa | 1 | 260.944 ± 0.339 | 413.489 ± 1.556 | 25.078 ± 0.059 | 365.764 ± 0.250 | 146016 | 5.23e-17 | 3.35e-15 | 3.30e-17 |
| 60 | densa | 10 | 2615.976 ± 0.779 | 4138.876 ± 0.857 | 249.927 ± 0.012 | 593.635 ± 1.138 | 146016 | 5.51e-17 | 3.46e-15 | 3.41e-17 |
| 60 | densa | 100 | 26206.083 ± 56.169 | 41489.591 ± 35.790 | 2518.384 ± 13.453 | 2849.406 ± 1.131 | 146016 | 1.11e-16 | 7.22e-15 | 3.44e-17 |
| 60 | densa | 1000 | 262893.761 ± 90.513 | 415334.213 ± 243.466 | 25171.297 ± 60.399 | 25470.940 ± 6.208 | 146016 | 8.92e-16 | 5.60e-14 | 3.44e-17 |
| 60 | triangular | 1 | 260.870 ± 0.459 | 178.030 ± 0.649 | 25.178 ± 0.011 | 161.568 ± 0.061 | 146016 | 5.39e-17 | 3.44e-15 | 3.74e-17 |
| 60 | triangular | 10 | 2618.265 ± 3.743 | 1785.998 ± 5.829 | 250.377 ± 0.179 | 395.971 ± 2.386 | 146016 | 1.00e-16 | 6.22e-15 | 4.51e-17 |
| 60 | triangular | 100 | 26196.053 ± 22.141 | 17801.440 ± 11.426 | 2531.409 ± 15.066 | 2651.020 ± 5.600 | 146016 | 2.21e-16 | 1.38e-14 | 5.29e-17 |
| 60 | triangular | 1000 | 268613.912 ± 2427.131 | 178894.980 ± 424.984 | 25174.486 ± 31.820 | 25271.420 ± 47.237 | 146016 | 1.77e-15 | 1.10e-13 | 5.35e-17 |
| 60 | antidiagonal | 1 | 268.785 ± 1.619 | 54.876 ± 0.070 | 24.466 ± 0.010 | 167.804 ± 0.060 | 146016 | 5.37e-17 | 3.33e-15 | 4.76e-17 |
| 60 | antidiagonal | 10 | 2681.093 ± 0.659 | 541.215 ± 4.465 | 244.169 ± 0.180 | 387.517 ± 0.090 | 146016 | 1.00e-16 | 6.22e-15 | 4.76e-17 |
| 60 | antidiagonal | 100 | 26880.241 ± 50.645 | 5401.604 ± 12.358 | 2450.450 ± 0.089 | 2601.498 ± 9.138 | 146016 | 2.15e-16 | 1.33e-14 | 4.79e-17 |
| 60 | antidiagonal | 1000 | 273276.927 ± 2979.841 | 55648.322 ± 115.390 | 24559.740 ± 65.905 | 24698.083 ± 44.127 | 146016 | 1.72e-15 | 1.07e-13 | 5.35e-17 |
| 90 | densa | 1 | 852.587 ± 14.333 | 1351.993 ± 3.599 | 58.794 ± 0.330 | 1200.181 ± 2.259 | 326976 | 5.29e-17 | 4.90e-15 | 3.26e-17 |
| 90 | densa | 10 | 8405.545 ± 6.548 | 13440.353 ± 32.582 | 577.470 ± 0.080 | 1685.163 ± 1.417 | 326976 | 5.57e-17 | 5.08e-15 | 3.34e-17 |
| 90 | densa | 100 | 85034.939 ± 24.655 | 132416.243 ± 602.686 | 5819.334 ± 10.686 | 6950.011 ± 5.999 | 326976 | 1.11e-16 | 1.04e-14 | 3.61e-17 |
| 90 | densa | 1000 | 836997.714 ± 2291.071 | 1330535.779 ± 888.541 | 56969.140 ± 49.341 | 58137.887 ± 48.980 | 326976 | 4.53e-16 | 4.26e-14 | 3.61e-17 |
| 90 | triangular | 1 | 849.880 ± 0.792 | 537.768 ± 1.002 | 57.399 ± 0.020 | 477.386 ± 0.840 | 326976 | 5.20e-17 | 4.77e-15 | 3.18e-17 |
| 90 | triangular | 10 | 8329.884 ± 35.955 | 5276.523 ± 5.486 | 559.573 ± 0.180 | 975.124 ± 4.163 | 326976 | 1.06e-16 | 9.77e-15 | 4.93e-17 |
| 90 | triangular | 100 | 84891.239 ± 278.847 | 54225.813 ± 24.186 | 5761.378 ± 2.347 | 6168.233 ± 4.425 | 326976 | 1.93e-16 | 1.78e-14 | 5.02e-17 |
| 90 | triangular | 1000 | 855112.962 ± 1961.134 | 546479.371 ± 2652.391 | 59994.737 ± 995.372 | 60001.549 ± 221.639 | 326976 | 8.89e-16 | 8.70e-14 | 5.43e-17 |
| 90 | antidiagonal | 1 | 873.654 ± 0.451 | 123.868 ± 0.029 | 56.288 ± 0.010 | 505.043 ± 0.570 | 326976 | 5.31e-17 | 4.88e-15 | 4.72e-17 |
| 90 | antidiagonal | 10 | 8868.651 ± 144.078 | 1246.418 ± 2.856 | 594.886 ± 21.351 | 1031.439 ± 18.960 | 326976 | 1.06e-16 | 9.77e-15 | 4.93e-17 |
| 90 | antidiagonal | 100 | 89662.784 ± 305.688 | 13216.991 ± 223.440 | 5654.938 ± 21.263 | 6512.309 ± 249.351 | 326976 | 1.93e-16 | 1.78e-14 | 4.93e-17 |
| 90 | antidiagonal | 1000 | 899032.485 ± 268.207 | 132489.560 ± 269.314 | 58757.453 ± 116.102 | 59296.020 ± 177.467 | 326976 | 8.49e-16 | 7.82e-14 | 5.24e-17 |

Em 90×90 densa, Gauss foi mais rápido para uma resolução. Com 1000 vetores, LU total consumiu 58,14 ms, contra 837,00 ms de Gauss e 1330,54 ms de Gauss-Jordan. Isso representa fatores de aproximadamente 14,4 e 22,9 nesta máquina. A verificação da reconstrução é cúbica e ocorre somente na fatoração.

### Controles do runtime

Matrizes densas, 30 chamadas por lote, µs por chamada. O executável da base exclui a LU. Diferenças de compilação e de disposição do código podem influenciar estes tempos.

| n | Função | Base | Nova | Δ |
|---:|---|---:|---:|---:|
| 10 | DET | 0.304 ± 0.000 | 0.349 ± 0.003 | +15.1% |
| 10 | INV | 0.977 ± 0.000 | 1.154 ± 0.001 | +18.0% |
| 10 | SOLVE AKTRIX | 0.461 ± 0.001 | 0.523 ± 0.005 | +13.3% |
| 10 | SOLVE AKSOLVER | 2.545 ± 0.001 | 2.533 ± 0.002 | -0.5% |
| 10 | GAUSSJORDAN | 3.863 ± 0.000 | 3.846 ± 0.002 | -0.4% |
| 10 | RREF | 3.141 ± 0.001 | 3.125 ± 0.002 | -0.5% |
| 10 | RANK | 2.934 ± 0.000 | 2.913 ± 0.001 | -0.7% |
| 30 | DET | 5.336 ± 0.003 | 5.464 ± 0.014 | +2.4% |
| 30 | INV | 18.258 ± 0.135 | 20.060 ± 0.079 | +9.9% |
| 30 | SOLVE AKTRIX | 6.307 ± 0.005 | 6.380 ± 0.007 | +1.2% |
| 30 | SOLVE AKSOLVER | 40.338 ± 0.051 | 40.414 ± 0.124 | +0.2% |
| 30 | GAUSSJORDAN | 62.599 ± 0.108 | 62.782 ± 0.146 | +0.3% |
| 30 | RREF | 56.938 ± 0.014 | 57.822 ± 0.140 | +1.6% |
| 30 | RANK | 55.024 ± 0.081 | 56.014 ± 0.027 | +1.8% |
| 60 | DET | 41.429 ± 0.061 | 40.525 ± 0.155 | -2.2% |
| 60 | INV | 149.503 ± 0.415 | 159.337 ± 0.174 | +6.6% |
| 60 | SOLVE AKTRIX | 45.246 ± 0.159 | 44.520 ± 0.164 | -1.6% |
| 60 | SOLVE AKSOLVER | 269.105 ± 0.211 | 261.856 ± 0.466 | -2.7% |
| 60 | GAUSSJORDAN | 420.998 ± 3.690 | 415.204 ± 0.607 | -1.4% |
| 60 | RREF | 392.847 ± 0.116 | 395.281 ± 3.432 | +0.6% |
| 60 | RANK | 387.174 ± 0.693 | 386.057 ± 0.219 | -0.3% |
| 90 | DET | 137.171 ± 1.498 | 141.283 ± 0.632 | +3.0% |
| 90 | INV | 535.881 ± 2.211 | 564.492 ± 0.409 | +5.3% |
| 90 | SOLVE AKTRIX | 148.827 ± 0.219 | 146.890 ± 0.772 | -1.3% |
| 90 | SOLVE AKSOLVER | 833.801 ± 1.452 | 829.376 ± 0.434 | -0.5% |
| 90 | GAUSSJORDAN | 1321.875 ± 2.721 | 1323.228 ± 3.873 | +0.1% |
| 90 | RREF | 1302.914 ± 3.808 | 1303.540 ± 6.481 | +0.0% |
| 90 | RANK | 1255.627 ± 1.865 | 1267.056 ± 14.202 | +0.9% |

### Verificação em programas Akade

O segundo controle usa o benchmark de Gauss-Jordan versionado com os dois compiladores recompilados, nove lotes e tempo de processo amortizado. A comparação exige saídas idênticas entre revisões. INV compara o primeiro elemento impresso. Esta medição inclui criação do processo e construção dos operandos.

| n | Forma | Função | Base µs | Nova µs | Δ |
|---:|---|---|---:|---:|---:|
| 10 | triangular | AKSOLVER/SOLVE | 2.980 | 2.927 | -1.77% |
| 10 | densa | AKSOLVER/SOLVE | 2.911 | 2.888 | -0.78% |
| 30 | triangular | AKSOLVER/SOLVE | 42.218 | 42.294 | +0.18% |
| 30 | densa | AKSOLVER/SOLVE | 42.416 | 42.627 | +0.50% |
| 60 | triangular | AKSOLVER/SOLVE | 287.781 | 287.401 | -0.13% |
| 60 | densa | AKSOLVER/SOLVE | 283.198 | 281.780 | -0.50% |
| 90 | triangular | AKSOLVER/SOLVE | 894.204 | 895.664 | +0.16% |
| 90 | densa | AKSOLVER/SOLVE | 893.357 | 900.223 | +0.77% |
| 90 | densa | AKTRIX/DET | 212.603 | 169.468 | -20.29% |
| 90 | densa | AKTRIX/INV | 640.532 | 650.017 | +1.48% |
| 90 | densa | AKTRIX/SOLVE | 222.677 | 178.783 | -19.71% |

### Riscos e classificação

- **Melhoria não bloqueante**. O controle nativo de INV apresentou aumentos de 5,3% a 18,0%. A maior variação relativa ocorreu em ordem 10, em cerca de 0,17 µs. O aumento de INV em 90×90 foi de 1,48% no programa Akade. DET e SOLVE da AKTRIX também variaram nos lotes curtos. O despacho final da LU é separado e o núcleo das operações anteriores permaneceu intacto. A causa da variação de tempo não foi isolada. Convém repetir em ambiente dedicado antes de concluir que há uma regressão persistente. A classificação considera a ausência de divergência funcional e de um limite de desempenho estabelecido.
- **Limitação numérica**. O formato público Double pode inviabilizar uma fatoração que caberia apenas em long double. Os casos negativos exigem erro explícito. Sistemas mal condicionados podem ter erro direto grande mesmo com pequeno resíduo.
- **Bloqueantes para o aceite**. A política exige o Quality Gate da integração e a revisão técnica independente antes do merge.

### Reprodução

Os registros do runtime usam shape 0, 1 e 2 para densa, triangular e antidiagonal. Operações 3, 4, 8, 15 a 18 correspondem à ordem dos controles acima. Operação 19 mede a fatoração, 20 o reuso e 22 o lote com uma fatoração incluída. total_us inclui o lote inteiro.

```bash
set -eu
dir=$(mktemp -d)
mkdir "$dir/base" "$dir/new"
git archive bd6e6f7 | tar xf - -C "$dir/base"
git archive f9d9db3 | tar xf - -C "$dir/new"
cd "$dir/new"
for v in base new; do
  flags="-I."
  if [ "$v" = base ]; then flags="-I../base -DBASELINE"; fi
  cc -std=c11 -O2 -static -fno-pie -no-pie $flags qa/benchmark-lu.c -lgmp -lm -o "../$v-test"
  /usr/bin/time -f '%M' -o "../$v.rss" taskset -c 2 "../$v-test" >"../$v.csv"
done
(cd ../base && ./build.sh)
./build.sh
taskset -c 2 python3 qa/benchmark-jordan.py ../base/akadec ./akadec >../controls
```

[Amostras da base](evidencias/lu-base.txt) · [Amostras LU](evidencias/lu-benchmark.txt) · [Programas compilados](evidencias/lu-controles.txt) · [Capturas dos testes](evidencias/lu.txt)
