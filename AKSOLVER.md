# AKSOLVER — equações não lineares

Biblioteca da Alpha 7 em desenvolvimento para encontrar zeros reais de uma função de uma variável. Use uma função determinística, contínua na região pesquisada e, para Newton, diferenciável perto da raiz.

## Uso

```akade
CALL_LIB AKSOLVER;
Double Fcc_F(Double $VR_X) ::
    ret $VR_X * $VR_X - 2;
::EFcc
Int Fcc_MAIN () ::
    Psh >> Fcc_NEWTON("Fcc_F", 1, 1e-12, 50) \L;
    Psh >> Fcc_BISECTION("Fcc_F", 0, 2, 1e-12, 100) \L;
    ret 0;
::EFcc
```

Compile o [exemplo](examples/aksolver.akd) e habilite as estatísticas opcionais em stderr.

```sh
./akadec examples/aksolver.akd -o /tmp/aksolver
AKADE_SOLVER_STATS=1 /tmp/aksolver
```

| Chamada | Parâmetros | Retorno |
|---|---|---|
| Fcc_NEWTON(nome, x0, tol, limite) | estimativa inicial x0 | Double |
| Fcc_BISECTION(nome, a, b, tol, limite) | extremos ordenados a < b | Double |

O nome deve ser uma string literal que identifica uma função Akade Double(Double). Para usar AKMATH, escreva uma função que chame a operação desejada. Pontos e tolerância são convertidos para Double e devem ser finitos. A tolerância absoluta deve ser positiva. O limite é Int de 1 a 100.000. A importação da AKFLUX é dispensável.

## Matemática e critérios de parada

Newton calcula x seguinte = x − f(x)/D. D é a diferença entre f(x+h) e f(x−h) dividida pela distância entre os pontos representados. O passo h = ε^(1/3) × max(1, |x|), com ε de Double, equilibra truncamento de segunda ordem e arredondamento para funções suaves em escala adequada. Se a diferença entre as amostras for no máximo 8ε vezes a maior magnitude delas, a inclinação é considerada não confiável. Esse teste relativo evita rejeitar automaticamente funções reescaladas. A convergência pode ser lenta perto de raízes múltiplas.

Newton aceita o candidato quando o módulo da correção e o módulo do novo resíduo são ambos ≤ tol. Se o candidato arredonda para x, exige os mesmos dois critérios. Caso contrário informa estagnação. Também rejeita ciclos de período dois sem convergência e oito aumentos consecutivos do módulo do resíduo. Esta última heurística pode interromper trajetórias que depois se recuperariam. Tente outra estimativa ou um intervalo com troca de sinal.

A bisseção avalia os extremos e exige sinais opostos se nenhum for zero. Compara sinais diretamente para evitar overflow ou underflow no produto. A cada passo mantém a metade com troca de sinal. Aceita o ponto médio se o módulo do resíduo e a maior distância do ponto aos extremos forem ≤ tol. Interrompe se o ponto médio arredonda para um extremo sem resolver a raiz. Uma raiz de multiplicidade par pode não mudar o sinal.

Nos dois métodos, um valor calculado de f igual a zero permite retorno imediato, inclusive no início. Um zero em Double pode resultar de arredondamento. O erro no argumento e o resíduo têm escalas diferentes. Normalize a função quando necessário. Convergência numérica não prova existência nem unicidade. Na bisseção, a garantia de existência depende da continuidade e de sinais corretos. Uma descontinuidade pode simular troca de sinal. Newton pode sair do domínio, inclusive ao amostrar x±h.

## Implementação e diagnósticos

O compilador resolve o nome pela tabela de assinaturas e gera a mesma ponte SysV da AKFLUX, com argumento empilhado para Akade e retorno em RAX. O sexto argumento nativo transporta a tolerância da bisseção em R9. A gramática permanece intacta. Arquivos .akd implementam as funções do usuário e exemplos. A linguagem atual não oferece parâmetros funcionais genéricos para encaminhar o callback. O runtime C permite compartilhar a diferença central, controlar o ambiente de ponto flutuante, usar long double em intermediários e preservar a localização de erros. Nenhum objeto gerenciado adicional é necessário para o método. O GC conservador percorre também os quadros intermediários e pode reter raízes temporárias.

Assinaturas inválidas, aridade, tipos e importações incorretas geram erro de compilação. O runtime encerra com código 2 e diagnóstico AKD_RUNTIME para parâmetros inválidos, amostras NaN ou infinitas, passo não representável, derivada mal condicionada, intervalo inválido, estagnação, divergência ou limite esgotado. Um candidato fora de Double ou arredondado de não zero para zero é rejeitado. Uma amostra zero com FE_UNDERFLOW ativo também é rejeitada. O indicador pode refletir outra operação do callback ou ser limpo por uma chamada interna. Não há rastreamento completo de perdas de precisão dentro da função.

AKFLUX e AKSOLVER compartilham até 1.000.001 avaliações e profundidade 32 por chamada externa. O orçamento inclui callbacks aninhados e não controla laços arbitrários dentro de uma avaliação. Cada método usa espaço auxiliar constante por nível. As estatísticas da chamada externa de AKSOLVER registram iterações e avaliações, incluindo as avaliações aninhadas.

## Validação

Base develop 035b9fb. Execuções isoladas de medir-cobertura.sh, testar-ferramentas.sh e testar-memoria-sanitizada.sh. A regressão e a suíte ampliada também passaram com o binário otimizado em modo AKADE_GC_STRESS=1. Repetições não entram no total.

| Verificações aprovadas | Base | AKSOLVER |
|---|---:|---:|
| Regressão | 40 | 40 |
| Ampliada | 2245 | 2296 |
| Diagnósticos, ferramentas, snippets | 69 | 69 |
| Memória normal e estresse | 32 | 36 |
| Grupos sanitizados | 6 | 8 |
| Total | 2392 | 2449 |

Zero falhas e zero ignorados nas campanhas finais. ASan, UBSan e LeakSanitizer passaram no harness C com callbacks nativos e raízes simuladas. Não instrumentaram o código de máquina gerado, GMP ou libc. Os testes de integração executaram ELFs nativos com callbacks que alocam matrizes. Em estresse, Newton recuperou 1.499 de 1.501 objetos e bisseção 4.499 de 4.501, preservando a matriz do chamador. Os testes Node simulam APIs do editor.

| gcov | Base | AKSOLVER |
|---|---:|---:|
| Linhas do compilador | 95,45% | 95,56% |
| Branches do compilador | 53,31% | 53,62% |
| Linhas do runtime | 92,08% | 92,80% |
| Branches do runtime | 79,28% | 80,19% |

Branches usam Taken at least once. A suíte de precisão usa tolerância relativa 2e−14 e absoluta 1e−300 para as respostas comparadas. O benchmark usa critérios próprios.

## Precisão e desempenho

Execute `python3 qa/benchmark-aksolver.py > /tmp/aksolver.csv`. O [CSV registrado](qa-results/aksolver-benchmark.csv) inclui os tempos brutos. Ambiente Ubuntu 24.04.4 LTS, Linux x86-64, Ryzen 7 5825U, GCC/G++ 13.3.0. build.sh usa C11 e C++17 com -O2 e ligação estática. O compilador AOT gera diretamente o código x86-64.

Cada cenário usa tol=1e−12 e 100 iterações máximas. Estimativas e intervalos foram 1 e [0,2] para x²−2, 3 e [3,4] para seno, 1 e [0,1] para exp(x)−2, 2 e [1,4] para ln(x)−1. Uma execução separada por cenário coleta contadores. Os lotes cronometrados repetem 10.000 resoluções e verificam a última resposta contra essa execução. Foram dois aquecimentos e 15 medições intercaladas com semente 7 por cenário. O tempo de parede inclui inicialização, laço e saída. Exclui compilação e validação. Os quartis mostram a variação entre lotes.

| Função | Método | Iterações / avaliações | Erro absoluto | Erro relativo | Resíduo absoluto | Mediana ms [Q1–Q3] |
|---|---|---:|---:|---:|---:|---:|
| x²−2 | Newton | 6 / 19 | 2,22e−16 | 1,57e−16 | 4,44e−16 | 17,22 [16,90–17,31] |
| x²−2 | Bisseção | 42 / 44 | 2,16e−13 | 1,53e−13 | 6,11e−13 | 37,71 [36,87–38,07] |
| seno | Newton | 4 / 12 | 0 | 0 | 1,22e−16 | 12,22 [12,07–12,31] |
| seno | Bisseção | 40 / 42 | 5,79e−13 | 1,84e−13 | 5,79e−13 | 38,54 [38,29–38,92] |
| exp(x)−2 | Newton | 5 / 16 | 0 | 0 | 0 | 15,44 [15,27–15,71] |
| exp(x)−2 | Bisseção | 41 / 43 | 2,82e−13 | 4,07e−13 | 5,65e−13 | 37,60 [37,38–37,95] |
| ln(x)−1 | Newton | 5 / 16 | 4,44e−16 | 1,63e−16 | 0 | 15,65 [15,46–15,85] |
| ln(x)−1 | Bisseção | 42 / 44 | 1,60e−13 | 5,90e−14 | 5,91e−14 | 39,17 [39,03–39,81] |

Os erros usam referências Double de Python math para √2, π, ln(2) e e. Zero indica igualdade na precisão usada. O resíduo é recalculado em Python. Os resultados dependem da função, da estimativa e do ambiente.
