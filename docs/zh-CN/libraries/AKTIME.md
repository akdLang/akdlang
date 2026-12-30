# AKTIME

[🇺🇸 English](../../en/libraries/AKTIME.md) · [🇧🇷 Português (Brasil)](../../libraries/AKTIME.md) · [🇪🇸 Español](../../es-ES/libraries/AKTIME.md) · [🇫🇷 Français](../../fr-FR/libraries/AKTIME.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKTIME.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKTIME.md) · [🇨🇳 简体中文](AKTIME.md)

日期、时刻及持续时间。

- 时刻为 Int：从 1970-01-01 UTC 起的秒数，不包含闰秒。使用公历，年份范围 1 至 9999。
- `DATEUTC` 不依赖运行机器。`DATELOCAL` 使用系统时区（`TZ`）。
- `TIMEFORMAT` 接受 `%Y %m %d %H %M %S %j %w %z`。`TIMEPARSE` 接受相同的格式，唯独不接受 `%j` 和 `%w`，同时要求年份、月份及日期。
- `ADDMONTHS` 保持日期，若目标月份没有该日，则使用目标月的最后一天：1 月 31 日加一个月得到 2 月 28 日或 29 日。
- 测量持续时间请使用 `MONOTONIC`，单位为纳秒（ns）。系统时钟调整时，单调时钟不会倒退。

**错误。** 不存在的日期，包括 `DATELOCAL` 中因夏令时而跳过的时刻。`TIMEVALID` 可提前验证文本内容。

[可执行示例](../../../examples/libraries/aktime.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_NOW()` | Int | 当前 Unix 秒 |
| `Fcc_NOWMS()` | Int | 当前 Unix 毫秒 |
| `Fcc_MONOTONIC()` | Int | 单调时钟（纳秒），用于测量持续时间 |
| `Fcc_DATEUTC(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | UTC 日期对应的时刻 |
| `Fcc_DATELOCAL(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | 本地时区日期对应的时刻 |
| `Fcc_TIMEPART(Int Instante, Str Parte, Bool Utc)` | Int | year、month、day、hour、minute、second、weekday(0 为星期日)或 yearday |
| `Fcc_TIMEFORMAT(Int Instante, Str Formato, Bool Utc)` | Str | 按 %Y %m %d %H %M %S %j %w %z 格式化的文本 |
| `Fcc_TIMEISO(Int Instante)` | Str | UTC 的 ISO 8601 文本 |
| `Fcc_TIMEVALID(Str Texto, Str Formato)` | Bool | 判断文本在该格式下是否为有效日期 |
| `Fcc_TIMEPARSE(Str Texto, Str Formato, Bool Utc)` | Int | 由 %Y %m %d %H %M %S %z 文本得到时刻 |
| `Fcc_TIMEDIFF(Int Fim, Int Inicio)` | Int | 相差秒数 |
| `Fcc_DAYDIFF(Int Fim, Int Inicio)` | Int | 相差的 UTC 日历天数 |
| `Fcc_ADDDAYS(Int Instante, Int Dias)` | Int | 加上以 24 小时计的天数 |
| `Fcc_ADDMONTHS(Int Instante, Int Meses)` | Int | 按 UTC 加月份,日期以月末为限 |
| `Fcc_ISLEAP(Int Ano)` | Bool | 判断是否为闰年 |
| `Fcc_DAYSINMONTH(Int Ano, Int Mes)` | Int | 该月天数 |
| `Fcc_UTCOFFSET(Int Instante)` | Int | 本地时区与 UTC 的偏差(秒) |
| `Fcc_SLEEP(Int Milissegundos)` | Void | 暂停程序 |
<!-- fim -->
