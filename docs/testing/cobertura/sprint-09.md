# Cobertura da Sprint 09

Base: `e7cde90`. As medições vêm de `medir-cobertura.sh`, com a base e a entrega compiladas na mesma máquina.

| Entrega | akdlangc.cpp linhas | akdlangc.cpp branches | runtime.c linhas | runtime.c branches |
|---|---:|---:|---:|---:|
| Base | 100,00% | 65,58% | 98,82% | 88,87% |
| [IMPORT no editor](../editor-modulos.md) | 100,00% | 65,45% | 98,82% | 88,87% |
| [Textos, conversões, datas e arquivos](../textos.md) | 100,00% | 64,97% | 98,82% | 88,88% |
| [Dados, bancos, rede, criptografia e sistema](../dados.md) | 100,00% | 65,06% | 98,82% | 88,88% |
| [Ciência, otimização e equações diferenciais](../ciencia.md) | 100,00% | 65,13% | 98,82% | 88,92% |
| [Sinais, imagens e protótipo C](../sinais.md) | 100,00% | 65,15% | 98,82% | 88,92% |
<!-- entregas -->

## Análise da queda em akdlangc.cpp branches

O gcov conta como branch cada saída por exceção e cada limpeza de temporário que o compilador C++ insere. Por isso a base já tinha 65,58%. O código novo cria mensagens, caminhos e listas, e a proporção dele fica um pouco abaixo da média.

Todas as linhas de `akdlangc.cpp` continuam executadas. Nas linhas novas ou alteradas da primeira entrega há 522 branches, e 230 não são tomados:

- **110 são saídas por exceção**, quase todas por falta de memória.
- **120 são os demais.** Estão quase todos em linhas densas que já existiam, como `main`, a impressão de diagnósticos e a verificação de `Fcc_MAIN`, onde o C++ limpa textos temporários em cada caminho.

Decisões do programa sem teste, encontradas nessa leitura:

| Decisão | Efeito se falhar |
|---|---|
| Caminho de módulo com quebra de linha, no depurador | O depurador não para nesse módulo |
| Falha ao gravar o mapa de depuração, por exemplo com o disco cheio | A compilação termina com erro |
| Abertura do arquivo-fonte que falha depois de existir | A compilação termina com erro |

**Risco:** baixo. Nenhum desses caminhos gera um executável incorreto.

**Justificativa:** os casos exigem injeção de falhas do sistema, que fica para a Beta. A análise ainda precisa da aprovação do revisor.

`runtime_native.c` e `bibliotecas/*.c` ficam fora da comparação do validador. Os testes de cada biblioteca e os sanitizers os exercitam.
