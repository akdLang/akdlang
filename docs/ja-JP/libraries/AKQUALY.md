# AKQUALY

[🇺🇸 English](../../en/libraries/AKQUALY.md) · [🇧🇷 Português (Brasil)](../../libraries/AKQUALY.md) · [🇪🇸 Español](../../es-ES/libraries/AKQUALY.md) · [🇫🇷 Français](../../fr-FR/libraries/AKQUALY.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKQUALY.md) · [🇯🇵 日本語](AKQUALY.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKQUALY.md)

akdLang で記述するテストと品質のエビデンスです。`CALL_LIB AKQUALY;` でインポートします。

- `Qualy` は参照セマンティクスを持つライブラリオブジェクトで、ガベージコレクターが管理します。`Fcc_SUITE` は呼び出しごとに独立したスイートを生成します。ある変数を別の変数へ代入すると同じスイートを共有します。
- `CHECK` はプログラムによってすでに評価された条件を記録します。`ASSERT...` 関数はプロセスを中断せず Bool を返します。結果を記録するには `CHECK` を使用するか、`TEST` のコールバックから Bool を返してください。言語の `ASSERT` 文の動作は従来どおりです。致命的失敗は終了コード 2 で終了し、AKQUALY では捕捉されません。
- `TEST` は Bool() 関数の名前を括弧なしで受け取り（FBACK）、直ちに実行して単調増加時計で時間を測定します。`TESTWITH` は 3 つの Bool() コールバックを受け取り、前処理、テストケース、後処理の順で実行します。前処理が失敗した場合はテストを実行しませんが、後処理は呼び出されます。いずれかが偽を返すとテストは不合格です。致命的な実行時エラーはすべてのコールバックを中断します。
- `CHECK` と `SKIP` はテストコードを実行しないため、所要時間は 0 として記録します。`TESTDURATION` はコールバックの合計所要時間だけをナノ秒単位で測定します。JUnit レポートは小数点以下 9 桁の秒単位です。
- `TESTEXIT` は 1 件以上が合格して失敗がない場合に 0 を返します。失敗がある場合、スイートが空の場合、全件スキップの場合は 1 を返します。このコードを `Fcc_MAIN` から返してください。CI で一切のスキップを許可しない場合は `TESTSKIPPED` も確認してください。
- Int の比較は厳密（64 ビット）です。Str は正規化せず UTF-8 バイト列を比較します。`ASSERTNEAR` は拡張精度で絶対差を使用し、有限かつ非負の許容誤差を受け付けます。NaN、無限大、不正な許容誤差は拒否します。参照が NULL かどうかを検証するには `ASSERTTRUE(Objeto==NULL)` を使用してください。
- 制限：1 スイート当たり最大 1024 ケース、一意かつ空でない名前が最大 256 バイト、理由が最大 1024 バイト。`SKIP` には空でない理由が必要です。名前と理由は XML 1.0 で表現可能な UTF-8 であり、禁止された制御文字を含めてはいけません。違反は実行時エラーとなります。NULL の `Qualy` もエラーです。
- `REPORTJSON` と `REPORTJUNIT` は指定したパスにスナップショットをアトミックに書き込み、Bool を返します。失敗した後は `QUALYERR` が理由を返し、その後の書き込みが成功するとエラーはクリアされます。JSON には各ケース、状態、理由、ナノ秒単位の所要時間が含まれます。XML は信頼できない内容をエスケープします。レポートは自動生成されず、プログラムが書き込みエラーを確認する必要があります。
- この最初の API はファイルの自動探索、並列実行、自動モック、致命的エラーの捕捉、プロセスの分離、タイムアウトを実装していません。致命的エラーを起こすプロセステストは外部ランナーを使用してください。パラメータ化には FOR で反復し、各ケースに異なる名前を付けてください。

[実行可能なサンプル](../../../examples/quality/akqualy.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_SUITE(Str Nome)` | Qualy | 独立したテストスイートを作成 |
| `Fcc_CHECK(Qualy Suite, Str Nome, Bool Condicao, Str Mensagem)` | Bool | ケースを記録し条件を返す |
| `Fcc_TEST(Qualy Suite, Str Nome, FBACK Bool() Caso)` | Bool | Bool コールバックを実行して結果を記録 |
| `Fcc_TESTWITH(Qualy Suite, Str Nome, FBACK Bool() Antes, FBACK Bool() Caso, FBACK Bool() Depois)` | Bool | 準備、テスト、後処理を実行 |
| `Fcc_SKIP(Qualy Suite, Str Nome, Str Motivo)` | Void | 理由付きでスキップを記録 |
| `Fcc_TESTCOUNT(Qualy Suite)` | Int | 記録済みケース数 |
| `Fcc_TESTPASSED(Qualy Suite)` | Int | 成功したケース数 |
| `Fcc_TESTFAILED(Qualy Suite)` | Int | 失敗したケース数 |
| `Fcc_TESTSKIPPED(Qualy Suite)` | Int | スキップされたケース数 |
| `Fcc_TESTEXIT(Qualy Suite)` | Int | 成功があり失敗がなければゼロ、それ以外は1 |
| `Fcc_TESTDURATION(Qualy Suite)` | Int | 合計所要時間（ナノ秒） |
| `Fcc_ASSERTEQUALINT(Int Obtido, Int Esperado)` | Bool | 整数の完全一致を確認 |
| `Fcc_ASSERTNOTEQUALINT(Int Obtido, Int Esperado)` | Bool | 整数の不一致を確認 |
| `Fcc_ASSERTEQUALSTR(Str Obtido, Str Esperado)` | Bool | 文字列の完全一致を確認 |
| `Fcc_ASSERTNOTEQUALSTR(Str Obtido, Str Esperado)` | Bool | 文字列の不一致を確認 |
| `Fcc_ASSERTTRUE(Bool Condicao)` | Bool | 条件が真であることを確認 |
| `Fcc_ASSERTFALSE(Bool Condicao)` | Bool | 条件が偽であることを確認 |
| `Fcc_ASSERTNEAR(Double Obtido, Double Esperado, Double Tolerancia)` | Bool | 有限値を絶対許容誤差で比較 |
| `Fcc_ASSERTCONTAINS(Str Texto, Str Procurado)` | Bool | 部分文字列の存在を確認 |
| `Fcc_REPORTJSON(Qualy Suite, Str Arquivo)` | Bool | JSON レポートを原子的に書き込む |
| `Fcc_REPORTJUNIT(Qualy Suite, Str Arquivo)` | Bool | JUnit XML レポートを原子的に書き込む |
| `Fcc_QUALYERR()` | Str | 直前の書き込み失敗の理由 |
<!-- fim -->
