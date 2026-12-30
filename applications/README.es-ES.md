# Aplicaciones reales en akdLang

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

Nueve programas completos. Toda la lógica principal de las aplicaciones está en akdLang. Python solo se utiliza en `testar.py`, que compila cada programa y comprueba sus resultados.

```bash
akdlang orbital/orbital.akdl -o orbital-app
./orbital-app terra 400 35786 200 orbita.csv
```

Todos devuelven el código de salida 0 en caso de éxito, 1 para un error previsto (con un mensaje en la salida) e información de uso cuando faltan argumentos.

| Aplicación | Qué hace | Bibliotecas principales |
|---|---|---|
| [orbital](orbital/orbital.akdl) | Órbita de un satélite, contrastada con la solución de Kepler | AKODE, AKASTRO |
| [circuitos](circuits/circuitos.akdl) | Tensiones, corrientes y carga de condensadores en el tiempo | AKSOLVER, AKCSV |
| [cadastro](registration/cadastro.akdl) | Clientes en SQLite: crear, listar, modificar, eliminar y transferir | AKDB, AKJSON |
| [financeira](finance/financeira.akdl) | Intereses, amortización Price y SAC y TIR, con importes monetarios exactos | AKMAG |
| [cliente-rest](rest-client/rest.akdl) | Tareas en un servidor HTTP mediante JSON | AKNET, AKJSON |
| [imagens](images/imagens.akdl) | Filtros, recorte, rotación y conversión de formato | AKPIXEL |
| [sinais](signals/sinais.akdl) | Mediciones, frecuencias más intensas y filtro de paso bajo | AKFFT, AKSIGNAL |
| [relatorios](reports/relatorio.akdl) | Agrupa un CSV y escribe una tabla Markdown | AKCSV, AKSTAT |
| [biblioteca-propria](custom-library/boletim.akdl) | Boletín de calificaciones con una biblioteca escrita mediante `LIB` | `IMPORT_LIB` |

## Uso y resultados esperados

**orbital**: `orbital CORPO PERIGEU_KM APOGEU_KM PASSOS [saida.csv]`. Cuerpos: mercurio, venus, terra, lua, marte, jupiter, saturno. Con `terra 400 35786 200`, el período es 634,675 min y la velocidad en el perigeo es 10 071,94 m/s. Código 3 si la integración no concuerda con Kepler. Dos cuerpos, sin rozamiento ni perturbaciones.

**circuitos**: `circuitos circuito.csv [tempo_s passos no]`. El archivo contiene las columnas `tipo,a,b,valor`, con tipos R, C, V e I; el nodo 0 es tierra. `divisor.csv` da 3,333333 V en el nodo 2. `rc.csv 0.005 1000 2` muestra la carga del condensador. Límite de 40 incógnitas.

**cadastro**: `cadastro banco.db criar NOME EMAIL CENTAVOS`, `listar [TRECHO]`, `alterar CODIGO NOME EMAIL CENTAVOS`, `transferir ORIGEM DESTINO CENTAVOS`, `excluir CODIGO`. El saldo es un entero en céntimos. Una transferencia es una transacción: ambas cuentas cambian o ninguna lo hace.

**financeira**: `financeira juros|price|sac VALOR TAXA_POR_CENTO MESES`; `financeira tir FLUXO0 FLUXO1 ...`. Use un punto decimal. `price 10000 1.5 6` da una cuota de R$ 1755,25. Medio céntimo se redondea hacia arriba y la última cuota ajusta los céntimos. No sustituye el cálculo oficial de un contrato.

**cliente-rest**: `rest URL listar|criar TITULO|concluir CODIGO|excluir CODIGO`. El servidor debe ofrecer `/tarefas` y `/tarefas/CODIGO`, con `id`, `titulo` y `feita`. El token procede de `API_TOKEN` y nunca se muestra. Solo se reintentan las lecturas tras fallos transitorios. `testar.py` incluye un servidor de ejemplo.

**imagens**: `imagens entrada saida OPERACAO ...`; `imagens --teste saida`. PNG y JPEG. Las operaciones se aplican en el orden indicado: `cinza inverter bordas nitidez espelhar virar girar=1 brilho=20 contraste=1.2 limiar=128 desfocar=1.5 tamanho=48x32 recortar=X,Y,L,A`.

**sinais**: `sinais dados.csv COLUNA TAXA_HZ [CORTE_HZ filtrado.csv]`. De 8 a 4096 muestras. El filtro tiene 101 coeficientes y retrasa la señal 50 muestras.

**relatorios**: `relatorio dados.csv COLUNA_GRUPO COLUNA_VALOR saida.md [SEPARADOR]`. Con `vendas.csv regiao valor`, hay 3 grupos y la suma es 1850,25. Hasta 8192 filas.

**biblioteca-propria**: `boletim NOME NOTA1 NOTA2 NOTA3`. Pesos 2, 3 y 5. `boletim "maria DA silva" 7 8.5 9` da una media de 8,45 y una calificación B. La biblioteca es [estatistica-escolar.akdl](custom-library/estatistica-escolar.akdl).

## Pruebas

```bash
python3 applications/testar.py
```

Hay 145 comprobaciones. El valor esperado procede de una fórmula, de `decimal`, `sqlite3` o `statistics` de Python, o de un lector PNG propio, nunca de una salida anterior del programa.
