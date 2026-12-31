# Catálogo de testes da akdLang

A linguagem se chamava Akade, e o compilador, `akadec`. As fichas e os logs de cada campanha mantêm o nome usado no commit que registram. Em commits atuais, use `./akdlangc`. Consulte a [renomeação](../RENOMEACAO.md).

**560 cenários e 11.305 verificações.** [Coleções · Map e FOREACH](#coleções--map-e-foreach) acrescenta 205 casos à base de 11.100. [Erros · TRY, CATCH e THROW](#erros--try-catch-e-throw) acrescenta 290 casos à base de 10.810. [Listas · List com índice e ordenação](#listas--list-com-índice-e-ordenação) acrescenta 148 casos à base de 10.662. [Memória · Limites configuráveis](#memória--limites-configuráveis) acrescenta 32 casos à base de 10.630. [AKMAG · Limite antes da conta](#akmag--limite-antes-da-conta) acrescenta 1 casos à base de 10.629. [AKMAG · Teoria dos números e combinatória](#akmag--teoria-dos-números-e-combinatória) acrescenta 64 casos à base de 10.565. [AKMATH · Funções especiais](#akmath--funções-especiais) acrescenta 39 casos à base de 10.526. [AKMATH · Sequências](#akmath--sequências) acrescenta 78 casos à base de 10.448. [Aritmética no código gerado](#aritmética-no-código-gerado) acrescenta 52 casos à base de 10.396. [AKMATH · Teoria dos números](#akmath--teoria-dos-números) acrescenta 87 casos à base de 10.309. [AKMATH · Funções elementares e hiperbólicas](#akmath--funções-elementares-e-hiperbólicas) acrescenta 47 casos à base de 10.262. [POO-06](#poo-06) acrescenta 292 casos à base de 9.897. [POO-05](#poo-05) acrescenta 292 casos à base de 9.605. [POO-03](#poo-03) acrescenta 239 casos à base de 9.366. [POO-02](#poo-02) acrescenta 208 casos à base de 9.158. [POO-01](#poo-01) acrescenta 180 casos à base de 8.978. [String e Str](scenarios/CEN-447.md) acrescenta um caso à base de 8.977. [Sprint 10](#sprint-10) acrescenta 26 casos à base de 8.951. [Falhas simuladas](#falhas-simuladas) acrescenta 45 casos à base de 8.906. [Sinais, imagens e protótipo C](#sinais-imagens-e-protótipo-c) acrescenta 209 casos à base de 8.697. [Ciência, otimização e equações diferenciais](#ciência-otimização-e-equações-diferenciais) acrescenta 146 casos à base de 8.551. [Dados, bancos, rede, criptografia e sistema](#dados-bancos-rede-criptografia-e-sistema) acrescenta 185 casos à base de 8.366. [Textos, conversões, datas e arquivos](#textos-conversões-datas-e-arquivos) acrescenta 102 casos à base de 8.264. [IMPORT no editor](#import-no-editor) acrescenta 8 casos à base de 8.256. [Bibliotecas compiladas](#bibliotecas-compiladas) acrescentam 93 casos à base de 8.163. [LIB e IMPORT_LIB](#lib-e-import_lib) acrescentam 81 casos à base de 8.082. [IMPORT](#import) acrescenta 135 casos à base de 7.947. [Nomes de função](#nomes-de-função) acrescentam 21 casos à base de 7.926. [FBACK](#fback) acrescenta 106 casos à base de 7.820. [REF](#ref) acrescenta 130 casos à base de 7.690. [Arrays](#arrays) acrescentam 179 casos à base de 7.511. [ASSERT](#assert) acrescenta 77 casos à base de 7.434. [LIVE STRUCT](#live-struct) acrescenta 141 casos à base de 7.293. [STRUCT](#struct) acrescenta 133 casos à base de 7.160. [Conversões](#sprint-02--conversões) acrescentam 167 casos à base de 6.993. [Sprint 02](#sprint-02) acrescenta 146 casos à base de 6.847. [Sprint 03](#sprint-03) acrescenta 102 casos à base de 6.745. [CORE-005](#core-005) acrescenta 4 casos à base de 6.741. [O4](#o4) acrescenta 150 casos à base de 6.591. [O3](#o3) acrescenta 156 casos à base de 6.435. [DEFINITION](#definition) acrescenta 92 casos à base de 6.343. [NULL](#null) acrescenta 46 casos à base de 6.297. [VOID](#void) acrescenta 68 casos à base de 6.229. [Char](#char) acrescenta 176 casos à base de 6.053. [Byte](#byte) acrescenta 162 casos à base de 5.891. [Bool](#bool) acrescenta 479 casos à base de 5.412. [Gauss](#aksolver--gauss) acrescenta 39 casos de `34482f4` à campanha histórica abaixo. A [auditoria de compatibilidade](gauss-compatibilidade.md) adiciona 18 casos de `96fb1c2`. [Gauss-Jordan](#gauss-jordan) adiciona 44 casos de `b5a23f2`. [LU](#decomposição-lu) adiciona 63 casos de `f9d9db3`. [Jacobi](#jacobi) adiciona 68 casos de `26ce0f7`. Use o commit indicado em cada ficha.

## Referência inicial

[Commit executado · f1d559d](https://github.com/thiagoalanjs/akade-lang/commit/f1d559dfd6da08997be9591f62eabd07331f6bee) · Linux x86-64 · 17/12/2026

**2.486 verificações aprovadas em 137 cenários.** As fichas cobrem a campanha pós-merge da secante. Cada combinação gerada na execução com a semente 20261215 tem seu próprio CT. Os códigos CEN identificam os cenários. Um caso de estresse com milhares de repetições continua sendo um caso. Os dados de entrada e a quantidade de repetições constam no programa ou no trecho do teste.

[Evidências e rastreabilidade](evidence/README.md) · [Mapa dos 5.412 casos](evidence/rastreabilidade.tsv)

[37 casos da secante](secante.md) · [Índice por caso](indice.md) · [Critérios de aceite](aceite.md)

## Como ler e reproduzir

1. Na raiz de uma cópia limpa de `f1d559d`, use o executável `./akadec` do commit. A execução de referência usou Python 3.12.3, Node.js 18.19.1 e GCC 13.3.0. As suítes usam diretórios temporários. Os scripts de regressão e a suíte ampliada podem escrever relatórios.
2. Abra o cenário e procure o ID do caso. Execute o comando indicado na ficha. Ele roda a suíte que contém o caso, inclusive a geração dos parâmetros na ordem original. Os scripts não oferecem um seletor universal por CT. Para o editor, mantenha a sequência dos eventos. Para o GC, o próprio script configura os modos e limites.
3. Procure o nome ou a asserção indicada e compare o valor da execução com o critério registrado. O estado de aprovação está separado do conteúdo da saída. Um erro de compilação ou execução previsto conta como aprovação.

### Nomes e dados de entrada

O [CT-0273](scenarios/CEN-008.md#ct-0273) tem o nome descritivo **Detecção de NaN na raiz quadrada de −1**. O identificador automatizado `biblioteca MATH/nan` permanece no log e na referência de reprodução. Na importação de dados, alguns leitores interpretam o texto isolado `nan` como um campo ausente.

As fichas numéricas separam o fluxo de entrada padrão dos parâmetros definidos no programa. As expressões são as fornecidas ao teste, inclusive em casos negativos. `stdin = ""` indica uma entrada padrão vazia. Uma chamada pode ter argumentos mesmo assim. A anotação `[omitido na chamada]` preserva erros intencionais de aridade. Valores como PI e expressões de divisão por zero permanecem na forma usada no código. As referências internas de matrizes são dados da comparação, não argumentos do método.

### Origem das evidências

- A regressão compara os programas e arquivos de referência de `testar-regressao.sh`. Para expor as saídas, cada programa também foi executado separadamente. Os arquivos temporários variam entre execuções.
- A suíte ampliada e a de memória têm capturas de parâmetros e saídas de uma reexecução em cópia temporária. As combinações da ampliada foram conferidas por categoria, nome e ordem contra os 2.330 resultados do commit. Dados binários aparecem em hexadecimal. As aspas e sequências como `\n` em stdout, stderr e stdin usam a representação JSON.
- As saídas mostram a fase verificada. Nos casos de compilação negativa, são as mensagens do compilador. Nos casos executáveis, são os resultados do programa. Os valores numéricos esperados vêm do oráculo do teste. A tolerância de `math.isclose` é independente de qualquer argumento de tolerância que apareça no código Akade. A verificação usa a maior das margens absoluta e relativa.
- No editor, os valores numerados correspondem às asserções na ordem registrada. `equal` e `deepEqual` verificam igualdade. `ok` mostra o resultado booleano da condição. `null` pode representar ausência de erro ou de sugestão. Os quatro eventos finais dos snippets usam consultas acumuladas do mesmo documento. O editor é simulado.
- Os sanitizers registram o PASS de cada grupo no harness C. As asserções de um grupo estão descritas em conjunto, sem inventar medições intermediárias. Os métodos do laço Newton/bisseção têm fichas próprias. O código de máquina emitido pela Akade, GMP e libc não foram instrumentados diretamente.
- As suítes originais foram reconfirmadas sem alteração de seus fontes. A contagem inclui as verificações executadas na campanha padrão. Opções que exigem um compilador anterior, benchmarks e medições de cobertura ficam fora desse total. Este registro descreve a execução existente e não constitui auditoria de cobertura funcional.

## Cenários

### Regressão · 40

| ID | Cenário | Casos |
|---|---|---:|
| [CEN-001](scenarios/CEN-001.md) | Execução | 30 |
| [CEN-002](scenarios/CEN-002.md) | Compilação | 10 |

### Ampliada · 2330

| ID | Cenário | Casos |
|---|---|---:|
| [CEN-003](scenarios/CEN-003.md) | inteiros diferenciais | 80 |
| [CEN-004](scenarios/CEN-004.md) | precedencia | 25 |
| [CEN-005](scenarios/CEN-005.md) | fronteiras inteiras | 13 |
| [CEN-006](scenarios/CEN-006.md) | erros inteiros | 11 |
| [CEN-007](scenarios/CEN-007.md) | double diferencial | 50 |
| [CEN-008](scenarios/CEN-008.md) | biblioteca MATH | 58 |
| [CEN-009](scenarios/CEN-009.md) | conversoes | 17 |
| [CEN-010](scenarios/CEN-010.md) | arrays | 35 |
| [CEN-011](scenarios/CEN-011.md) | funcoes | 8 |
| [CEN-012](scenarios/CEN-012.md) | controle | 3 |
| [CEN-013](scenarios/CEN-013.md) | strings | 9 |
| [CEN-014](scenarios/CEN-014.md) | FILE | 14 |
| [CEN-015](scenarios/CEN-015.md) | entrada | 17 |
| [CEN-016](scenarios/CEN-016.md) | compilacao negativa | 50 |
| [CEN-017](scenarios/CEN-017.md) | fuzz truncamento | 30 |
| [CEN-018](scenarios/CEN-018.md) | AKTRIX produto | 60 |
| [CEN-019](scenarios/CEN-019.md) | AKTRIX soma subtracao | 50 |
| [CEN-020](scenarios/CEN-020.md) | AKTRIX transposta | 35 |
| [CEN-021](scenarios/CEN-021.md) | AKTRIX determinante | 45 |
| [CEN-022](scenarios/CEN-022.md) | AKTRIX sistemas | 45 |
| [CEN-023](scenarios/CEN-023.md) | AKTRIX inversa | 40 |
| [CEN-024](scenarios/CEN-024.md) | AKTRIX vetores | 80 |
| [CEN-025](scenarios/CEN-025.md) | AKTRIX dimensoes | 10 |
| [CEN-026](scenarios/CEN-026.md) | AKTRIX integracao | 12 |
| [CEN-027](scenarios/CEN-027.md) | AKTRIX compilacao negativa | 13 |
| [CEN-028](scenarios/CEN-028.md) | AKTRIX runtime negativo | 16 |
| [CEN-029](scenarios/CEN-029.md) | AKTRIX GC | 1 |
| [CEN-030](scenarios/CEN-030.md) | aliases alpha4 | 4 |
| [CEN-031](scenarios/CEN-031.md) | conformidade sintatica | 14 |
| [CEN-032](scenarios/CEN-032.md) | AKSTAT diferencial · Fcc_MEAN | 31 |
| [CEN-033](scenarios/CEN-033.md) | AKSTAT diferencial · Fcc_MEDIAN | 31 |
| [CEN-034](scenarios/CEN-034.md) | AKSTAT diferencial · Fcc_MODE | 32 |
| [CEN-035](scenarios/CEN-035.md) | AKSTAT diferencial · Fcc_VARIANCE | 31 |
| [CEN-036](scenarios/CEN-036.md) | AKSTAT diferencial · Fcc_STDDEV | 32 |
| [CEN-037](scenarios/CEN-037.md) | AKSTAT diferencial · Fcc_SAMPLEVAR | 30 |
| [CEN-038](scenarios/CEN-038.md) | AKSTAT diferencial · Fcc_SAMPLESTD | 30 |
| [CEN-039](scenarios/CEN-039.md) | AKSTAT diferencial · Fcc_MIN | 30 |
| [CEN-040](scenarios/CEN-040.md) | AKSTAT diferencial · Fcc_MAX | 30 |
| [CEN-041](scenarios/CEN-041.md) | AKSTAT diferencial · Fcc_SUM | 31 |
| [CEN-042](scenarios/CEN-042.md) | AKSTAT diferencial · Fcc_PERCENTILE | 30 |
| [CEN-043](scenarios/CEN-043.md) | AKSTAT diferencial · Fcc_GEOMEAN | 30 |
| [CEN-044](scenarios/CEN-044.md) | AKSTAT diferencial · Fcc_HARMEAN | 31 |
| [CEN-045](scenarios/CEN-045.md) | AKSTAT bivariada · Fcc_COVARIANCE | 24 |
| [CEN-046](scenarios/CEN-046.md) | AKSTAT bivariada · Fcc_CORRELATION | 24 |
| [CEN-047](scenarios/CEN-047.md) | AKSTAT bivariada · Fcc_REGRESSION | 48 |
| [CEN-048](scenarios/CEN-048.md) | AKSTAT diferencial · Fcc_QUARTILE | 5 |
| [CEN-049](scenarios/CEN-049.md) | AKPROB combinatoria | 91 |
| [CEN-050](scenarios/CEN-050.md) | AKPROB distribuicoes · Fcc_BINOMIAL | 40 |
| [CEN-051](scenarios/CEN-051.md) | AKPROB distribuicoes · Fcc_POISSON | 40 |
| [CEN-052](scenarios/CEN-052.md) | AKPROB distribuicoes · Fcc_GAUSSIAN | 40 |
| [CEN-053](scenarios/CEN-053.md) | AKRAND reproducibilidade | 72 |
| [CEN-054](scenarios/CEN-054.md) | AKRAND propriedades | 8 |
| [CEN-055](scenarios/CEN-055.md) | alpha5 erros | 31 |
| [CEN-056](scenarios/CEN-056.md) | alpha5 compilacao negativa | 8 |
| [CEN-057](scenarios/CEN-057.md) | alpha5 integracao | 1 |
| [CEN-058](scenarios/CEN-058.md) | AKMAG inteiros · Fcc_BIGMUL | 27 |
| [CEN-059](scenarios/CEN-059.md) | AKMAG inteiros · Fcc_BIGSUB | 13 |
| [CEN-060](scenarios/CEN-060.md) | AKMAG inteiros · Fcc_BIGADD | 16 |
| [CEN-061](scenarios/CEN-061.md) | AKMAG inteiros · Fcc_BIGGCD | 20 |
| [CEN-062](scenarios/CEN-062.md) | AKMAG inteiros · Fcc_BIGQUOT | 14 |
| [CEN-063](scenarios/CEN-063.md) | AKMAG inteiros · Fcc_BIGMOD | 13 |
| [CEN-064](scenarios/CEN-064.md) | AKMAG inteiros · Fcc_BIGCMP | 17 |
| [CEN-065](scenarios/CEN-065.md) | AKMAG racionais · Fcc_RATMUL | 28 |
| [CEN-066](scenarios/CEN-066.md) | AKMAG racionais · Fcc_RATSUB | 29 |
| [CEN-067](scenarios/CEN-067.md) | AKMAG racionais · Fcc_RATDIV | 20 |
| [CEN-068](scenarios/CEN-068.md) | AKMAG racionais · Fcc_RATADD | 23 |
| [CEN-069](scenarios/CEN-069.md) | AKMAG decimal | 80 |
| [CEN-070](scenarios/CEN-070.md) | AKCOMPLEX diferencial · Fcc_CSIN | 26 |
| [CEN-071](scenarios/CEN-071.md) | AKCOMPLEX diferencial · Fcc_CLOG | 14 |
| [CEN-072](scenarios/CEN-072.md) | AKCOMPLEX diferencial · Fcc_CPOW | 10 |
| [CEN-073](scenarios/CEN-073.md) | AKCOMPLEX diferencial · Fcc_CEXP | 28 |
| [CEN-074](scenarios/CEN-074.md) | AKCOMPLEX diferencial · Fcc_CADD | 12 |
| [CEN-075](scenarios/CEN-075.md) | AKCOMPLEX diferencial · Fcc_CMUL | 12 |
| [CEN-076](scenarios/CEN-076.md) | AKCOMPLEX diferencial · Fcc_CSQRT | 10 |
| [CEN-077](scenarios/CEN-077.md) | AKCOMPLEX diferencial · Fcc_CCOS | 10 |
| [CEN-078](scenarios/CEN-078.md) | AKCOMPLEX diferencial · Fcc_CSUB | 16 |
| [CEN-079](scenarios/CEN-079.md) | AKCOMPLEX diferencial · Fcc_CDIV | 12 |
| [CEN-080](scenarios/CEN-080.md) | AKCOMPLEX diferencial · Fcc_CONJ | 10 |
| [CEN-081](scenarios/CEN-081.md) | AKMAG fronteiras | 14 |
| [CEN-082](scenarios/CEN-082.md) | AKMAG arredondamento | 10 |
| [CEN-083](scenarios/CEN-083.md) | alpha6 exatos | 6 |
| [CEN-084](scenarios/CEN-084.md) | AKCOMPLEX fronteiras | 1 |
| [CEN-085](scenarios/CEN-085.md) | AKMAG GC | 1 |
| [CEN-086](scenarios/CEN-086.md) | alpha6 runtime | 13 |
| [CEN-087](scenarios/CEN-087.md) | alpha6 funcoes | 1 |
| [CEN-088](scenarios/CEN-088.md) | AKFLUX | 22 |
| [CEN-089](scenarios/CEN-089.md) | AKFLUX fuzz | 50 |
| [CEN-090](scenarios/CEN-090.md) | AKSOLVER · Fcc_NEWTON | 27 |
| [CEN-091](scenarios/CEN-091.md) | AKSOLVER · Fcc_BISECTION | 19 |
| [CEN-092](scenarios/CEN-092.md) | AKSOLVER · Fcc_SECANT | 5 |
| [CEN-093](scenarios/CEN-093.md) | AKSOLVER secant | 25 |

### Memória · 38

| ID | Cenário | Casos |
|---|---|---:|
| [CEN-094](scenarios/CEN-094.md) | Coleta de lixo · matrix_10000 | 1 |
| [CEN-095](scenarios/CEN-095.md) | Coleta de lixo · vector_10000 | 1 |
| [CEN-096](scenarios/CEN-096.md) | Coleta de lixo · bigint_100000 | 1 |
| [CEN-097](scenarios/CEN-097.md) | Coleta de lixo · rat_25000 | 1 |
| [CEN-098](scenarios/CEN-098.md) | Coleta de lixo · complex_25000 | 1 |
| [CEN-099](scenarios/CEN-099.md) | Coleta de lixo · string_100000 | 1 |
| [CEN-100](scenarios/CEN-100.md) | Coleta de lixo · file_70000 | 1 |
| [CEN-101](scenarios/CEN-101.md) | Coleta de lixo · matrix_alias | 2 |
| [CEN-102](scenarios/CEN-102.md) | Coleta de lixo · aliases_all | 2 |
| [CEN-103](scenarios/CEN-103.md) | Coleta de lixo · temporary_str_argument | 2 |
| [CEN-104](scenarios/CEN-104.md) | Coleta de lixo · temporary_big_argument | 2 |
| [CEN-105](scenarios/CEN-105.md) | Coleta de lixo · nested_assignment | 2 |
| [CEN-106](scenarios/CEN-106.md) | Coleta de lixo · nested_initializer | 2 |
| [CEN-107](scenarios/CEN-107.md) | Coleta de lixo · recursive_return | 2 |
| [CEN-108](scenarios/CEN-108.md) | Coleta de lixo · loop_for | 2 |
| [CEN-109](scenarios/CEN-109.md) | Coleta de lixo · live_matrix_limit | 1 |
| [CEN-110](scenarios/CEN-110.md) | Coleta de lixo · live_advanced_limit | 1 |
| [CEN-111](scenarios/CEN-111.md) | Coleta de lixo · decimal_temporaries | 1 |
| [CEN-112](scenarios/CEN-112.md) | Coleta de lixo · gmp_large_integer_limbs | 1 |
| [CEN-113](scenarios/CEN-113.md) | Coleta de lixo · gmp_large_rational_limbs | 1 |
| [CEN-114](scenarios/CEN-114.md) | Coleta de lixo · no_alloc | 2 |
| [CEN-115](scenarios/CEN-115.md) | Coleta de lixo · flux_roots | 2 |
| [CEN-116](scenarios/CEN-116.md) | Coleta de lixo · solver_NEWTON | 2 |
| [CEN-117](scenarios/CEN-117.md) | Coleta de lixo · solver_BISECTION | 2 |
| [CEN-118](scenarios/CEN-118.md) | Coleta de lixo · solver_SECANT | 2 |

### Diagnósticos · 25

| ID | Cenário | Casos |
|---|---|---:|
| [CEN-119](scenarios/CEN-119.md) | Validação do compilador | 2 |
| [CEN-120](scenarios/CEN-120.md) | Diagnóstico AKD201 | 5 |
| [CEN-121](scenarios/CEN-121.md) | Diagnóstico AKD101 | 2 |
| [CEN-122](scenarios/CEN-122.md) | Diagnóstico AKD303 | 4 |
| [CEN-123](scenarios/CEN-123.md) | Diagnóstico AKD304 | 2 |
| [CEN-124](scenarios/CEN-124.md) | Diagnóstico AKD301 | 3 |
| [CEN-125](scenarios/CEN-125.md) | Diagnóstico AKD202 | 2 |
| [CEN-126](scenarios/CEN-126.md) | Diagnóstico AKD305 | 1 |
| [CEN-127](scenarios/CEN-127.md) | Diagnóstico AKD306 | 1 |
| [CEN-128](scenarios/CEN-128.md) | Diagnóstico AKD102 | 1 |
| [CEN-129](scenarios/CEN-129.md) | Diagnóstico AKD103 | 1 |
| [CEN-130](scenarios/CEN-130.md) | Diagnóstico AKD104 | 1 |

### Ferramentas · 24

| ID | Cenário | Casos |
|---|---|---:|
| [CEN-131](scenarios/CEN-131.md) | Editor e compilador | 13 |
| [CEN-132](scenarios/CEN-132.md) | Depurador | 11 |

### Snippets · 20

| ID | Cenário | Casos |
|---|---|---:|
| [CEN-133](scenarios/CEN-133.md) | Expansão e compilação | 16 |
| [CEN-134](scenarios/CEN-134.md) | Mudanças no documento | 4 |

### Sanitizers · 9

| ID | Cenário | Casos |
|---|---|---:|
| [CEN-135](scenarios/CEN-135.md) | C · AKSOLVER | 3 |
| [CEN-136](scenarios/CEN-136.md) | C · AKFLUX | 1 |
| [CEN-137](scenarios/CEN-137.md) | C · GC | 5 |

## AKSOLVER · Gauss

| Cenário | Objetivo | Casos |
|---|---|---:|
| [CEN-138](scenarios/CEN-138.md) | Soluções e resíduos | 17 |
| [CEN-139](scenarios/CEN-139.md) | Diagnósticos numéricos e dimensões | 14 |
| [CEN-140](scenarios/CEN-140.md) | Tipos, dimensões e importações | 5 |
| [CEN-141](scenarios/CEN-141.md) | Reuso e capacidade | 2 |
| [CEN-142](scenarios/CEN-142.md) | GC com sanitizers | 1 |
| [CEN-143](scenarios/CEN-143.md) | Compatibilidade e corte relativo | 16 |
| [CEN-144](scenarios/CEN-144.md) | Matriz densa 90×90 | 2 |

## Gauss-Jordan

| Cenário | Objetivo | Casos |
|---|---|---:|
| [CEN-145](scenarios/CEN-145.md) | RREF, posto e idempotência | 8 |
| [CEN-146](scenarios/CEN-146.md) | Soluções e resíduos | 11 |
| [CEN-147](scenarios/CEN-147.md) | Diagnósticos do runtime | 15 |
| [CEN-148](scenarios/CEN-148.md) | Compilação e importações | 7 |
| [CEN-149](scenarios/CEN-149.md) | Capacidade matricial | 2 |
| [CEN-150](scenarios/CEN-150.md) | Coleta e sanitizers | 1 |

## Decomposição LU

| Cenário | Objetivo | Casos |
|---|---|---:|
| [CEN-151](scenarios/CEN-151.md) | Fatoração e reconstrução | 14 |
| [CEN-152](scenarios/CEN-152.md) | Determinante e expoentes | 6 |
| [CEN-153](scenarios/CEN-153.md) | Reutilização e operações | 7 |
| [CEN-154](scenarios/CEN-154.md) | Erros numéricos e dimensões | 18 |
| [CEN-155](scenarios/CEN-155.md) | Identidade e área privada | 7 |
| [CEN-156](scenarios/CEN-156.md) | Diagnósticos do compilador | 9 |
| [CEN-157](scenarios/CEN-157.md) | Limite de memória | 1 |
| [CEN-158](scenarios/CEN-158.md) | GC e instrumentação | 1 |

## Jacobi

| Cenário | Objetivo | Casos |
|---|---|---:|
| [CEN-159](scenarios/CEN-159.md) | Sistemas e normalização local | 23 |
| [CEN-160](scenarios/CEN-160.md) | Sistemas densos | 4 |
| [CEN-161](scenarios/CEN-161.md) | Não convergência e limites numéricos | 16 |
| [CEN-162](scenarios/CEN-162.md) | Parâmetros inválidos | 12 |
| [CEN-163](scenarios/CEN-163.md) | Compilação e tipos | 8 |
| [CEN-164](scenarios/CEN-164.md) | Reuso, comparação e preservação | 3 |
| [CEN-165](scenarios/CEN-165.md) | Atualizações e GC | 1 |
| [CEN-166](scenarios/CEN-166.md) | IntelliSense e assinatura | 1 |
| [CEN-167](scenarios/CEN-167.md) | Triangulares e falsa convergência | 8 |
| [CEN-168](scenarios/CEN-168.md) | Blocos homogêneos e escalas extremas | 4 |
| [CEN-169](scenarios/CEN-169.md) | Contagem de atualizações e GC | 1 |

[Correção e evidências de BUG-AKSOLVER-001](bug001.md)

## Gauss-Seidel

[Relatório e referências](gauss-seidel.md) · 270 verificações adicionais

| Cenário | Objetivo | Casos |
|---|---|---:|
| [CEN-170](scenarios/CEN-170.md) | Assinaturas e tipos | 8 |
| [CEN-171](scenarios/CEN-171.md) | Soluções de referência | 10 |
| [CEN-172](scenarios/CEN-172.md) | Atualização sequencial | 1 |
| [CEN-173](scenarios/CEN-173.md) | Diagonais e cadeias triangulares | 187 |
| [CEN-174](scenarios/CEN-174.md) | Sistemas densos | 4 |
| [CEN-175](scenarios/CEN-175.md) | Convergência comparativa | 4 |
| [CEN-176](scenarios/CEN-176.md) | Blocos e soluções nulas | 10 |
| [CEN-177](scenarios/CEN-177.md) | BUG-AKSOLVER-001 | 9 |
| [CEN-178](scenarios/CEN-178.md) | Limites e ciclos | 6 |
| [CEN-179](scenarios/CEN-179.md) | Dimensões e parâmetros | 17 |
| [CEN-180](scenarios/CEN-180.md) | Intervalo numérico | 7 |
| [CEN-181](scenarios/CEN-181.md) | Singulares e incompatíveis | 2 |
| [CEN-182](scenarios/CEN-182.md) | Métodos diretos | 1 |
| [CEN-183](scenarios/CEN-183.md) | Independência dos resultados | 2 |
| [CEN-184](scenarios/CEN-184.md) | GC e ciclos em C | 1 |
| [CEN-185](scenarios/CEN-185.md) | IntelliSense | 1 |

## Newton multivariável

[Relatório e benchmark](newton-system.md) · 78 verificações adicionais

| Cenário | Objetivo | Casos |
|---|---|---:|
| [CEN-186](scenarios/CEN-186.md) | Importação, literal e assinatura | 9 |
| [CEN-187](scenarios/CEN-187.md) | Contrato do retorno vetorial | 3 |
| [CEN-188](scenarios/CEN-188.md) | Uma incógnita | 1 |
| [CEN-189](scenarios/CEN-189.md) | Círculo e reta | 3 |
| [CEN-190](scenarios/CEN-190.md) | Polinômios acoplados | 2 |
| [CEN-191](scenarios/CEN-191.md) | Sistemas lineares | 2 |
| [CEN-192](scenarios/CEN-192.md) | Exponencial, logaritmo e seno | 3 |
| [CEN-193](scenarios/CEN-193.md) | Raízes múltiplas e soluções singulares | 3 |
| [CEN-194](scenarios/CEN-194.md) | Jacobiana analítica | 1 |
| [CEN-195](scenarios/CEN-195.md) | Representabilidade e cancelamento | 3 |
| [CEN-196](scenarios/CEN-196.md) | Escalas e estimativas extremas | 3 |
| [CEN-197](scenarios/CEN-197.md) | Raízes próximas de zero | 2 |
| [CEN-198](scenarios/CEN-198.md) | Jacobianas singulares ou inseguras | 4 |
| [CEN-199](scenarios/CEN-199.md) | Divergência, ciclos e estagnação | 4 |
| [CEN-200](scenarios/CEN-200.md) | Resíduo, tolerância e limite de atualizações | 8 |
| [CEN-201](scenarios/CEN-201.md) | Domínio e diferenciabilidade | 3 |
| [CEN-202](scenarios/CEN-202.md) | Valores não finitos e faixa de Double | 8 |
| [CEN-203](scenarios/CEN-203.md) | Dimensões 10 a 90 e limite superior | 5 |
| [CEN-204](scenarios/CEN-204.md) | Mutação, alias e alocação | 3 |
| [CEN-205](scenarios/CEN-205.md) | Aninhamento e orçamento numérico | 4 |
| [CEN-206](scenarios/CEN-206.md) | Contadores e coleta forçada | 1 |
| [CEN-207](scenarios/CEN-207.md) | Mil chamadas nativas e cópia independente | 1 |
| [CEN-208](scenarios/CEN-208.md) | IntelliSense e assinatura | 1 |
| [CEN-209](scenarios/CEN-209.md) | Comparação com Gauss e LU | 1 |

## Indicadores de ponto flutuante

[BUG-AKSOLVER-002](bug002.md) · 59 verificações adicionais

| Cenário | Objetivo | Casos |
|---|---|---:|
| [CEN-210](scenarios/CEN-210.md) | Underflow anterior à chamada | 16 |
| [CEN-211](scenarios/CEN-211.md) | Underflow posterior à chamada | 14 |
| [CEN-212](scenarios/CEN-212.md) | Zero externo exato | 14 |
| [CEN-213](scenarios/CEN-213.md) | Underflow no solver interno | 8 |
| [CEN-214](scenarios/CEN-214.md) | Indicadores do chamador e amostras independentes | 2 |
| [CEN-215](scenarios/CEN-215.md) | Falhas da biblioteca de ponto flutuante | 5 |

## BUG-AKSOLVER-003

[Relatório técnico](bug003.md) · 78 novas verificações

| Cenário | Objetivo | Casos |
|---|---|---:|
| [CEN-216](scenarios/CEN-216.md) | Newton escalar e AKFLUX | 12 |
| [CEN-217](scenarios/CEN-217.md) | Newton vetorial e AKFLUX | 12 |
| [CEN-218](scenarios/CEN-218.md) | Transferência de marcas | 22 |
| [CEN-219](scenarios/CEN-219.md) | Amostras, malha e reinicialização | 7 |
| [CEN-220](scenarios/CEN-220.md) | Fronteiras entre funções | 10 |
| [CEN-221](scenarios/CEN-221.md) | ABI C e mapas sob sanitizers | 2 |
| [CEN-222](scenarios/CEN-222.md) | Dependências de operações nativas | 13 |

## BUG-AKSOLVER-003 · Perda na origem

[Resultados e limites](bug003-origem.md) · 65 verificações adicionais

| Cenário | Objetivo | Casos |
|---|---|---:|
| [CEN-223](scenarios/CEN-223.md) | Amostra não nula em Newton escalar | 11 |
| [CEN-224](scenarios/CEN-224.md) | Amostra não nula em Newton vetorial | 11 |
| [CEN-225](scenarios/CEN-225.md) | Origem e descarte da perda | 20 |
| [CEN-226](scenarios/CEN-226.md) | Retornos e callbacks sem AKFLUX | 4 |
| [CEN-227](scenarios/CEN-227.md) | Amostra não nula na ABI C | 1 |
| [CEN-228](scenarios/CEN-228.md) | Isolamento e falhas de fenv | 6 |
| [CEN-229](scenarios/CEN-229.md) | Subnormal retido no passo | 5 |
| [CEN-230](scenarios/CEN-230.md) | Perda em kernels e passos finitos | 7 |

## Interpolação linear

[Relatório e benchmarks](interplin.md) · 733 verificações novas.

| Cenário | Objetivo | Casos |
|---|---|---:|
| [CEN-231](scenarios/CEN-231.md) | Comparar com a reta em malha uniforme | 100 |
| [CEN-232](scenarios/CEN-232.md) | Interpolar intervalos irregulares | 100 |
| [CEN-233](scenarios/CEN-233.md) | Cruzar coordenadas negativas e positivas | 100 |
| [CEN-234](scenarios/CEN-234.md) | Separar escalas extremas | 100 |
| [CEN-235](scenarios/CEN-235.md) | Consultar vizinhos imediatos de nós | 100 |
| [CEN-236](scenarios/CEN-236.md) | Resolver cancelamento de sinais opostos | 100 |
| [CEN-237](scenarios/CEN-237.md) | Verificar nós, pesos e fronteiras binary64 | 22 |
| [CEN-238](scenarios/CEN-238.md) | Recusar dados inválidos ou perda de faixa | 14 |
| [CEN-239](scenarios/CEN-239.md) | Validar assinatura e importação | 5 |
| [CEN-240](scenarios/CEN-240.md) | Preservar propriedades, aliases e capacidade | 11 |
| [CEN-241](scenarios/CEN-241.md) | Isolar dependências de underflow em callbacks | 80 |
| [CEN-242](scenarios/CEN-242.md) | Conservar flags, mapas e memória sob GC | 1 |

## Monotonicidade de INTERPLIN

[Correção e reprodução](monotonia.md) · 37 verificações novas.

| Cenário | Objetivo | Casos |
|---|---|---:|
| [CEN-243](scenarios/CEN-243.md) | Preservar ordem e arredondamento no caso reproduzido | 12 |
| [CEN-244](scenarios/CEN-244.md) | Verificar empates, escalas e sinais em consultas adjacentes | 24 |
| [CEN-245](scenarios/CEN-245.md) | Preservar marcas e indicadores no arredondamento | 1 |

## Lagrange

[Análise e medições](lagrange.md) · 1.361 verificações adicionais.

- [CEN-246 · Polinômios cúbicos](scenarios/CEN-246.md)
- [CEN-247 · Nós equidistantes](scenarios/CEN-247.md)
- [CEN-248 · Nós irregulares](scenarios/CEN-248.md)
- [CEN-249 · Nós de Chebyshev](scenarios/CEN-249.md)
- [CEN-250 · Eixos com sinais variados](scenarios/CEN-250.md)
- [CEN-251 · Escalas extremas](scenarios/CEN-251.md)
- [CEN-252 · Consultas adjacentes](scenarios/CEN-252.md)
- [CEN-253 · Nós quase coincidentes](scenarios/CEN-253.md)
- [CEN-254 · Cancelamento](scenarios/CEN-254.md)
- [CEN-255 · Subnormais](scenarios/CEN-255.md)
- [CEN-256 · Mau condicionamento](scenarios/CEN-256.md)
- [CEN-257 · Compatibilidade com INTERPLIN](scenarios/CEN-257.md)
- [CEN-258 · Fronteiras numéricas](scenarios/CEN-258.md)
- [CEN-259 · Diagnósticos](scenarios/CEN-259.md)
- [CEN-260 · Propriedades e alias](scenarios/CEN-260.md)
- [CEN-261 · Dependências em callbacks](scenarios/CEN-261.md)
- [CEN-262 · Memória e ambiente numérico](scenarios/CEN-262.md)

## Bool

Revisão local `d368bda8c18b564652804a684db526bf2ec7dd40`. Compilador reconstruído com SHA-256 `337f18240993a92df18981718188c8e0634b41feb78385c9d0fdbd336eeb293e`. Capturas com código, entradas e saídas em [bool.jsonl](evidence/bool.jsonl). Os 20 controles legados estão incluídos uma vez nos 479 casos.

- [CEN-263 · Bool · Compatibilidade legada](scenarios/CEN-263.md) · 20
- [CEN-264 · Bool · Atribuição](scenarios/CEN-264.md) · 132
- [CEN-265 · Bool · Argumentos](scenarios/CEN-265.md) · 132
- [CEN-266 · Bool · Retornos](scenarios/CEN-266.md) · 132
- [CEN-267 · Bool · Operadores e inicialização](scenarios/CEN-267.md) · 17
- [CEN-268 · Bool · Condições numéricas](scenarios/CEN-268.md) · 18
- [CEN-269 · Bool · Diagnósticos](scenarios/CEN-269.md) · 13
- [CEN-270 · Bool · Underflow em callbacks](scenarios/CEN-270.md) · 14
- [CEN-271 · Bool · Editor e depuração](scenarios/CEN-271.md) · 1

## Byte

Revisão local `2791824a99af3b0d80c55d680a056c01f677f9f0`. [Contrato](../CORE-003-BYTE.md) · [Matriz cumulativa](byte-matriz.tsv) · [Capturas](evidence/byte.jsonl). Os 256 valores e os 65.536 pares da campanha complementar não aumentam a contagem oficial.

- [CEN-272 · Byte · Matriz de atribuição](scenarios/CEN-272.md) · 24
- [CEN-273 · Byte · Matriz de argumentos](scenarios/CEN-273.md) · 24
- [CEN-274 · Byte · Matriz de retornos](scenarios/CEN-274.md) · 24
- [CEN-275 · Byte · Exemplos executáveis](scenarios/CEN-275.md) · 3
- [CEN-276 · Byte · Domínio e fronteiras](scenarios/CEN-276.md) · 12
- [CEN-277 · Byte · Rejeições de tipos e sintaxe](scenarios/CEN-277.md) · 21
- [CEN-278 · Byte · Operadores, controle e índices](scenarios/CEN-278.md) · 19
- [CEN-279 · Byte · Falhas de domínio e aritmética](scenarios/CEN-279.md) · 10
- [CEN-280 · Byte · Funções e caminhos de retorno](scenarios/CEN-280.md) · 7
- [CEN-281 · Byte · Bibliotecas nativas](scenarios/CEN-281.md) · 5
- [CEN-282 · Byte · Underflow e callbacks](scenarios/CEN-282.md) · 11
- [CEN-283 · Byte · Editor e depuração](scenarios/CEN-283.md) · 1
- [CEN-284 · Byte · Memória e sanitizers](scenarios/CEN-284.md) · 1

## Char

[Relatório](char.md) · [Matriz cumulativa](char-matriz.tsv) · [Capturas](evidence/char.jsonl)

- [CEN-285 · Char · Atribuição](scenarios/CEN-285.md) · 26
- [CEN-286 · Char · Argumentos](scenarios/CEN-286.md) · 26
- [CEN-287 · Char · Retorno](scenarios/CEN-287.md) · 26
- [CEN-288 · Char · Limites Unicode](scenarios/CEN-288.md) · 14
- [CEN-289 · Char · Literais](scenarios/CEN-289.md) · 14
- [CEN-290 · Char · Entrada e saída nativas](scenarios/CEN-290.md) · 25
- [CEN-291 · Char · Rastreamento de underflow](scenarios/CEN-291.md) · 4
- [CEN-292 · Char · Expressões e conversões](scenarios/CEN-292.md) · 39
- [CEN-293 · Char · Editor e depurador](scenarios/CEN-293.md) · 1
- [CEN-294 · Char · Memória e sanitizers](scenarios/CEN-294.md) · 1

## VOID

[Relatório](void.md) · [Capturas](evidence/void.jsonl)

- [CEN-295 · VOID · Chamadas e saídas](scenarios/CEN-295.md) · 15
- [CEN-296 · VOID · Pilha, GC e mutações](scenarios/CEN-296.md) · 5
- [CEN-297 · VOID · Uso indevido de resultado](scenarios/CEN-297.md) · 14
- [CEN-298 · VOID · Assinaturas e retornos inválidos](scenarios/CEN-298.md) · 25
- [CEN-299 · VOID · Callbacks e marcas de underflow](scenarios/CEN-299.md) · 8
- [CEN-300 · VOID · Editor](scenarios/CEN-300.md) · 1

## NULL

[Relatório](null.md) · [Capturas](evidence/null.jsonl)

- [CEN-301 · NULL · Igualdade e identidade](scenarios/CEN-301.md) · 15
- [CEN-302 · NULL · Passagem, cópias e ciclo de vida](scenarios/CEN-302.md) · 8
- [CEN-303 · NULL · Recursos nulos ou fechados](scenarios/CEN-303.md) · 11
- [CEN-304 · NULL · Restrições de tipo e ausência](scenarios/CEN-304.md) · 12

## DEFINITION

[Relatório](definition.md) · [Capturas](evidence/definition.jsonl)

- [CEN-305 · DEFINITION · Cadeias nos 13 tipos](scenarios/CEN-305.md) · 13
- [CEN-306 · DEFINITION · Nomes, escopo e restrições](scenarios/CEN-306.md) · 42
- [CEN-307 · DEFINITION · Compatibilidade e recursos](scenarios/CEN-307.md) · 8
- [CEN-308 · DEFINITION · Diagnósticos](scenarios/CEN-308.md) · 16
- [CEN-309 · DEFINITION · Integração](scenarios/CEN-309.md) · 12
- [CEN-310 · DEFINITION · Editor](scenarios/CEN-310.md) · 1

## O3

[Relatório](compound.md) · [Capturas](evidence/compound.jsonl)

- [CEN-311 · Atribuições compostas · Operadores e promoção](scenarios/CEN-311.md) · 90
- [CEN-312 · Atribuições compostas · Escrita e arredondamento](scenarios/CEN-312.md) · 13
- [CEN-313 · Atribuições compostas · Restrições de uso](scenarios/CEN-313.md) · 15
- [CEN-314 · Atribuições compostas · Exceções numéricas](scenarios/CEN-314.md) · 11
- [CEN-315 · Atribuições compostas · Ordem de avaliação e células](scenarios/CEN-315.md) · 5
- [CEN-316 · Atribuições compostas · Underflow direto em callback](scenarios/CEN-316.md) · 12
- [CEN-317 · Atribuições compostas · Dependência de amostras aninhadas](scenarios/CEN-317.md) · 10

## O4

[Relatório](literals.md) · [Capturas](evidence/literals.jsonl)

- [CEN-318 · O4 · Valores e prefixos](scenarios/CEN-318.md) · 80
- [CEN-319 · O4 · Grafia inválida e overflow](scenarios/CEN-319.md) · 35
- [CEN-320 · O4 · Expressões e integração](scenarios/CEN-320.md) · 20
- [CEN-321 · O4 · Restrições e erros em execução](scenarios/CEN-321.md) · 10
- [CEN-322 · O4 · Diagnósticos do editor](scenarios/CEN-322.md) · 5

## CORE-005

[Capturas](evidence/core005.jsonl)

- [CEN-323 · CORE-005 · Escopo por função](scenarios/CEN-323.md) · 4

## Sprint 03

[Relatório](controlflow.md) · [Capturas](evidence/controlflow.jsonl)

- [CEN-324 · Sprint 03 · DO e WHILE](scenarios/CEN-324.md) · 9
- [CEN-325 · Sprint 03 · SWITCH e CASE](scenarios/CEN-325.md) · 23
- [CEN-326 · Sprint 03 · BREAK e CONTINUE](scenarios/CEN-326.md) · 21
- [CEN-327 · Sprint 03 · Rejeições na compilação](scenarios/CEN-327.md) · 41
- [CEN-328 · Sprint 03 · Editor](scenarios/CEN-328.md) · 8

## Sprint 02

[Relatório](constenum.md) · [Capturas](evidence/constenum.jsonl)

- [CEN-329 · Sprint 02 · Comentários de bloco](scenarios/CEN-329.md) · 13
- [CEN-330 · Sprint 02 · CONST](scenarios/CEN-330.md) · 24
- [CEN-331 · Sprint 02 · ENUM](scenarios/CEN-331.md) · 10
- [CEN-332 · Sprint 02 · SWITCH com ENUM](scenarios/CEN-332.md) · 6
- [CEN-333 · Sprint 02 · Rejeições de CONST](scenarios/CEN-333.md) · 35
- [CEN-334 · Sprint 02 · Rejeições do tipo ENUM](scenarios/CEN-334.md) · 26
- [CEN-335 · Sprint 02 · Rejeições na declaração de ENUM](scenarios/CEN-335.md) · 20
- [CEN-336 · Sprint 02 · Editor](scenarios/CEN-336.md) · 12

## Sprint 02 · Conversões

[Relatório](conversions.md) · [Capturas](evidence/conversions.jsonl)

- [CEN-337 · Sprint 02 · Conversões para Int](scenarios/CEN-337.md) · 16
- [CEN-338 · Sprint 02 · Conversões para Float e Double](scenarios/CEN-338.md) · 30
- [CEN-339 · Sprint 02 · Conversões para Bool](scenarios/CEN-339.md) · 11
- [CEN-340 · Sprint 02 · Conversões para Str](scenarios/CEN-340.md) · 12
- [CEN-341 · Sprint 02 · Conversões de ENUM](scenarios/CEN-341.md) · 6
- [CEN-342 · Sprint 02 · Integração das conversões](scenarios/CEN-342.md) · 18
- [CEN-343 · Sprint 02 · Origens rejeitadas](scenarios/CEN-343.md) · 35
- [CEN-344 · Sprint 02 · Falhas de domínio](scenarios/CEN-344.md) · 35
- [CEN-345 · Sprint 02 · Conversões no editor](scenarios/CEN-345.md) · 3
- [CEN-346 · Sprint 02 · Memória e sanitizers das conversões](scenarios/CEN-346.md) · 1

## STRUCT

[Relatório](struct.md) · [Capturas](evidence/struct.jsonl)

- [CEN-347 · STRUCT · Campos, padrões e cópia](scenarios/CEN-347.md) · 13
- [CEN-348 · STRUCT · Aninhamento, alias e limites](scenarios/CEN-348.md) · 10
- [CEN-349 · STRUCT · Funções](scenarios/CEN-349.md) · 15
- [CEN-350 · STRUCT · Operações nos campos](scenarios/CEN-350.md) · 9
- [CEN-351 · STRUCT · Callbacks numéricos](scenarios/CEN-351.md) · 11
- [CEN-352 · STRUCT · Rejeições na declaração](scenarios/CEN-352.md) · 28
- [CEN-353 · STRUCT · Rejeições no uso](scenarios/CEN-353.md) · 37
- [CEN-354 · STRUCT · Editor](scenarios/CEN-354.md) · 10

## LIVE STRUCT

[Relatório](live-struct.md) · [Capturas](evidence/live-struct.jsonl)

- [CEN-355 · LIVE STRUCT · Declaração e instanciação](scenarios/CEN-355.md) · 9
- [CEN-356 · LIVE STRUCT · Acesso e alteração de campos](scenarios/CEN-356.md) · 19
- [CEN-357 · LIVE STRUCT · Atribuição por referência](scenarios/CEN-357.md) · 7
- [CEN-358 · LIVE STRUCT · Passagem para funções](scenarios/CEN-358.md) · 5
- [CEN-359 · LIVE STRUCT · Retorno de funções](scenarios/CEN-359.md) · 6
- [CEN-360 · LIVE STRUCT · Isolamento entre instâncias](scenarios/CEN-360.md) · 5
- [CEN-361 · LIVE STRUCT · NULL](scenarios/CEN-361.md) · 11
- [CEN-362 · LIVE STRUCT · Garbage Collector](scenarios/CEN-362.md) · 4
- [CEN-363 · LIVE STRUCT · Referências aninhadas e circulares](scenarios/CEN-363.md) · 6
- [CEN-364 · LIVE STRUCT · Ausência de coleta prematura](scenarios/CEN-364.md) · 6
- [CEN-365 · LIVE STRUCT · Ausência de vazamentos](scenarios/CEN-365.md) · 18
- [CEN-366 · LIVE STRUCT · Preservação de STRUCT](scenarios/CEN-366.md) · 6
- [CEN-367 · LIVE STRUCT · Rejeições](scenarios/CEN-367.md) · 31
- [CEN-368 · LIVE STRUCT · Editor](scenarios/CEN-368.md) · 8

## ASSERT

[Relatório](assert.md) · [Capturas](evidence/assert.jsonl)

- [CEN-369 · ASSERT · Condição verdadeira](scenarios/CEN-369.md) · 18
- [CEN-370 · ASSERT · Condição falsa](scenarios/CEN-370.md) · 27
- [CEN-371 · ASSERT · Rejeições](scenarios/CEN-371.md) · 27
- [CEN-372 · ASSERT · Editor](scenarios/CEN-372.md) · 5

## Arrays

[Relatório](arrays.md) · [Capturas](evidence/arrays.jsonl)

- [CEN-373 · ARRAY · Tamanho](scenarios/CEN-373.md) · 30
- [CEN-374 · ARRAY · Elementos e índices](scenarios/CEN-374.md) · 40
- [CEN-375 · ARRAY · Passagem para funções](scenarios/CEN-375.md) · 16
- [CEN-376 · ARRAY · Fcc_LEN](scenarios/CEN-376.md) · 11
- [CEN-377 · ARRAY · Memória e marcas de underflow](scenarios/CEN-377.md) · 28
- [CEN-378 · ARRAY · Rejeições](scenarios/CEN-378.md) · 45
- [CEN-379 · ARRAY · Editor](scenarios/CEN-379.md) · 9

## REF

[Relatório](ref.md) · [Capturas](evidence/ref.jsonl)

- [CEN-380 · REF · Alteração do argumento](scenarios/CEN-380.md) · 21
- [CEN-381 · REF · Campos e elementos](scenarios/CEN-381.md) · 17
- [CEN-382 · REF · Chamadas e repasse](scenarios/CEN-382.md) · 10
- [CEN-383 · REF · Coletor e marcas de underflow](scenarios/CEN-383.md) · 35
- [CEN-384 · REF · Rejeições](scenarios/CEN-384.md) · 38
- [CEN-385 · REF · Editor](scenarios/CEN-385.md) · 9

## FBACK

[Relatório](fback.md) · [Capturas](evidence/fback.jsonl)

- [CEN-386 · FBACK · Função recebida e assinaturas](scenarios/CEN-386.md) · 13
- [CEN-387 · FBACK · Repasse e chamadas](scenarios/CEN-387.md) · 11
- [CEN-388 · FBACK · AKSOLVER, AKFLUX e marcas de underflow](scenarios/CEN-388.md) · 19
- [CEN-389 · FBACK · Rejeições](scenarios/CEN-389.md) · 55
- [CEN-390 · FBACK · Editor](scenarios/CEN-390.md) · 8

## Nomes de função

[Relatório](nomes.md) · [Capturas](evidence/nomes.jsonl)

- [CEN-391 · NOMES · Prefixo Fcc_ exclusivo](scenarios/CEN-391.md) · 21

## IMPORT

[Relatório](import.md) · [Capturas](evidence/import.jsonl)

- [CEN-392 · IMPORT · Caminho, posição e sintaxe](scenarios/CEN-392.md) · 20
- [CEN-393 · IMPORT · Cada arquivo uma vez só](scenarios/CEN-393.md) · 8
- [CEN-394 · IMPORT · Importação circular](scenarios/CEN-394.md) · 6
- [CEN-395 · IMPORT · Nomes repetidos](scenarios/CEN-395.md) · 18
- [CEN-396 · IMPORT · Fcc_MAIN, arquivo inexistente e ilegível](scenarios/CEN-396.md) · 11
- [CEN-397 · IMPORT · Arquivo e linha dos erros](scenarios/CEN-397.md) · 17
- [CEN-398 · IMPORT · CALL_LIB por arquivo e visibilidade](scenarios/CEN-398.md) · 32
- [CEN-399 · IMPORT · Declarações que atravessam](scenarios/CEN-399.md) · 12
- [CEN-400 · IMPORT · Palavra reservada e compatibilidade](scenarios/CEN-400.md) · 8
- [CEN-401 · IMPORT · Depurador, diagnósticos e saída](scenarios/CEN-401.md) · 3

## LIB e IMPORT_LIB

[Relatório](lib.md) · [Capturas](evidence/lib.jsonl)

- [CEN-402 · LIB · Estrutura da LIB](scenarios/CEN-402.md) · 20
- [CEN-403 · LIB · Comando certo para cada arquivo](scenarios/CEN-403.md) · 8
- [CEN-404 · LIB · Conteúdo público e visibilidade](scenarios/CEN-404.md) · 12
- [CEN-405 · LIB · Nomes de LIB e nomes repetidos](scenarios/CEN-405.md) · 18
- [CEN-406 · LIB · Regras comuns ao IMPORT](scenarios/CEN-406.md) · 15
- [CEN-407 · LIB · Palavras reservadas](scenarios/CEN-407.md) · 7
- [CEN-408 · LIB · Diagnósticos, depurador e saída](scenarios/CEN-408.md) · 1

## Bibliotecas compiladas

[Relatório](nativa.md) · [Capturas](evidence/nativa.jsonl)

- [CEN-409 · Bibliotecas compiladas · Chamadas e tipos](scenarios/CEN-409.md) · 21
- [CEN-410 · Bibliotecas compiladas · Onde e como declarar](scenarios/CEN-410.md) · 32
- [CEN-411 · Bibliotecas compiladas · Conferência na compilação](scenarios/CEN-411.md) · 17
- [CEN-412 · Bibliotecas compiladas · Carregamento na execução](scenarios/CEN-412.md) · 9
- [CEN-413 · Bibliotecas compiladas · Memória, callbacks e outras bibliotecas](scenarios/CEN-413.md) · 13
- [CEN-414 · Bibliotecas compiladas · Diagnósticos, depurador e saída](scenarios/CEN-414.md) · 1

## IMPORT no editor

[Relatório](editor-modulos.md) · [Capturas](evidence/editor-modulos.jsonl)

- [CEN-437 · Editor · arquivos que importam outros](scenarios/CEN-437.md) · 8

## Textos, conversões, datas e arquivos

[Relatório](textos.md) · [Capturas](evidence/textos.jsonl)

- [CEN-415 · AKSTR · texto Unicode, busca, troca e listas](scenarios/CEN-415.md) · 35
- [CEN-416 · AKCONVERT · conversões, bases e limites](scenarios/CEN-416.md) · 22
- [CEN-417 · AKFORMAT · formatação de números e textos](scenarios/CEN-417.md) · 11
- [CEN-418 · AKTIME · datas, fusos e durações](scenarios/CEN-418.md) · 20
- [CEN-419 · AKFILE · arquivos, pastas e dados binários](scenarios/CEN-419.md) · 14

## Dados, bancos, rede, criptografia e sistema

[Relatório](dados.md) · [Capturas](evidence/dados.jsonl)

- [CEN-420 · AKJSON · leitura, escrita e edição de JSON](scenarios/CEN-420.md) · 36
- [CEN-421 · AKCSV · leitura, escrita e edição de CSV](scenarios/CEN-421.md) · 20
- [CEN-422 · AKREGEX · expressões regulares](scenarios/CEN-422.md) · 14
- [CEN-423 · AKDB · SQLite, PostgreSQL, MySQL/MariaDB, MongoDB e Redis](scenarios/CEN-423.md) · 49
- [CEN-424 · AKNET · TCP, UDP, DNS, HTTP e HTTPS em endereços locais](scenarios/CEN-424.md) · 38
- [CEN-425 · AKCRYPTO · vetores publicados e recusas](scenarios/CEN-425.md) · 19
- [CEN-426 · AKSYS · informações do sistema e do processo](scenarios/CEN-426.md) · 9

## Ciência, otimização e equações diferenciais

[Relatório](ciencia.md) · [Capturas](evidence/ciencia.jsonl)

- [CEN-427 · AKGEOMATH · geometria, coordenadas e rotações](scenarios/CEN-427.md) · 47
- [CEN-428 · AKUNIT · unidades e dimensões](scenarios/CEN-428.md) · 11
- [CEN-429 · AKPHYS · fórmulas e constantes físicas](scenarios/CEN-429.md) · 18
- [CEN-430 · AKASTRO · órbitas, coordenadas e distâncias](scenarios/CEN-430.md) · 31
- [CEN-431 · AKOPT · otimização e convergência](scenarios/CEN-431.md) · 19
- [CEN-432 · AKODE · equações diferenciais](scenarios/CEN-432.md) · 20

## Sinais, imagens e protótipo C

[Relatório](sinais.md) · [Capturas](evidence/sinais.jsonl)

- [CEN-433 · AKFFT · transformadas e espectros](scenarios/CEN-433.md) · 27
- [CEN-434 · AKSIGNAL · sinais, janelas e filtros](scenarios/CEN-434.md) · 54
- [CEN-435 · AKPIXEL · imagens, filtros e formatos](scenarios/CEN-435.md) · 77
- [CEN-436 · IMPORT_LIB · protótipo C e int de 32 bits](scenarios/CEN-436.md) · 24
- [CEN-438 · Editor · bibliotecas da Sprint 09](scenarios/CEN-438.md) · 5
- [CEN-439 · Bibliotecas · ASan, UBSan e LeakSanitizer](scenarios/CEN-439.md) · 22

## Falhas simuladas

[Relatório](falhas.md) · [Capturas](evidence/falhas.jsonl)

- [CEN-440 · Runtime · falhas de memória, entrada, arquivos e limites numéricos](scenarios/CEN-440.md) · 10
- [CEN-441 · Bibliotecas · falhas em textos, datas, arquivos e dados](scenarios/CEN-441.md) · 8
- [CEN-442 · Bibliotecas · domínios e limites de ciência e sinais](scenarios/CEN-442.md) · 8
- [CEN-443 · Bibliotecas · falhas de rede, bancos, criptografia e componentes](scenarios/CEN-443.md) · 12
- [CEN-444 · Compilador · programas inválidos, arquivos e falta de memória](scenarios/CEN-444.md) · 7

## Sprint 10

[Relatório](sprint-10.md) · [Capturas](evidence/sprint-10.jsonl)

- [CEN-445 · AKMATH · arredondamento com casas decimais](scenarios/CEN-445.md) · 17
- [CEN-446 · Idiomas e comando · catálogos, escolha do idioma, mensagens, exec e códigos de saída](scenarios/CEN-446.md) · 9

## Bibliotecas em validação

- [AKQUALY — cenários adicionais e evidências](AKQUALY.md)

## POO-01

[Relatório](poo-01.md) · [Capturas](evidence/poo-01.jsonl)

- [CEN-448 · CLASS · declarações aceitas](scenarios/CEN-448.md) · 17
- [CEN-449 · CLASS · declarações recusadas, com arquivo e linha](scenarios/CEN-449.md) · 84
- [CEN-450 · CLASS · recursos de orientação a objetos fora da POO-01](scenarios/CEN-450.md) · 41
- [CEN-451 · CLASS · nomes entre arquivos importados](scenarios/CEN-451.md) · 23
- [CEN-452 · Editor · CLASS em diagnósticos, sugestões, realce e snippet](scenarios/CEN-452.md) · 14
- [CEN-453 · Idiomas · mensagens de CLASS nos sete idiomas](scenarios/CEN-453.md) · 1

## POO-02

[Relatório](poo-02.md) · [Capturas](evidence/poo-02.jsonl)

- [CEN-454 · Objetos · criação com NEW](scenarios/CEN-454.md) · 15
- [CEN-455 · Objetos · leitura e escrita de atributos, com marcas de underflow](scenarios/CEN-455.md) · 25
- [CEN-456 · Objetos · isolamento entre instâncias](scenarios/CEN-456.md) · 6
- [CEN-457 · Objetos · identidade e referências compartilhadas](scenarios/CEN-457.md) · 13
- [CEN-458 · Objetos · referências nulas](scenarios/CEN-458.md) · 19
- [CEN-459 · Objetos · tipos incompatíveis e usos recusados](scenarios/CEN-459.md) · 73
- [CEN-460 · Objetos · coletor de memória](scenarios/CEN-460.md) · 11
- [CEN-461 · Objetos · classes de arquivos importados](scenarios/CEN-461.md) · 8
- [CEN-462 · Editor · objetos em diagnósticos, sugestões, realce, snippet e depurador](scenarios/CEN-462.md) · 17
- [CEN-463 · Objetos · tamanho, marcas, ciclos e limite no runtime](scenarios/CEN-463.md) · 2
- [CEN-464 · Idiomas · mensagens de objetos nos sete idiomas](scenarios/CEN-464.md) · 1
- [CEN-465 · Objetos · contadores do coletor, ciclos abandonados e limites de memória](scenarios/CEN-465.md) · 18

## POO-03

[Relatório](poo-03.md) · [Capturas](evidence/poo-03.jsonl)

- [CEN-466 · Métodos · parâmetros, retornos, recursão e chamadas](scenarios/CEN-466.md) · 40
- [CEN-467 · Métodos · this e isolamento entre objetos](scenarios/CEN-467.md) · 14
- [CEN-468 · Métodos · construtor](scenarios/CEN-468.md) · 16
- [CEN-469 · Métodos · nomes iguais em classes, funções e bibliotecas](scenarios/CEN-469.md) · 8
- [CEN-470 · Métodos · chamada em objeto NULL](scenarios/CEN-470.md) · 9
- [CEN-471 · Métodos · ordem de avaliação](scenarios/CEN-471.md) · 5
- [CEN-472 · Métodos · usos recusados](scenarios/CEN-472.md) · 84
- [CEN-473 · Métodos · coletor de memória](scenarios/CEN-473.md) · 7
- [CEN-474 · Métodos · marcas de underflow em callbacks](scenarios/CEN-474.md) · 13
- [CEN-475 · Métodos · classes de arquivos importados](scenarios/CEN-475.md) · 10
- [CEN-476 · Editor · métodos em diagnósticos, sugestões, realce, snippet e depurador](scenarios/CEN-476.md) · 20
- [CEN-477 · Idiomas · mensagens de métodos nos sete idiomas](scenarios/CEN-477.md) · 1
- [CEN-478 · Métodos · contadores do coletor, com this e construtor](scenarios/CEN-478.md) · 11
- [CEN-479 · Métodos · chamada em objeto NULL no runtime](scenarios/CEN-479.md) · 1

## POO-05

[Relatório](poo-05.md) · [Capturas](evidence/poo-05.jsonl)

- [CEN-480 · Herança · atributos herdados](scenarios/CEN-480.md) · 36
- [CEN-481 · Herança · métodos herdados](scenarios/CEN-481.md) · 18
- [CEN-482 · Herança · compatibilidade entre ancestral e derivada, e identidade](scenarios/CEN-482.md) · 16
- [CEN-483 · Herança · construção com SUPER](scenarios/CEN-483.md) · 20
- [CEN-484 · Herança · nomes iguais em classes irmãs, funções e bibliotecas](scenarios/CEN-484.md) · 5
- [CEN-485 · Herança · isolamento entre objetos](scenarios/CEN-485.md) · 3
- [CEN-486 · Herança · coletor de memória](scenarios/CEN-486.md) · 6
- [CEN-487 · Herança · marcas de underflow nos blocos da base e da derivada](scenarios/CEN-487.md) · 27
- [CEN-488 · Herança · classes de arquivos importados](scenarios/CEN-488.md) · 11
- [CEN-489 · Herança · usos recusados](scenarios/CEN-489.md) · 99
- [CEN-490 · Herança · palavras novas como nomes do programa](scenarios/CEN-490.md) · 19
- [CEN-491 · Editor · herança em diagnósticos, sugestões, realce, snippet e depurador](scenarios/CEN-491.md) · 20
- [CEN-492 · Idiomas · mensagens de herança nos sete idiomas](scenarios/CEN-492.md) · 1
- [CEN-493 · Herança · contadores do coletor e limite de memória](scenarios/CEN-493.md) · 10
- [CEN-494 · Herança · falta ou atraso de SUPER junto de outros erros](scenarios/CEN-494.md) · 1

## POO-06

[Relatório](poo-06.md) · [Capturas](evidence/poo-06.jsonl)

- [CEN-495 · Polimorfismo · versão escolhida pelo objeto](scenarios/CEN-495.md) · 19
- [CEN-496 · Polimorfismo · tipos de parâmetros e retornos](scenarios/CEN-496.md) · 18
- [CEN-497 · Polimorfismo · posições na tabela de métodos e hierarquias aleatórias](scenarios/CEN-497.md) · 40
- [CEN-498 · Polimorfismo · chamada da base com SUPER](scenarios/CEN-498.md) · 7
- [CEN-499 · Polimorfismo · métodos virtuais nos construtores](scenarios/CEN-499.md) · 6
- [CEN-500 · Polimorfismo · classes e métodos abstratos e finais](scenarios/CEN-500.md) · 9
- [CEN-501 · Polimorfismo · ordem de avaliação e objeto NULL](scenarios/CEN-501.md) · 5
- [CEN-502 · Polimorfismo · coletor de memória](scenarios/CEN-502.md) · 4
- [CEN-503 · Polimorfismo · marcas de underflow na versão executada](scenarios/CEN-503.md) · 19
- [CEN-504 · Polimorfismo · classes de arquivos importados](scenarios/CEN-504.md) · 9
- [CEN-505 · Polimorfismo · usos recusados](scenarios/CEN-505.md) · 99
- [CEN-506 · Polimorfismo · palavras novas como nomes do programa](scenarios/CEN-506.md) · 20
- [CEN-507 · Editor · polimorfismo em diagnósticos, sugestões, realce, snippet e depurador](scenarios/CEN-507.md) · 24
- [CEN-508 · Idiomas · mensagens de polimorfismo nos sete idiomas](scenarios/CEN-508.md) · 1
- [CEN-509 · Polimorfismo · contadores do coletor](scenarios/CEN-509.md) · 9
- [CEN-510 · Polimorfismo · métodos recusados junto de outros erros](scenarios/CEN-510.md) · 1
- [CEN-511 · Polimorfismo · erro na instrução que cria o objeto](scenarios/CEN-511.md) · 1
- [CEN-512 · Herança · SUPER atrasado no limite de erros e com classe de mesmo nome](scenarios/CEN-512.md) · 1

## POO-04

[Encapsulamento](scenarios/CEN-513.md) · [Capturas](evidence/poo-04.jsonl)

## POO-07

[Interfaces](scenarios/CEN-514.md) · [Capturas](evidence/poo-07.jsonl)

## POO-08

[Coleções](scenarios/CEN-515.md) · [Capturas](evidence/poo-08.jsonl)

## POO-09

[Ciência](scenarios/CEN-516.md) · [Capturas](evidence/poo-09.jsonl)

## POO-10

[Estáticos](scenarios/CEN-517.md) · [Capturas](evidence/poo-10.jsonl)

## POO-11

[Tipos](scenarios/CEN-518.md) · [Capturas](evidence/poo-11.jsonl)

## POO-12

[Métodos](scenarios/CEN-519.md) · [Capturas](evidence/poo-12.jsonl)

## POO-REGRESSOES

[Regressões](scenarios/CEN-520.md) · [Capturas](evidence/poo-regressoes.jsonl)

## POO-13

[Metadados](scenarios/CEN-521.md) · [Capturas](evidence/poo-13.jsonl)

## POO-14

[Cadastro](scenarios/CEN-522.md) · [Capturas](evidence/poo-14.jsonl)

## POO-15

[Callbacks de instância](scenarios/CEN-523.md) · [Capturas](evidence/poo-15.jsonl)

## AKMATH · Funções elementares e hiperbólicas

[Relatório](akmath-elementar.md) · [Capturas](evidence/akmath-elementar.jsonl)

- [CEN-524 · AKMATH · raízes, logaritmos, sinal, partes do número, hipotenusa e infinito](scenarios/CEN-524.md) · 31
- [CEN-525 · AKMATH · funções hiperbólicas e inversas](scenarios/CEN-525.md) · 16

## AKMATH · Teoria dos números

[Relatório](akmath-numeros.md) · [Capturas](evidence/akmath-numeros.jsonl)

- [CEN-526 · AKMATH · números primos, fatores, divisores e totiente](scenarios/CEN-526.md) · 60
- [CEN-527 · AKMATH · divisor e múltiplo comuns, paridade, raiz inteira e aritmética modular](scenarios/CEN-527.md) · 27

## Aritmética no código gerado

[Relatório](codigo-gerado.md) · [Capturas](evidence/codigo-gerado.jsonl)

- [CEN-528 · Código gerado · aritmética Int, índices, coletor e linha do erro](scenarios/CEN-528.md) · 32
- [CEN-529 · Código gerado · aritmética e comparações Double e Float](scenarios/CEN-529.md) · 20

## AKMATH · Sequências

[Relatório](akmath-sequencias.md) · [Capturas](evidence/akmath-sequencias.jsonl)

- [CEN-530 · AKMATH · sequências de Fibonacci, por índice e por valor](scenarios/CEN-530.md) · 35
- [CEN-531 · AKMATH · sequências de Lucas, Tribonacci, Pell, Catalan e Bell, números triangulares e harmônicos](scenarios/CEN-531.md) · 43

## AKMATH · Funções especiais

[Relatório](akmath-especiais.md) · [Capturas](evidence/akmath-especiais.jsonl)

- [CEN-532 · AKMATH · funções Gamma, Beta e erro](scenarios/CEN-532.md) · 20
- [CEN-533 · AKMATH · funções de Bessel, zeta de Riemann e W de Lambert](scenarios/CEN-533.md) · 19

## AKMAG · Teoria dos números e combinatória

[Relatório](akmag-inteiros.md) · [Capturas](evidence/akmag-inteiros.jsonl)

- [CEN-534 · AKMAG · primos, múltiplo comum, aritmética modular e raiz inteira com BigInt](scenarios/CEN-534.md) · 31
- [CEN-535 · AKMAG · Fibonacci, Catalan, combinações e permutações exatas, com limite de tamanho](scenarios/CEN-535.md) · 33

## AKMAG · Limite antes da conta

[Relatório](akmag-limites.md) · [Capturas](evidence/akmag-limites.jsonl)

- [CEN-536 · AKMAG · tamanho recusado antes dos produtos ou a cada fator, com ASan e UBSan](scenarios/CEN-536.md) · 1

## Memória · Limites configuráveis

[Relatório](memoria-limites.md) · [Capturas](evidence/memoria-limites.jsonl)

- [CEN-537 · Memória · limites padrão, AKDLANG_MEMORY e lixo perto do limite](scenarios/CEN-537.md) · 32

## Listas · List com índice e ordenação

[Relatório](listas.md) · [Capturas](evidence/listas.jsonl)

- [CEN-538 · Listas · operações, índice e atribuição](scenarios/CEN-538.md) · 15
- [CEN-539 · Listas · tipos dos itens, lugares aceitos e nomes já usados](scenarios/CEN-539.md) · 23
- [CEN-540 · Listas · ordenação estável e função de comparação](scenarios/CEN-540.md) · 15
- [CEN-541 · Listas · erros de compilação e de execução](scenarios/CEN-541.md) · 66
- [CEN-542 · Listas · coletor e limite de memória](scenarios/CEN-542.md) · 8
- [CEN-543 · Listas · operações sorteadas, comparadas com o Python](scenarios/CEN-543.md) · 12
- [CEN-544 · Listas · diagnósticos, autocompletar e depurador no editor](scenarios/CEN-544.md) · 9

## Erros · TRY, CATCH e THROW

[Relatório](erros.md) · [Capturas](evidence/erros.jsonl)

- [CEN-545 · TRY · erros da linguagem capturados, com mensagem, linha e código, e o mesmo erro sem TRY](scenarios/CEN-545.md) · 91
- [CEN-546 · TRY · THROW: textos, uso fora de TRY e retorno obrigatório](scenarios/CEN-546.md) · 9
- [CEN-547 · TRY · saídas por ret, BREAK e CONTINUE, aninhamento e erro que atravessa funções](scenarios/CEN-547.md) · 25
- [CEN-548 · TRY · nomes já usados pelos programas](scenarios/CEN-548.md) · 23
- [CEN-549 · TRY · erros de compilação](scenarios/CEN-549.md) · 21
- [CEN-550 · TRY · funções chamadas por AKSOLVER, AKFLUX, AKOPT, AKODE, AKSIGNAL, AKQUALY e Fcc_SORT](scenarios/CEN-550.md) · 46
- [CEN-551 · TRY · memória, coletor e o que é desfeito](scenarios/CEN-551.md) · 6
- [CEN-552 · TRY · programas sorteados, comparados com exceções do Python](scenarios/CEN-552.md) · 60
- [CEN-553 · TRY · diagnósticos, autocompletar e depurador no editor](scenarios/CEN-553.md) · 9

## Coleções · Map e FOREACH

[Relatório](mapas.md) · [Capturas](evidence/mapas.jsonl)

- [CEN-554 · Map · criar, trocar, retirar, copiar e percorrer na ordem de inserção](scenarios/CEN-554.md) · 19
- [CEN-555 · Map · tipos de chave e valor, onde cabe e nomes já usados pelos programas](scenarios/CEN-555.md) · 17
- [CEN-556 · FOREACH · itens, chaves, saídas, conversão e troca de valores durante o laço](scenarios/CEN-556.md) · 23
- [CEN-557 · Map · erros em execução e de compilação, também de FOREACH](scenarios/CEN-557.md) · 94
- [CEN-558 · Map · memória, coletor e hash comparado com o do Python](scenarios/CEN-558.md) · 18
- [CEN-559 · Map · operações sorteadas, comparadas com o dict do Python](scenarios/CEN-559.md) · 20
- [CEN-560 · Map · diagnósticos, autocompletar e depurador no editor, também de FOREACH](scenarios/CEN-560.md) · 14
