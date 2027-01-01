# Limitações conhecidas

[🇺🇸 English](../en/limitations.md) · [🇧🇷 Português (Brasil)](../pt-BR/limitations.md) · [🇪🇸 Español](../es-ES/limitations.md) · [🇫🇷 Français](../fr-FR/limitations.md) · [🇩🇪 Deutsch](../de-DE/limitations.md) · [🇯🇵 日本語](../ja-JP/limitations.md) · [🇨🇳 简体中文](../zh-CN/limitations.md)

O último pré-lançamento publicado é a [beta.1](https://github.com/akdLang/akdlang/releases/tag/v1.0.0-beta.1). Não a utilize em produção.

**Arquivos-fonte**

- `.akdl` é a única extensão de código-fonte aceita. Arquivos `.akd` antigos precisam ser renomeados e suas importações atualizadas.

**Linguagem**

- O [capítulo de classes](language.md#classes) descreve `PUBLIC`, `PROTECTED`, `PRIVATE` e interfaces `INTF`/`IMPL`. Os construtores são públicos; a sobrecarga de métodos comuns e construtores é por aridade, não por tipos de mesma aridade. Não há herança entre interfaces nem sobrecarga de métodos virtuais ou de contratos. Arrays de referências a classes e interfaces são admitidos localmente e como parâmetros de uma ou duas dimensões, mas não como campos. Para um campo que cresce, use [`List`](language.md#listas). O acesso direto a campos de temporários exige uma variável. Consulte [classes e callbacks de instância](objects.md) e os contratos da POO.
- Blocos, parênteses, sinais, chamadas e métodos encadeados podem ser aninhados até 256 níveis no total. Uma cadeia longa de `ELSE IF` ou uma soma longa não constitui aninhamento. Os blocos de `NAMESPACE` são contados separadamente, também até 256 níveis.

**Plataforma**

- Apenas Linux x86-64. O pacote foi testado no Ubuntu 24.04.
- Execução em uma única thread. Não há garantia de tempo real.
- Os programas compilados são estáticos, mas as bibliotecas que utilizam SQLite, HTTP, imagens, criptografia ou expressões regulares precisam dos pacotes do sistema.
- `TRY` não captura erros das bibliotecas, falta de memória nem `ASSERT`: o programa termina com código 2. Não há `FINALLY`.

**Tamanhos**

- `Matrix`, `Vector` e arrays com tamanho literal: 8192 elementos. Um espectro tem até 4096 amostras.
- Textos: 1 GiB em uso simultâneo. O mesmo vale para matrizes e vetores.
- `AKDLANG_MEMORY`, uma variável de ambiente do programa compilado, muda esses limites, em MiB: `AKDLANG_MEMORY=4096 ./programa` dá 4 GiB a cada grupo. Os objetos das bibliotecas têm quatro vezes mais. Um texto tem até 1 GiB. Perto do limite, um texto ou objeto muito grande pode ser recusado mesmo havendo memória que o programa já não usa e que ainda não foi liberada.
- `List`: 1 GiB de itens, junto com os arrays de tamanho calculado. `AKDLANG_MEMORY` também muda esse limite. `Fcc_SORT` usa mais 16 bytes por item enquanto ordena, fora do limite.
- `Map`: usa o mesmo limite de `List`, com 40 bytes por lugar. Os lugares dobram quando faltam, por isso o limite padrão comporta 16.777.216 chaves. Perto do limite, o mapa ainda aproveita os lugares das chaves retiradas.
- `BigInt`, `BigRat` e `Complex`: 262144 objetos simultâneos. `BigInt`: 16384 bits.

**Números**

- `Double` está sujeito a arredondamento, como em qualquer linguagem que use IEEE 754. Para valores monetários exatos, use centavos em `Int` ou `BigRat`.
- `Psh` mostra um `Double` com até 17 dígitos: 33.21 aparece como 33.210000000000001. Use `Fcc_FMTFIXED` ou `Fcc_DOUBLESTR`.
- `Fcc_BIGDECIMAL` arredonda os casos de empate para o dígito par.

**Bibliotecas**

- A AKODE não oferece métodos para problemas rígidos.
- A AKASTRO limita-se a dois corpos e órbitas elípticas. É destinada a estudos, não à navegação.
- A AKNET atende uma conexão por vez. IPv6 não foi testado em uma rede real.
- A AKDB lê todo o resultado na memória, e Redis não tem TLS.

**Ferramentas**

- Consulte os [limites do depurador](debugging.md#limites).
- As traduções [ainda não foram revisadas por falantes nativos](languages.md#estado-das-traduções).
- Se o repositório estiver privado, é necessário ter acesso para baixar os pacotes. Ainda não existe PPA, e os arquivos não têm assinatura digital.
