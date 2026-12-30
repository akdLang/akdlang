# Ecossistema da akdLang no GitHub

[🇺🇸 English](ECOSYSTEM.md) · [🇧🇷 Português (Brasil)](ECOSYSTEM.pt-BR.md) · [🇪🇸 Español](ECOSYSTEM.es-ES.md) · [🇫🇷 Français](ECOSYSTEM.fr-FR.md) · [🇩🇪 Deutsch](ECOSYSTEM.de-DE.md) · [🇯🇵 日本語](ECOSYSTEM.ja-JP.md) · [🇨🇳 简体中文](ECOSYSTEM.zh-CN.md)

## Responsabilidades dos repositórios

Este é um plano de organização por etapas, não uma afirmação de que os repositórios propostos já existam. No momento deste inventário, o repositório privado da organização é [akdLang/akdlang](https://github.com/akdLang/akdlang). Os dois repositórios de demonstração existentes são mantidos na conta pessoal do responsável.

| Repositório | Responsabilidade | Estado |
|---|---|---|
| `akdlang` | Compilador, ambiente de execução, implementações das bibliotecas padrão, ABI, especificação da linguagem, testes de regressão e empacotamento de versões | Existente; preservar o repositório canônico e seu histórico |
| `.github` | Perfil da organização e navegação entre projetos | Proposto; publicar somente informações aprovadas |
| `documentation` | Manual do usuário versionado e referência de funções em sete idiomas | Proposto; primeiro estabilizar a documentação no repositório principal |
| `guldin` | Guldin Framework, arquitetura de aplicações nativas e componentes reutilizáveis | Planejado; não apresentar funcionalidades não implementadas como disponíveis |
| `vscode-akdlang` | Integração com o editor, gramática, preenchimento automático, diagnósticos e depurador | Extração proposta após testar a compatibilidade entre compilador e editor |
| `examples` | Pequenos tutoriais e demonstrações aplicadas independentes | Proposto; os arquivos de testes de regressão do núcleo permanecem no repositório do compilador |
| [akdCRM](https://github.com/thiagoalanjs/akdCRM) | Demonstração de CRM | Repositório pessoal existente; transferir somente após validar remotos, segredos e workflows |
| [SuperMarketAKD](https://github.com/thiagoalanjs/SuperMarketAKD) | Demonstração de varejo e estoque | Repositório pessoal existente; mesmas precauções para transferência |

## Bibliotecas

Mantenha as bibliotecas padrão distribuídas com a linguagem (incluindo AKMATH, AKMAG, AKTRIX e AKQUALY) em `akdlang` enquanto compartilharem o registro do compilador, o código do ambiente de execução, a distribuição e o Quality Gate obrigatório. Separar repositórios não justifica introduzir uma ABI instável ou duplicar código-fonte. Bibliotecas opcionais distribuídas de forma independente podem ter seus próprios repositórios quando seus contratos de API, dependências, empacotamento e compatibilidade forem comprovados. Integre os projetos por meio de artefatos versionados das versões publicadas, não por uma branch em constante mudança.

## Critérios de migração

1. Prepare a visão geral da organização e o mapa de repositórios. Mantenha o repositório atual privado; não divulgue novas informações publicamente sem aprovação do mantenedor.
2. Introduza o [padrão de documentação (inglês)](DOCUMENTATION-STANDARD.md) e realize um piloto dos sete idiomas. Inventarie todos os símbolos públicos da API a partir do registro versionado do compilador e das bibliotecas.
3. Prepare novos repositórios de forma privada quando apropriado, com definição de propriedade, licença, CI, instruções de contribuição, compatibilidade de versões e links verificados. Preserve o histórico e as referências a issues e PRs. Confirme antes de transferir repositórios existentes ou alterar sua visibilidade.
4. Extraia a documentação, o editor ou os exemplos somente após reproduzir a instalação limpa, todo o Quality Gate existente e a compatibilidade entre repositórios. Preserve os pontos de entrada e links existentes durante a transição; esta proposta não remove arquivos principais nem branches.
5. Publique versões por meio de PRs revisados; não faça merge sem autorização do mantenedor. Não promova um repositório apenas porque ele possui um README.

A migração não deve bloquear o desenvolvimento em curso do compilador ou das bibliotecas. Cada alteração é isolada e pode ser revisada de forma independente.
