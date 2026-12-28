# CORE-003 · NULL e File

`NULL` representa a ausência de um identificador de arquivo. O literal tem categoria N e só se converte implicitamente para File. O slot de File sem inicializador começa em zero. Escrever o inteiro `0` em File é erro de tipo.

Use `==` e `!=` para comparar File e NULL em qualquer ordem, dois identificadores File ou dois literais NULL. O resultado é Bool. Duas aberturas do mesmo arquivo geram identificadores distintos. A comparação verifica identidade, sem consultar o estado do recurso.

Atribuições e argumentos copiam o identificador. Atribuir NULL a uma cópia não fecha o arquivo. Fechar por qualquer cópia impede operações pelas demais, mesmo que um identificador fechado ainda compare diferente de NULL. Ao reabrir, uma cópia antiga não ganha acesso ao novo arquivo. Mantenha uma referência até o fechamento explícito. O GC não fecha identificadores de File.

`File Fcc_AUSENTE() :: ret NULL; ::EFcc` é válido. Imprimir NULL diretamente, usá-lo como condição ou operando aritmético e convertê-lo para número ou texto são erros de compilação. As operações existentes que requerem arquivo aberto diagnosticam `File nulo ou fechado` com código 2. Uma falha de abertura pode ser tratada por comparação com NULL.

## Exemplo reproduzível

O [programa de leitura](../examples/null-file.akdl) mantém uma cópia válida depois de atribuir NULL ao primeiro identificador. Com `fixture` contendo `abc`, imprime `abc` e termina com código 0. Sem esse arquivo, imprime `indisponivel` e termina com código 1.

Esta entrega consolida T05 com testes e documentação. Preserva o compilador, o runtime, o conjunto de operações de AKFILE e a matriz de 546 combinações. EMPTY permanece adiado. Consulte o [catálogo e as evidências](testes/null.md).
