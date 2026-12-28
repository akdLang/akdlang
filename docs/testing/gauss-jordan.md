# Gauss-Jordan · validação e desempenho

A base 14be1af já implementava Gauss com substituição regressiva. A revisão b5a23f2 acrescenta as operações 16 a 18 ao despacho matricial e preserva a seleção anterior das operações de AKTRIX e AKSOLVER. Reutiliza as cópias de trabalho, a validação de finitude e o coletor. A verificação de resíduo agora percorre as colunas de matrizes retangulares. A parametrização do catálogo alimenta o IntelliSense. Não há iteração até convergência.

As [fichas](README.md#gauss-jordan) usam formas canônicas determinadas manualmente, colunas de pivô unitárias, linhas nulas finais e uma segunda redução. Para soluções, o teste prescreve x e constrói b com frações exatas dos valores binários, arredondando para Double. A matriz densa inverte as linhas de (n+1)I + J com J de uns e x de 1 a 90, cuja soma é 4095. O cálculo independente do resíduo usa frações da saída impressa. A classificação abaixo do corte verifica a política numérica. Os erros de compilação e execução são intencionais e devem produzir os diagnósticos especificados.

## Medições

Linux x86-64, GCC 13.3, CPU lógica 2. Compile as duas revisões com ./build.sh e execute na revisão nova `taskset -c 2 python3 qa/benchmark-jordan.py /caminho/base/akadec ./akadec`. O primeiro lote aquece cada variante e mede RSS máximo do processo em KiB com GNU time. Depois são nove lotes de 3000, 400, 70 ou 25 chamadas para n = 10, 30, 60 ou 90. Em AKTRIX são 30 chamadas por lote. O tempo por chamada inclui a parcela amortizada da criação do processo, inicialização, impressão e coleta. O pico inclui o processo inteiro, não isola o espaço temporário do algoritmo. MAD é a mediana dos desvios absolutos da mediana.

A densa é (n+1)I + J. A triangular superior zera os elementos abaixo da diagonal. Para b de 1 a n, a solução densa tem xᵢ = (bᵢ − Σb/(2n+1))/(n+1). A triangular usa substituição regressiva racional independente. O resíduo relativo divide o erro de cada linha por |bᵢ| + Σ|aᵢⱼxⱼ|. A tabela mostra máximos por vetor e tempos em µs. [Amostras e saídas](evidencias/benchmark-jordan.txt).

| Ordem | Matriz | Biblioteca/operação | Base | Nova ± MAD | RSS | Erro x | Resíduo abs. | Relativo |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 10 | triangular | AKSOLVER/SOLVE | 2.844 | 2.763 ± 0.022 | 1036 | 1.11e-16 | 5.55e-16 | 4.67e-17 |
| 10 | triangular | AKSOLVER/GAUSSJORDAN | inédita | 2.814 ± 0.035 | 1036 | 1.11e-16 | 5.55e-16 | 4.67e-17 |
| 10 | densa | AKSOLVER/SOLVE | 2.776 | 2.814 ± 0.017 | 1036 | 3.84e-17 | 4.02e-16 | 2.70e-17 |
| 10 | densa | AKSOLVER/GAUSSJORDAN | inédita | 4.131 ± 0.012 | 1036 | 3.84e-17 | 4.02e-16 | 2.70e-17 |
| 30 | triangular | AKSOLVER/SOLVE | 41.383 | 41.482 ± 0.081 | 1164 | 2.78e-17 | 7.22e-16 | 2.00e-17 |
| 30 | triangular | AKSOLVER/GAUSSJORDAN | inédita | 32.766 ± 0.176 | 1164 | 2.78e-17 | 7.22e-16 | 2.00e-17 |
| 30 | densa | AKSOLVER/SOLVE | 41.486 | 41.481 ± 0.200 | 1164 | 4.74e-17 | 1.48e-15 | 2.67e-17 |
| 30 | densa | AKSOLVER/GAUSSJORDAN | inédita | 64.377 ± 0.245 | 1164 | 4.74e-17 | 1.49e-15 | 2.68e-17 |
| 60 | triangular | AKSOLVER/SOLVE | 277.426 | 276.572 ± 1.549 | 1164 | 1.11e-16 | 3.44e-15 | 3.74e-17 |
| 60 | triangular | AKSOLVER/GAUSSJORDAN | inédita | 193.425 ± 1.275 | 1164 | 1.11e-16 | 3.44e-15 | 3.74e-17 |
| 60 | densa | AKSOLVER/SOLVE | 278.104 | 278.404 ± 2.030 | 1164 | 5.23e-17 | 3.35e-15 | 3.30e-17 |
| 60 | densa | AKSOLVER/GAUSSJORDAN | inédita | 435.844 ± 1.116 | 1164 | 5.23e-17 | 3.35e-15 | 3.30e-17 |
| 90 | triangular | AKSOLVER/SOLVE | 878.832 | 881.229 ± 6.348 | 1292 | 1.11e-16 | 4.77e-15 | 3.18e-17 |
| 90 | triangular | AKSOLVER/GAUSSJORDAN | inédita | 571.564 ± 6.254 | 1292 | 1.11e-16 | 4.77e-15 | 3.18e-17 |
| 90 | densa | AKSOLVER/SOLVE | 879.711 | 881.336 ± 1.235 | 1292 | 5.29e-17 | 4.90e-15 | 3.26e-17 |
| 90 | densa | AKSOLVER/GAUSSJORDAN | inédita | 1378.526 ± 2.127 | 1292 | 5.29e-17 | 4.90e-15 | 3.26e-17 |
| 90 | densa | AKTRIX/DET | 195.708 | 196.142 ± 1.630 | 1164 | n/a | n/a | n/a |
| 90 | densa | AKTRIX/INV | 611.150 | 613.230 ± 5.466 | 2188 | n/a | n/a | n/a |
| 90 | densa | AKTRIX/SOLVE | 206.794 | 204.187 ± 1.251 | 1164 | 6.90e-16 | 6.03e-14 | 9.39e-16 |

DET e INV são controles de tempo sem vetor solução. Para INV o controle compara apenas o primeiro elemento. Todos os controles reproduziram as saídas observadas na base. DET e INV tiveram aumentos de cerca de 0,2% e 0,3%. A maior alta relativa de SOLVE na AKSOLVER foi cerca de 1,1% na densa 10×10. Variações pequenas nessa campanha isolada não permitem atribuição causal. O caminho de Gauss permanece com as mesmas verificações para matrizes quadradas. Em 90×90, Gauss-Jordan percorre mais linhas na densa, enquanto a triangular permite saltar fatores nulos. Os resultados são específicos desta carga.
