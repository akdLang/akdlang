# akdLang SE 1.0.0-beta.1 — candidata de homologação beta

[🇺🇸 English](RELEASE-1.0.0-beta.1.md) · [🇧🇷 Português (Brasil)](RELEASE-1.0.0-beta.1.pt-BR.md) · [🇪🇸 Español](RELEASE-1.0.0-beta.1.es-ES.md) · [🇫🇷 Français](RELEASE-1.0.0-beta.1.fr-FR.md) · [🇩🇪 Deutsch](RELEASE-1.0.0-beta.1.de-DE.md) · [🇯🇵 日本語](RELEASE-1.0.0-beta.1.ja-JP.md) · [🇨🇳 简体中文](RELEASE-1.0.0-beta.1.zh-CN.md)

**Estado:** Candidata beta ainda não publicada, destinada a testes. Última versão publicada: alpha.1. A plataforma de pacote suportada permanece Ubuntu 24.04 LTS em Linux x86-64; outras distribuições são experimentais até serem verificadas.

## Congelamento de funcionalidades

O conjunto de funcionalidades da linguagem está congelado na base de desenvolvimento existente: classes e interfaces, namespaces, exceções, List e Map e as 31 bibliotecas padrão. Antes da versão estável, o escopo inclui apenas correções de bugs, correções de segurança, documentação, testes e distribuição. Não estão previstos novos recursos da linguagem nem novas APIs de bibliotecas.

## Critérios de aceitação

O Quality Gate completo deve ser aprovado sem regressões, incluindo memória e GC stress, sanitizers, editor, documentação, aplicações e instalação limpa do pacote. O pacote e a extensão do editor devem ser gerados a partir da revisão exata testada. Verifique de forma independente a instalação, atualização, remoção, seleção de idioma e aplicações práticas representativas. Registre distribuições não suportadas e limitações conhecidas. A beta não está pronta para produção.

## Artefatos e publicação

Os artefatos candidatos esperados são `akdlang_1.0.0-beta.1_amd64.deb`, `akdlang-0.9.201.vsix`, `SHA256SUMS` e `SOURCE_COMMIT`. Confira o manifesto, a versão e a revisão do código-fonte. O responsável deve aprovar a revisão final da main antes de criar uma tag ou publicar; não há declaração de PPA, assinatura ou versão pública.

[Guia de instalação](pt-BR/install.md) · [Limitações conhecidas](pt-BR/limitations.md)
