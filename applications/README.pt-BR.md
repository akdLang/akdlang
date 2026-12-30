# Aplicações reais em akdLang

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

Nove programas completos. Toda a lógica principal está em akdLang. O Python aparece só em `testar.py`, que compila cada programa e confere os resultados.

```bash
akdlang orbital/orbital.akdl -o orbital-app
./orbital-app terra 400 35786 200 orbita.csv
```

Em todas: código de saída 0 em caso de sucesso, 1 para erro previsto (com a mensagem na saída) e a forma de uso quando faltam argumentos.

| Aplicação | O que faz | Bibliotecas principais |
|---|---|---|
| [orbital](orbital/orbital.akdl) | Órbita de um satélite, conferida com a solução de Kepler | AKODE, AKASTRO |
| [circuitos](circuits/circuitos.akdl) | Tensões e correntes, e carga de capacitores no tempo | AKSOLVER, AKCSV |
| [cadastro](registration/cadastro.akdl) | Clientes em SQLite: criar, listar, alterar, excluir e transferir | AKDB, AKJSON |
| [financeira](finance/financeira.akdl) | Juros, Price, SAC e TIR, com dinheiro exato | AKMAG |
| [cliente-rest](rest-client/rest.akdl) | Tarefas em um servidor HTTP com JSON | AKNET, AKJSON |
| [imagens](images/imagens.akdl) | Filtros, recorte, giro e troca de formato | AKPIXEL |
| [sinais](signals/sinais.akdl) | Medidas, frequências mais fortes e filtro passa-baixas | AKFFT, AKSIGNAL |
| [relatorios](reports/relatorio.akdl) | Agrupa um CSV e grava uma tabela em Markdown | AKCSV, AKSTAT |
| [biblioteca-propria](custom-library/boletim.akdl) | Boletim que usa uma biblioteca escrita com `LIB` | `IMPORT_LIB` |

## Como usar e o que esperar

**orbital**: `orbital CORPO PERIGEU_KM APOGEU_KM PASSOS [saida.csv]`. Corpos: mercurio, venus, terra, lua, marte, jupiter, saturno. Com `terra 400 35786 200`, o período é 634,675 min e a velocidade no perigeu, 10071,94 m/s. Código 3 se a integração não conferir com Kepler. Dois corpos, sem atrito e sem perturbações.

**circuitos**: `circuitos circuito.csv [tempo_s passos no]`. O arquivo tem as colunas `tipo,a,b,valor`, com tipos R, C, V e I, e o nó 0 é o terra. `divisor.csv` dá 3,333333 V no nó 2. `rc.csv 0.005 1000 2` mostra a carga do capacitor. Limite de 40 incógnitas.

**cadastro**: `cadastro banco.db criar NOME EMAIL CENTAVOS`, `listar [TRECHO]`, `alterar CODIGO NOME EMAIL CENTAVOS`, `transferir ORIGEM DESTINO CENTAVOS`, `excluir CODIGO`. O saldo é um inteiro em centavos. A transferência é uma transação: as duas contas mudam ou nenhuma muda.

**financeira**: `financeira juros|price|sac VALOR TAXA_POR_CENTO MESES`; `financeira tir FLUXO0 FLUXO1 ...`. Use ponto decimal. `price 10000 1.5 6` tem parcela de R$ 1.755,25. Meio centavo sobe, e a última parcela ajusta os centavos. Não substitui o cálculo oficial de um contrato.

**cliente-rest**: `rest URL listar|criar TITULO|concluir CODIGO|excluir CODIGO`. O servidor deve atender `/tarefas` e `/tarefas/CODIGO`, com `id`, `titulo` e `feita`. O token vem da variável `API_TOKEN` e nunca é mostrado. Só a leitura é repetida em falhas passageiras. `testar.py` tem um servidor de exemplo.

**imagens**: `imagens entrada saida OPERACAO ...`; `imagens --teste saida`. PNG e JPEG. Operações, na ordem dada: `cinza inverter bordas nitidez espelhar virar girar=1 brilho=20 contraste=1.2 limiar=128 desfocar=1.5 tamanho=48x32 recortar=X,Y,L,A`.

**sinais**: `sinais dados.csv COLUNA TAXA_HZ [CORTE_HZ filtrado.csv]`. De 8 a 4096 amostras. O filtro tem 101 coeficientes e atrasa o sinal em 50 amostras.

**relatorios**: `relatorio dados.csv COLUNA_GRUPO COLUNA_VALOR saida.md [SEPARADOR]`. Com `vendas.csv regiao valor`, há 3 grupos e soma 1.850,25. Até 8192 linhas.

**biblioteca-propria**: `boletim NOME NOTA1 NOTA2 NOTA3`. Pesos 2, 3 e 5. `boletim "maria DA silva" 7 8.5 9` dá média 8.45 e conceito B. A biblioteca está em [estatistica-escolar.akdl](custom-library/estatistica-escolar.akdl).

## Testes

```bash
python3 applications/testar.py
```

São 145 verificações. O valor esperado vem de uma fórmula, do `decimal`, do `sqlite3` ou do `statistics` do Python, ou de um leitor de PNG próprio, nunca da saída anterior do programa.
