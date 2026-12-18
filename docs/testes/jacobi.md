# Jacobi · validação e desempenho

> Registro histórico. Consulte a [correção da normalização, do oráculo e da memória](bug001.md).

A revisão 26ce0f7 parte de 29a736c, que integrou a LU pelo PR #9. [Assinatura, normalizações e limitações](../../AKSOLVER.md#jacobi) · [Catálogo](README.md#jacobi) · [CSV com todas as amostras](evidencias/jacobi.csv)

## Arquitetura e validação

O compilador reconhece cinco argumentos por uma chamada nativa própria. Mantém as referências anteriores na pilha durante a avaliação dos argumentos. MaxIter exige Int. O catálogo alimenta os provedores de autocompletar, ajuda de assinatura e hover. O teste CT-2438 conserva o conjunto anterior de 114 entradas e verifica separadamente a nova assinatura. Não houve alteração de gramática.

O runtime reutiliza a representação de Matrix e Vector, os limites de dimensão, os diagnósticos e o alocador de resultados do GC. Reserva três vetores de n elementos long double na pilha, dois de iteração e um de escalas de referência. A verificação do orçamento de 64 MiB inclui os três vetores e o resultado antes de iniciar. A área temporária sai do escopo sem alocações por atualização. Com long double de 16 bytes são 4320 bytes na ordem 90. Só o resultado novo exige uma alocação no GC. O contador de atualizações é instrumentado apenas no teste C e no benchmark.

A soma compensada é usada no cálculo do passo e do resíduo. Ao detectar cancelamento total ou tolerância inferior a 64 n LDBL_EPSILON, a avaliação do resíduo também recupera o arredondamento dos produtos via fmal. O teste de convergência usa os componentes convertidos a Double sem corromper os buffers internos.

### Casos críticos

- No exemplo, a primeira atualização é (1,4; 18/11; 3). A referência decimal de 80 dígitos e a solução analítica são [1, 2, 3]. O resultado de 22 atualizações teve resíduo absoluto máximo 3,29714 × 10⁻¹² e normalizado 1,02786 × 10⁻¹³. O limite de 21 atualizações produz diagnóstico.
- Para A = [[1,0],[1,1]], B = [1,2] e X0 = [0,0], a primeira atualização simultânea é [1,2]. A segunda é [1,1]. O teste C observa ambos os estados e a contagem, além dos retornos com zero atualizações. Uma atualização sequencial chegaria a [1,1] já no primeiro passo.
- A solução de 3x = 1 não satisfaz Tol = 10⁻²⁰ em Double. Um passo arredondado nulo não basta. Há testes para resíduo subnormal, blocos independentes com escalas até 10²⁰⁰ e 10⁻³⁰⁰, oscilações amortecidas, ciclo exato e sistema invertível divergente.
- O oráculo dos sistemas pequenos usa eliminação direta em Decimal a partir dos coeficientes binários, com 80 dígitos. As densas funcionais usam (n+1)I + J, com J de uns e solução [1,…,n]. Para verificar resíduos dos vetores impressos, frações exatas representam os Double. Nos casos com Bᵢ nulo a referência local positiva já surge em X0 ou no primeiro passo, ou permanece nula. O oráculo usa a escala inicial ou a contribuição de Bⱼ/Aⱼⱼ nas entradas inicialmente nulas dessas fichas.

### Contagem e cobertura

A baseline tem 158 cenários e 2650 verificações. As oito páginas adicionais cobrem 66 programas, um grupo C sob sanitizers e uma verificação dos provedores de editor. Os 1000 ciclos e as asserções internas do grupo C, a repetição da suíte sob estresse e as amostras de tempo não aumentam o total de 2718 verificações em 166 cenários. Os sanitizers cobrem o runtime usado pelo harness C. O código de máquina emitido não é instrumentado diretamente.

| Métrica gcov | Base | Jacobi |
|---|---:|---:|
| Compilador · linhas | 95,65% | 95,85% |
| Compilador · branches | 53,86% | 54,04% |
| Runtime · linhas | 95,97% | 96,34% |
| Runtime · branches | 82,41% | 83,09% |

[Log de cobertura](evidencias/jacobi-cobertura.txt). ANTES e DEPOIS no log medem níveis da suíte na mesma revisão. A tabela compara as revisões usando o nível ampliado e branches tomadas pelo menos uma vez.

## Medições

Na raiz do commit 26ce0f7 execute `taskset -c 2 ./qa/benchmark-jacobi.sh > /tmp/jacobi.csv`. Use Linux x86-64, GCC 13.3 com -O2 e GMP. Ambiente medido em Ubuntu 24.04.5, AMD Ryzen 7 5825U, CPU lógica 2. O script usa o runtime nativo em processo separado por combinação. Cada processo executa um aquecimento e sete amostras com CLOCK_MONOTONIC. A mediana e o desvio absoluto mediano (MAD) estão em µs. O tempo inclui as validações internas e a alocação do vetor, exclui construção do sistema, medição externa do erro e coleta entre chamadas. LU total inclui uma fatoração por solução. LU reuso mede a solução com fatores prontos.

Para todos os métodos, A tem diagonal d e demais coeficientes −1. A solução exata é xᵢ = i + 1 (índice inicial zero), Bᵢ = (d+1)(i+1) − n(n+1)/2. O raio espectral de Jacobi é (n−1)/d. No regime rápido d = 2(n−1), no lento d = n. Jacobi parte de zero, Tol = 10⁻¹⁴ e MaxIter = 10000. Os diretos mantêm suas validações próprias. O critério externo comum exige erro relativo em norma infinita ≤ 10⁻¹¹ e resíduo relativo ≤ 10⁻¹². O erro relativo divide o erro máximo por n. O resíduo relativo usa o máximo por linha de |Ax−B|ᵢ dividido por |Bᵢ| + Σⱼ |Aᵢⱼxⱼ|. As referências externas usam long double.

A tabela apresenta máximos de erros e memória por combinação. O CSV registra zero atualizações para métodos diretos porque não há varreduras de Jacobi. RSS é o máximo do processo em KiB, com bibliotecas e pilha. GC mede apenas seu próprio pico de bytes. A coluna scratch do CSV contabiliza separadamente os três vetores de Jacobi, sem medir áreas externas dos demais métodos. As 280 amostras não incluem aquecimentos.

| n | Regime | Método | µs ± MAD | Passos | Erro abs. | Erro rel. | Res. abs. | Res. rel. | GC bytes | RSS KiB |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 10 | rapida | Gauss | 2.570 ± 0.001 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 1104 | 1792 |
| 10 | rapida | Gauss-Jordan | 3.975 ± 0.020 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 1104 | 1792 |
| 10 | rapida | LU_total | 3.734 ± 0.010 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 4512 | 1920 |
| 10 | rapida | LU_reuso | 0.863 ± 0.000 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 4512 | 1920 |
| 10 | rapida | Jacobi | 43.545 ± 0.009 | 48 | 1.954e-14 | 1.954e-15 | 1.759e-13 | 1.659e-15 | 1104 | 1920 |
| 10 | lenta | Gauss | 2.579 ± 0.019 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 1104 | 1920 |
| 10 | lenta | Gauss-Jordan | 3.975 ± 0.020 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 1104 | 1920 |
| 10 | lenta | LU_total | 3.684 ± 0.011 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 4512 | 1920 |
| 10 | lenta | LU_reuso | 0.853 ± 0.010 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 4512 | 1920 |
| 10 | lenta | Jacobi | 263.043 ± 2.771 | 291 | 2.665e-13 | 2.665e-14 | 2.682e-13 | 2.682e-15 | 1104 | 1920 |
| 30 | rapida | Gauss | 40.423 ± 0.844 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 7984 | 1920 |
| 30 | rapida | Gauss-Jordan | 69.001 ± 6.062 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 7984 | 1920 |
| 30 | rapida | LU_total | 55.600 ± 0.051 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 37312 | 1920 |
| 30 | rapida | LU_reuso | 6.475 ± 0.001 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 37312 | 1920 |
| 30 | rapida | Jacobi | 313.804 ± 2.489 | 49 | 2.842e-14 | 9.474e-16 | 8.313e-13 | 8.504e-16 | 7984 | 1920 |
| 30 | lenta | Gauss | 39.639 ± 0.120 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 7984 | 1920 |
| 30 | lenta | Gauss-Jordan | 62.245 ± 0.071 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 7984 | 1920 |
| 30 | lenta | LU_total | 55.540 ± 0.051 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 37312 | 1920 |
| 30 | lenta | LU_reuso | 6.485 ± 0.031 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 37312 | 1920 |
| 30 | lenta | Jacobi | 5051.339 ± 82.300 | 872 | 2.249e-12 | 7.496e-14 | 2.277e-12 | 2.469e-15 | 7984 | 1920 |
| 60 | rapida | Gauss | 267.540 ± 0.883 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 30304 | 1920 |
| 60 | rapida | Gauss-Jordan | 420.046 ± 0.331 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 30304 | 1920 |
| 60 | rapida | LU_total | 385.915 ± 11.535 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 146512 | 1920 |
| 60 | rapida | LU_reuso | 25.715 ± 0.050 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 146512 | 1920 |
| 60 | rapida | Jacobi | 1143.808 ± 4.657 | 49 | 5.684e-14 | 9.474e-16 | 3.460e-12 | 8.626e-16 | 30304 | 1920 |
| 60 | lenta | Gauss | 268.881 ± 2.248 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 30304 | 1920 |
| 60 | lenta | Gauss-Jordan | 428.329 ± 5.751 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 30304 | 1920 |
| 60 | lenta | LU_total | 375.133 ± 1.685 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 146512 | 1920 |
| 60 | lenta | LU_reuso | 25.674 ± 0.039 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 146512 | 1920 |
| 60 | lenta | Jacobi | 38500.431 ± 47.003 | 1717 | 8.946e-12 | 1.491e-13 | 9.036e-12 | 2.461e-15 | 30304 | 1920 |
| 90 | rapida | Gauss | 848.781 ± 1.596 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 67024 | 1920 |
| 90 | rapida | Gauss-Jordan | 1350.420 ± 12.777 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 67024 | 1920 |
| 90 | rapida | LU_total | 1196.623 ± 14.524 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 327712 | 1920 |
| 90 | rapida | LU_reuso | 56.469 ± 0.111 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 327712 | 1920 |
| 90 | rapida | Jacobi | 2405.903 ± 12.275 | 49 | 8.527e-14 | 9.474e-16 | 7.937e-12 | 8.962e-16 | 67024 | 1920 |
| 90 | lenta | Gauss | 847.716 ± 5.731 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 67024 | 1920 |
| 90 | lenta | Gauss-Jordan | 1361.721 ± 29.961 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 67024 | 1920 |
| 90 | lenta | LU_total | 1255.580 ± 48.038 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 327712 | 1920 |
| 90 | lenta | LU_reuso | 58.164 ± 0.121 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 327712 | 1920 |
| 90 | lenta | Jacobi | 123584.211 ± 163.381 | 2545 | 2.034e-11 | 2.260e-13 | 2.055e-11 | 2.537e-15 | 67024 | 1920 |

Nas densas de ordem 90, Jacobi passou de 49 para 2545 atualizações quando o raio espectral aumentou de 0,5 para 89/90. As medianas foram 2,406 ms e 123,584 ms. Gauss levou cerca de 0,85 ms nos dois regimes. O custo de Jacobi depende do número de atualizações e cada uma percorre uma matriz densa. Esses resultados não cobrem armazenamento esparso, execução paralela ou outras famílias de matrizes.
