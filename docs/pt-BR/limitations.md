# Limitações conhecidas

[🇺🇸 English](../en/limitations.md) · [🇧🇷 Português (Brasil)](../pt-BR/limitations.md) · [🇪🇸 Español](../es-ES/limitations.md) · [🇫🇷 Français](../fr-FR/limitations.md) · [🇩🇪 Deutsch](../de-DE/limitations.md) · [🇯🇵 日本語](../ja-JP/limitations.md) · [🇨🇳 简体中文](../zh-CN/limitations.md)

A versão publicada é um pré-lançamento alpha. O projeto está em testes beta; não o utilize em produção.

**Arquivos-fonte**

- `.akdl` é a única extensão de código-fonte aceita. Arquivos `.akd` antigos precisam ser renomeados e suas importações atualizadas.

**Linguagem**

- O [capítulo de classes](language.md#classes) apresenta exemplos de atributos e métodos públicos. A limitação anterior quanto a `PRIVATE`, interfaces e sobrecarga está desatualizada; veja [classes e callbacks de instância](objects.md) e os contratos da POO para a revisão atual.
- Blocos, parênteses, sinais, chamadas e métodos encadeados podem ser aninhados até 256 níveis no total. Uma cadeia longa de `ELSE IF` ou uma soma longa não constitui aninhamento. Os blocos de `NAMESPACE` são contados separadamente, também até 256 níveis.

**Plataforma**

- Apenas Linux x86-64. O pacote foi testado no Ubuntu 24.04.
- Uma thread. Não há garantia de tempo real.
- Os programas compilados são estáticos, mas as bibliotecas que utilizam SQLite, HTTP, imagens, criptografia ou expressões regulares precisam dos pacotes do sistema.

**Tamanhos**

- `Matrix`, `Vector` e arrays com tamanho literal: 8192 elementos. Um espectro tem até 4096 amostras.
- Textos: 64 MiB em uso simultâneo. O mesmo vale para matrizes e vetores.
- `BigInt`, `BigRat` e `Complex`: 8192 objetos simultâneos. `BigInt`: 16384 bits.

**Números**

- `Double` está sujeito a arredondamento, como em qualquer linguagem que use IEEE 754. Para valores monetários exatos, use centavos em `Int` ou `BigRat`.
- `Psh` mostra um `Double` com até 17 dígitos: 33.21 aparece como 33.210000000000001. Use `Fcc_FMTFIXED` ou `Fcc_DOUBLESTR`.
- `Fcc_BIGDECIMAL` arredonda os casos de empate para o dígito par.

**Bibliotecas**

- AKODE não tem método para problemas rígidos.
- AKASTRO é limitada a dois corpos e órbitas elípticas. É destinada a estudos, não à navegação.
- AKNET atende uma conexão por vez. IPv6 não foi testado em uma rede real.
- AKDB lê todo o resultado na memória, e Redis não tem TLS.

**Ferramentas**

- Consulte os [limites do depurador](debugging.md#limites).
- As traduções [ainda não foram revisadas por falantes nativos](languages.md#estado-das-traduções).
- Os pacotes são destinados apenas a pessoas com acesso ao repositório. Ainda não há PPA e os arquivos não são assinados.
