# AKFLUX · Validação de Lagrange

A revisão [3bf8225](https://github.com/thiagoalanjs/akade-lang/commit/3bf82257cacfcfb3e108d158f4553297cda3019c) acrescenta 1.361 verificações em 17 cenários às 4.051 anteriores. Consulte [CT-4052 a CT-5412](indice.md#índice-dos-casos), [capturas](evidencias/lagrange.txt) e [integridade](evidencias/SHA256SUMS).

## Protótipo e limites

Antes da integração, o núcleo isolado foi comparado com diferenças divididas de Newton usando Fraction. A repetição no núcleo integrado produziu 712 decisões rápidas, 18 recuperações, um overflow e uma recusa pelo limite de bits. A execução forçou também a via exata para conferir o arredondamento das decisões rápidas. Pico observado de 11.072 bytes vivos solicitados à GMP nessa amostra. [Entradas](evidencias/lagrange-prototype.in) e [repetição](evidencias/lagrange-prototype.out) registram por linha pico, decisão rápida, valor rápido, estado racional (0 sucesso, 1 overflow, 2 limite), valor racional, marca e tempos em µs. Apenas o valor da via bem-sucedida é significativo.

- Limite por consulta de 65.536 fatores escalonados e até 65.280 produtos de base na recuperação. Vetor de trabalho limitado por asserção estática a 8 KiB.
- Com D e N as somas dos termos do denominador e numerador, B e A as respectivas somas de módulos e ε = 64n·2⁻¹¹², exige-se d = |D| − εB positivo. Para v = N/D, a faixa estimada usa raio ε(A + |v|B)/d. Os extremos devem arredondar ao mesmo Double normal seguro. A margem cobre as operações por termo e as somas compensadas de forma conservadora. É uma estimativa em aritmética finita, sem garantia formal universal. Diferença de expoentes superior a 8.000 aciona recuperação.
- Sete racionais GMP em fluxo. A previsão conservadora antes de cada produto acumulado e soma limita cada numerador e denominador a 65.536 bits, até 112 KiB de conteúdo lógico. Uma recusa pode ocorrer mesmo se a simplificação posterior coubesse. Alocador, capacidade reservada, pilha e temporários internos são adicionais. Não é teto de RSS ou de tempo. A GMP usa memória externa ao GC, com liberação explícita e política padrão de falta de memória. Os observadores de alocação só existem no executável de medição.
- A conversão truncada da GMP serve de vizinho inferior em módulo. A comparação racional do ponto médio decide o arredondamento final, inclusive em subnormais, empates e sinais opostos.

## Validação independente

CEN-246 a 257 têm 100 consultas cada, semente 20261215. Newton racional sobre valores binários de entrada e conversão conferida com Decimal a 1.100 dígitos. Comparação textual com 17 dígitos ou diagnóstico de underflow (50 casos). CEN-258 a 262 acrescentam 23 fronteiras, 22 negativos, 9 propriedades, 104 integrações e 3 grupos de asserções sob sanitizers. Os ensaios suplementares abaixo ficam fora da contagem oficial.

[Runge](evidencias/lagrange-runge.csv) usa 1/(1+25x²), 7 tamanhos por malha e 64 consultas por tamanho. O eixo uniforme usa índices inteiros mapeados em [−1,1]. As 896 avaliações coincidiram com Newton decimal a 450 dígitos convertido para Double. Para 256 pontos, o máximo erro absoluto de aproximação foi 7,64·10⁵¹ na malha uniforme e 6,93·10⁻¹⁷ em Chebyshev–Lobatto. Os máximos amostrados da função de Lebesgue foram 4,94·10⁷⁰ e 4,47. O CSV separa erro da aproximação e erro aritmético. A [comparação SciPy](evidencias/lagrange-scipy.csv) encontrou igualdade com a referência racional arredondada em 211 de 700 avaliações da SciPy. Diferenças em ULP estão na última coluna. O oráculo obrigatório continua independente da SciPy.

## Desempenho

Linux x86-64, GCC -O2 estático, afinidade em uma CPU. [1.560 amostras](evidencias/lagrange-bench.csv) com três lotes de aquecimento e 30 medidos por configuração. Mediana e p95 empírico (29º lote ordenado) em µs por chamada.

| Nós | Carga | Mediana | p95 |
|---:|---|---:|---:|
|2|Uniforme|0,071|0,074|
|32|Uniforme|124,23|125,35|
|32|Base direta de controle|1,28|1,31|
|32|Recuperação de zero|321,71|325,75|
|256|Uniforme|7992,11|8209,72|
|256|Nó|0,387|0,388|
|256|Recuperação de zero|25789,76|25857,75|
|256|Consulta adjacente a 0,5|57828,67|58900,40|
|256|Chebyshev|7576,69|7737,68|

A base direta simples é controle de custo em dados regulares até 32 nós, sem as garantias numéricas da API. A via racional pode dominar o tempo. Pico observado de 7.224 bytes GMP nos lotes. [Pares AOT](evidencias/lagrange-pairs.csv) contra a8f48cf em sete cargas anteriores tiveram variação de medianas entre −0,69% e +1,04% nesta execução. [AKFLUX](evidencias/lagrange-flux.csv) e [INTERPLIN](evidencias/lagrange-il.csv) têm séries separadas. Tempos dependem do ambiente.

## Reprodução suplementar

Na raiz, com GMP, GCC e Python 3.11+, use um diretório temporário. A comparação SciPy requer NumPy e SciPy.

```sh
out=$(mktemp -d)
cc -std=c11 -static -O2 qa/benchmark-lagrange.c -lgmp -lm -o "$out/bench"
(cd "$out" && python3 "$OLDPWD/qa/lagrange-prototype.py" "$out/bench")
python3 qa/lagrange-audit.py "$out/bench" "$out"
taskset -c "$(python3 -c 'import os;print(max(os.sched_getaffinity(0)))')" "$out/bench" > "$out/bench.csv"
python3 qa/benchmark-provenance.py /caminho/base/akadec ./akadec
python3 qa/benchmark-akflux.py
cc -std=c11 -O2 -static qa/benchmark-interplin.c -lgmp -lm -o "$out/il"
"$out/il"
```
