# Revisão pré-lançamento · akdLang SE

O escopo foi congelado em 24/12/2026 para testes beta. A versão distribuída permanece `1.0.0-alpha.1`. A revisão não declara um novo release, nem altera silenciosamente a gramática.

## Identidade e estrutura

- Padronizar o nome público: **akdLang Standard Edition (SE)**. Preservar `akdlangc` como entrada compatível, oficializar `akdlang` e a extensão única `.akdl`, preservando identificadores do editor e APIs.
- Organizar o README, o mapa de documentação e os exemplos. Arquivar logs antigos preservando os bytes e os registros históricos.
- Manter inicialmente os pontos de entrada de build/QA e a localização dos fontes, pois compilação, empacotamento, instrumentação e ferramentas dependem desses caminhos.
- Avaliar depois uma migração de fontes para `src/compiler/` e `src/runtime/`, com atualização e validação de todos os consumidores. Não mover evidências ou quebrar URLs históricas sem uma estratégia de compatibilidade.

## Pontos de sintaxe a decidir (propostas, não implementadas)

| Prioridade | Ponto | Revisão sugerida |
|---|---|---|
| Alta | Conversões numéricas | Avaliar diagnóstico para conversão implícita que perde casas decimais; preservar conversão explícita e testar limites. |
| Média | Potenciação | Avaliar operador `**`, hoje o cálculo usa `Fcc_POW`; definir precedência, associatividade e domínio antes de implementar. |
| Média | Bitwise | Avaliar operadores/aliases para AND, OR, XOR, NOT e shifts; definir largura, sinais e comportamento de deslocamentos inválidos. |
| Média | Consistência da sintaxe | Revisar convenções de nomes, terminadores de blocos, importações e mensagens, sem retirar recursos válidos por conveniência editorial. |

Cada alteração deve ter decisão explícita de sintaxe, compatibilidade, casos positivos e negativos, documentação, editor e testes de regressão. Alterações de comportamento da linguagem devem ir em PR próprio. O Quality Gate e a revisão independente continuam obrigatórios.

A revisão do comando e da extensão inclui testes de rejeição da extensão legada em compilação, execução, checagem, editor, depuração e importação; também verifica saída de versão redirecionada e em terminal (com e sem `NO_COLOR`).
