# CORE-003 · T06 · DEFINITION

`DEFINITION Distancia = Double;` dá outro nome a Double no arquivo atual. O [exemplo](../examples/definition.akdl) encadeia Metros sobre Distancia, passa 2,5 à função e imprime 5. As duas grafias são intercambiáveis com Double. O compilador permite somar distâncias e tempos se ambos forem aliases de Double.

## Contrato

Após o último CALL_LIB e antes da primeira função, declare o nome com inicial A a Z, seguida de letras ASCII, dígitos ou sublinhados. A caixa importa. Nomes duplicados, prefixo Fcc_, palavras da linguagem, tipos e bibliotecas em uso são inválidos. Com AKMATH, PI e E também são protegidos.

O lado direito aceita Int, Float, Double, Str, File, Matrix, Vector, Complex, BigInt, BigRat, Bool, Byte, Char ou um alias anterior. Referências futuras, ciclos, expressões, dimensões, VOID, NULL e EMPTY são inválidos. Um alias numérico pode declarar um array quando a base permite. O ponto de entrada exige a grafia `Int Fcc_MAIN()`.

Use o construtor original em conversões explícitas. Por exemplo, após `DEFINITION Octeto = Byte;`, use `Octeto $VR_B = Byte(255);`. A chamada `Octeto(255)` é inválida. Valem os prefixos, limites, inicialização, operadores, conversões, retornos obrigatórios e assinaturas de callback da base.

## Implementação e limites

Cada compilação guarda a posição de declaração e o tipo final. A cadeia é resolvida ao ler cada definição, antes da coleta de assinaturas. A busca na tabela ordenada é logarítmica no número de nomes, sem percorrer a cadeia a cada uso. A memória da tabela cresce linearmente com as declarações e suas grafias.

Os diagnósticos de conversão mostram o alias e a base quando a declaração é identificável. Expressões compostas têm tipo canônico. O editor oferece sugestão e navegação no arquivo. A validação semântica cabe ao compilador.

A geração nativa, os identificadores de tipo no depurador, as raízes do GC, o compartilhamento de recursos e as marcas de underflow seguem a base. Não há verificação de unidades físicas. STRONG DEFINITION e EMPTY seguem adiados.

[Contrato e matriz de conversões](CORE-003.md) · [Validação](testes/definition.md)
