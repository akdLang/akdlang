# Critério de aceite de funcionalidades

A atualização do [catálogo de testes](README.md) é obrigatória para aceitar uma funcionalidade da akdLang. O autor deve incluir as fichas no mesmo pull request da mudança. A revisão deve conferir as evidências antes de aprovar. Esta é uma regra de revisão do projeto. A configuração de proteção das branches é independente.

## Como atualizar

1. Identifique as funcionalidades e os cenários afetados. Preserve os identificadores dos registros existentes. Para um novo cenário, reserve o próximo `CEN-NNN` livre e crie a página em `scenarios/`. Para cada nova combinação, use o próximo `CT-NNNN` livre. Não reutilize identificadores retirados.
2. Leia as entradas e o critério no código automatizado. Liste cada conjunto de argumentos, cada modo e cada variante com seu próprio CT. Para geração pseudoaleatória, informe a semente e materialize os valores gerados. Inclua o programa, o stdin e os arquivos relevantes. Explicite no campo de entrada as fórmulas, operandos, estimativas, limites, tolerâncias e dados de vetores ou matrizes aplicáveis. Use nomes descritivos que permaneçam legíveis na importação de CSV e preserve a chave automatizada na referência. Identifique espaços, terminadores e dados binários quando alterarem o significado.
3. Execute a revisão de código que será documentada. Registre o SHA, o ambiente, o comando, o nome automatizado e um link permanente para o arquivo e a linha do teste. Registre o parâmetro de tolerância passado ao algoritmo separadamente da tolerância usada pela asserção.
4. Transcreva o esperado a partir do teste. Registre o observado a partir da execução, mesmo quando divergir. Vincule cada CT à linha do log e à captura disponível, atualize a tabela de rastreabilidade e renove os hashes dos arquivos alterados. Inclua código de retorno, saída padrão, diagnósticos e efeitos em arquivos quando verificados. Se o teste só emitir PASS ou FAIL, declare esse limite. Se não houver execução, marque o caso como não executado. Preserve a causa de falhas ou bloqueios.
5. Atualize o catálogo, o [índice de CTs](indice.md), as contagens e os índices temáticos afetados. Uma ficha antiga continua sendo evidência da revisão indicada nela. Não atribua o resultado a outra versão sem executar o caso.
6. Na revisão, confira a correspondência entre os parâmetros executados e os IDs, incluindo casos negativos. Uma alteração apenas documental não deve modificar os testes para coincidir com o relatório. Registre divergências para auditoria separada.

## Campos por caso

Use [CT-2288](sscenarios/CEN-092.md#ct-2288) como exemplo de teste numérico e [CT-2349](sscenarios/CEN-093.md#ct-2349) como exemplo de diagnóstico.

| Campo | Registro obrigatório |
|---|---|
| Identificação | CEN, CT, suíte e nome do caso automatizado |
| Escopo | Funcionalidade ou biblioteca, descrição e objetivo |
| Preparação | Ambiente, dependências, estado inicial e pré-condições |
| Entrada | Dados completos de uma combinação concreta |
| Reprodução | Comando, passos e identificação da saída correspondente |
| Esperado | Critério definido no código e tolerância, se aplicável |
| Obtido | Evidência da execução, separada do esperado |
| Status | Aprovado, reprovado, bloqueado ou não executado |
| Rastreabilidade | Commit executado, arquivo, linha e origem da evidência |
