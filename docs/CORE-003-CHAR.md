# akdLang · CORE-003 · Char

Um `Char` representa um escalar Unicode de U+0000 a U+10FFFF, excluindo U+D800…U+DFFF. O valor padrão é U+0000. O compilador usa um slot de 64 bits por valor, sem raiz de GC. `Byte` mantém o domínio 0…255 e as promoções numéricas próprias. Uma sequência com acento combinante pode exigir vários escalares.

Literais como `'A'`, `'é'` e `'😀'` usam UTF-8 estrito. Escapes aceitos são `\\`, `\'`, `\n` e `\t`. Literal vazio, vários escalares, quebra física de linha e NUL bruto são inválidos.

Atribuição, parâmetro e retorno exigem Char. Funções Char exigem retorno explícito. Os seis comparadores entre Char usam ordem de código e produzem Bool. Aritmética, condição direta, índices e incremento são inválidos. `Char(i)` verifica um Int em execução. `Int(c)` devolve seu ordinal. `Str(c)` aloca UTF-8 no GC e rejeita U+0000 para preservar a terminação de Str. Não há conversão implícita para Byte ou Int.

## Entrada e saída sem importação

1. `Scn << $VR_C;` consome exatamente um escalar UTF-8 a partir da posição corrente.
2. Espaço e tabulação são dados. Delimitadores deixados pela leitura numérica permanecem disponíveis.
3. CR e LF são consumidos separadamente, inclusive em CRLF.
4. BOM representa U+FEFF e o byte zero representa U+0000.
5. EOF antes do primeiro byte gera diagnóstico de EOF. EOF dentro do escalar gera diagnóstico de truncamento.
6. Sequências inválidas e falhas de leitura geram erro. Nenhuma leitura malsucedida atribui valor parcial. O processo encerra com código 2, sem sentinela.
7. `Psh >> $VR_C;` escreve de um a quatro bytes, inclusive NUL, sem normalização ou quebra de linha automática.

[Exemplo](../examples/char-eco.akdl) após reconstruir o compilador no Linux

```sh
./build.sh
./akdlangc examples/char-eco.akdl -o /tmp/char-eco
printf '😀' | /tmp/char-eco
```

A saída é `😀 128512` seguida de LF. O depurador mostra `U+1F600`. A [validação](testes/char.md) inclui entrada binária, conversões e propagação de underflow.
