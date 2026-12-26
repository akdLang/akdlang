# AKFLUX — Alpha 7 em desenvolvimento

Issue #1 · Linux x86-64 · versão oficial preservada.

Importe `CALL_LIB AKFLUX;`. O [exemplo completo](examples/akflux.akdl) calcula a derivada e duas aproximações da integral do quadrado.

```sh
./akdlangc examples/akflux.akdl -o /tmp/akflux-demo
/tmp/akflux-demo
```

| Chamada com retorno Double | Contrato |
|---|---|
| `Fcc_DERIV("Fcc_QUAD", x, h)` | Diferença central com h positivo. Divide pela distância efetivamente representada entre x−h e x+h. |
| `Fcc_SIMPSON("Fcc_QUAD", a, b, n)` | Simpson 1/3 composto, n par entre 2 e 1.000.000. |
| `Fcc_TRAPEZOID("Fcc_QUAD", a, b, n)` | Trapézios compostos, n entre 1 e 1.000.000. |

O primeiro argumento é uma string literal com o nome de uma função akdLang declarada no programa com assinatura Double(Double). Para usar AKMATH, escreva uma função akdLang que chame a operação desejada. Os pontos aceitam conversão numérica para Double. A quantidade de subdivisões exige Int. Intervalos invertidos trocam o sinal. Limites iguais retornam zero sem avaliar a função após validar n.

## Implementação e limites

A tabela de assinaturas resolve inclusive declarações posteriores. A ponte gerada recebe os bits em RDI pela ABI SysV, empilha um argumento, chama o rótulo akdLang e devolve os bits em RAX. A chamada de entrada no runtime reutiliza o alinhamento de 16 bytes. Nenhum endereço é fornecido pelo programa fonte. Durante a coleta conservadora, quadros C intermediários também podem reter objetos temporariamente. O runtime é single-thread.

A quadratura usa soma compensada de Neumaier em long double e avalia n+1 pontos em ordem. O custo adicional é linear em n e o espaço é constante por chamada. O limite compartilhado é de 1.000.001 avaliações e 32 chamadas AKFLUX simultâneas. Isso não limita laços, recursão comum ou alocações dentro da função fornecida.

Erros de assinatura, importação e tipos impedem a compilação. O runtime encerra com código 2 para parâmetros ou amostras não finitos, passos inválidos, malha sem resolução, limites excedidos e resultado fora da faixa ou arredondado de não zero para zero. Subnormais representáveis são permitidos. Underflow ocorrido dentro da função pode já produzir zero.

Para funções suficientemente suaves, os erros de truncamento são de ordem h² na diferença central e nos trapézios e h⁴ em Simpson, com h igual à largura do subintervalo na integração. Reduzir demais o passo da derivada amplifica o arredondamento. Compare refinamentos sucessivos. Não há controle adaptativo nem garantia de convergência. Uma singularidade entre amostras pode passar despercebida. A diferença central de abs em zero retornou zero embora a derivada não exista.

## Validação local

Base c753296 e implementação medidas com medir-cobertura.sh em cópias isoladas. Branches correspondem a “Taken at least once” do gcov. A referência histórica do compilador (94,74% e 53,12%) variou nesta medição. A causa da diferença não foi isolada.

| Cobertura | Base | AKFLUX |
|---|---:|---:|
| Linhas do compilador | 94,81% | 95,45% |
| Branches do compilador | 53,08% | 53,31% |
| Linhas do runtime | 90,36% | 92,08% |
| Branches do runtime | 78,27% | 79,28% |

| Grupos aprovados | Base | AKFLUX |
|---|---:|---:|
| Regressão | 40 | 40 |
| Suíte ampliada | 2167 | 2245 |
| Diagnósticos, ferramentas e snippets | 69 | 69 |
| Memória normal e sob estresse | 30 | 32 |
| Harness C com ASan, UBSan e LeakSanitizer | 5 | 6 |
| Total | 2311 | 2392 |

Zero falhas e zero casos ignorados nas campanhas concluídas. Repetições não entram na soma. A suíte ampliada inclui 50 casos pseudoaleatórios de funções afins com oráculo analítico, semente padrão 20261215, e testes de limites, descontinuidade, tipos e chamadas aninhadas. O binário otimizado passou também em regressão, suíte ampliada e ferramentas com AKDLANG_GC_STRESS=1. O teste de raízes durante callbacks recuperou 2.000 de 2.002 objetos em estresse e preservou a matriz do chamador. Os sanitizers cobrem o harness C direto, sem instrumentar o código de máquina gerado ou GMP. O editor foi validado pelos testes Node com APIs simuladas, sem sessão real de VS Code.

A suíte usa tolerância relativa 2e−14 e absoluta 1e−300 em casos exatos ou com discretização suficientemente fina. Para trapézios grosseiros compara a regra discreta. Medições adicionais no binário otimizado incluem os seguintes erros absolutos aproximados.

| Caso | Erro |
|---|---:|
| Derivada de exp em 1, h=1e−5 | 5,59e−11 (tolerância 1e−9) |
| Simpson de seno em [0,π], n=4096 | 4,0e−15 |
| Simpson de exp em [0,1], n=2048 | 6,7e−16 |
| Trapézios de x² em [0,1], n=1000 | 1,67e−7 (erro teórico 1/(6n²)) |

A mediana de 11 execuções do exemplo com 1.000.000 de trapézios foi 22,5 ms, incluindo inicialização, saída, derivada e Simpson. É uma medição local. A amostra NaN foi rejeitada com código 2. Durante a preparação foi corrigida uma colisão do nome square no harness com uma função interna de AKTRIX. A sandbox bloqueou Node e LeakSanitizer inicialmente. Ambos passaram na reexecução externa.

## Benchmark por método

Execute `python3 qa/benchmark-akflux.py > /tmp/akflux.csv`. A [amostra registrada](qa-results/akflux-benchmark.csv) usou o binário de 518a196 em AMD Ryzen 7 5825U. Cada cenário teve dois aquecimentos e 15 medições em ordem intercalada pseudoaleatória. O tempo de parede inclui criação do processo, laço, soma e saída. Compilação e validação ficam fora do cronômetro. O CSV inclui tempos brutos, mediana e quartis.

Cada lote calcula 500.000 derivadas em x=1 com h=0,125 (n=0 no CSV) ou 1.000.000/n integrais em [0,1]. A taxa conta duas avaliações por derivada e n+1 por integral. O custo por chamada é amortizado. Todas as 238 execuções produziram somas compatíveis com as fórmulas discretas, com tolerância relativa de 1e−10 para acomodar a soma repetida. Essa verificação não mede erro de discretização.

| Mediana por chamada | x² | exp(x) |
|---|---:|---:|
| Derivada | 38,25 ns | 45,08 ns |
| Simpson, n=1.000.000 | 20,243 ms | 22,649 ms |
| Trapézios, n=1.000.000 | 20,283 ms | 22,668 ms |

Os intervalos interquartis dos dois integradores se sobrepõem para um milhão de subdivisões em ambas as funções. A diferença observada não permite apontar um vencedor em velocidade.

## Aninhamento com AKSOLVER

Cada amostra de derivação ou integração inicia com FE_UNDERFLOW limpo. O runtime preserva os indicadores do chamador ao retornar do método. Uma amostra interna com underflow descartado não invalida o zero matemático devolvido por um callback externo de AKSOLVER. AKFLUX mantém sua política de validação de valores finitos e de faixa do resultado. Veja [testes de isolamento e medições](docs/testes/bug002.md).

Dentro de um callback de AKSOLVER, cada operação monitorada pode marcar um resultado com FE_UNDERFLOW. A AKFLUX acumula as marcas recebidas, inclusive em amostras não nulas. Também verifica o arredondamento final para Double e conserva a verificação histórica de zero com FE_UNDERFLOW. O resultado leva uma marca auxiliar até o consumidor. Descartar o resultado no código akdLang elimina essa dependência. Uma perda descartada dentro da própria amostra ainda pode marcar um zero devolvido por ela. Na ABI C antiga, uma chamada aninhada suspeita termina com código 2 por não haver canal para acompanhar o uso do resultado. A chamada isolada mantém o comportamento anterior. Consulte [BUG-AKSOLVER-003](docs/testes/bug003.md) e [perdas intermediárias](docs/testes/bug003-origem.md).

## Interpolação linear

Com `CALL_LIB AKFLUX;`, use `Double Fcc_INTERPLIN(Vector X, Vector Y, Double XQ)`. O [programa executável](examples/interplin.akdl) consulta 15 entre os pontos (10, 100) e (20, 400) e imprime 250. Não exige AKTRIX.

X e Y devem ter o mesmo tamanho, de 2 a 8192. X deve crescer estritamente após a conversão para Double. Todos os valores devem ser finitos. O runtime valida a tabela inteira, inclusive em consultas nos extremos. Dimensão incompatível, valor não finito, nó repetido, desordem ou consulta fora de [X₀,Xₙ₋₁] geram diagnóstico. Não há extrapolação ou ordenação automática.

A função lê os vetores sem alterá-los, inclusive quando são aliases. Em um nó devolve os bits originais de Y. Entre a e b com ordenadas l e r, calcula ((b−q)l + (q−a)r)/(b−a). Cada distância é calculada separadamente para preservar pesos pequenos. Com ordenadas de sinais opostos, uma expansão de produtos e somas em precisão estendida protege o numerador contra cancelamento. A conversão final é para Double. O contrato pressupõe o alvo nativo Linux x86-64 com arredondamento padrão, sem fast-math.

Um zero exato e um subnormal exato são aceitos. Para |resultado arredondado| ≤ DBL_MIN, o runtime verifica o resíduo da expressão com os operandos binários. Se for inexato, a chamada comum sinaliza underflow. Em callbacks instrumentados a perda marca o resultado, permitindo o descarte. X e a consulta controlam a seleção e recusam dependências comprometidas. Y transmite as marcas apenas do nó ou par utilizado. As limitações de detecção de perdas anteriores e o tratamento conservador de zero na mesma avaliação continuam válidos.

A busca binária custa O(log n), a validação custa O(n) e o espaço auxiliar é constante. Dentro de callbacks também pode haver busca nos mapas de marcas do GC. O método aproxima uma curva por segmentos. Para uma função duas vezes continuamente diferenciável, o erro de aproximação em um intervalo de largura h é limitado por h² max|f″|/8, além do arredondamento. Não há garantia universal de arredondamento correto.

[Casos, medições e comandos de reprodução](docs/testes/interplin.md)

### Ordem em consultas adjacentes

No mesmo segmento, consultas crescentes admitem resultados iguais por arredondamento, mas devem preservar a direção das ordenadas. Se a aproximação em precisão estendida estiver próxima do ponto médio entre dois valores Double, o núcleo compara a reta com esse ponto médio por meio do resíduo exato. Em empate, escolhe o significando par. O teste de perda na fronteira subnormal usa o valor final. Veja a [regressão de monotonicidade](docs/testes/monotonia.md).

## Interpolação polinomial de Lagrange

`Double Fcc_LAGRANGE(Vector X, Vector Y, Double XQ)` avalia em XQ o polinômio de grau no máximo n−1 que passa pelos n pares de dados. O [exemplo executável](examples/lagrange.akdl) interpola os quadrados de 0, 10, 20 e 30 em 15 e imprime 225.

- Forneça dois vetores de mesmo tamanho, com 2 a 256 valores finitos e X estritamente crescente. Não há ordenação automática. Repetições, inclusive −0 e +0, são inválidas. Nós distintos muito próximos são permitidos.
- XQ deve ser finito e pertencer ao intervalo fechado dos nós. Não há extrapolação. A validação abrange todos os dados mesmo em um nó. Nesse caso devolvemos o Double armazenado, inclusive seu sinal de zero. Com dois pontos aplica-se o contrato de INTERPLIN.
- Fora dos nós, a segunda fórmula baricêntrica usa `t_i = 1 / ((XQ − X_i) ∏_{j≠i}(X_i − X_j))` e `P = Σ(t_i Y_i) / Σt_i`. O runtime separa expoentes binários, usa escala comum, precisão binária de 113 bits e somas compensadas.
- Se o denominador for incerto, a faixa de erro permitir arredondamentos distintos, a escala for excessiva ou o resultado se aproximar dos limites numéricos, a avaliação passa à base de Lagrange racional exata sobre os dados Double. O runtime compara o valor com o ponto médio exato entre vizinhos, desempata pelo significando par e restaura o sinal. Magnitude acima de DBL_MAX ou orçamento racional insuficiente gera diagnóstico.
- Zeros exatos e subnormais exatos são válidos. Na recuperação, um arredondamento inexato com magnitude final até DBL_MIN marca perda numérica. Fora de instrumentação gera erro de underflow. Em callbacks a marca acompanha o resultado. Em um nó apenas a ordenada selecionada contribui, fora dele todas contribuem, inclusive em tabelas constantes. Eixo e consulta participam do controle. Os vetores são somente leitura.
- Cada consulta custa O(n²) operações e O(n) espaço auxiliar, sem cache. Nós e tabelas constantes exigem O(n) de validação. O custo das operações racionais varia com o número de bits. Consulte [limites e medições](docs/testes/lagrange.md).

Um polinômio global pode ultrapassar os valores fornecidos. Nós equidistantes em grau alto podem produzir oscilações enormes nas bordas (fenômeno de Runge). Quando puder escolher a malha, considere nós de Chebyshev–Lobatto. A recuperação de precisão não elimina o mau condicionamento nem recupera informações perdidas nos dados originais.
