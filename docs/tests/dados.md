# Dados, bancos, rede, criptografia e sistema · Evidências

Compilação isolada de `1be0aa3f0f8d1b2de588bdb50f2dc0e8cd04382b`, com 8.366 verificações antes desta entrega. As [capturas](evidence/dados.jsonl) vão de CT-8367 a CT-8551. O [catálogo](README.md#dados-bancos-rede-criptografia-e-sistema) passa a 8.551 verificações em 427 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-420](scenarios/CEN-420.md) · AKJSON | 36 | Leitura, escrita e edição de json |
| [CEN-421](scenarios/CEN-421.md) · AKCSV | 20 | Leitura, escrita e edição de csv |
| [CEN-422](scenarios/CEN-422.md) · AKREGEX | 14 | Expressões regulares |
| [CEN-423](scenarios/CEN-423.md) · AKDB | 49 | SQLite, PostgreSQL, MySQL/MariaDB, MongoDB e Redis |
| [CEN-424](scenarios/CEN-424.md) · AKNET | 38 | TCP, UDP, DNS, HTTP e HTTPS em endereços locais |
| [CEN-425](scenarios/CEN-425.md) · AKCRYPTO | 19 | Vetores publicados e recusas |
| [CEN-426](scenarios/CEN-426.md) · AKSYS | 9 | Informações do sistema e do processo |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 100,00% | 100,00% |
| akdlangc.cpp branches | 65,58% | 65,06% |
| runtime.c linhas | 98,82% | 98,82% |
| runtime.c branches | 88,87% | 88,88% |

Origem dos valores esperados:

- AKJSON, AKCSV e AKREGEX: módulos `json`, `csv` e `re` do Python e os textos das RFC 8259, 6901 e 4180.
- AKCRYPTO: `hashlib` e `hmac` do Python e vetores publicados do NIST e das RFC.
- AKDB e AKNET: servidores reais em `127.0.0.1`, descritos em [Testes de integração](../SPRINT-09.md#testes-de-integração). As senhas são sorteadas e não aparecem nas capturas.
- Componente ausente: o programa encontra, no lugar de cada um, uma biblioteca que não carrega.

Sem IPv6 na máquina de testes, os dois casos `ipv6` conferem só o diagnóstico.

**Queda de cobertura.** [Análise](coverage/sprint-09.md).
