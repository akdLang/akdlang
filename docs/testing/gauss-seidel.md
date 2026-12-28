# Gauss-Seidel · integração nativa e validação

Base c8a939e2b812172ba4676bb5821b4fd749e5004f. Commit executado af8caf4bbe61ebb8f45af7bdf06746a79adee423. [Contrato público](../../AKSOLVER.md#gauss-seidel) · [programa](../../examples/gauss-seidel.akdl) · [catálogo](README.md#gauss-seidel).

## Implementação

O compilador usa a mesma convenção de chamada e mantém os operandos na pilha visível ao coletor durante chamadas aninhadas. O runtime seleciona a fonte dos elementos à esquerda da diagonal uma vez por linha. O modo simultâneo lê prev e o sequencial lê next. À direita ambos leem prev. A ordem dos termos de Jacobi foi mantida. Antes de escrever next[i], o runtime compara o novo valor com o estado de duas varreduras atrás nessa posição. A primeira varredura não lê histórico inexistente. Só há troca de buffers e incremento do contador após completar todas as linhas.

O orçamento inclui os três vetores long double, a fila de n bytes e espaço para o resultado. Na ordem 90 são 4.410 bytes auxiliares nesta plataforma. O GC só aloca o vetor de saída. O teste [CT-3000](cenarios/CEN-184.md) cobre o ciclo [1,1] → [−1,−1] → [1,1], mil chamadas, cópia independente e liberação. As asserções em C e no editor só imprimem PASS em caso de sucesso.

## Validação independente

- [CT-2750](cenarios/CEN-172.md) e CT-3000 confirmam [1,1] em uma única varredura de Gauss-Seidel. O estado interno de Jacobi é [1,2], com resíduo [0,1]. A API de Jacobi recusa esse resultado.
- [CEN-175](cenarios/CEN-175.md) usa A = [[1,−1,−1],[−1,1,−2],[−1,2,3]], B = [−1,−2,4] e partida zero. Multiplicação racional confirma J³ = 0 para J = [[0,1,1],[1,0,2],[1/3,−2/3,0]]. Para Gauss-Seidel, a primeira coluna é nula e o bloco restante é [[1,3],[−1/3,−5/3]]. O polinômio característico é λ(λ²+2λ/3−2/3). Os autovalores não nulos são (−1±√7)/3. O raio é 1,2152504 e o erro inicial excita o modo instável. Com Tol = 1e−12 e limite 200, Jacobi devolveu [1,1,1] e Gauss-Seidel acusou MaxIter. A nilpotência exata não exige três varreduras em ponto flutuante, pois 1/3 sofre arredondamento.
- No sentido inverso, diagonal 1 e coeficientes externos 0,75 têm autovalores 2,5 e 0,25 (duplo). Com B constante 2,5, o erro inicial de Jacobi está no modo −1,5 e a execução esgotou 200 passos. Gauss-Seidel convergiu para [1,1,1] com erro máximo abaixo de 3e−12. Esses exemplos impedem concluir superioridade geral de um método.
- [CEN-173](cenarios/CEN-173.md) contém uma campanha nova de 184 programas pareados, separada da revisão externa cujas entradas originais não estavam disponíveis. Há duas orientações por ordem de 2 a 90 e seis variações de escala em 2, 45 e 90. Cada vetor esperado alterna ±1 por substituição direta. Cada equação interna cancela dois termos opostos e a extremidade forçada vale 1. A partida vale 1e100 em cada posição. Cada programa compara literalmente as duas saídas com o gabarito. As triangulares inferiores exigem apenas um passo sequencial. Os outros três casos do cenário são fixtures pequenas.
- [CEN-177](cenarios/CEN-177.md) revalida BUG-AKSOLVER-001. Com partida [1e100,1e30,0], limites 1 e 2 falham, 3 e 100 produzem [1,−1,1] com resíduo racional zero. Permanecem os 13 testes originais. [Comparação histórica](evidencias/gauss-seidel-jacobi.txt) inclui os 78 casos da suíte ampliada de Jacobi e do defeito nas duas revisões. Entradas, fase, código e stdout coincidiram integralmente. Em stderr foi normalizado apenas o diretório temporário aleatório antes da comparação.
- A referência geral usa eliminação direta Decimal com 80 dígitos ou solução analítica. O oráculo mede resíduos sobre os valores lidos com frações exatas. Para linhas com termo independente e produtos analíticos todos nulos usa a soma dos módulos dos coeficientes como escala absoluta. As demais usam |Bᵢ| + Σ|Aᵢⱼ yⱼ|. Os testes de blocos também impõem limites absolutos nas componentes nulas. O ponto inicial não define a tolerância do oráculo.
- Em ensaio exploratório com diagonais 100 e demais entradas ±99, número de condição em norma ∞ igual a 199, Tol = 1e−12 resultou em erros de aproximadamente 9,61e−11 e 9,71e−11. A exigência independente de 2e−11 foi mantida. Os dois casos novos pedem Tol = 1e−14, com erros abaixo de 1e−12. A tolerância de parada não limita diretamente o erro na solução. A limitação de acoplamento unilateral e o tratamento de blocos de Jacobi permanecem válidos.

## Reprodução

Execute na raiz com as dependências do projeto instaladas. O diretório de saída do Quality Gate precisa ser novo. Use a revisão que inclui o catálogo para validar as contagens.

```sh
./build.sh
./akadec examples/gauss-seidel.akd -o /tmp/gs-demo
/tmp/gs-demo
taskset -c 2 ./qa/benchmark-gauss-seidel.sh > /tmp/gs.csv
bash .github/qa/executar.sh c8a939e /tmp/gs-gate
(cd docs/testes/evidencias && sha256sum --quiet -c SHA256SUMS)
```

A execução ampliada em af8caf4 aprovou 2.837 casos. A cobertura local de linhas e branches passou de 95,85% e 54,04% para 95,88% e 54,12% no compilador e de 96,46% e 83,30% para 96,50% e 83,48% no runtime. [Sanitizers](evidencias/gauss-seidel-sanitizers.txt) · [Editor](evidencias/gauss-seidel-editor.txt) · [Capturas](evidencias/gauss-seidel.txt).

## Benchmark

[CSV completo](evidencias/gauss-seidel.csv) · Ubuntu 24.04.5 LTS, Linux 7.0.0-44-generic, Ryzen 7 5825U, CPU lógica 2, GCC 13.3.0, C11 estático -O2, relógio monotônico. O script usa o mesmo programa C ampliado de Jacobi para evitar divergência de metodologia. Cada combinação roda em processo separado, com um aquecimento excluído e sete amostras. São 48 combinações e 336 medições.

A tem diagonal d e demais entradas −1. d = 2(n−1) no regime rápido e n no lento. Bᵢ = (d+1)i − n(n+1)/2 para i de 1 a n. Assim xᵢ = i é referência exata. A partida é zero, Tol = 1e−14 e MaxIter = 10.000 para ambos os iterativos. Os diretos usam seus controles próprios. LU_total inclui fatoração e solução. LU_reuso cronometra apenas a solução com fatores retidos. A conferência independente e a coleta após cada chamada ficam fora do tempo.

Mediana e desvio absoluto mediano (MAD) em µs. Erros máximos em norma ∞ e divididos por n. Resíduos máximos em módulo e relativos por linha. GC e área auxiliar dos iterativos em bytes, RSS do processo em KiB. Zero na coluna auxiliar dos diretos indica que o contador é exclusivo dos iterativos. RSS inclui o processo e tem granularidade limitada. As comparações são específicas desta carga e desta máquina.

| n | Regime | Método | Mediana | MAD | Passos | Erro | Erro rel. | Resíduo | Res. rel. | GC | Aux. iter. | RSS |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 10 | rapida | Gauss | 2.533 | 0.020 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 1104 | 0 | 1792 |
| 10 | rapida | Gauss-Jordan | 3.955 | 0.060 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 1104 | 0 | 1792 |
| 10 | rapida | LU_total | 3.624 | 0.010 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 4512 | 0 | 1920 |
| 10 | rapida | LU_reuso | 0.841 | 0.010 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 4512 | 0 | 1920 |
| 10 | rapida | Jacobi | 44.302 | 0.040 | 48 | 1.954e-14 | 1.954e-15 | 1.759e-13 | 1.659e-15 | 1104 | 490 | 1920 |
| 10 | rapida | Gauss-Seidel | 26.711 | 0.060 | 28 | 4.885e-15 | 4.885e-16 | 6.284e-14 | 5.818e-16 | 1104 | 490 | 1920 |
| 10 | lenta | Gauss | 2.523 | 0.000 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 1104 | 0 | 1920 |
| 10 | lenta | Gauss-Jordan | 3.904 | 0.049 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 1104 | 0 | 1920 |
| 10 | lenta | LU_total | 3.645 | 0.011 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 4512 | 0 | 1920 |
| 10 | lenta | LU_reuso | 0.841 | 0.010 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 4512 | 0 | 1920 |
| 10 | lenta | Jacobi | 264.934 | 0.161 | 291 | 2.665e-13 | 2.665e-14 | 2.682e-13 | 2.682e-15 | 1104 | 490 | 1920 |
| 10 | lenta | Gauss-Seidel | 140.786 | 0.079 | 153 | 1.303e-13 | 1.303e-14 | 2.440e-13 | 2.260e-15 | 1104 | 490 | 1920 |
| 30 | rapida | Gauss | 39.577 | 0.090 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 7984 | 0 | 1920 |
| 30 | rapida | Gauss-Jordan | 61.003 | 0.702 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 7984 | 0 | 1920 |
| 30 | rapida | LU_total | 55.135 | 0.130 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 37312 | 0 | 1920 |
| 30 | rapida | LU_reuso | 6.408 | 0.021 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 37312 | 0 | 1920 |
| 30 | rapida | Jacobi | 320.539 | 1.662 | 49 | 2.842e-14 | 9.474e-16 | 8.313e-13 | 8.504e-16 | 7984 | 1470 | 1920 |
| 30 | rapida | Gauss-Seidel | 186.791 | 0.470 | 29 | 6.106e-15 | 2.035e-16 | 2.396e-13 | 2.582e-16 | 7984 | 1470 | 1920 |
| 30 | lenta | Gauss | 39.767 | 0.060 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 7984 | 0 | 1920 |
| 30 | lenta | Gauss-Jordan | 62.023 | 0.079 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 7984 | 0 | 1920 |
| 30 | lenta | LU_total | 55.766 | 0.130 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 37312 | 0 | 1920 |
| 30 | lenta | LU_reuso | 6.447 | 0.010 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 37312 | 0 | 1920 |
| 30 | lenta | Jacobi | 5060.937 | 16.480 | 872 | 2.249e-12 | 7.496e-14 | 2.277e-12 | 2.469e-15 | 7984 | 1470 | 1920 |
| 30 | lenta | Gauss-Seidel | 2624.395 | 13.225 | 453 | 1.164e-12 | 3.880e-14 | 2.275e-12 | 2.452e-15 | 7984 | 1470 | 1920 |
| 60 | rapida | Gauss | 265.464 | 0.701 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 30304 | 0 | 1920 |
| 60 | rapida | Gauss-Jordan | 425.413 | 6.207 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 30304 | 0 | 1920 |
| 60 | rapida | LU_total | 363.139 | 1.491 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 146512 | 0 | 1920 |
| 60 | rapida | LU_reuso | 24.879 | 0.021 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 146512 | 0 | 1920 |
| 60 | rapida | Jacobi | 1151.943 | 3.344 | 49 | 5.684e-14 | 9.474e-16 | 3.460e-12 | 8.626e-16 | 30304 | 2940 | 1920 |
| 60 | rapida | Gauss-Seidel | 699.237 | 2.463 | 29 | 1.343e-14 | 2.239e-16 | 1.087e-12 | 2.971e-16 | 30304 | 2940 | 1920 |
| 60 | lenta | Gauss | 267.366 | 1.211 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 30304 | 0 | 1920 |
| 60 | lenta | Gauss-Jordan | 419.697 | 1.002 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 30304 | 0 | 1920 |
| 60 | lenta | LU_total | 371.930 | 1.992 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 146512 | 0 | 1920 |
| 60 | lenta | LU_reuso | 25.420 | 0.020 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 146512 | 0 | 1920 |
| 60 | lenta | Jacobi | 37996.554 | 36.053 | 1717 | 8.946e-12 | 1.491e-13 | 9.036e-12 | 2.461e-15 | 30304 | 2940 | 1920 |
| 60 | lenta | Gauss-Seidel | 19910.256 | 87.004 | 891 | 4.439e-12 | 7.398e-14 | 8.785e-12 | 2.402e-15 | 30304 | 2940 | 1920 |
| 90 | rapida | Gauss | 853.004 | 4.094 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 67024 | 0 | 1920 |
| 90 | rapida | Gauss-Jordan | 1352.869 | 6.858 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 67024 | 0 | 1920 |
| 90 | rapida | LU_total | 1188.153 | 3.955 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 327712 | 0 | 1920 |
| 90 | rapida | LU_reuso | 57.488 | 0.300 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 327712 | 0 | 1920 |
| 90 | rapida | Jacobi | 2475.634 | 4.505 | 49 | 8.527e-14 | 9.474e-16 | 7.937e-12 | 8.962e-16 | 67024 | 4410 | 1920 |
| 90 | rapida | Gauss-Seidel | 1492.014 | 3.153 | 29 | 2.076e-14 | 2.307e-16 | 2.655e-12 | 3.242e-16 | 67024 | 4410 | 1920 |
| 90 | lenta | Gauss | 847.268 | 2.254 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 67024 | 0 | 1920 |
| 90 | lenta | Gauss-Jordan | 1334.798 | 4.236 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 67024 | 0 | 1920 |
| 90 | lenta | LU_total | 1191.377 | 6.558 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 327712 | 0 | 1920 |
| 90 | lenta | LU_reuso | 57.598 | 0.100 | — | 0.000e+00 | 0.000e+00 | 0.000e+00 | 0.000e+00 | 327712 | 0 | 1920 |
| 90 | lenta | Jacobi | 121570.105 | 196.956 | 2545 | 2.034e-11 | 2.260e-13 | 2.055e-11 | 2.537e-15 | 67024 | 4410 | 1920 |
| 90 | lenta | Gauss-Seidel | 63293.145 | 45.434 | 1320 | 1.006e-11 | 1.117e-13 | 1.997e-11 | 2.439e-15 | 67024 | 4410 | 1920 |


## Condicionamento e erro direto

[CT-2746 e CT-2747](cenarios/CEN-171.md#ct-2746) executam as duas tolerâncias em cada programa desde a860010. A primeira chamada preserva o teste anterior. A segunda mede o efeito de uma tolerância menos estrita. A saída de 1e−12 excede o alvo de erro direto de 2e−11 em ambos os sistemas. Esse alvo continua obrigatório na primeira chamada.

| CT | Tol | Erro direto ∞ | Resíduo ∞ | Resíduo normalizado máximo | Limite derivado |
|---|---:|---:|---:|---:|---:|
| CT-2746 | 1e-14 | 9.632294962e-13 | 1.930455795e-12 | 4.850391445e-15 | 3.980000000e-12 |
| CT-2746 | 1e-12 | 9.611067497e-11 | 1.912615621e-10 | 4.805566888e-13 | 3.980000001e-10 |
| CT-2747 | 1e-14 | 9.725553696e-13 | 1.939781669e-12 | 4.873823288e-15 | 3.980000000e-12 |
| CT-2747 | 1e-12 | 9.704992365e-11 | 1.931350635e-10 | 4.852639786e-13 | 3.980000001e-10 |

As duas chamadas exigem resíduo normalizado por linha ≤ t, com t igual à Tol de cada chamada. O oráculo usa frações sobre a saída Double. Como ‖A⁻¹‖∞ = 1, ‖A‖∞ = ‖B‖∞ = 199 e ‖x*‖∞ = 1, o erro direto E satisfaz E ≤ R = ‖Ax−B‖∞ ≤ t(398+199E). Logo E ≤ R ≤ 398t/(1−199t). Para 1e−14 também vale o critério original de 2e−11 por componente (absoluto e relativo). O limite analítico é específico destas matrizes.
