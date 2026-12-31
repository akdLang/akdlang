# akdLang · Sprint 06 · Arrays dinâmicos e de duas dimensões

O [exemplo executável](../examples/arrays-dinamicos.akdl) lê um array de tamanho informado na entrada e preenche uma tabela em outra função. A [validação](tests/arrays.md) lista os casos por regra.

```akdl
Int $VR_N;
Scn << $VR_N;

Int $VR_V[$VR_N];          // tamanho definido na execução
Double $VR_M[3][4];        // duas dimensões

$VR_M[1][2] = 5.0;
Psh >> Fcc_LEN($VR_V) \L;
```

## Regras

- O tamanho é qualquer expressão Int, inclusive uma CONST, avaliada uma vez na declaração. Não muda depois. Bool, Byte e Double são rejeitados.
- São aceitas uma ou duas dimensões, com elementos Int, Float ou Double e índices a partir de zero. Os elementos começam em zero.
- Um tamanho menor que 1 ou um índice fora dos limites encerra o programa com código 2, a linha e a mensagem. O tamanho literal `0` já é rejeitado na compilação.
- Uma declaração dentro de um laço cria um array novo a cada passagem.
- `Fcc_LEN` devolve o total de elementos e não exige biblioteca. Um array 3 x 4 devolve 12. Com AKTRIX, `Fcc_LEN` continua aceitando Vector. Uma função do programa com esse nome tem prioridade.

A inicialização segue a dos arrays e da Matrix: `= {1, 2}` ou `= {{1, 2}, {3, 4}}`. As posições omitidas ficam em zero. O excesso é rejeitado na compilação quando o tamanho é literal e encerra o programa nos demais casos.

## Funções

O parâmetro usa `[]` ou `[][]`, sem tamanho. O argumento é o nome do array, sem índice.

```akdl
Void Fcc_ZERAR(Int $VR_V[]) :: ... ::EFcc
Void Fcc_PREENCHER(Double $VR_M[][], Int $VR_LINHAS, Int $VR_COLUNAS) :: ... ::EFcc

Fcc_ZERAR($VR_V);
Fcc_PREENCHER($VR_M, 3, 4);
```

- A função recebe os mesmos dados, sem cópia. O que ela altera aparece em quem chamou. Uma [STRUCT](STRUCT.md), ao contrário, é copiada.
- A regra vale para todos os arrays numéricos, inclusive os de tamanho literal que já existiam.
- O tipo do elemento e o número de dimensões devem ser iguais aos do parâmetro. Não há conversão, e uma linha de um array de duas dimensões não pode ser passada separadamente.
- `Fcc_LEN` funciona no parâmetro, mas só informa o total. Em duas dimensões, passe também as linhas e as colunas.

## Memória

- Um array de uma dimensão com tamanho literal de 1 a 8192 continua na pilha, com o limite de 16.384 posições por função.
- Os demais ficam no heap e são liberados pelo coletor. O limite é de 64 MiB simultâneos (1 GiB por padrão desde 2026-12-30), separado dos limites de Str, Matrix e LIVE STRUCT. Os 64 MiB equivaliam a 8.388.608 elementos, ou 7.456.540 em funções executadas por AKSOLVER e AKFLUX, que guardam também as marcas de underflow.
- Quando um array novo não cabe no limite, o coletor roda antes de o programa encerrar.
- Um array declarado em um ramo que não executou não existe. Usá-lo encerra com `array nao inicializado`.

## Fora desta entrega

Redimensionar, retornar array, atribuir um array a outro, arrays de Str, STRUCT e outros tipos, arrays como campo de STRUCT e mais de duas dimensões. Matrix e Vector continuam exigindo dimensões literais.

## Compatibilidade

Programas válidos não mudam de resultado. `Int $VR_A[1+2]`, `Int $VR_A[0x2]` e `Int $VR_A[8193]` eram rejeitados e agora são aceitos. No editor, AKD305 indica erro de tamanho ou de dimensões, e o depurador mostra até 8 elementos.
