# akdLang — Academic Knowledge Development Language

## CORE-003 · Entrega 2 · Byte

Referência `8d018e2`, após homologação de Bool no PR #21. A entrega segue [T02, T08 e T09](CORE-003.md). O executável, então chamado `akadec`, hoje é [`akdlangc`](RENOMEACAO.md). Reconstrua com `./build.sh` em uma cópia de trabalho isolada com GCC, G++, binutils, Python e GMP de desenvolvimento. O binário histórico distribuído não contém esta entrega.

```akdl
Byte Fcc_IDENTIDADE(Byte $VR_VALOR) ::
    ret $VR_VALOR;
::EFcc

Int Fcc_MAIN() ::
    Byte $VR_A = Byte(255);
    Byte $VR_B;
    Bool $VR_OK = Fcc_IDENTIDADE($VR_A) > 100;
    Psh >> $VR_OK >> " " >> ($VR_A + 1) >> " " >> $VR_B \L;
    ret 0;
::EFcc
```

Saída `1 256 0` seguida de quebra de linha. Execute os [exemplos](../examples/byte-default.akdl) com `./akdlangc examples/byte-default.akdl -o /tmp/byte-default && /tmp/byte-default`. Há programas separados para [função identidade](../examples/byte-identity.akdl) e [comparação com resultado Bool](../examples/byte-bool.akdl).

## Decisões de linguagem

- `Byte` é um escalar sem sinal de 0 a 255, com prefixo `$VR_` e padrão zero a cada execução da declaração. Atribuição, argumento e retorno com destino Byte exigem Byte. A função Byte exige retorno em todos os caminhos estruturais. Um laço isolado pode executar zero vezes. `Fcc_MAIN` continua exigindo Int.
- Os literais 255, 128 e 200 dos exemplos candidatos são Int. Escreva `Byte(255)`, `Byte(128)` e `Byte(200)`. A forma implícita falha em compilação. O construtor exige exatamente um Int, avaliado uma vez. Rejeita Bool, Float, Double, Byte e demais tipos, inclusive valores fracionários e expressões reais que produziriam NaN ou infinito. Erro estático resulta em código 1.
- `Byte(-1)` e `Byte(256)` falham em execução com código 2. A verificação precede a escrita e não acontece em ramo ignorado. Nenhum valor é mascarado, saturado ou truncado pelo construtor. Uma conversão anterior e separada de Double a Int continua obedecendo ao contrato histórico de truncamento e faixa.
- Em `+ - * / % ^` e sinal unário, Byte promove a Int. O resultado segue a promoção usual para Int, Float ou Double. `Byte(0)-1` produz −1 como Int. Para armazenar de volta, a reconstrução explícita verifica o intervalo. Divisão inteira trunca para zero, divisor zero e overflow de Int mantêm os diagnósticos vigentes. Não há novos operadores bit a bit.
- Comparações e lógica produzem Bool. Zero é falso e os demais bytes são verdadeiros. O curto-circuito e os índices verificados de arrays, Vector e Matrix seguem as guardas históricas. Não há conversão implícita para Bool. Para testar explicitamente, use `$VR_B != 0`.
- `Psh` imprime decimal. `Scn` direto, `++`, `--` e arrays de Byte são rejeitados. Para ler, use `Scn << $VR_N;` com variável Int e em seguida `Byte($VR_N)`. Dimensões continuam exigindo literais inteiros.

## Arquitetura e compatibilidade

O lexer já reconhece a grafia como identificador. O parser reconhece o tipo em declarações e a construção em expressões. A etiqueta 12 foi anexada após Bool, preservando os códigos anteriores. O valor válido ocupa o slot existente de 64 bits com os 56 bits superiores zerados. Não há empacotamento, endereço público adicional, alocação no heap ou raiz própria do GC. A ABI nativa de parâmetros e retorno continua por valor.

O compilador emite a chamada a `ak_byte` com a palavra original. A comparação sem sinal com UINT8_MAX também rejeita todos os Int negativos. A operação devolve a palavra validada. O byte auxiliar de proveniência continua separado na pilha das funções instrumentadas. A chamada não limpa FE_UNDERFLOW nem sobrescreve a marca. A promoção de operandos é distinta da verificação de tipo exato em destino. A exibição no depurador usa inteiro decimal. IntelliSense identifica tipos, parâmetros, retornos e variáveis.

As assinaturas das nativas permanecem inalteradas. Os argumentos numéricos aceitam a promoção usual. Uma função que retorna Byte não serve como callback Double(Double). O [cenário 282](testes/cenarios/CEN-282.md) exercita zeros exatos, perda antes de uma chamada aninhada, derivada de amostras não nulas contaminadas, retorno não nulo, controle, índices, descarte, sobrescrita e curto-circuito. A política conservadora para zero com underflow na própria amostra permanece vigente.

## Compatibilidade e testes

A [matriz executada](testes/byte-matriz.tsv) associa cada tripla da [matriz aprovada](CORE-003-MATRIZ.tsv) ao seu CT. São 13 origens contando NULL, 12 destinos e três contextos, ou 468 combinações. As 396 anteriores foram preservadas. Byte acrescenta 24 por contexto, das quais quatro são aceitas (Byte para Byte, Int, Float ou Double). Total acumulado de 75 aceitações e 393 rejeições implícitas. O construtor explícito é testado separadamente. As linhas de Char continuam apenas no planejamento.

O [catálogo](testes/README.md#byte) acrescenta 160 verificações de linguagem, uma de editor e uma do harness com ASan, UBSan e LSan. As capturas referem-se à revisão de código `2791824`. A execução com GC sob estresse é adicional. O harness instrumenta C e a execução funcional cobre o código AOT. Não se atribui instrumentação de sanitizers ao código de máquina gerado.

Consulte o [relatório de cobertura e desempenho](testes/byte.md). TECH-006 permanece em aberto. As medições locais não comprovam reprodutibilidade binária entre ambientes. Não houve mudança de versão ou ampliação das bibliotecas.
