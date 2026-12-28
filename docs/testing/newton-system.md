# Newton multivariável · relatório técnico

[Contrato e limitações](../../AKSOLVER.md#sistemas-não-lineares) · [Exemplo](../../examples/nonlinear-system.akdl) · [Catálogo](README.md#newton-multivariável) · [Capturas individuais](evidencias/newton-system.txt)

Base b420f5c6cc16d4f13cee0c362709fbb9cc8402ac. Revisão executada 76f80a242a1c5432a31c05a1dc224b9c523a617a. Linux x86-64, Ubuntu 24.04.5 LTS, kernel 7.0.0-44-generic, Ryzen 7 5825U, GCC 13.3.0.

## Integração

O compilador resolve o literal na tabela de funções e valida a assinatura antes de gerar código. A ponte comum recebe um argumento SysV em RDI, empilha o valor para a convenção Akade e devolve RAX. O callback vetorial recebe uma referência, enquanto os escalares recebem os bits de Double. A validação de tipos permanece separada. Não houve extensão de gramática, dependência nova ou busca de símbolos em execução.

O runtime mantém a Jacobiana original e a cópia transformada pelo núcleo de Gauss. A eliminação com pivotamento parcial compartilha o código de Fcc_SOLVE e recebe escalas das colunas originais. Fcc_SOLVE preserva seus diagnósticos. O sistema linear auxiliar singular ou inseguro produz diagnóstico específico da Jacobiana, sem inferir que o problema não linear seja incompatível. Tanto o resíduo linear antes da atualização quanto os resíduos das equações após arredondamento são verificados. O custo por atualização é O(n³ + n C_F), onde C_F inclui o custo de um callback vetorial e suas cópias. O espaço próprio é O(n²).

## Verificação matemática

- Para F = (x²+y²−25, x−y−1), substituição de x=y+1 dá 2(y−3)(y+4)=0. [CT-3015 e CT-3016](cenarios/CEN-189.md) retornaram [4,3] e [−3,−4], ambos com resíduos [0,0]. Em [3,2] a Jacobiana analítica é [[6,4],[1,−1]]. A correção inicial analítica é [1.2,1.2]. O limite de um passo gera diagnóstico, sem devolver a aproximação intermediária.
- [CEN-194](cenarios/CEN-194.md) compara as quatro entradas numéricas com as derivadas exatas com erro absoluto inferior a 1e−8. [CEN-206](cenarios/CEN-206.md) mede cinco atualizações, 26 amostras, cinco Jacobianas e cinco resoluções para [3,2]. A partida exata requer apenas uma amostra. A contagem do solver exclui a chamada extra do programa de teste que imprime F no vetor devolvido.
- As referências para √2 e ln(2) usam Decimal com 80 dígitos, convertidas a Double para a comparação. As demais incluem soluções analíticas, π da biblioteca matemática de Python e uma verificação cruzada com Gauss e LU. A verificação de F(y) por componente repete o callback Akade. O vetor esperado e a Jacobiana analítica são referências externas a esse cálculo.
- [CEN-198](cenarios/CEN-198.md) cobre pivô inseguro, dependência e incompatibilidade. [CEN-201](cenarios/CEN-201.md) cobre violações nas duas direções e uma função não diferenciável. [CEN-203](cenarios/CEN-203.md) explicita os vetores completos de ordens 10, 30, 60 e 90. O ensaio de dimensão 91 deve falhar.
- A tolerância absoluta por equação pressupõe que o autor escalonou F nas unidades adequadas. O piso unitário na variação evita o denominador que encolhe com componentes nulas. Não há normalização histórica por X0. A limitação TECH-004 dos outros métodos permanece fora do escopo.

## Memória e segurança

Uma área privada por chamada contém o cabeçalho, duas matrizes e oito vetores long double. A dimensão máxima é verificada antes da aritmética de tamanhos. A área é debitada do orçamento matricial compartilhado inclusive durante chamadas aninhadas. A liberação ocorre ao retornar ou no caminho fatal de erro. A contagem de payload do GC é separada dessa reserva privada. Cada amostra cria uma cópia do argumento, protegida por raiz explícita até a inspeção do retorno. Os elementos são copiados antes de um novo ponto de coleta. Um callback pode alocar outros objetos e o registro de alocações pode mudar de endereço durante a chamada.

[Sanitizers](evidencias/newton-system-sanitizers.txt) cobrem o runtime C com ASan, UBSan e detecção de vazamentos habilitada. O teste C força coleta dentro do callback com raiz explícita e verifica o saldo em mil resoluções. A ponte e as instruções de máquina emitidas pelo akadec não são instrumentadas por esses sanitizers. A suíte nativa cobre a ponte com GC normal e sob estresse. [CT-3077](cenarios/CEN-207.md) executa mil resoluções e altera a cópia para conferir independência. [Log do exemplo](evidencias/newton-system-example.txt) inclui dois vetores vivos antes da limpeza final. [Integração com o editor](evidencias/newton-system-editor.txt) usa provedores simulados de VS Code.

## Regressão e reprodução

A captura da revisão de código aprovou 2.912 verificações ampliadas. A comparação das primeiras 2.837 com a base encontrou os mesmos casos, fontes, dados, expectativas, códigos de saída, fases e stdout. Em stderr só foi normalizado o nome aleatório do diretório temporário akd-qa. No compilador as coberturas de linhas e branches passaram de 95,88% e 54,12% para 96,23% e 54,38%. No runtime passaram de 96,50% e 83,48% para 96,86% e 83,83%.

Execute na raiz da revisão com o catálogo atualizado e com um novo diretório para o Quality Gate.

```sh
./build.sh
./akadec examples/nonlinear-system.akd -o /tmp/newton-demo
AKADE_GC_STRESS=1 AKADE_GC_STATS=1 /tmp/newton-demo
taskset -c 2 ./qa/benchmark-newton-system.sh > /tmp/newton-system.csv
bash .github/qa/executar.sh b420f5c /tmp/newton-system-gate
(cd docs/testes/evidencias && sha256sum --quiet -c SHA256SUMS)
```

## Desempenho do núcleo C

[CSV integral com resíduos por equação](evidencias/newton-system.csv) · [Programa C](../../qa/benchmark-newton-system.c) · [Executor](../../qa/benchmark-newton-system.sh)

São oito dimensões e dois sistemas separáveis com Jacobiana armazenada em formato denso. Cada componente inicia em 3. Para raiz simples usa-se xᵢ²−4 com alvo 2, para raiz dupla (xᵢ−1)² com alvo 1. Tol = 1e−12, MaxIter = 100. Um processo por combinação, uma execução de aquecimento excluída e sete amostras cronometradas. CPU lógica 2, C11 estático -O2 e relógio monotônico. A referência de resíduo usa long double e, no caso simples, (xᵢ−2)(xᵢ+2). O erro direto máximo em norma infinita é dividido pela norma da solução exata para obter o relativo.

As medições usam um callback C com alocação de Vector. O tempo de avaliação inclui cópia, callback, verificação e eventual GC. A coluna J desconta as avaliações das perturbações. A coluna linear inclui preparação, Gauss e conferência do resíduo linear. O total inclui instrumentação e trabalho adicional. Essas medições não incluem compilação nem custo da ponte de um programa Akade arbitrário. A instrumentação pesa especialmente em ordens pequenas. As medianas separadas não precisam somar a mediana total.

Tempos em µs, dispersão pelo desvio absoluto mediano (MAD). k é o número de atualizações, também igual ao de Jacobianas e de resoluções lineares. N conta avaliações. GC é o máximo de payload gerenciado, área é a reserva privada, ambos em bytes. RSS em KiB é o máximo do processo, incluindo aquecimento. A última coluna traz o maior módulo do resíduo das sete amostras.

| n | Raiz | Total | MAD | Avaliações | J | Linear | k | N | GC | Área | RSS | Máx. resíduo |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | simples | 3.304 | 0.021 | 1.802 | 0.580 | 0.231 | 5 | 16 | 816 | 224 | 1792 | 0.0000e+00 |
| 1 | dupla | 25.537 | 0.040 | 13.954 | 4.737 | 1.883 | 41 | 124 | 6000 | 224 | 1792 | 8.2718e-25 |
| 2 | simples | 5.526 | 0.020 | 3.062 | 1.202 | 0.430 | 5 | 26 | 1728 | 448 | 1792 | 0.0000e+00 |
| 2 | dupla | 52.997 | 1.122 | 33.135 | 9.907 | 3.493 | 41 | 206 | 8256 | 448 | 1792 | 8.2718e-25 |
| 3 | simples | 8.218 | 0.050 | 4.383 | 1.981 | 0.772 | 5 | 36 | 2960 | 736 | 1792 | 0.0000e+00 |
| 3 | dupla | 84.730 | 0.601 | 53.738 | 16.248 | 6.277 | 41 | 288 | 10320 | 736 | 1792 | 8.2718e-25 |
| 4 | simples | 12.063 | 0.080 | 6.016 | 2.915 | 1.241 | 5 | 46 | 4512 | 1088 | 1792 | 0.0000e+00 |
| 4 | dupla | 108.916 | 0.230 | 63.931 | 23.623 | 10.093 | 41 | 370 | 12384 | 1088 | 1792 | 8.2718e-25 |
| 10 | simples | 39.432 | 0.040 | 15.945 | 11.440 | 8.970 | 5 | 106 | 20544 | 4544 | 1792 | 0.0000e+00 |
| 10 | dupla | 364.809 | 0.891 | 176.715 | 94.166 | 73.338 | 41 | 862 | 24768 | 4544 | 1792 | 8.2718e-25 |
| 30 | simples | 334.597 | 0.781 | 85.069 | 77.962 | 164.225 | 5 | 306 | 66048 | 32704 | 1792 | 0.0000e+00 |
| 30 | dupla | 2809.935 | 15.206 | 723.736 | 652.908 | 1385.925 | 41 | 2502 | 66048 | 32704 | 1792 | 8.2718e-25 |
| 60 | simples | 1764.280 | 6.117 | 254.784 | 290.619 | 1202.470 | 5 | 606 | 127968 | 122944 | 1792 | 0.0000e+00 |
| 60 | dupla | 15354.896 | 715.693 | 2220.279 | 2583.363 | 10442.433 | 41 | 4962 | 127968 | 122944 | 1792 | 8.2718e-25 |
| 90 | simples | 5054.928 | 35.808 | 484.663 | 648.463 | 3882.638 | 5 | 906 | 189888 | 270784 | 1792 | 0.0000e+00 |
| 90 | dupla | 42057.136 | 191.735 | 4234.270 | 5394.207 | 32262.464 | 41 | 7422 | 189888 | 270784 | 1792 | 8.2718e-25 |
