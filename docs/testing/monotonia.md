# BUG-AKFLUX-001 · Ordem de consultas adjacentes em INTERPLIN

A revisão `0cc232a` invertia a ordem no [CT-4015](cenarios/CEN-243.md#ct-4015). Para X = [0, 1.3] e Y = [1.9, 1.9000000000000001], as consultas 0.64999999999933389 e 0.649999999999334 são consecutivas em binary64. A primeira também pode ser escrita 0.6499999999993339. O valor matemático aumenta e ambas as referências arredondam para o mesmo Double.

| Revisão | Primeira saída | Segunda saída | Primeira maior que a segunda |
|---|---:|---:|---:|
| 0cc232a | 1.9000000000000001 | 1.8999999999999999 | 1 |
| 0193977 | 1.8999999999999999 | 1.8999999999999999 | 0 |

O erro isolado de 1 ULP cabia na tolerância diferencial anterior. Os novos testes exigem simultaneamente ordem e os dois valores de referência. Antes da mudança no runtime, [22 dos 36 casos falharam](evidencias/monotonia-antes.txt), incluindo divergências de desempate sem inversão de ordem. Depois, [todos passaram](evidencias/monotonia.txt). O [grupo instrumentado](cenarios/CEN-245.md) valida a marca herdada de Y e a preservação de FE_UNDERFLOW e FE_DIVBYZERO.

## Decisão numérica

Os dois pesos arredondados separadamente podiam deslocar resultados em sentidos opostos. O alvo Linux x86-64 usa long double com pelo menos 64 bits de significando e arredondamento ao mais próximo. Com ordenadas de mesmo sinal a soma ponderada não sofre cancelamento. Com sinais opostos o numerador é reconstruído com até oito termos de uma expansão sem sobreposição, antes da divisão. A margem de 32 epsilons de long double cobre as operações intermediárias nesses caminhos e fica abaixo de meia ULP de Double. Ela seleciona o cálculo exato perto da fronteira de arredondamento e não altera as tolerâncias de teste.

Para o ponto médio z entre o candidato e seu vizinho, a expansão existente determina o sinal de (b−q)l + (q−a)r − (b−a)z. Como b−a é positivo, esse sinal decide qual vizinho é mais próximo. Em empate, o último bit do significando decide. A verificação de subnormais é feita depois dessa decisão. Não há estado entre chamadas, alteração dos vetores ou da ABI.

## Reprodução

Na revisão 0193977 com GCC 13.3 e GMP, execute em diretórios de saída distintos. A execução com o binário anterior deve falhar nos testes novos.

```sh
git show 0cc232a:akadec > /tmp/interplin-anterior
chmod +x /tmp/interplin-anterior
python3 qa/suite.py --compiler /tmp/interplin-anterior --report /tmp/il-antigo
./build.sh
python3 qa/suite.py --report /tmp/il-atual
AKADE_GC_STRESS=1 python3 qa/suite.py --report /tmp/il-estresse
./testar-memoria-sanitizada.sh
```

[CEN-243](cenarios/CEN-243.md) e [CEN-244](cenarios/CEN-244.md) cobrem inclinações crescentes e decrescentes, sinais, fronteiras de potência de dois, cancelamento, empates e eixos extremos. Nas campanhas complementares locais, o núcleo percorreu 500 segmentos de 12.000 consultas consecutivas sem inversão. A reexecução da auditoria confirmou as 5.532 avaliações de valores e marcas e 98 execuções de callbacks. A campanha adicional de 10.000 casos confirmou 9.979 valores limpos e 21 marcados. Essas campanhas não integram a contagem obrigatória.

## Custo observado

Mesma CPU, três aquecimentos e 30 rodadas por carga, conforme o [protocolo de INTERPLIN](interplin.md). Medianas locais em ns por consulta sequencial do núcleo. Os valores descrevem as cargas medidas, sem garantia para consultas que caiam sistematicamente no caminho de desempate.

| Pontos | [0cc232a](evidencias/monotonia-base.csv) | [0193977](evidencias/monotonia-bench.csv) |
|---:|---:|---:|
| 2 | 64,30 | 65,78 |
| 16 | 85,12 | 85,53 |
| 8192 | 5730,62 | 5709,15 |
