# akdLang · CORE-003 · Contrato consolidado do sistema de tipos

**Aprovado pelo responsável do projeto.** O [contrato de Bool](CORE-003-BOOL.md) e seus complementos foram aprovados. A sequência de entregas começa por Bool. A aprovação do contrato não equivale à homologação do executável. Os exemplos de sintaxe futura especificam resultados de aceite. As alterações executáveis seguem as entregas homologadas abaixo.

## Roadmap de entregas

Bool, Byte e Char estão homologados. O responsável do projeto homologou VOID em `4d1810404007bd69318505d5aff763e702df0995`. O [PR #24](https://github.com/thiagoalanjs/akade-lang/pull/24) foi integrado à develop em [14aeb66](https://github.com/thiagoalanjs/akade-lang/commit/14aeb66ab57964e6be0c0e3b2a4b70dfdd0756f1). O [gate de integração](https://github.com/thiagoalanjs/akade-lang/actions/runs/51151989959) aprovou 6.297 verificações em 300 cenários. A árvore de arquivos é idêntica à homologada. TECH-006 permanece aberta.

NULL para File (T05) foi homologado em `cd8b36b` e integrado pelo [PR #25](https://github.com/thiagoalanjs/akade-lang/pull/25) em `bf4d3ab`. O [gate de integração](https://github.com/thiagoalanjs/akade-lang/actions/runs/51171754607) aprovou 6.343 verificações em 304 cenários na mesma árvore do merge.

O [PR #26](https://github.com/thiagoalanjs/akade-lang/pull/26) integrou [DEFINITION (T06)](CORE-003-DEFINITION.md) em `c05521a` e concluiu o escopo aprovado do CORE-003. EMPTY e STRONG DEFINITION permanecem adiados.

## Base de referência

Referência de compatibilidade em `267554f`, versão `0.1-alpha.6.1`. Aplicam-se o [aceite do CORE-001](CORE-001-ACEITE.md), os [tipos observados](specification/TYPE_SYSTEM.md) e os IDs do [inventário](LANGUAGE_FEATURE_INVENTORY.tsv). Mantêm-se a nomenclatura akdLang, `.akdl` e akdLangc como alvo. A migração de nomes e os demais COREs ficam fora desta entrega.

## Decisão humana em bloco

T01 a T09 aprovadas em bloco. EMPTY e STRONG DEFINITION permanecem adiados. As entregas seguintes dependem da validação da anterior.

| ID | Objeto | Decisão aprovada | Consequência |
|---|---|---|---|
| T01 | Char · `1 | Um escalar Unicode, literal com aspas simples, comparação ordinal e saída UTF-8 | Preserva Str por bytes. U+0000 pode ser impresso, mas falha ao virar Str |
| T02 | Byte · `2 | Octeto sem sinal, construção verificada e promoção a Int | Sem redução modular, escrita direta por Scn ou armazenamento compacto |
| T03 | VOID · `3 | Apenas retorno de função, com `ret;` ou fim do corpo | Chamada apenas como instrução, sem valor implícito |
| T04 | EMPTY · `4 | Adiar até haver domínio e consumidor definidos | Sem sentinela universal ou nova grafia reservada |
| T05 | NULL · `5 | Consolidar exclusivamente para File | Preserva igualdade, identificadores e ciclo de vida do recurso |
| T06 | DEFINITION · `6 | Alias transparente de tipo declarável, no arquivo | Mesma identidade, ABI, inicialização e restrições da base |
| T07 | STRONG DEFINITION · `7 | Adiar a identidade nominal | Sem construtores nominais ou reserva de STRONG |
| T08 | Conversões · `8 | Adotar a matriz e somente as quatro formas explícitas descritas | Separar erro estático de falha de domínio em execução |
| T09 | Integração · `9 | Grafias contextuais, retorno explícito também para Byte e Char, sem novos arrays ou assinaturas nativas | Preserva escopos, ABI histórica, instrumentação e bibliotecas |

## 1. Char · CORE-003-12

1. **Sintaxe.** `Char $VR_C = 'é';`. Uma aspa simples abre e fecha o literal. Aceitar um escalar em UTF-8 estrito ou um escape entre `\\`, `\'`, `\n` e `\t`. Exigir forma de escape para barra invertida e apóstrofo. Proibir quebra física de linha e NUL bruto no literal.
2. **Semântica.** Uma posição de código escalar, sem normalização, regras de localidade ou agrupamento de símbolos visuais. `'é'` difere da sequência U+0065 U+0301, que tem dois escalares.
3. **Representação.** Inteiro sem sinal em slot de oito bytes, bits altos zerados. UTF-8 somente na entrada textual e saída.
4. **Limites.** U+0000 a U+10FFFF, excluídos U+D800 a U+DFFF. São 1.112.064 valores. Rejeitar UTF-8 truncado, codificação excessivamente longa, substitutos e valores além do limite.
5. **Inicialização.** Sem inicializador, U+0000. `Psh` emite os bytes correspondentes por comprimento, inclusive um byte 00 para U+0000.
6. **Operadores.** Atribuição e `== != < <= > >=` entre Char, com comparação ordinal e resultado Bool. Sem aritmética, concatenação direta, condição, índice ou incremento. Scn lê um escalar conforme o [contrato aprovado de Char](CORE-003-CHAR.md).
7. **Conversões.** Identidade implícita. `Char(i)` valida Int, `Int(c)` devolve o escalar e `Str(c)` codifica de um a quatro bytes. Esta última falha em U+0000 para impedir truncamento de Str. Sem conversão inversa de Str.
8. **Funções.** Passagem por valor. `Char Fcc_ECO(Char $VR_C) :: ret $VR_C; ::EFcc` preserva o escalar. Retorno exige expressão Char.
9. **Impacto.** Compilador valida o literal e o tipo. Runtime verifica domínio e emite bytes. Char não cria raiz de GC. A construção de Str segue alocação, limites e proteção de temporários existentes.
10. **Compatibilidade.** Aspas duplas continuam produzindo Str. Manter comprimento, índices e comparação por bytes existentes. Sem alteração na leitura de arquivos.
11. **Exemplos.** `Int('😀')` produz 128512. `Char $VR_C = "A";`, `''` e `'ab'` falham na compilação. `Char(55296)` falha em execução.
12. **Aceite.** Conferir ida e volta em 0, 127, 128, 2047, 2048, 55295, 57344, 65535, 65536 e 1114111. Rejeitar −1, 55296, 57343 e 1114112. Testar escapes, bytes inválidos, sequência combinante, comparação e saída hexadecimal de `'😀'` igual a `F0 9F 98 80`. Verificar `Str(Char(0))` e conversões sucessivas sob GC forçado.

## 2. Byte · CORE-003-13

[Contrato da entrega](CORE-003-BYTE.md) · [468 combinações exercitadas e respectivos CTs](testes/byte-matriz.tsv)

1. **Sintaxe.** `Byte $VR_B = Byte(255);`. Literais decimais inteiros continuam Int.
2. **Semântica.** Inteiro sem sinal com domínio de um octeto, sem aritmética modular implícita.
3. **Representação.** Slot de oito bytes com os 56 bits altos zerados. Nenhuma promessa de empacotamento ou layout de arquivo.
4. **Limites.** 0 a 255 inclusive. Fora disso, falhar antes da escrita, sem saturar ou truncar.
5. **Inicialização.** Zero por padrão. Inicializador do tipo Byte ou construção explícita a partir de Int.
6. **Operadores.** Atribuição Byte. Promover a Int antes de sinais, `+ - * / % ^`, comparações e operações mistas. Aplicar regras históricas de overflow e divisão. Condições e lógica usam zero falso. Aceitar índice por promoção com verificação de limites. `Psh` decimal. Rejeitar `++`, `--` e Scn direto.
7. **Conversões.** Identidade e promoção a Int, Float ou Double. `Byte(i)` exige um operando Int exato. Proibir entrada direta de Bool, Char, Float ou Double no construtor.
8. **Funções.** Por valor. `Byte Fcc_ECO(Byte $VR_B) :: ret $VR_B; ::EFcc` aceita `Byte(1)` e rejeita `1`. Um retorno Int pode receber Byte por promoção.
9. **Impacto.** Compilador distingue o tipo de armazenamento do resultado aritmético. Runtime valida a faixa antes de construir o valor. Sem heap ou raiz do GC.
10. **Compatibilidade.** Não alterar Int, arrays existentes, dimensões literais, representação dos agregados ou AKFILE.
11. **Exemplos.** `Int $VR_N = Byte(255) + Byte(1);` produz 256. `Byte $VR_B = 1;` falha na compilação. `Byte(Byte(255) + 1)` falha em execução.
12. **Aceite.** Percorrer os 256 valores, comparar impressão e promoção com o inteiro de referência. Rejeitar −1 e 256, testar `-Byte(1)` igual a −1, `Byte(5) % 2` igual a 1, divisor zero, índices dentro e fora do limite, condição zero e retorno sem expressão.

## 3. VOID · CORE-003-14

[Implementação e exemplo](CORE-003-VOID.md) · [Casos e evidências](testes/void.md)

1. **Sintaxe.** `VOID Fcc_AVISO() :: Psh >> "ok"; ret; ::EFcc`. Parâmetros vazios continuam escritos `()`.
2. **Semântica.** A chamada executa efeitos e devolve o controle ao chamador. Só cabe como instrução.
3. **Representação.** Categoria de assinatura do compilador. Nenhum slot de resultado ou metadado de valor. O registrador de retorno é irrelevante para o chamador.
4. **Limites.** Nenhum valor possível. Vedado como variável, elemento, parâmetro, alias, retorno de Fcc_MAIN ou callback científico.
5. **Inicialização.** Inaplicável. `ret;` e fim do corpo são saídas válidas. Não sintetizar zero.
6. **Operadores.** Nenhum. Vedados impressão do resultado, comparação, condição e uso em expressões.
7. **Conversões.** Nenhuma. Descartar o resultado de uma chamada historicamente permitida mantém sua semântica.
8. **Funções.** Parâmetros normais preservam tipos e ordem. Rejeitar `ret expressão;` em VOID e `ret;` em função com valor.
9. **Impacto.** Compilador verifica o contexto antes da emissão. Runtime preserva convenção de pilha, profundidade e orçamento de callbacks. Toda saída desfaz o quadro e libera suas raízes temporárias. Efeitos sobre objetos compartilhados e suas marcas persistem.
10. **Compatibilidade.** Preservar `Int Fcc_MAIN()` e epílogos históricos. Não reinterpretar ausência de retorno antiga como VOID.
11. **Exemplos.** `Fcc_AVISO();` imprime `ok` uma vez. `Int $VR_N = Fcc_AVISO();` e `VOID Fcc_X() :: ret 0; ::EFcc` falham na compilação.
12. **Aceite.** Comparar saída por fim natural e retorno antecipado, comprovar que a instrução após retorno não produz efeito, rejeitar VOID como argumento e testar chamadas repetidas com temporários Str e mutações em Vector sob GC forçado.

## 4. EMPTY · CORE-003-15

1. **Sintaxe.** Adiar. Nenhuma produção para literal ou tipo EMPTY.
2. **Semântica.** Não há uma única operação que distinga ausência, fim de arquivo, valor vazio e falha em todos os domínios. Manter o contrato de cada operação.
3. **Representação.** Sem etiqueta, sentinela ou bit adicional.
4. **Limites.** Nenhum valor EMPTY disponível.
5. **Inicialização.** Cada tipo mantém o próprio padrão. Não injetar EMPTY em declarações.
6. **Operadores.** Nenhum teste genérico de vazio. Usar predicado do domínio.
7. **Conversões.** Nenhuma relação com `""`, `0`, `FALSE`, NULL ou VOID.
8. **Funções.** Não usar como parâmetro, retorno ou substituto de erro.
9. **Impacto.** Compilador mantém a resolução de identificadores. Runtime e GC permanecem sem representação adicional.
10. **Compatibilidade.** Preservar grafias válidas de identificadores e os contratos atuais de EOF, texto e recursos.
11. **Exemplos.** `Str $VR_S = "";` e `$VR_S == ""` são válidos. `Str $VR_S = EMPTY;` não define uma sentinela e falha sem um símbolo válido.
12. **Aceite.** Confirmar comprimento zero para texto vazio, igualdade de File nulo com NULL e falsidade de zero em condição separadamente. Rejeitar uso de EMPTY como tipo ou constante embutida. Reabrir apenas com domínio, representação e consumidores especificados.

## 5. NULL · CORE-003-16

[Contrato de uso](CORE-003-NULL.md) · [Sondagens e evidências](testes/null.md)

1. **Sintaxe.** `File $VR_F = NULL;`. NULL é uma expressão literal com destino restrito.
2. **Semântica.** Ausência de identificador de arquivo. Um identificador fechado pode continuar diferente de zero e ser inválido para operações.
3. **Representação.** Etiqueta interna N, valor zero no slot de File. Não expõe ponteiro.
4. **Limites.** Uma sentinela de recurso. Não torna outros tipos anuláveis.
5. **Inicialização.** File sem inicializador começa nulo. Atribuir NULL substitui apenas a variável de destino.
6. **Operadores.** Atribuição a File, igualdade e desigualdade entre File e NULL nos dois sentidos, File com File e NULL com NULL. Resultado Bool conforme contrato aprovado. Sem Psh direto, condição direta ou aritmética.
7. **Conversões.** NULL para File implícita. Sem construção por inteiro, cast para número ou conversão para Str.
8. **Funções.** `File Fcc_NULO() :: ret NULL; ::EFcc` é válido. Parâmetro File aceita NULL por valor, sujeito às pré-condições da operação chamada.
9. **Impacto.** Compilador conserva a distinção N e File. Runtime valida o identificador ao usá-lo. Atribuir NULL não fecha o recurso nem delega fechamento ao GC.
10. **Compatibilidade.** Manter a tabela de recursos e o compartilhamento entre cópias. Fechar por um alias invalida o uso pelos demais.
11. **Exemplos.** `File $VR_F;` seguido de `$VR_F == NULL` produz verdadeiro. `File $VR_F = 0;` e `Str $VR_S = NULL;` falham na compilação.
12. **Aceite.** Exercitar ambos os sentidos de igualdade, `NULL != NULL` falso, passagem e retorno nulos, atribuição de NULL a uma cópia com a outra ainda utilizável e operação sobre alias fechado com diagnóstico. Usar somente operações existentes de AKFILE.

## 6. DEFINITION · CORE-003-17

1. **Sintaxe.** `DEFINITION Distancia = Double;` em escopo de arquivo, após diretivas e antes das funções. Nome com inicial ASCII maiúscula seguida de letras ASCII, dígitos ou sublinhados, com distinção de caixa. Proibir colisão com tipo, palavra da linguagem, biblioteca em uso, alias ou nome de função. Preservar prefixos de funções e variáveis.
2. **Semântica.** Segundo nome transparente para um tipo declarável. Resolver para a base antes da verificação de compatibilidade. Não produz isolamento entre unidades físicas.
3. **Representação.** Tabela de símbolos do compilador guarda grafia, localização e tipo canônico. Código nativo usa exatamente a base.
4. **Limites.** Lado direito restrito a tipo declarável ou alias anterior do mesmo arquivo. Sem referência futura, recursão, redefinição, forma de array, expressão, VOID, NULL ou EMPTY. Mantêm-se limites da base.
5. **Inicialização.** Mesmas regras da base, inclusive valor padrão, restrições de construção e prefixos `$VR_` ou `$VT_`.
6. **Operadores.** Exatamente os da base. Resultados seguem as regras canônicas. Não acrescentar sobrecarga.
7. **Conversões.** Alias e base são idênticos nos dois sentidos. Dois aliases da mesma base também. Não criar construtores pelo nome do alias.
8. **Funções.** Parâmetros e retornos usam o tipo canônico, inclusive para verificar assinatura exata de callback. Manter a grafia de entrada `Int Fcc_MAIN()`. Alias de Bool, Byte ou Char mantém obrigação de retorno. Alias histórico preserva o epílogo da base.
9. **Impacto.** Compilador resolve uma vez e mostra nome e base em diagnóstico. Runtime, códigos de tipo, marcas e raízes do GC seguem a base, inclusive handles compartilhados e objetos avançados.
10. **Compatibilidade.** O CORE-001 fixa DEFINITION como grafia. A transparência é a proposta desta etapa. Manter convenções de bibliotecas, escopo de arquivo e APIs existentes.
11. **Exemplos.** Após a definição acima, `Distancia $VR_D = 2.5; Double $VR_X = $VR_D;` é válido. `DEFINITION Ciclo = Ciclo;` e `DEFINITION Nada = VOID;` falham na compilação.
12. **Aceite.** Testar cadeia válida, duplicata, colisão, ordem, ciclo e referências entre arquivos sem visibilidade. Comparar diagnósticos e saídas com a base. Validar alias de Vector por mutação compartilhada, File por fechamento, Str sob estresse e Double com marca de underflow. Confirmar que alias de Bool rejeita 1.

## 7. STRONG DEFINITION · CORE-003-18

1. **Sintaxe.** Adiar. `STRONG DEFINITION Metros = Double;` ilustra somente a alternativa avaliada.
2. **Semântica.** A identidade nominal permitiria separar Metros e Segundos mesmo com base igual. Replicar a transparência de DEFINITION não acrescentaria proteção. Adotar identidade nominal agora exigiria definir como cada operação preserva ou perde a unidade.
3. **Representação.** Nenhuma etiqueta nesta etapa. Uma alternativa futura usaria identidade no compilador e representação física da base, sujeita à validação das fronteiras nativas.
4. **Limites.** Nenhum tipo nominal disponível. Cada declaração futura criaria uma identidade distinta, tornando a matriz dependente do programa.
5. **Inicialização.** Sem valor padrão nominal. Uma futura construção teria de distinguir literal, conversão e cópia de mesma identidade.
6. **Operadores.** Nenhum operador nominal autorizado. Herança automática de aritmética permitiria, por exemplo, tratar o produto de dois comprimentos como comprimento.
7. **Conversões.** Não criar ponte implícita com a base nem construtores nominais. Uma futura proposta precisaria controlar entrada e saída explicitamente.
8. **Funções.** Sem assinaturas nominais. A igualdade de representação física seria insuficiente para autorizar troca de parâmetros.
9. **Impacto.** Nenhuma mudança no compilador, runtime ou GC. A alternativa exigiria identidade nos diagnósticos, validação de callbacks e preservação de raízes e marcas da base.
10. **Compatibilidade.** Preservar STRONG sem reserva adicional. Não reinterpretar aliases transparentes já declarados.
11. **Exemplos.** Sob T06, `DEFINITION Metros = Double;` e `DEFINITION Segundos = Double;` admitem atribuição mútua. A forma com STRONG deve ser rejeitada como declaração nesta etapa.
12. **Aceite.** Testar a aceitação transparente e a rejeição da forma nominal. Só reconsiderar com exemplos de incompatibilidade desejada, operadores dimensionais, conversões, limites de ABI e testes por identidade.

## 8. Matriz completa · CORE-003-01 a 13, 16, 19 e 20

A linha fornece o tipo da expressão já resolvida e a coluna fornece o tipo exigido. A mesma grade se aplica a atribuição (inclui inicialização), argumento comum por valor e retorno com expressão. O [TSV com as 546 decisões individuais](CORE-003-MATRIZ.tsv) identifica cada tripla por contexto, origem e destino. A grade é a visualização agrupada das mesmas decisões.

| Origem ↓ / destino → | Int | Float | Double | Str | Matrix | Vector | File | BigInt | BigRat | Complex | Bool | Byte | Char |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Int | I | C | C | X | X | X | X | X | X | X | X | E | E |
| Float | T | I | C | X | X | X | X | X | X | X | X | X | X |
| Double | T | C | I | X | X | X | X | X | X | X | X | X | X |
| Str | X | X | X | I | X | X | X | X | X | X | X | X | X |
| Matrix | X | X | X | X | I | X | X | X | X | X | X | X | X |
| Vector | X | X | X | X | X | I | X | X | X | X | X | X | X |
| File | X | X | X | X | X | X | I | X | X | X | X | X | X |
| BigInt | X | X | X | X | X | X | X | I | X | X | X | X | X |
| BigRat | X | X | X | X | X | X | X | X | I | X | X | X | X |
| Complex | X | X | X | X | X | X | X | X | X | I | X | X | X |
| Bool | P | P | P | X | X | X | X | X | X | X | I | X | X |
| Byte | P | P | P | X | X | X | X | X | X | X | X | I | X |
| Char | E | X | X | E | X | X | X | X | X | X | X | X | I |
| NULL | X | X | X | X | X | X | N | X | X | X | X | X | X |

- **I** indica identidade. Para Matrix e Vector copia-se o handle, preservando a forma e o compartilhamento. Os limites existentes de 8.192 células e de 16.384 bits por componente GMP permanecem.
- **C** indica conversão numérica histórica. Int passa por Double ao virar Float. O estreitamento a Float pode arredondar novamente ou produzir infinito. Float já é transportado em Double. Testar vizinhos de 2²⁴ e 2⁵³.
- **T** indica truncamento para zero, apenas com valor finito no intervalo [−2⁶³, 2⁶³). Testar limites, frações negativas, NaN e ambos os infinitos. A expressão é estaticamente compatível, mas um valor inválido falha em execução.
- **P** promove Bool ou Byte a Int antes da regra numérica do destino. **N** converte a sentinela NULL em File nulo.
- **E** rejeita a forma implícita e admite uma expressão explícita. **X** rejeita a transferência direta e não oferece conversão direta nova. Predicados e funções especializadas existentes continuam sujeitos aos seus próprios contratos.

A [Sprint 02](SPRINT-02.md#conversões) amplia as formas explícitas. O texto a seguir registra o contrato original.

As quatro formas explícitas propostas são `Byte(Int)`, `Char(Int)`, `Int(Char)` e `Str(Char)`, com o nome do tipo do operando usado aqui como notação. Exigem o tipo canônico exato e avaliam o operando uma única vez. Sem encadeamento automático de construtores. Por exemplo, `Byte(Int('A'))` produz 65 e `Byte('A')` falha. Após a construção, aplicar a matriz ao tipo do resultado. As quatro formas exigem testes positivos e negativos próprios, inclusive nos três contextos.

**Contagem sem duplicação.** Os dez tipos históricos mais Bool, Byte e Char fornecem 13 destinos. NULL acrescenta uma origem. São 14 × 13 = 182 pares dirigidos, cada um em três contextos, totalizando **546 combinações**. Por contexto há 13 identidades, seis conversões entre números históricos, seis promoções e uma conversão de NULL. As 26 aceitações e 156 rejeições por contexto somam **78 aceitações e 468 rejeições implícitas**. As 12 posições E já integram as rejeições. Os testes com construtor explícito exercitam outra expressão.

A base ocupa 330 posições. Bool adiciona 66 e leva a 396. Byte adiciona 72 e leva a 468. Char adiciona 78 e leva a 546. Esses totais são cumulativos. O conjunto de cada linha no TSV indica a primeira entrega em que a tripla existe.

VOID não produz valor. EMPTY e tipos fortes ficam adiados. DEFINITION resolve para a base. Arrays legados não circulam como valores autônomos. Escritas em células, referências de saída, operadores, limites de valor, chamadas nativas e assinaturas exatas são verificações adicionais. Não multiplicar a matriz por grafias, valores, caminhos de controle ou execuções sob sanitizers.

## 9. Invariantes e homologação

### Semântica histórica e Bool aprovado

- Bool próprio, padrão FALSE, slot escalar 0 ou 1, impressão decimal, sem GC. Comparações permitidas e lógica produzem Bool. Número algum inicializa Bool implicitamente, inclusive 0 e 1. Promover na direção histórica dos usos numéricos. Respeitar integralmente os [complementos aprovados](CORE-003-BOOL.md).
- Em IF, WHILE, FOR e lógica, +0 e −0 permanecem falsos. Finitos não nulos, NaN, +∞ e −∞ permanecem verdadeiros quando chegam à condição como números válidos para avaliação. Usar a regra histórica de teste contra zero. Não truncar antes do teste. Manter comparações IEEE existentes, inclusive NaN diferente de si mesmo. Exercitar cada controle com saída limitada a uma iteração e efeitos observáveis.
- Preservar curto-circuito, ordem e tipos dos resultados numéricos. Verificar `TRUE + TRUE` igual a 2, `3<2<1` igual a 1 e `Fcc_ABS(TRUE)%2` igual a 1. Manter assinaturas publicadas, inclusive predicados Int. Não ampliar AKFILE ou bibliotecas científicas.

### Compilação e execução

- Reconhecer as novas grafias somente nas posições aprovadas, sem reserva global adicional. Verificar colisões antes de aceitar a mudança. Manter nomes e prefixos válidos do legado. Não introduzir arrays de Bool, Byte ou Char. Preservar a exigência de dimensões literais.
- Para Bool, Byte e Char, rejeitar saída alcançável sem retorno com valor. Uma sequência que termina em retorno ou uma seleção com todos os caminhos retornando satisfaz a prova. Na dúvida, considerar possível a saída de um laço. Não depender de otimização. Testar seleção incompleta, seleção completa, laço seguido de retorno e função histórica que alcança o epílogo.
- Erro de forma, contexto ou tipo interrompe a compilação com código 1. Domínio inválido de construção bem tipada interrompe a execução com código 2, inclusive se o argumento é constante. Indicar local, operação e domínio. Não antecipar falhas em trechos não avaliados.
- Em [akdlangc.cpp](../akdlangc.cpp), conferir classificação numérica, promoção por ordem de enumeração, índices, variantes de nativas e despacho de Psh. Em [runtime.c](../runtime.c), preservar códigos de tipo existentes, depurador, convenção de chamada e tratamento de handles. Nenhum novo escalar deve ser confundido com referência avançada.
- Manter a proveniência de underflow separada do valor. Cópia, comparação, conversão, promoção, alias, parâmetro, retorno, armazenamento e leitura devem conservar dependências. Proibir perda silenciosa nas fronteiras de código instrumentado, incluindo transformação em Str. Se a fronteira não puder representar uma dependência, aplicar diagnóstico conservador antes de perdê-la. Não marcar resultados independentes por compartilharem quadro ou slot reutilizado.
- Reexecutar BUG-AKSOLVER-002 e 003. Combinar zero exato, subnormal e perda marcada com resultado zero ou não nulo. Cobrir perda antes, durante e depois de callbacks aninhados, valor usado, descartado, sobrescrito e ramo não avaliado. Verificar guardas antes de condições e índices de leitura e escrita, preservação de FE_UNDERFLOW externo, independência da avaliação seguinte e ausência de contaminação de constantes limpas.

### Evidências e sequência condicionada à aprovação

Os [20 controles LEG-01 a LEG-20](CORE-003-BOOL-LEGADO.json) foram recompilados e reexecutados sem alteração em diretórios temporários com o binário de referência de SHA-256 `51658df835100f60833f9bb9eb86837571f414f32e2bb4bed229bd3a45472b3a`. Os 20 retornaram 0 na compilação e execução, com stdout esperado e stderr do programa vazio. A evidência se refere à base atual. A matriz e os novos exemplos permanecem planejados.

Após aprovação do conjunto, separar as entregas abaixo. Cada uma começa pelos testes, inclui os documentos e as evidências correspondentes e precisa passar pelo gate antes de prosseguir.

1. **Bool.** Fixar os controles e a matriz histórica, introduzir o contrato aprovado, alcançar 396 combinações e verificar callbacks, índices, lógica e retornos.
2. **Byte.** Exercitar domínio completo, promoção, erros de escrita e 468 combinações acumuladas.
3. **Char.** Conferir validação UTF-8, saída binária, construção de Str e 546 combinações acumuladas.
4. **VOID.** Conferir contextos, efeitos, pilha e GC. Sem nova coluna de valores.
5. **NULL e ausência.** Homologar a restrição a File e os controles negativos de EMPTY sem ampliar APIs.
6. **DEFINITION.** Conferir equivalência com cada base, nomes e diagnósticos. Manter STRONG DEFINITION indisponível conforme T07.

Preservar integralmente as [5.412 verificações em 262 cenários](QUALITY_GATE.md) e os 20 controles adicionais. Confrontar IDs e fontes com o catálogo antes de somar novos casos. Exigir 100% das verificações obrigatórias, zero falhas, ignorados ou regressões conhecidas. Manter GC sob estresse, ASan, UBSan, LSan, cobertura de linhas e branches, análise de qualquer redução e benchmarks comparáveis de condições, conversões e callbacks. Aplicar [CONTRIBUTING](../CONTRIBUTING.md) e [critérios de aceite](testes/aceite.md), com revisão técnica e autorização humana. Registrar por caso o ID, cenário, objetivo, pré-condições, fonte, entradas, reprodução, esperado independente, obtido, tolerância, diagnóstico, status, código automatizado, commit e evidência verificável. Não alterar expectativas para obter aprovação.
