# BUG-AKSOLVER-003 · Detecção de underflow na operação de origem

[Issue 17](https://github.com/thiagoalanjs/akade-lang/issues/17) · [PR 15](https://github.com/thiagoalanjs/akade-lang/pull/15) · [Primeira campanha](bug003.md) · [Catálogo](README.md)

## Evidência da regressão

A função g(t) = 10³⁰⁰ exp(t − 800) + 10⁻¹²⁰ provoca underflow em exp antes da multiplicação. O valor binary64 da amostra se torna 10⁻¹²⁰. Em 9a7c98b a marca não era criada porque a amostra final não era zero. Para a diferença central em 0 com passo 0,25, o termo constante cancela e a referência é 3,7062011858836901 × 10⁻⁴⁸. A derivada amostrada incorretamente era zero. O resíduo externo independe de x, não tem raiz e excede a tolerância 10⁻¹⁰⁰.

Na integração de 0 a 1, quatro subdivisões, subtrair 10⁻¹²⁰ do resultado cancela a integral da constante. A referência decimal da parte exponencial é 6,3025780077984135 × 10⁻⁴⁸ para Simpson e 6,3352333249614946 × 10⁻⁴⁸ para trapézios. Sem a subtração, somar 10⁻¹²⁰ às duas referências. O oráculo independente usa Decimal de 80 dígitos em qa/suite.py.

| Expressão | Newton | 9a7c98b | 84bdd59 |
|---|---|---|---|
| Derivada central | Escalar e vetorial | rc 0, −800 ou [−800] | rc 2, underflow |
| Simpson ou trapézios menos a constante | Escalar e vetorial | rc 0, −800 ou [−800] | rc 2, underflow |
| Simpson ou trapézios diretos | Escalar | rc 2, derivada nula ou mal condicionada | rc 2, underflow |
| Simpson ou trapézios diretos | Vetorial | rc 0, [−800] | rc 2, underflow |

Os 12 controles de constante exata ou perda descartada mantêm rc 0. Veja [CEN-223](cenarios/CEN-223.md) e [CEN-224](cenarios/CEN-224.md). Na comparação das 58 verificações Akade novas, 39 falharam com o compilador anterior e todas passaram no candidato. Os sete casos C estão em [CEN-227](cenarios/CEN-227.md) e [CEN-228](cenarios/CEN-228.md). A injeção de falhas usa símbolos da implementação nova.

## Decisão técnica

O primeiro commit 3a953e6 introduziu as reproduções antes da correção. O commit 393f39d acrescentou isolamento por operação e a revisão 84bdd59 ampliou os controles. O compilador preserva os bits em RAX e combina a marca de RDX com a dos operandos na pilha. As variantes de callback são geradas mesmo sem importar AKFLUX. A entrada normal continua disponível. Nenhum tipo público ou regra gramatical mudou.

OriginScope verifica o indicador anterior, salva e limpa somente FE_UNDERFLOW se necessário, materializa o resultado e lê o evento local. Se o indicador já estava presente e a operação nova foi limpa, restaura-o. Os demais indicadores ficam intactos. Os testes cobrem a coexistência com FE_DIVBYZERO e as falhas de isolamento e restauração. O protocolo de BUG-AKSOLVER-002 continua separando chamadas numéricas. Um protótipo com operandos constantes mostrou que o otimizador pode pré-calcular uma operação e suprimir o evento de hardware. Por isso os testes executam o caminho nativo com operandos recebidos em tempo de execução.

Aritmética, conversões, AKMATH, rotinas científicas, operações avançadas e matriciais recebem o escopo no caminho instrumentado. Cada kernel nativo é observado como uma unidade. Quando um kernel matricial sinaliza uma perda sem identificar sua origem interna, o runtime marca todas as células de saída ou rejeita a criação de fatores LU suspeitos. O callback C opaco sem publicação de metadados não permite provar que uma perda foi descartada. Uma amostra assim sinalizada é rejeitada conservadoramente dentro do solver.

Os diagnósticos históricos para 1/x em x muito grande e para uma Jacobiana de escala extrema exigem detectar o overflow real do passo. Um subnormal retido com perda pode participar desse diagnóstico. Uma perda pendente bloqueia a aceitação da raiz e a atualização do ponto. Subnormais exatos sem sinal não são marcados. [CEN-229](cenarios/CEN-229.md) e [CEN-230](cenarios/CEN-230.md) exercitam também passos finitos.

O mecanismo depende de exceções observáveis no ambiente numérico. Não detecta toda perda de precisão, cancelamento, arredondamento de literal, dados serializados ou valores degradados antes de entrar na cadeia instrumentada. Uma amostra que descarta uma operação com perda e retorna zero ainda pode ser recusada pela regra histórica de mesma avaliação. A marca não mede erro direto nem prova existência de raiz.

## Reprodução e custo

Use o checkout de 84bdd59 e execute `./build.sh`, `python3 qa/suite.py --seed 20261215`, `AKADE_GC_STRESS=1 python3 qa/suite.py --seed 20261215`, `./testar-memoria-sanitizada.sh` e `./medir-cobertura.sh`. Para o comparativo anterior use o mesmo gerador com `--compiler` apontando para o akadec extraído de 9a7c98b. Execute o gate no commit que inclui o catálogo com `bash .github/qa/executar.sh 9a7c98b /tmp/akade-origem-gate`, usando um destino inexistente.

[Cobertura](evidencias/origem-cobertura.txt) · [Capturas individuais](evidencias/origem.txt) · [Sanitizers](evidencias/origem-sanitizers.txt) · [Backlog de desempenho](../backlog-tecnico.md) · [AKFLUX](evidencias/origem-flux.csv) · [AKSOLVER](evidencias/origem-solver.csv) · [Newton vetorial](evidencias/origem-system.csv)
