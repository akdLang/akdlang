# akdLang 实际应用程序

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

九个完整程序。应用程序的主要逻辑全部使用 akdLang 编写。Python 仅用于 `testar.py`，该脚本编译各程序并检查结果。

```bash
akdlang orbital/orbital.akdl -o orbital-app
./orbital-app terra 400 35786 200 orbita.csv
```

所有应用程序成功时返回退出码 0，发生预期错误时返回 1 并输出消息，缺少参数时显示使用说明。

| 应用程序 | 功能 | 主要库 |
|---|---|---|
| [orbital](orbital/orbital.akdl) | 使用开普勒解验证的卫星轨道 | AKODE, AKASTRO |
| [circuitos](circuits/circuitos.akdl) | 电压、电流以及电容器随时间充电的过程 | AKSOLVER, AKCSV |
| [cadastro](registration/cadastro.akdl) | SQLite 客户管理：创建、列出、修改、删除和转账 | AKDB, AKJSON |
| [financeira](finance/financeira.akdl) | 采用精确金额计算利息、Price 和 SAC 还款以及内部收益率 | AKMAG |
| [cliente-rest](rest-client/rest.akdl) | 通过 JSON 操作 HTTP 服务器上的任务 | AKNET, AKJSON |
| [imagens](images/imagens.akdl) | 滤镜、裁剪、旋转和格式转换 | AKPIXEL |
| [sinais](signals/sinais.akdl) | 测量值、主频和低通滤波 | AKFFT, AKSIGNAL |
| [relatorios](reports/relatorio.akdl) | 对 CSV 数据分组并输出 Markdown 表格 | AKCSV, AKSTAT |
| [biblioteca-propria](custom-library/boletim.akdl) | 使用 `LIB` 编写的库生成成绩单 | `IMPORT_LIB` |

## 使用方法和预期结果

**orbital**: `orbital CORPO PERIGEU_KM APOGEU_KM PASSOS [saida.csv]`. 天体：mercurio、venus、terra、lua、marte、jupiter、saturno。使用 `terra 400 35786 200` 时，周期为 634.675 分钟，近地点速度为 10,071.94 m/s。若积分结果与开普勒解不一致，返回退出码 3。采用无摩擦、无摄动的二体模型。

**circuitos**: `circuitos circuito.csv [tempo_s passos no]`. 文件包含 `tipo,a,b,valor` 列，类型为 R、C、V 和 I；节点 0 为接地。`divisor.csv` 在节点 2 得到 3.333333 V。`rc.csv 0.005 1000 2` 展示电容器充电过程。最多 40 个未知量。

**cadastro**: `cadastro banco.db criar NOME EMAIL CENTAVOS`, `listar [TRECHO]`, `alterar CODIGO NOME EMAIL CENTAVOS`, `transferir ORIGEM DESTINO CENTAVOS`, `excluir CODIGO`. 余额为以分为单位的整数。转账是一项事务：两个账户要么同时更新，要么都不更新。

**financeira**: `financeira juros|price|sac VALOR TAXA_POR_CENTO MESES`; `financeira tir FLUXO0 FLUXO1 ...`. 请使用小数点。`price 10000 1.5 6` 的每期还款额为 R$ 1,755.25。半分钱向上取整，最后一期调整分位差额。不替代正式合同计算。

**cliente-rest**: `rest URL listar|criar TITULO|concluir CODIGO|excluir CODIGO`. 服务器必须提供 `/tarefas` 和 `/tarefas/CODIGO`，包含 `id`、`titulo` 和 `feita`。令牌来自 `API_TOKEN`，且不会显示。出现临时故障时仅重试读操作。`testar.py` 包含示例服务器。

**imagens**: `imagens entrada saida OPERACAO ...`; `imagens --teste saida`. 支持 PNG 和 JPEG。按给定顺序执行操作： `cinza inverter bordas nitidez espelhar virar girar=1 brilho=20 contraste=1.2 limiar=128 desfocar=1.5 tamanho=48x32 recortar=X,Y,L,A`.

**sinais**: `sinais dados.csv COLUNA TAXA_HZ [CORTE_HZ filtrado.csv]`. 8 至 4096 个采样点。滤波器具有 101 个系数，使信号延迟 50 个采样点。

**relatorios**: `relatorio dados.csv COLUNA_GRUPO COLUNA_VALOR saida.md [SEPARADOR]`. 使用 `vendas.csv regiao valor` 时，共有 3 组，总和为 1,850.25。最多 8192 行。

**biblioteca-propria**: `boletim NOME NOTA1 NOTA2 NOTA3`. 权重为 2、3 和 5。`boletim "maria DA silva" 7 8.5 9` 得到平均分 8.45，等级 B。库为 [estatistica-escolar.akdl](custom-library/estatistica-escolar.akdl)。

## 测试

```bash
python3 applications/testar.py
```

共 145 项检查。预期值来自公式、Python 的 `decimal`、`sqlite3` 或 `statistics`，或自有 PNG 读取器，而不是程序此前的输出。
