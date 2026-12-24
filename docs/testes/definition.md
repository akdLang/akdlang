# DEFINITION · evidências de T06

A base de NULL em `bf4d3aba8e3204bdc32f4bb91c59fd1b9cd85fa5` contém 6.343 verificações em 304 cenários. A revisão de implementação `9fb56523b02323238b1699cc7161ef8d4e9a4719` acrescenta 91 casos da suíte ampliada e um de editor. O [catálogo](README.md#definition) passa a 6.435 verificações em 310 cenários.

As [capturas](evidencias/definition.jsonl) vêm da compilação isolada dessa revisão. O primeiro ensaio na base executou 89 casos de linguagem, com 86 falhas e três rejeições já compatíveis. Dois casos posteriores distinguem retorno direto e expressão composta nos diagnósticos. O teste de editor reúne as asserções de símbolos, conclusão e navegação.

Além do catálogo, os 21 programas com controle canônico de [qa/definition.py](../../qa/definition.py) produziram os mesmos códigos, stdout, stderr e SHA-256 do executável sob GC em estresse. Para comparar os binários locais, fixamos o caminho e alinhamos as linhas com linhas vazias no controle. A localização de código faz parte do executável. Essa comparação não estabelece reprodutibilidade entre ambientes. TECH-006 continua aberta.

Para a campanha integral, execute `bash .github/qa/executar.sh bf4d3aba8e3204bdc32f4bb91c59fd1b9cd85fa5 /tmp/gate-t06` em uma cópia Git da revisão que inclui o catálogo, com destino ainda inexistente.
