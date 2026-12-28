# Revisão SE · extensão e interface de linha de comando

## Contrato

- `akdlang` é o comando oficial. `akdlangc` permanece como binário compatível.
- A única extensão de arquivo fonte é `.akdl` (inclusive em módulos); bibliotecas nativas `.so` continuam aceitas por `IMPORT_LIB`.
- `--version` retorna três linhas, sem códigos ANSI quando redirecionado. Um terminal interativo apresenta nome/versão em roxo e edição em cinza-claro; `NO_COLOR` desativa as cores.
- O número de versão continua 1.0.0-alpha.1. A alteração exige reconstruir o compilador, o pacote e a extensão VS Code.

## Cenários e reprodução

| Cenário | Resultado esperado | Automação |
|---|---|---|
| Alias oficial pelo caminho relativo e PATH | Mesma versão de akdlangc | `qa/test-cli-oficial.sh` |
| `akdlang exec case.akdl` | Saída 42, exit 0 | `qa/test-cli-oficial.sh` |
| `.akd` em compilação direta, com `-o`, exec, check, check-all, check-editor e debug | Exit 2, sem criar executável | `qa/test-comando.py` |
| `.txt`, `.AKDL` e ausência de extensão | Exit 2 | `qa/test-comando.py` |
| `IMPORT` e `IMPORT_LIB` de arquivo `.akd` existente | Exit 1, diagnóstico com extensão requerida | `qa/test-comando.py` |
| Rejeição em sete idiomas | Mensagem de uso no idioma selecionado | `qa/test-idiomas.py` |
| Versão com stdout redirecionado, terminal interativo e NO_COLOR | Três linhas e cores somente no terminal | `qa/test-comando.py` |
| Versão e execução após instalar pacote | Os dois comandos disponíveis e equivalentes | `qa/pacote-no-ubuntu.sh` |
| Editor | Extensão registrada exclusivamente como `.akdl` | Gerador em `extension/gerar.py` |

```bash
./build.sh
sh qa/test-cli-oficial.sh
python3 qa/test-comando.py ./akdlangc
python3 qa/test-idiomas.py ./akdlangc
python3 qa/test-docs.py ./akdlangc
./testar-regressao.sh
./testar-ferramentas.sh
```

Os 57 arquivos fonte legados foram renomeados. Os identificadores de cenários e a evidência histórica são preservados; as fichas antigas podem mencionar `.akd` porque refletem a versão executada na época. Não usar a evidência antiga como prova de que o novo commit passou.
