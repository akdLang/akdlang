# AKSOLVER — raízes reais, sistemas lineares e não lineares

A biblioteca resolve [sistemas não lineares](#sistemas-não-lineares) com Newton multivariável, resolve [sistemas lineares](#sistemas-lineares) e encontra zeros reais de uma função de uma variável. Use uma função determinística, contínua na região pesquisada e, para Newton, diferenciável perto da raiz.

## Uso

```akdlang
CALL_LIB AKSOLVER;
Double Fcc_F(Double $VR_X) ::
    ret $VR_X * $VR_X - 2;
::EFcc
Int Fcc_MAIN () ::
    Psh >> Fcc_NEWTON("Fcc_F", 1, 1e-12, 50) \L;
    Psh >> Fcc_BISECTION("Fcc_F", 0, 2, 1e-12, 100) \L;
    Psh >> Fcc_SECANT("Fcc_F", 0, 2, 1e-12, 100) \L;
    ret 0;
::EFcc
```

Compile o [exemplo](examples/aksolver.akdl) e habilite as estatísticas opcionais em stderr.

```sh
./akdlangc examples/aksolver.akdl -o /tmp/aksolver
AKDLANG_SOLVER_STATS=1 /tmp/aksolver
```

| Chamada | Parâmetros | Retorno |
|---|---|---|
| Fcc_NEWTON(nome, x0, tol, limite) | estimativa inicial x0 | Double |
| Fcc_BISECTION(nome, a, b, tol, limite) | extremos ordenados a < b | Double |
| Fcc_SECANT(nome, x0, x1, tol, limite) | duas estimativas distintas, em qualquer ordem | Double |

Para os métodos escalares, o nome deve ser uma string literal que identifica uma função akdLang Double(Double). Para usar AKMATH, escreva uma função que chame a operação desejada. Pontos e tolerância são convertidos para Double e devem ser finitos. A tolerância absoluta deve ser positiva. O limite é Int de 1 a 100.000. A importação da AKFLUX é dispensável.

## Matemática e critérios de parada

Newton calcula x seguinte = x − f(x)/D. D é a diferença entre f(x+h) e f(x−h) dividida pela distância entre os pontos representados. O passo h = ε^(1/3) × max(1, |x|), com ε de Double, equilibra truncamento de segunda ordem e arredondamento para funções suaves em escala adequada. Se a diferença entre as amostras for no máximo 8ε vezes a maior magnitude delas, a inclinação é considerada não confiável. Esse teste relativo evita rejeitar automaticamente funções reescaladas. A convergência pode ser lenta perto de raízes múltiplas.

Newton aceita o candidato quando o módulo da correção e o módulo do novo resíduo são ambos ≤ tol. Se o candidato arredonda para x, exige os mesmos dois critérios. Caso contrário informa estagnação. Também rejeita ciclos de período dois sem convergência e oito aumentos consecutivos do módulo do resíduo. Esta última heurística pode interromper trajetórias que depois se recuperariam. Tente outra estimativa ou um intervalo com troca de sinal.

A bisseção avalia os extremos e exige sinais opostos se nenhum for zero. Compara sinais diretamente para evitar overflow ou underflow no produto. A cada passo mantém a metade com troca de sinal. Aceita o ponto médio se o módulo do resíduo e a maior distância do ponto aos extremos forem ≤ tol. Interrompe se o ponto médio arredonda para um extremo sem resolver a raiz. Uma raiz de multiplicidade par pode não mudar o sinal.

### Secante

A [secante](examples/secant.akdl) estima a inclinação pelos dois últimos pontos. Para a e b com valores fa e fb, calcula b − fb × (b − a)/(fb − fa). A implementação usa a forma equivalente ancorada no ponto de menor resíduo, com intermediários long double. Depois das duas amostras iniciais, cada passo precisa de no máximo uma nova avaliação. Para raízes simples e estimativas suficientemente próximas, a ordem de convergência típica é aproximadamente 1,618.

As estimativas podem ter valores de função com o mesmo sinal. A secante pode sair do intervalo inicial, atingir uma singularidade ou convergir para outra raiz. Escolha pontos próximos da raiz desejada, com valores de função bem distintos. Se houver um intervalo contínuo com troca de sinal e for importante permanecer nele, prefira a bisseção.

A secante exige resíduo absoluto e correção absoluta ≤ tol, salvo zero calculado. Rejeita estimativas iguais, diferença entre amostras ≤ 8ε × max(|fa|, |fb|), candidato fora da faixa, arredondamento de candidato não nulo para zero, estagnação sem convergência, retorno ao penúltimo ponto e oito aumentos consecutivos do resíduo absoluto. As salvaguardas são conservadoras e podem rejeitar trajetórias recuperáveis. Uma correção pequena não garante erro pequeno na raiz, especialmente com raízes múltiplas.

Nos três métodos, um valor calculado de f igual a zero permite retorno imediato, inclusive no início. Um zero em Double pode resultar de arredondamento. O erro no argumento e o resíduo têm escalas diferentes. Normalize a função quando necessário. Convergência numérica não prova existência nem unicidade. Na bisseção, a garantia de existência depende da continuidade e de sinais corretos. Uma descontinuidade pode simular troca de sinal. Newton pode sair do domínio, inclusive ao amostrar x±h.

## Implementação e diagnósticos

O compilador resolve o nome pela tabela de assinaturas e gera a mesma ponte SysV da AKFLUX, com argumento empilhado para akdLang e retorno em RAX. O sexto argumento nativo transporta a tolerância da bisseção ou da secante em R9. A gramática permanece intacta. Arquivos .akdl implementam as funções do usuário e exemplos. A linguagem atual não oferece parâmetros funcionais genéricos para encaminhar o callback. O runtime C permite compartilhar a diferença central, controlar o ambiente de ponto flutuante, usar long double em intermediários e preservar a localização de erros. Nenhum objeto gerenciado adicional é necessário para o método. O GC conservador percorre também os quadros intermediários e pode reter raízes temporárias.

Assinaturas inválidas, aridade, tipos e importações incorretas geram erro de compilação. O runtime encerra com código 2 e diagnóstico AKD_RUNTIME para parâmetros inválidos, amostras NaN ou infinitas, passo não representável, derivada mal condicionada, intervalo inválido, estagnação, divergência ou limite esgotado. Um candidato fora de Double ou arredondado de não zero para zero é rejeitado. Uma amostra zero com FE_UNDERFLOW ativo também é rejeitada. O indicador pode refletir outra operação do callback ou ser limpo por uma chamada interna. Não há rastreamento completo de perdas de precisão dentro da função.

AKFLUX e AKSOLVER compartilham até 1.000.001 avaliações e profundidade 32 por chamada externa. O orçamento inclui callbacks aninhados e não controla laços arbitrários dentro de uma avaliação. Cada método usa espaço auxiliar constante por nível. As estatísticas da chamada externa de AKSOLVER registram iterações e avaliações, incluindo as avaliações aninhadas.

## Validação

Base develop 6d092a2. Execuções isoladas de medir-cobertura.sh, testar-ferramentas.sh e testar-memoria-sanitizada.sh. A regressão e a suíte ampliada também passaram com o binário otimizado em modo AKDLANG_GC_STRESS=1. Repetições não entram no total.

| Verificações aprovadas | Base | AKSOLVER |
|---|---:|---:|
| Regressão | 40 | 40 |
| Ampliada | 2296 | 2330 |
| Diagnósticos, ferramentas, snippets | 69 | 69 |
| Memória normal e estresse | 36 | 38 |
| Grupos sanitizados | 8 | 9 |
| Total | 2449 | 2486 |

Zero falhas e zero ignorados nas campanhas finais. ASan, UBSan e LeakSanitizer passaram no harness C com callbacks nativos e raízes simuladas. Não instrumentaram o código de máquina gerado, GMP ou libc. Os testes de integração executaram ELFs nativos com callbacks que alocam matrizes. Em estresse, a secante recuperou 4.499 de 4.501 objetos, preservando a matriz do chamador. Os testes Node simulam APIs do editor.

| gcov | Base | AKSOLVER |
|---|---:|---:|
| Linhas do compilador | 95,56% | 95,56% |
| Branches do compilador | 53,62% | 53,62% |
| Linhas do runtime | 92,80% | 93,22% |
| Branches do runtime | 80,19% | 80,65% |

Branches usam Taken at least once. A suíte de precisão usa tolerância relativa 2e−14 e absoluta 1e−300 para as respostas comparadas. O benchmark usa critérios próprios.

## Precisão e desempenho

Execute `python3 qa/benchmark-aksolver.py > /tmp/aksolver.csv`. O [CSV registrado](qa-results/aksolver-benchmark.csv) inclui os tempos brutos. Ambiente Ubuntu 24.04.4 LTS, Linux x86-64, Ryzen 7 5825U, GCC/G++ 13.3.0. build.sh usa C11 e C++17 com -O2 e ligação estática. O compilador AOT gera diretamente o código x86-64.

Cada cenário usa tol=1e−12 e 100 iterações máximas. Estimativas e intervalos foram 1 e [0,2] para x²−2, 3 e [3,4] para seno, 1 e [0,1] para exp(x)−2, 2 e [1,4] para ln(x)−1. A secante usa os mesmos extremos da bisseção como estimativas. Uma execução separada por cenário coleta contadores. Os lotes cronometrados repetem 10.000 resoluções e verificam a última resposta contra essa execução. Foram dois aquecimentos e 15 medições intercaladas com semente 7 por cenário. O tempo de parede inclui inicialização, laço e saída. Exclui compilação e validação. Os quartis mostram a variação entre lotes.

| Função | Método | Iterações / avaliações | Erro absoluto | Erro relativo | Resíduo absoluto | Mediana ms [Q1–Q3] |
|---|---|---:|---:|---:|---:|---:|
| x²−2 | Newton | 6 / 19 | 2,22e-16 | 1,57e-16 | 4,44e-16 | 17,56 [17,43–17,81] |
| x²−2 | Bisseção | 42 / 44 | 2,16e-13 | 1,53e-13 | 6,11e-13 | 38,55 [38,32–38,63] |
| x²−2 | Secante | 8 / 10 | 2,22e-16 | 1,57e-16 | 4,44e-16 | 11,62 [11,55–11,75] |
| seno | Newton | 4 / 12 | 0 | 0 | 1,22e-16 | 12,37 [12,26–12,59] |
| seno | Bisseção | 40 / 42 | 5,79e-13 | 1,84e-13 | 5,79e-13 | 39,32 [38,73–39,79] |
| seno | Secante | 5 / 7 | 0 | 0 | 1,22e-16 | 8,51 [8,34–8,63] |
| exp(x)−2 | Newton | 5 / 16 | 0 | 0 | 0 | 15,69 [15,62–15,90] |
| exp(x)−2 | Bisseção | 41 / 43 | 2,82e-13 | 4,07e-13 | 5,65e-13 | 39,08 [38,51–39,22] |
| exp(x)−2 | Secante | 7 / 9 | 1,11e-16 | 1,6e-16 | 0 | 10,86 [10,73–11,15] |
| ln(x)−1 | Newton | 5 / 16 | 4,44e-16 | 1,63e-16 | 0 | 16,19 [16,10–16,42] |
| ln(x)−1 | Bisseção | 42 / 44 | 1,6e-13 | 5,9e-14 | 5,91e-14 | 40,22 [39,95–40,56] |
| ln(x)−1 | Secante | 7 / 9 | 4,44e-16 | 1,63e-16 | 0 | 10,99 [10,78–11,14] |

Os erros usam referências Double de Python math para √2, π, ln(2) e e. Zero indica igualdade na precisão usada. O resíduo é recalculado em Python. Os resultados dependem da função, da estimativa e do ambiente.

Nestes quatro cenários a secante usou de 7 a 10 avaliações por raiz, contra 12 a 19 de Newton e 42 a 44 da bisseção. A menor mediana observada em cada caso não garante vantagem para outras estimativas ou funções.

## Sistemas lineares

`Fcc_SOLVE(Matrix A, Vector b) -> Vector` resolve Ax = b. Use somente `CALL_LIB AKSOLVER;` para aplicar as verificações de posto, intervalo e resíduo descritas abaixo. **Se AKTRIX estiver importada, prevalece a implementação histórica em Double**, inclusive quando as duas bibliotecas aparecem em qualquer ordem. Esse comportamento preserva os programas que já usavam ambas na develop. AKTRIX testa pivôs exatamente nulos, pode retornar soluções imprecisas e não distingue as causas de singularidade. Veja a [comparação e os benchmarks](docs/testes/gauss-compatibilidade.md). O resultado é independente das entradas, que permanecem intactas. Não há tolerância configurável.

```akdlang
CALL_LIB AKSOLVER;
Int Fcc_MAIN () ::
    Matrix $VT_A[3][3] = {{4,2,1},{2,1,3},{1,3,1}};
    Vector $VT_B[3] = {3,9,-2};
    Vector $VT_X = Fcc_SOLVE($VT_A, $VT_B);
    Psh >> $VT_X \L;
    ret 0;
::EFcc
```

Execute `./akdlangc examples/gauss.akdl -o /tmp/gauss-demo && /tmp/gauss-demo`. A segunda coluna exige uma troca de linhas. O resultado é `[1, -2, 3]`, pois os produtos das linhas por esse vetor são 3, 9 e −2.

### Algoritmo e limites

- A deve ser quadrada, de ordem 1 a 90 pelo limite de 8192 elementos. b deve ter a mesma ordem. Dimensões vazias e tipos incorretos são rejeitados na compilação. O runtime valida formato e finitude.
- Em cada coluna, a linha ativa de maior módulo fornece o pivô. A troca inclui o termo independente. A eliminação seguida de substituição regressiva custa O(n³) em tempo e O(n²) em memória. Cópias temporárias em `long double` reduzem o risco de estouro intermediário. A precisão extra depende da plataforma.
- Uma coluna ativa nula indica variável livre. A eliminação continua para estimar o posto. Nas linhas restantes, um termo independente acima de `8 n LDBL_EPSILON S` em módulo indica incompatibilidade. S começa em |b| e acumula os módulos das contribuições de cada eliminação. Caso contrário o sistema de posto incompleto é classificado como indeterminado.
- Um pivô não nulo de módulo até `8 n DBL_EPSILON maxᵢ |Aᵢₖ|` indica singularidade numérica. A escala original de cada coluna evita um corte absoluto que descartaria sistemas pequenos. A classificação é aproximada e pode recusar uma matriz invertível.
- A solução deve caber em Double sem arredondar um componente não nulo para zero. Após conversão, cada linha precisa satisfazer `|Ax−b|ᵢ ≤ 32 n DBL_EPSILON (|bᵢ| + Σⱼ |Aᵢⱼ xⱼ|)`. Resíduo excessivo gera erro. Mesmo um resíduo pequeno pode acompanhar erro grande na solução de sistemas mal condicionados. Não há estimativa de condicionamento.

O [catálogo](docs/testes/README.md#aksolver--gauss) inclui as referências matemáticas, os diagnósticos e o teste do coletor.

## Gauss-Jordan, forma reduzida e posto

Importe `CALL_LIB AKSOLVER;`. Estas operações continuam disponíveis se AKTRIX também for importada. Nenhuma modifica seus argumentos.

| Assinatura | Resultado |
|---|---|
| `Fcc_GAUSSJORDAN(Matrix A, Vector b) -> Vector` | Para A de m×n e b de tamanho m, devolve n componentes se houver solução única. Aceita sistemas altos consistentes. |
| `Fcc_RREF(Matrix A) -> Matrix` | Forma escalonada reduzida numérica, com o mesmo formato da entrada, inclusive retangular. |
| `Fcc_RANK(Matrix A) -> Int` | Quantidade de pivôs aceitos, entre zero e min(m,n). |

```akdlang
CALL_LIB AKSOLVER;
Int Fcc_MAIN () ::
    Matrix $VT_A[3][3] = {{4,2,1},{2,1,3},{1,3,1}};
    Vector $VT_B[3] = {3,9,-2};
    Vector $VT_X = Fcc_GAUSSJORDAN($VT_A, $VT_B);
    Psh >> $VT_X \L;
    Psh >> Fcc_RREF($VT_A) \L;
    Psh >> Fcc_RANK($VT_A) \L;
    ret 0;
::EFcc
```

Execute `./akdlangc examples/gauss-jordan.akdl -o /tmp/jordan && /tmp/jordan`. O programa imprime [1, −2, 3], a identidade 3×3 e o posto 3.

A redução usa uma cópia em long double e seleciona o maior módulo ativo da coluna k. Seja d = max(m,n). Se esse módulo não exceder `8 d DBL_EPSILON maxᵢ |Aᵢₖ|`, a coluna é livre e os elementos ainda ativos são zerados. Nos demais casos a linha pivô é normalizada e eliminamos a coluna acima e abaixo dela. Os limites são 8192 elementos e ordem quadrada máxima 90. O tempo é O(m n min(m,n)) e o espaço adicional O(m n + m).

O vetor b acompanha as operações sem participar da seleção de pivôs. As escalas S começam em |b|, são divididas pelo módulo do pivô na normalização e acumulam |fator| vezes a escala da linha pivô em cada eliminação. Nas linhas sem pivô, um termo independente acima de `8 d DBL_EPSILON S` em módulo indica incompatibilidade numérica. Se o posto for menor que n e o teste de consistência passar, o diagnóstico indica a primeira variável livre (índice inicial zero). Todas as variáveis livres correspondem às colunas sem pivô da RREF.

A solução em Double precisa satisfazer o limite de resíduo de Gauss com d no lugar de n. Entradas não finitas, intermediários não finitos e resultados fora do intervalo ou arredondados de não zero para zero são rejeitados. Subnormais representáveis podem perder precisão. A precisão estendida depende da plataforma. O posto estimado pode mudar com a escala e o arredondamento, especialmente em matrizes mal condicionadas. O corte pode descartar pivôs matematicamente não nulos. A RREF numérica pode perder idempotência perto desse limite.

Veja [referências e medições](docs/testes/gauss-jordan.md).

## Decomposição LU

Importe `CALL_LIB AKSOLVER;`. Quando A é fixa e apenas b muda, guarde o resultado da primeira chamada.

| Assinatura | Contrato |
|---|---|
| `Fcc_LU(Matrix A) -> Matrix` | Para uma matriz quadrada não singular de ordem n, calcula PA = LU com pivotamento parcial e retorna uma Matrix de n linhas e n+1 colunas. |
| `Fcc_LUSOLVE(Matrix F, Vector b) -> Vector` | Usa a permutação e os fatores já calculados para resolver Ly = Pb e Ux = y. Devolve um vetor novo de tamanho n. |
| `Fcc_LUDET(Matrix F) -> Double` | Combina a paridade das trocas com o produto da diagonal de U. |

```akdlang
CALL_LIB AKSOLVER;
Int Fcc_MAIN () ::
    Matrix $VT_A[3][3] = {{4,2,1},{2,1,3},{1,3,1}};
    Vector $VT_B1[3] = {3,9,-2};
    Vector $VT_B2[3] = {7,6,5};
    Matrix $VT_LU = Fcc_LU($VT_A);
    Psh >> $VT_LU \L;
    Psh >> Fcc_LUSOLVE($VT_LU,$VT_B1) \L;
    Psh >> Fcc_LUSOLVE($VT_LU,$VT_B2) \L;
    Psh >> Fcc_LUDET($VT_LU) \L;
    ret 0;
::EFcc
```

Execute `./akdlangc examples/lu.akdl -o /tmp/lu-demo && /tmp/lu-demo`. Saída do exemplo

```text
[[4, 2, 1, 0], [0.25, 2.5, 0.75, 2], [0.5, 0, 2.5, 1]]
[1, -2, 3]
[1, 1, 1]
-25
```

Em F, os valores estritamente abaixo da diagonal são os multiplicadores de L. A diagonal de L é implicitamente 1. A diagonal e o triângulo superior formam U. A última coluna é a permutação p com índices desde zero, de modo que a linha i de PA é a linha p[i] de A. No exemplo, a troca das linhas 1 e 2 move também os multiplicadores 0,5 e 0,25. O sinal negativo decorre de uma troca e o produto dos pivôs é 25.

### Reutilização e integridade

Atribuir F a outra variável compartilha a referência. Uma escrita por qualquer alias altera os dados visíveis. Antes de resolver ou calcular o determinante, o runtime verifica a origem do bloco no GC e compara todos os elementos com a representação privada arredondada para Double. Qualquer divergência atual causa erro. Transpor, somar ou copiar os elementos produz dados matriciais comuns sem a identidade da fatoração. Para alterar A, faça uma nova fatoração. A anterior mantém uma cópia independente da matriz original.

O cálculo inicial e a verificação de PA ≈ LU custam O(n³). Cada solução usa O(n²), inclusive validação e resíduo. O produto diagonal custa O(n), mas a validação de integridade mantém a consulta completa em O(n²), além da busca do bloco no GC. Não há refatoração em nenhuma consulta. O limite de 8192 elementos admite ordem 90 (8190 células públicas). O bloco inteiro, inclusive metadados, alinhamento, fatores em long double e cópia da matriz, conta para os 64 MiB de matrizes. Na plataforma testada uma fatoração de ordem 90 ocupa 260688 bytes.

### Singularidade e faixa numérica

A cada coluna k, escolhemos o maior pivô em módulo entre as linhas ativas. **Pivô zero interrompe Fcc_LU com erro de matriz singular.** Se o módulo for não nulo mas não exceder `8 n DBL_EPSILON maxᵢ |Aᵢₖ|`, a operação sinaliza singularidade numérica. Esse critério pode rejeitar matrizes invertíveis. Não existe fator válido para passar a Fcc_LUDET nesses dois casos. Para obter o determinante de uma matriz com pivô exatamente nulo, a operação histórica `Fcc_DET` de AKTRIX continua disponível.

O runtime exige entradas finitas e rejeita fatores públicos não representáveis ou que perdem um valor não nulo para zero. Por elemento, a reconstrução dos fatores públicos exige `|PA−LU| ≤ 32 n DBL_EPSILON (|PA| + |L||U|)` com produto matricial dos módulos. A solução usa os fatores privados e passa pelo mesmo teste de resíduo de Gauss sobre a cópia original. Um resíduo pequeno não garante erro pequeno em sistemas mal condicionados. A precisão estendida depende da plataforma.

O determinante acumula mantissa e expoente binário separadamente. Um resultado final além de Double ou arredondado a zero é rejeitado. Subnormais representáveis podem perder precisão. Veja o [relatório de desempenho e segurança](docs/testes/lu.md).

## Jacobi

`Fcc_JACOBI(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter) -> Vector`

Importe AKSOLVER. A deve ser quadrada, de ordem n entre 1 e 90. B e X0 devem ter n componentes. Todos os valores precisam ser finitos. Tol é positiva, MaxIter é um inteiro positivo. O resultado é um novo vetor, mesmo quando X0 já satisfaz a tolerância. As entradas permanecem intactas.

```akdlang
CALL_LIB AKSOLVER;
Int Fcc_MAIN () ::
    Matrix $VT_A[3][3] = {{10,-1,2},{-1,11,-1},{2,-1,10}};
    Vector $VT_B[3] = {14,18,30};
    Vector $VT_X0[3] = {0,0,0};
    Vector $VT_X = Fcc_JACOBI($VT_A,$VT_B,$VT_X0,1e-12,1000);
    Psh >> $VT_X \L;
    ret 0;
::EFcc
```

Execute `./akdlangc examples/jacobi.akdl -o /tmp/jacobi-demo && /tmp/jacobi-demo`. Na revisão 26ce0f7 o programa devolveu `[0.99999999999974076, 2.0000000000001763, 2.9999999999997398]` após 22 atualizações. A solução analítica é [1, 2, 3].

### Atualizações e convergência

A partir de x⁰ = X0, cada componente de xᵏ⁺¹ é (Bᵢ − Σⱼ≠ᵢ Aᵢⱼ xⱼᵏ)/Aᵢᵢ. A ordem das equações é preservada. Dois buffers independentes em long double trocam de função após uma atualização completa. A precisão adicional depende da plataforma. O custo em matriz densa é O((k+1)n²) para k atualizações, incluindo o teste inicial. Para k ≥ 1, O(kn²). O espaço auxiliar é O(n).

Seja yᵏ o vetor xᵏ arredondado para Double. Todas as decisões de aceite usam y, inclusive o cálculo do resíduo. Para cada linha i, defina

- rᵢᵏ = Σⱼ Aᵢⱼ yⱼᵏ − Bᵢ.
- Sᵢᵏ = |Bᵢ| + Σⱼ |Aᵢⱼ yⱼᵏ|.
- Conecte os índices i e j se Aᵢⱼ ≠ 0 ou Aⱼᵢ ≠ 0. Para cada componente conexa C, fixe Hᵢ = 0 se algum Bⱼ ≠ 0 em C. Caso contrário, fixe Hᵢ = |Aᵢᵢ| min(1, ‖X0_C‖∞).
- O resíduo normalizado é η = maxᵢ |rᵢᵏ| / max(Sᵢᵏ, Hᵢ).
- Para a variação, use a referência Cᵢ = |Bᵢ|/|Aᵢᵢ| quando Bᵢ ≠ 0 e Cᵢ = Hᵢ/|Aᵢᵢ| caso contrário. A variação é δ = maxᵢ |yᵢᵏ − yᵢᵏ⁻¹| / max(|yᵢᵏ|, |yᵢᵏ⁻¹|, Cᵢ).
- Em ambos os quocientes, 0/0 vale zero. Numerador não nulo com denominador zero não satisfaz o teste.

Apenas blocos homogêneos independentes recebem uma escala fixa. Isso permite que resíduo e variação decaiam geometricamente até zero. O teto unitário limita o efeito de partidas extremas e introduz uma escala absoluta para amplitudes acima de um. Em blocos com algum Bⱼ não nulo, nenhuma linha usa o histórico de X0. Mesmo um acoplamento unilateral mínimo impede a separação. Componentes que tendem a zero nesse bloco podem exigir mais iterações ou esgotar MaxIter. Veja [BUG-AKSOLVER-001](docs/testes/bug001.md).

1. Depois das validações de entrada, se η ≤ Tol em X0, retorne uma cópia com zero atualizações.
2. Faça no máximo MaxIter atualizações. Aceite quando η ≤ Tol **e** δ ≤ Tol, ou quando todos os resíduos computados forem zero. A última atualização permitida também é avaliada.
3. Se não houve aceite, igualdade exata do vetor interno com o anterior indica estagnação. Igualdade exata com o vetor de duas iterações atrás indica ciclo de período dois. A comparação usa long double e todas as componentes. Passos pequenos, alternância de sinais ou crescimento transitório não bastam para interromper o método.
4. Sem aceite, o runtime emite diagnóstico, nunca devolve a última estimativa como solução.

### Limitações

Jacobi pode divergir mesmo para A invertível. A convergência para qualquer X0 requer raio espectral de I − D⁻¹A menor que 1, com D diagonal de A. Dominância diagonal estrita é suficiente, mas não obrigatória. Não se calcula o raio espectral nem se tenta provar singularidade. A diagonal nula impede a divisão. Para |Aᵢᵢ| ≤ 8 n DBL_EPSILON maxⱼ |Aᵢⱼ| com diagonal não nula, a implementação rejeita uma divisão numericamente insegura. Essa recusa não prova singularidade nem impossibilidade de convergência.

Somas compensadas reduzem perdas por cancelamento, mas resíduo computado nulo não constitui prova de exatidão. Um resíduo pequeno não garante erro pequeno em sistemas mal condicionados nem demonstra unicidade. Em um sistema singular compatível, uma solução admissível pode ser aceita. Tolerâncias excessivamente permissivas podem aceitar X0 e tolerâncias abaixo da precisão disponível podem resultar em estagnação. Overflow, desaparecimento de componente não nula ao converter para Double, falta de memória e limite de iterações geram diagnósticos. Divergência lenta ou ciclos mais longos podem aparecer apenas como esgotamento de MaxIter.

[Relatório de validação e desempenho](docs/testes/jacobi.md) · [Exemplo](examples/jacobi.akdl)

## Gauss-Seidel

`Fcc_GAUSSSEIDEL(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter) -> Vector`

```akdlang
CALL_LIB AKSOLVER;

Int Fcc_MAIN () ::
    Matrix $VT_A[2][2] = {{1,0},{1,1}};
    Vector $VT_B[2] = {1,2};
    Vector $VT_X0[2] = {0,0};
    Vector $VT_X = Fcc_GAUSSSEIDEL($VT_A,$VT_B,$VT_X0,1e-12,1);
    Psh >> $VT_X \L;
    ret 0;
::EFcc
```

Compile com `./akdlangc examples/gauss-seidel.akdl -o /tmp/gs-demo && /tmp/gs-demo`. A primeira linha produz 1 e a segunda já usa esse valor, resultando em `[1, 1]`. Jacobi produziria internamente [1, 2] e sinalizaria MaxIter com o mesmo limite.

Para i crescente, sem permutar linhas, cada atualização usa

```text
xᵢ(k+1) = (Bᵢ − Σⱼ<ᵢ Aᵢⱼ xⱼ(k+1) − Σⱼ>ᵢ Aᵢⱼ xⱼ(k)) / Aᵢᵢ
```

A deve ser quadrada de ordem 1 a 90, B e X0 devem ter a mesma ordem. Os dados e Tol devem ser finitos, Tol e MaxIter positivos. A função devolve um novo Vector e preserva as entradas. Usa soma compensada e intermediários long double com precisão dependente da plataforma. O custo denso é O((k+1)n²) e o espaço auxiliar é O(n).

Aplicam-se os [critérios de resíduo e variação de Jacobi](#atualizações-e-convergência), inclusive a escala limitada dos blocos homogêneos independentes. O teste inicial pode aceitar X0 sem varreduras. MaxIter conta varreduras completas. A cada uma, sobre o vetor convertido em Double, exigem-se resíduo e variação dentro da tolerância ou resíduo computado exatamente nulo. Um passo pequeno isolado não basta. Após o teste de aceite, igualdade interna com o estado anterior indica estagnação e com o penúltimo indica ciclo exato de período dois. Ciclos mais longos ou aproximados podem esgotar MaxIter. Nenhuma aproximação é retornada em caso de erro.

Diagonal nula ou |Aᵢᵢ| ≤ 8 n DBL_EPSILON maxⱼ |Aᵢⱼ| impede a divisão. Uma recusa por segurança numérica ou ausência de convergência não demonstra singularidade. Intermediários não finitos, overflow e perda de valor não nulo ao converter para zero são diagnosticados. Subnormais podem perder precisão.

Escrevendo A = D + L + U (diagonal, triangular inferior estrita e superior estrita), a convergência para toda partida equivale em aritmética exata a ρ(−(D+L)⁻¹U) < 1. Dominância diagonal estrita por linhas ou simetria definida positiva são condições suficientes. O runtime não exige essas propriedades nem calcula o espectro. A ordem das equações pode mudar a convergência. Em sistemas mal condicionados, resíduo pequeno pode coexistir com erro grande. Em sistemas singulares compatíveis pode haver aceite sem unicidade.

[Exemplo](examples/gauss-seidel.akdl) · [Validação e benchmark](docs/testes/gauss-seidel.md)

## Sistemas não lineares

`Fcc_NEWTONSYSTEM(Str Func, Vector X0, Double Tol, Int MaxIter) -> Vector` aplica Newton clássico a n equações reais em n incógnitas, com 1 ≤ n ≤ 90. O compilador exige um nome **literal** de função akdLang definida com assinatura Vector(Vector). Não há busca de símbolos em execução. A declaração pode aparecer depois da chamada.

```akdlang
CALL_LIB AKSOLVER;
Int Fcc_MAIN () ::
 Vector $VT_X0[2]={3,2};
 Vector $VT_R=Fcc_NEWTONSYSTEM("Fcc_SYSTEM",$VT_X0,1e-12,100);
 Psh >> $VT_R \L;
 ret 0;
::EFcc
Vector Fcc_SYSTEM(Vector $VT_X) ::
 Vector $VT_F[2];
 $VT_F[0]=$VT_X[0]*$VT_X[0]+$VT_X[1]*$VT_X[1]-25;
 $VT_F[1]=$VT_X[0]-$VT_X[1]-1;
 ret $VT_F;
::EFcc
```

Execute `./akdlangc examples/nonlinear-system.akdl -o /tmp/newton-demo && /tmp/newton-demo`. Para [3,2] a saída é [4,3]. Para [−2,−3] a outra raiz é [−3,−4]. A partida influencia a solução e a convergência.

### Contrato do sistema

O callback deve ser determinístico, diferenciável na vizinhança pesquisada e aceitar as perturbações nos dois sentidos. Recebe uma cópia de X e deve devolver exatamente n componentes finitas. O runtime valida a origem, o tipo de alocação, o tamanho e a forma do retorno. Pode retornar a própria entrada intacta. Uma alteração visível da cópia ao fim da chamada é diagnosticada, inclusive via alias. Uma escrita desfeita antes do retorno não é detectável por essa comparação. A função preserva X0 e devolve um vetor independente.

Todas as entradas devem ser finitas. Tol deve ser positiva e MaxIter um Int positivo. Normalize as equações **no callback** com escalas fixas do problema se tiverem unidades ou magnitudes muito distintas. Por exemplo, retorne [F₁/s₁,F₂/s₂] com s₁,s₂ positivos e definidos pelo significado das equações. O teste absoluto passa então a exigir |Fᵢ| ≤ Tol·sᵢ. Fatores exagerados podem aceitar uma estimativa ruim. O runtime não divide pelo resíduo inicial.

### Jacobiana e atualização

1. Avalie F no vetor Double atual. Aceite X0 com zero atualizações se R = maxᵢ |Fᵢ| ≤ Tol, mesmo com Jacobiana singular.
2. Para cada j, use h = ∛DBL_EPSILON · max(1, |xⱼ|). Arredonde xⱼ ± h para Double e verifique se os dois pontos são finitos e distintos do centro. Se um coincidir com o centro, tente o vizinho representável nessa direção. Perturbações fora da faixa produzem diagnóstico.
3. Sejam a = xⱼ − x⁻ e b = x⁺ − xⱼ as distâncias representadas, F⁺ e F⁻ as avaliações com apenas j perturbado. Para a = b use (F⁺ − F⁻)/(a+b). Caso contrário, use [b/(a+b)]·(F − F⁻)/a + [a/(a+b)]·(F⁺ − F)/b. O cálculo interno usa long double. As avaliações do callback são Double.
4. Resolva JΔ = −F pelo núcleo de Gauss com pivotamento parcial. Não há inversa explícita. Verifique |(JΔ+F)ᵢ| ≤ 32 n DBL_EPSILON (|Fᵢ| + Σⱼ|Jᵢⱼ Δⱼ|) antes de somar a correção.
5. Converta X+Δ para Double e avalie F nesse vetor. Para duas aproximações representadas x e y, calcule δ = maxⱼ |yⱼ−xⱼ|/max(1,|yⱼ|,|xⱼ|). Aceite R = 0 ou simultaneamente R ≤ Tol e δ ≤ Tol. A última atualização permitida é testada. Reutilize F(y) na iteração seguinte.

Com k atualizações completas sem interrupção, são 1+k(2n+1) chamadas diretas do callback, k Jacobianas e k resoluções lineares. Avaliações adicionais de métodos aninhados também consomem o orçamento compartilhado de 1.000.001 amostras e profundidade numérica 32. Isso não limita a recursão comum ou os laços internos do programa.

### Limitações

- Não há busca linear, amortecimento, inversão simbólica ou reutilização de uma Jacobiana antiga. Newton pode divergir, oscilar, estagnar ou atingir outra raiz. Ciclos exatos de período dois são detectados. Ciclos aproximados ou longos podem atingir MaxIter.
- O passo equilibra truncamento e arredondamento em funções suaves. O piso unitário pode ser grande para variáveis minúsculas. Reescale as variáveis quando necessário. Cancelamento pode apagar derivadas. Uma coluna numérica nula ou pivô de módulo ≤ 8 n DBL_EPSILON vezes o máximo da coluna original impede a solução linear. Esse controle não estima o número de condição nem detecta toda singularidade analítica.
- Erros de domínio são propagados sem trocar para diferenças unilaterais. Durante as perturbações, o diagnóstico indica coluna de base zero e sentido. Um zero acompanhado do sinal de underflow na avaliação é recusado conservadoramente. O sinal vale para a chamada inteira e pode vir de outra operação. Subnormais podem perder precisão.
- Um resíduo pequeno não limita sozinho o erro direto, especialmente perto de raízes múltiplas. O solver não certifica continuidade, unicidade, existência ou inexistência de raízes. Um zero por cancelamento dentro do callback pode ser indistinguível de um zero matemático.

[Relatório técnico e benchmark](docs/testes/newton-system.md) · [Exemplo](examples/nonlinear-system.akdl)

### Indicadores de ponto flutuante e aninhamento

Newton escalar e vetorial, bisseção e secante avaliam o callback com FE_UNDERFLOW limpo. Ao terminar a amostra, verificam o indicador próprio e recuperam o estado anterior. Uma chamada numérica interna de AKSOLVER com callback ou de AKFLUX restaura os indicadores do chamador antes de devolver o resultado. Isso preserva um underflow anterior à chamada interna e impede que uma operação interna descartada invalide um zero exato externo.

O diagnóstico é conservador no escopo de **uma mesma avaliação**. Se o programador calcular um valor com underflow e retornar zero em outra componente dessa avaliação, o runtime não consegue provar a origem do zero. A política não recupera informação já perdida por arredondamento, nem certifica expressões arbitrárias. Consulte [BUG-AKSOLVER-002](docs/testes/bug002.md).

### Dependências de underflow da AKFLUX

O compilador AOT emite entradas instrumentadas para os callbacks de Newton escalar e vetorial, bisseção e secante, inclusive sem AKFLUX. As funções alcançadas por esses callbacks também usam o caminho instrumentado. Um novo FE_UNDERFLOW em uma operação monitorada marca seu resultado. A marca acompanha o cálculo mesmo se o valor voltar a ser não nulo. Uma operação de AKFLUX aninhada transmite também as marcas recebidas. A restauração de fenv continua independente dessas marcas.

O solver recusa com código 2 um resíduo marcado mesmo que ele seja diferente de zero. Também recusa o uso da marca para decidir o fluxo, escolher índices de leitura ou escrita, ou controlar operações nativas que não conseguem preservar a dependência. Descartar o resultado da AKFLUX ou sobrescrevê-lo com uma origem limpa não marca a nova origem. Uma cópia feita antes da sobrescrita conserva sua marca.

A política é conservadora. Por exemplo, uma amostra que descarta exp(−800) e retorna zero exato pode ser marcada pelo indicador local. Cancelamentos não removem a marca. A detecção não cobre perdas sem indicador, dados serializados nem todos os arredondamentos anteriores. Recompile o programa para usar a nova ponte. Consulte [o contrato da ABI C, os casos e os custos](docs/testes/bug003.md).


Uma operação com resultado subnormal exato sem FE_UNDERFLOW não recebe marca de origem. Um subnormal inexato sinalizado pode participar do cálculo de um passo de diagnóstico para preservar a identificação de overflow. O solver rejeita o passo antes de aceitar a raiz ou atualizar a aproximação. Uma perda em operação nativa que produz um agregado sem informar qual célula foi afetada pode marcar o agregado inteiro. A ABI C opaca também recusa amostras não nulas com o indicador ativo. Veja [detecção na origem e limites](docs/testes/bug003-origem.md).
