# akdLang · CORE-004 · O4 · Literais inteiros

O [exemplo executável](../examples/literals.akdl) imprime `57005 13 255`. A [validação](testes/literals.md) inclui diagnósticos e testes de fronteira.

| Base | Prefixos | Dígitos | Exemplos |
|---|---|---|---|
| Hexadecimal | `0x` e `0X` | 0 a 9, A a F, a a f | `0xDEAD`, `0Xff` |
| Binária | `0b` e `0B` | 0 e 1 | `0b1010`, `0B11` |

Use pelo menos um dígito depois do prefixo. Zeros à esquerda são válidos. A letra E em `0xE+1` representa 14, portanto a expressão vale 15. Não há separador de dígitos, parte fracionária, expoente ou sufixo de tipo. Literais malformados como `0x`, `0b2` e `0x1G` produzem diagnóstico léxico AKD105 no editor.

O tipo é Int. A magnitude vai de zero a `0x7FFFFFFFFFFFFFFF` (2⁶³−1). O sinal é um operador externo. Uma magnitude maior causa erro na compilação (AKD106), inclusive em `-0x8000000000000000`. Para expressar o mínimo use `(-0x7FFFFFFFFFFFFFFF-1)`. Ultrapassar o limite em uma operação entre literais válidos continua gerando o diagnóstico aritmético em execução.

Aplicam-se as conversões de [CORE-003](CORE-003.md). Use `Byte(0xFF)` ou `Char(0x41)` explicitamente. As dimensões continuam decimais. A expressão de índice aceita as novas bases, como em `Int $VR_A[2]={1,2}; $VR_A[0b1]+=0xA;`.

## Implementação e compatibilidade

O lexer captura o prefixo e a sequência contígua de letras e dígitos ASCII, ponto, sublinhado ou cifrão. A conversão inteira de `std::from_chars` em base 2 ou 16 deve consumir a sequência inteira e caber em int64_t. Preservar a grafia original permite validar dimensões e emitir diagnósticos no intervalo correto. O token armazena um campo de 64 bits para o valor, com −1 indicando ausência. O custo da leitura é linear no tamanho do literal, com espaço auxiliar constante para a conversão.

O compilador emite o mesmo imediato Int usado para o decimal equivalente, sem conversão intermediária para Double. A ABI, o runtime, as bibliotecas e a leitura por Scn permanecem inalterados. Os operadores bit a bit e deslocamentos de O5 e O6 continuam adiados. A potência mantém a grafia `^`.
