# akdLang · CORE-003 · VOID

`VOID` só aparece na posição de retorno de função. A chamada é uma instrução independente. Os argumentos são avaliados uma vez, da esquerda para a direita. O corpo pode terminar naturalmente ou executar `ret;`. Nenhuma dessas saídas produz um valor.

```akdl
VOID Fcc_AVISO(Char $VR_C) ::
    Psh >> $VR_C;
    ret;
::EFcc

Int Fcc_MAIN() ::
    Fcc_AVISO('A');
    ret 0;
::EFcc
```

O programa imprime `A`. O [exemplo com duas chamadas](../examples/void-echo.akdl) imprime `AB!`. Para reproduzir em Linux, execute `./build.sh`, `./akdlangc examples/void-echo.akdl -o /tmp/void-echo` e `/tmp/void-echo`.

## Regras verificadas pelo compilador

- `ret 0;` em VOID e `ret;` em função com valor geram erro. `Int Fcc_MAIN()` continua obrigatório. O fim natural das funções históricas com valor conserva o epílogo anterior.
- `Psh >> Fcc_AVISO('A');`, `Int $VR_I=Fcc_AVISO('A');` e o uso da chamada em condições, argumentos ou operadores geram erro. As chamadas já permitidas que descartam um valor continuam válidas.
- VOID não pode declarar variável, array ou parâmetro, nem fornecer o retorno de um callback científico. A [matriz de 546 combinações](testes/char-matriz.tsv) continua inalterada porque VOID não fornece origem ou destino de valor.

## Implementação e limites

O compilador registra a categoria de retorno nas assinaturas antes de compilar os corpos. Assim reconhece funções posteriores e chamadas recursivas. Apenas uma chamada direta como instrução pode usar um procedimento. A geração de código reutiliza a convenção de argumentos e restaura a pilha do chamador.

O epílogo de VOID executa `leave` e `ret` sem sintetizar zero. Não há slot de resultado nem transferência de marca de retorno. Quando há parâmetros instrumentados, o procedimento recebe as marcas dos argumentos. Mutações em objetos compartilhados permanecem visíveis, inclusive as marcas das células. Um retorno libera o quadro da pilha. A coleta dos objetos que perderam as raízes segue a política normal do GC.

O custo da passagem de n argumentos é linear em n, além da avaliação das expressões. Recursão continua limitada pela pilha. Nenhum novo mecanismo de gerenciamento de memória ou callback foi introduzido. Consulte o [relatório de validação](testes/void.md).
