# Jacobi

CT-2651 a CT-2718 · [26ce0f7](https://github.com/thiagoalanjs/akade-lang/commit/26ce0f7). Os últimos blocos de ampliada.txt, editor.txt e sanitizers.txt contêm os novos PASS. [jacobi.txt](jacobi.txt) preserva as capturas de qa/suite.py via .github/qa/capturar.py com semente 20261215 e stdout e stderr em hexadecimal. As últimas duas linhas registram o PASS de cada grupo instrumentado. [jacobi-editor.txt](jacobi-editor.txt) contém a execução do CT-2438 atualizado. [CSV bruto](jacobi.csv) · [Relatório](../jacobi.md).

# Decomposição LU

CT-2588 a CT-2650 · [f9d9db3](https://github.com/thiagoalanjs/akade-lang/commit/f9d9db3). Os últimos blocos de ampliada.txt e sanitizers.txt contêm os novos PASS. [lu.txt](lu.txt) registra os casos e fluxos hexadecimais de qa/suite.py via .github/qa/capturar.py, semente 20261215. O último registro contém o PASS das asserções C. [lu-editor.txt](lu-editor.txt) cobre o CT-2438 atualizado. Consulte o [relatório](../lu.md) para as medições.

# Gauss-Jordan

CT-2544 a CT-2587 · [b5a23f2](https://github.com/thiagoalanjs/akade-lang/commit/b5a23f2). Os últimos blocos de ampliada.txt e sanitizers.txt registram os novos PASS. [jordan.txt](jordan.txt) contém as capturas de `.github/qa/capturar.py` para qa/suite.py com semente 20261215 e fluxos hexadecimais. O último registro é a linha emitida pelo harness C após as asserções. [Benchmark](benchmark-jordan.txt) e [metodologia](../gauss-jordan.md).

# Compatibilidade da AKTRIX

CT-2526 a CT-2543 registram [96fb1c2](https://github.com/thiagoalanjs/akade-lang/commit/96fb1c2). O último bloco de ampliada.txt contém os 18 PASS. [compatibilidade.txt](compatibilidade.txt) registra os parâmetros e as saídas hexadecimais de cada programa. A [auditoria](../gauss-compatibilidade.md) explica as duas medições e a mudança da operação interna do teste C.

# Evidências de Gauss

CT-2487 a CT-2525 correspondem a [34482f4](https://github.com/thiagoalanjs/akade-lang/commit/34482f49fbc5253c7f2c385f749bc1e0a7bf14bb). Os blocos finais de ampliada.txt e sanitizers.txt contêm somente os novos PASS. [gauss.txt](gauss.txt) contém as capturas JSON por caso, com stdout e stderr em hexadecimal para os programas Akade. O teste C só emite PASS após as asserções. As capturas foram feitas com o binário versionado, via `python3 .github/qa/capturar.py qa/suite.py /tmp/ga-proof --report /tmp/ga-proof/res` e `./testar-memoria-sanitizada.sh`.

# Evidências da campanha de f1d559d

[Catálogo](../README.md) · [Tabela de rastreabilidade](rastreabilidade.tsv) · [Revisão executada](https://github.com/thiagoalanjs/akade-lang/commit/f1d559dfd6da08997be9591f62eabd07331f6bee)

Cada linha da tabela identifica o cenário, o caso, a ficha, o arquivo automatizado e as linhas das evidências. A ficha é relativa a `docs/testes/`. O código é relativo à raiz da revisão executada. Os arquivos de log e captura são relativos a esta pasta.

## Como conferir um caso

Abra [CT-2288](../scenarios/CEN-092.md#ct-2288). A [declaração do caso parametrizado](https://github.com/thiagoalanjs/akade-lang/blob/f1d559dfd6da08997be9591f62eabd07331f6bee/qa/suite.py#L341) usa o valor calculado na tabela de funções. A [comparação do teste](https://github.com/thiagoalanjs/akade-lang/blob/f1d559dfd6da08997be9591f62eabd07331f6bee/qa/suite.py#L447) usa math.isclose. Compare a [saída capturada](execucao-ampliada-6.txt#L248) com a [linha de aprovação](ampliada.txt#L2248). A tolerância recebida pela secante e as margens de verificação do teste são independentes.

## Origem dos registros

| Suíte | Casos | Log de confirmação | Detalhe por caso |
|---|---:|---|---|
| Regressão | 40 | [Script original](regressao.txt) | [Execução individual dos programas e rejeições](execucao-regressao.txt) |
| Ampliada | 2.330 | [Semente 20261215](ampliada.txt) | [1–400](execucao-ampliada-1.txt), [401–800](execucao-ampliada-2.txt), [801–1200](execucao-ampliada-3.txt), [1201–1600](execucao-ampliada-4.txt), [1601–2000](execucao-ampliada-5.txt), [2001–2330](execucao-ampliada-6.txt) |
| Memória | 38 | [Normal e estresse](memoria.txt) | [Código de saída, stdout, stderr e modo](execucao-memoria.txt) |
| Diagnósticos, ferramentas e snippets | 69 | [Node.js](editor.txt) | [Valores das asserções](assercoes-editor.txt) |
| Sanitizers | 9 | [Harness C](sanitizers.txt) | Um PASS por grupo de asserções |

Os logs de confirmação são os registros das suítes originais. As capturas complementares de stdout, stderr e das asserções vêm de execuções separadas da mesma revisão. Os arquivos de detalhe trazem um objeto JSON por linha, identificado pelo CT. Os nomes de diretórios temporários e os contadores do GC podem variar entre execuções. Os dados do caso e as mensagens de saída estão preservados nas fichas. Os arquivos em hexadecimal representam os bytes das entradas e dos arquivos comparados.

O editor registra individualmente 65 resultados e agrega os quatro eventos finais na contagem de 20 snippets e eventos. CT-2474 a CT-2477 têm capturas individuais do contador de consultas. Para CT-2477, o teste também exige pelo menos quatro exclusões de diagnósticos. O log confirma a aprovação, sem informar a contagem exata. Em testes booleanos, a captura registra o valor da condição. No harness C, o PASS registra a aprovação do grupo, sem imprimir cada valor intermediário. A tabela repete o endereço do log na coluna de captura nesses nove casos.

## Integridade

Para verificar os arquivos de evidência após o download, execute na raiz da documentação versionada do repositório.

```sh
cd docs/tests/evidence
sha256sum -c SHA256SUMS
```

Os hashes cobrem os logs, as capturas e a tabela de rastreabilidade. Servem para conferir a integridade dos arquivos desta revisão.

[BUG-AKSOLVER-001](../bug001.md) · bug001-antes.txt contém as falhas de 98afeba1a1785179ab662301adcd323557ea13c1 com o compilador de 928c980a7bc917a56ffd7c6f4c80b45a343bfb31. bug001.txt reúne as capturas por CT, incluindo a linha do teste C. bug001.csv contém o benchmark de 3be226ef4e0d9ad29a9e7014a0005d96df39ee1d.

[Gauss-Seidel](../gauss-seidel.md) · af8caf4bbe61ebb8f45af7bdf06746a79adee423. gauss-seidel.txt contém 268 capturas da suíte em ordem de CT e os dois registros de asserções C e JS. Os arquivos gauss-seidel-editor.txt e gauss-seidel-sanitizers.txt preservam os logs desses executores. gauss-seidel.csv contém as 336 amostras.

As linhas 15 e 16 de gauss-seidel.txt foram recapturadas em a8600107388c3d6ea81d55f92c5d87c239782028 com as duas tolerâncias, preservando a primeira saída. Os rótulos PASS permaneceram idênticos.

[Newton multivariável](../newton-system.md) · 76f80a242a1c5432a31c05a1dc224b9c523a617a. newton-system.txt reúne 75 capturas nativas e três resultados de asserções C e JS na ordem dos CTs. newton-system-editor.txt, newton-system-sanitizers.txt e newton-system-example.txt registram os executores e o exemplo. newton-system.csv inclui os resíduos individuais de cada amostra.

[BUG-AKSOLVER-002](../bug002.md) · bug002.txt contém pares de capturas nativas e registros das asserções C. bug002-antes.txt preserva o recorte das execuções de b8381d81e8d7b41124f735ed93e8812ed51012d7 com o compilador de 68064c117d9eaaed9865d511042ecd7a28d6c383. bug002-sanitizers.txt registra a execução de f8324e98953ff673ee19f3ac95012beaae435612. CSVs antes, intermediário e depois correspondem respectivamente a 68064c117d9eaaed9865d511042ecd7a28d6c383, 90dd1ef0278f4affa94a3bc2444132b2ed8991e8 e f8324e98953ff673ee19f3ac95012beaae435612.

## BUG-AKSOLVER-003

CT-3139 a CT-3216. [Dados anteriores](bug003-antes.txt) e [capturas individuais](bug003.txt), uma linha JSON por caso. Os fluxos dos testes Akade estão em hexadecimal. Os dois testes C têm como evidência o PASS do executor com asserções e [log de sanitizers](bug003-sanitizers.txt). [Relatório e medições](../bug003.md).

## BUG-AKSOLVER-003 · Perdas intermediárias

CT-3217 a CT-3281. [Capturas antes e depois](origem.txt) em JSON por linha com os fluxos em hexadecimal para os testes Akade. Para a ABI C, veja a [execução anterior](origem-abi-antes.txt) e os [resultados dos sanitizers](origem-sanitizers.txt). [Relatório e comandos](../bug003-origem.md).

## CORE-005

CT-6742 a CT-6745. [Capturas individuais](core005.jsonl), extraídas sem alteração de `suite.jsonl` do artefato da execução 51424975298 (commit `49c739747b0aa3c87f91e22b94c25cb5943cef92`), com os campos `id` e `revision` acrescentados. O gate dessa execução reprovou apenas porque os quatro casos ainda não estavam no catálogo.

## Sprint 09 · IMPORT no editor

CT-8257 a CT-8264. [Capturas individuais](editor-modulos.jsonl), uma linha JSON por caso, geradas por `.github/qa/catalogar.py` a partir da campanha registrada no [relatório](../editor-modulos.md).

## Sprint 09 · Textos, conversões, datas e arquivos

CT-8265 a CT-8366. [Capturas individuais](textos.jsonl), uma linha JSON por caso, geradas por `.github/qa/catalogar.py` a partir da campanha registrada no [relatório](../textos.md).

## Sprint 09 · Dados, bancos, rede, criptografia e sistema

CT-8367 a CT-8551. [Capturas individuais](dados.jsonl), uma linha JSON por caso, geradas por `.github/qa/catalogar.py` a partir da campanha registrada no [relatório](../dados.md).

## Sprint 09 · Ciência, otimização e equações diferenciais

CT-8552 a CT-8697. [Capturas individuais](ciencia.jsonl), uma linha JSON por caso, geradas por `.github/qa/catalogar.py` a partir da campanha registrada no [relatório](../ciencia.md).

## Sprint 09 · Sinais, imagens e protótipo C

CT-8698 a CT-8906. [Capturas individuais](sinais.jsonl), uma linha JSON por caso, geradas por `.github/qa/catalogar.py` a partir da campanha registrada no [relatório](../sinais.md).

## AKMATH · Funções elementares e hiperbólicas

CT-10263 a CT-10309. [Capturas individuais](akmath-elementar.jsonl), uma linha JSON por caso, geradas por `.github/qa/catalogar.py` a partir da campanha registrada no [relatório](../akmath-elementar.md).

## AKMATH · Teoria dos números

CT-10310 a CT-10396. [Capturas individuais](akmath-numeros.jsonl), uma linha JSON por caso, geradas por `.github/qa/catalogar.py` a partir da campanha registrada no [relatório](../akmath-numeros.md).

## Aritmética no código gerado

CT-10397 a CT-10448. [Capturas individuais](codigo-gerado.jsonl), uma linha JSON por caso, geradas por `.github/qa/catalogar.py` a partir da campanha registrada no [relatório](../codigo-gerado.md).

## AKMATH · Sequências

CT-10449 a CT-10526. [Capturas individuais](akmath-sequencias.jsonl), uma linha JSON por caso, geradas por `.github/qa/catalogar.py` a partir da campanha registrada no [relatório](../akmath-sequencias.md).

## AKMATH · Funções especiais

CT-10527 a CT-10565. [Capturas individuais](akmath-especiais.jsonl), uma linha JSON por caso, geradas por `.github/qa/catalogar.py` a partir da campanha registrada no [relatório](../akmath-especiais.md).

## AKMAG · Teoria dos números e combinatória

CT-10566 a CT-10629. [Capturas individuais](akmag-inteiros.jsonl), uma linha JSON por caso, geradas por `.github/qa/catalogar.py` a partir da campanha registrada no [relatório](../akmag-inteiros.md).

## AKMAG · Limite antes da conta

CT-10630. [Captura](akmag-limites.jsonl), uma linha JSON, gerada por `.github/qa/catalogar.py` a partir da campanha registrada no [relatório](../akmag-limites.md).

## Memória · Limites configuráveis

CT-10631 a CT-10662. [Capturas individuais](memoria-limites.jsonl), uma linha JSON por caso, geradas por `.github/qa/catalogar.py` a partir da campanha registrada no [relatório](../memoria-limites.md).

## Listas · List com índice e ordenação

CT-10663 a CT-10810. [Capturas individuais](listas.jsonl), uma linha JSON por caso, geradas por `.github/qa/catalogar.py` a partir da campanha registrada no [relatório](../listas.md).

## Erros · TRY, CATCH e THROW

CT-10811 a CT-11100. [Capturas individuais](erros.jsonl), uma linha JSON por caso, geradas por `.github/qa/catalogar.py` a partir da campanha registrada no [relatório](../erros.md).

## Coleções · Map e FOREACH

CT-11101 a CT-11305. [Capturas individuais](mapas.jsonl), uma linha JSON por caso, geradas por `.github/qa/catalogar.py` a partir da campanha registrada no [relatório](../mapas.md).
