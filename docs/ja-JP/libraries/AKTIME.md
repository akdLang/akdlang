# AKTIME

[🇺🇸 English](../../en/libraries/AKTIME.md) · [🇧🇷 Português (Brasil)](../../libraries/AKTIME.md) · [🇪🇸 Español](../../es-ES/libraries/AKTIME.md) · [🇫🇷 Français](../../fr-FR/libraries/AKTIME.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKTIME.md) · [🇯🇵 日本語](AKTIME.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKTIME.md)

日付、時刻、時間間隔。

- ある時点は Int で表し、UTC の 1970-01-01 からの秒数（うるう秒は含まない）です。暦は 1 年から 9999 年までのグレゴリオ暦です。
- `DATEUTC` はマシンに依存しません。`DATELOCAL` はシステムのタイムゾーン（`TZ`）を使用します。
- `TIMEFORMAT` は `%Y %m %d %H %M %S %j %w %z` を受け付けます。`TIMEPARSE` は `%j` と `%w` を除く同じ指定子を受け付け、年、月、日が必要です。
- `ADDMONTHS` は日を維持するか、対象月の末日を使用します。1 月 31 日の 1 か月後は 2 月 28 日または 29 日です。
- 時間間隔の測定にはナノ秒単位の `MONOTONIC` を使用します。壁時計が調整されても逆行しません。

**エラー。** 存在しない日付（`DATELOCAL` で夏時間により飛ばされた時刻を含む）。`TIMEVALID` で事前にテキストを検証できます。

[実行可能なサンプル](../../../examples/libraries/aktime.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_NOW()` | Int | 現在時刻(Unix 秒) |
| `Fcc_NOWMS()` | Int | 現在時刻(Unix ミリ秒) |
| `Fcc_MONOTONIC()` | Int | 間隔測定用の単調増加クロック(ナノ秒) |
| `Fcc_DATEUTC(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | UTC 日付の時刻 |
| `Fcc_DATELOCAL(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | ローカル時間帯の日付の時刻 |
| `Fcc_TIMEPART(Int Instante, Str Parte, Bool Utc)` | Int | year、month、day、hour、minute、second、weekday(0 は日曜)、yearday |
| `Fcc_TIMEFORMAT(Int Instante, Str Formato, Bool Utc)` | Str | %Y %m %d %H %M %S %j %w %z による書式化 |
| `Fcc_TIMEISO(Int Instante)` | Str | UTC の ISO 8601 テキスト |
| `Fcc_TIMEVALID(Str Texto, Str Formato)` | Bool | テキストがその書式で有効な日付かどうか |
| `Fcc_TIMEPARSE(Str Texto, Str Formato, Bool Utc)` | Int | %Y %m %d %H %M %S %z のテキストから時刻を得る |
| `Fcc_TIMEDIFF(Int Fim, Int Inicio)` | Int | 秒数の差 |
| `Fcc_DAYDIFF(Int Fim, Int Inicio)` | Int | UTC 暦日での差 |
| `Fcc_ADDDAYS(Int Instante, Int Dias)` | Int | 24時間単位の日数を加える |
| `Fcc_ADDMONTHS(Int Instante, Int Meses)` | Int | UTC で月数を加える。日は月末で打ち切る |
| `Fcc_ISLEAP(Int Ano)` | Bool | うるう年かどうか |
| `Fcc_DAYSINMONTH(Int Ano, Int Mes)` | Int | 月の日数 |
| `Fcc_UTCOFFSET(Int Instante)` | Int | ローカル時間帯と UTC の差(秒) |
| `Fcc_SLEEP(Int Milissegundos)` | Void | プログラムを一時停止する |
<!-- fim -->
