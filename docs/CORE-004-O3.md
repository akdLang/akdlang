# akdLang · CORE-004 · O3 · Atribuições compostas

[Exemplo executável](../examples/compound.akdl) · [Catálogo e evidências](testes/compound.md)

## Contrato aprovado

| Operador | Efeito sobre o valor anterior |
|---|---|
| `+=` | Soma |
| `-=` | Subtração |
| `*=` | Multiplicação |
| `/=` | Divisão, com truncamento para zero se ambos os operandos promovidos forem Int |
| `%=` | Resto inteiro com o sinal do dividendo quando não nulo |
| `^=` | Potência |

Use `alvo operador expressão;` como instrução ou `alvo operador expressão` no passo de FOR. O operador ocupa dois caracteres contíguos. O alvo deve existir e ser gravável. São válidos Int, Float, Double, seus aliases transparentes e células numéricas de arrays, Vector ou Matrix. A célula de Vector ou Matrix tem tipo Double.

A forma composta não produz valor. Declaração, inicialização de FOR, encadeamento e uso dentro de expressão são inválidos. Str mantém a concatenação com + em expressão. Bool e Byte promovem a Int à direita, mas não admitem escrita composta. Char não participa. O resto exige Int dos dois lados após promoção.

`Int $VR_I=3; $VR_I+=1.9;` grava 4. A operação soma em Double antes do truncamento. A escrita preserva os limites e os diagnósticos da [conversão para o destino](CORE-003.md). Overflow inteiro, divisão inteira por zero e expoente inteiro negativo continuam sendo erros. A divisão em ponto flutuante segue a semântica existente, inclusive infinitos e NaN. Converter esses valores em Int falha.

## Ordem e efeitos

1. Calcular uma única vez o endereço, incluindo índices em ordem de origem. Validar tipo, marca e limites antes do lado direito.
2. Salvar o valor anterior e sua marca. Avaliar a expressão da direita uma vez, com a precedência usual.
3. Aplicar a operação binária, converter ao tipo do alvo e gravar na posição original. Uma falha anterior à gravação não desfaz efeitos já realizados pela expressão.

Se a célula contém 4 e a função da direita escreve 8 nessa célula e devolve 2, `+=` grava 6. Reatribuir o parâmetro da função a outro vetor não altera o endereço salvo. A linguagem passa o identificador por valor e compartilha o objeto.

## Compilação e memória

O lexer reconhece os seis tokens. O compilador AOT empilha o endereço verificado e o valor anterior. Reutiliza a leitura, a operação binária, a conversão e a escrita existentes. O GC reconhece o endereço interno na pilha como raiz do objeto. O custo adicional de armazenamento por alvo é constante. Não há novo tipo, chamada de biblioteca obrigatória ou mudança da ABI.

Nos callbacks instrumentados, a marca do valor anterior e a do lado direito são combinadas antes da operação. A operação e a conversão podem produzir novas marcas. A distinção entre o indicador de underflow local e marcas de avaliações aninhadas segue [AKSOLVER](../AKSOLVER.md). Preservam-se os contratos O1 e O2, com as quatro conversões explícitas existentes. Literais em outras bases pertencem a O4. O5 e O6 seguem adiados.
