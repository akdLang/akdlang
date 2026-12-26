# akdLang · CORE-003-11 · Contrato aprovado de Bool

**Aprovado pelo responsável, incluindo os complementos. Primeira entrega incremental.** A proposta descreve a linguagem-alvo. A [especificação atual](specification/TYPE_SYSTEM.md) continua descrevendo 267554f. Os exemplos com Bool são candidatos a testes futuros.

## 1. Contrato apresentado pelo responsável

`Bool` é um tipo primitivo próprio. Seus únicos valores são `FALSE` e `TRUE`, representados por 0 e 1. A declaração sem inicializador produz `FALSE`. O valor é escalar, sem objeto de heap ou gestão própria pelo GC. `Psh` imprime `0` ou `1`. A nomenclatura segue o prefixo escalar `$VR_`.

```akdl
Bool Fcc_POSITIVO(Double $VR_VALOR) ::
    ret $VR_VALOR > 0;
::EFcc

Int Fcc_MAIN() ::
    Bool $VR_ATIVO = TRUE;
    Bool $VR_VALIDO = FALSE;
    Bool $VR_RESULTADO;
    Psh >> $VR_RESULTADO;
    $VR_RESULTADO = $VR_ATIVO && !$VR_VALIDO && Fcc_POSITIVO(2.0);
    Int $VR_LEGADO = $VR_RESULTADO;
    Psh >> $VR_RESULTADO >> $VR_LEGADO;
    ret 0;
::EFcc
```

Saída proposta `011` sem quebra final. O programa testa valor inicial, chamada, operadores, atribuição e impressão. Deve existir um teste separado para cada regra.

- Literais TRUE/FALSE, comparações válidas e operadores lógicos produzem Bool. Preservar a ordem, precedência e curto-circuito vigentes. A igualdade entre Str e a comparação entre File e NULL também produzem Bool. A entrega de Bool isolada preserva os pares de operandos não numéricos já comparáveis.
- Atribuição de número a Bool é proibida, inclusive para literais 0 e 1. Para obter um predicado, escrever uma comparação explícita, por exemplo `$VR_N != 0`.
- Em contexto numérico, promover Bool a Int 0 ou 1 antes de aplicar as regras numéricas atuais. `TRUE + TRUE` produz Int 2. Preservar `Int $VR_RESULTADO = 10 > 5;`.
- IF, WHILE e FOR aceitam Bool e mantêm as condições numéricas históricas. Zero e −0 são falsos. NaN e ambos os infinitos continuam verdadeiros no teste numérico atual. Reavaliar essa política separadamente em CORE-002 e CORE-012. O uso em condição não cria conversão implícita para armazenamento em Bool.

## 2. Complementos técnicos aprovados

| Contexto | Regra aprovada | Verificação discriminante |
|---|---|---|
| Inicialização, atribuição, argumento e retorno com destino Bool | Aceitar somente expressão Bool. Rejeitar número, Str, NULL, File, agregado ou avançado na compilação | `ret 1;` em função Bool deve falhar. `ret 1 > 0;` deve compilar |
| Destino Int, Float ou Double | Promover Bool a Int e então usar a conversão vigente | `Double $VR_D = TRUE;` produz 1.0 |
| Operadores aritméticos, inclusive sinal, potência e resto | Promover antes de resolver o operador. O resultado aritmético não é Bool | `-TRUE` produz Int −1. `Bool $VR_B = TRUE + FALSE;` deve falhar |
| Comparação numérica mista e comparação entre Bool | Preservar o resultado histórico após promoção numérica | `TRUE == 2` é falso. `FALSE < TRUE` é verdadeiro |
| Operadores lógicos | Aceitar Bool e as condições numéricas existentes. Preservar guardas e metadados | `FALSE && (1/0)` não avalia a divisão. `!2` é FALSE |
| Índices e argumentos inteiros de nativas | Promover para os usos legados, sem relaxar os testes de limites, forma, domínio ou aridade | `$VR_A[10>5]` seleciona 1. TRUE como MaxIter equivale a 1 |
| Declarações de dimensão | Manter o requisito atual de literal inteiro decimal | `Int $VR_A[TRUE];` continua inválido |
| Escritas não canônicas | Rejeitar ++, -- e Scn direto em Bool nesta etapa. Uma variável Int pode receber Scn e ser comparada explicitamente | Jamais armazenar 2 ou −1 em Bool |
| Arrays | Adiar arrays de Bool até CORE-007. Manter os arrays numéricos atuais, inclusive expressões Bool nos inicializadores numéricos | Não ampliar os tipos de elemento por efeito da promoção |
| Funções | Permitir parâmetros e retornos Bool por valor. Preservar a exigência de Int Fcc_MAIN() e as assinaturas exatas de callbacks científicos | Uma função Bool(Double) não substitui Double(Double) |
| Predicados das bibliotecas | Manter os retornos Int publicados, sem reclassificar as APIs | Para uma função que retorna Int, usar `Fcc_ISFINITE($VR_X) != 0` como inicializador Bool |

**Retorno aprovado.** Rejeitar uma nova função Bool se houver caminho alcançável até o fim sem retorno explícito. Não introduzir FALSE implícito no epílogo. Preservar o comportamento das funções históricas. Limitar a verificação ao contrato dos novos tipos, sem iniciar o CORE-007.

## 3. Impacto arquitetural

- Preservar os códigos de tipos existentes. Preferir um slot de oito bytes contendo o valor canônico, mantendo a convenção de chamada atual. Um Bool não requer alocação, mas sua dependência de underflow pode exigir marca auxiliar como a de outro escalar.
- Em [akdlangc.cpp](../akdlangc.cpp), verificar enum Ty, isType/type, tyName, numeric, convert, truth, primary, unary, binary, land e expr. O código usa ordenação de etiquetas e max para decidir caminhos. Tratar o tipo lógico explicitamente antes da promoção aritmética. Condição sobre Bool deve interpretar 0/1 como inteiro.
- Verificar as comparações diretas com I em address, iterativeCall, systemCall e numericalCall. Fcc_ABS usa o tipo para escolher a variante inteira. A mudança indevida para Double quebra `Fcc_ABS(TRUE)%2`.
- Conferir Psh, Scn, atribuição e depurador. A condição `x>=C` no despacho de impressão pode encaminhar incorretamente uma etiqueta nova para objetos avançados. No [runtime](../runtime.c), distinguir valor lógico, bit de proveniência e handle. Conferir as mensagens e as tabelas do editor sem mudar o nome do executável nessa etapa.
- Em callbacks, testar perda antes da comparação, marca passando por variável, argumento, retorno, promoção e decisão de controle. Preservar a distinção entre operando avaliado, descartado e não alcançado por curto-circuito. Revalidar BUG-AKSOLVER-002 e 003.

## 4. Plano de homologação

A [campanha de referência](CORE-003-BOOL-LEGADO.json) contém 20 programas sem declaração Bool executados com akadec em 267554f. SHA-256 do binário `51658df835100f60833f9bb9eb86837571f414f32e2bb4bed229bd3a45472b3a`. Para cada fonte, executar `./akadec p.akdl -o p.bin` e depois `./p.bin` em diretório novo, sem stdin. Todos os programas retornaram 0, com stdout igual ao esperado e stderr vazio. São controles adicionais da base, não testes da implementação futura.

1. Reproduzir os 20 programas sem alterações na revisão candidata. Comparar status, stdout e stderr. A comparação encadeada `3<2<1` deve conservar a associação à esquerda.
2. Ampliar a matriz original de 330 para 396 combinações de tipos e contextos. São 12 origens (11 tipos e NULL), 11 destinos e três contextos (atribuição, argumento, retorno). Das 66 combinações novas, em cada contexto aceitar Bool para Bool, Int, Float e Double e rejeitar as outras 18. Total adicional de 12 aceitações e 54 rejeições. São combinações planejadas, sem contar variações de valor.
3. Testar separadamente os dois valores e os dois sentidos das expressões mistas, declaração sem inicializador, reentrada em laços, passagem por valor, escrita inválida, igualdade de Str e File/NULL, condições, curto-circuito com efeito visível, diagnóstico, editor e debug. Verificar o tipo por contexto que discrimine Bool de Int. A impressão de 1, isoladamente, não prova a distinção.
4. Preservar as 5.412 verificações e os 262 cenários históricos. Acrescentar CTs individualizados antes de alterar a implementação. Executar regressão, GC sob estresse, sanitizers, cobertura e comparação de desempenho em condições e callbacks. Não somar as campanhas auxiliares à contagem obrigatória sem catalogá-las.

As 396 combinações são um subconjunto cumulativo da [matriz consolidada](CORE-003.md). A complexidade do tipo escalar é média. A integração com conversões, callbacks e validação de retornos tem risco maior. As demais entregas aprovadas continuam separadas.
