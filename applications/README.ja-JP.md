# akdLang の実践的なアプリケーション

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

9 種類の完全なプログラムです。アプリケーションの主要なロジックはすべて akdLang で記述されています。Python は各プログラムをコンパイルして結果を確認する `testar.py` でのみ使用します。

```bash
akdlang orbital/orbital.akdl -o orbital-app
./orbital-app terra 400 35786 200 orbita.csv
```

すべてのアプリケーションで、成功時は終了コード 0、想定されたエラー時は 1（出力にメッセージを表示）を返し、引数が不足している場合は使用方法を表示します。

| アプリケーション | 機能 | 主なライブラリ |
|---|---|---|
| [orbital](orbital/orbital.akdl) | ケプラーの解と照合する衛星軌道 | AKODE, AKASTRO |
| [circuitos](circuits/circuitos.akdl) | 電圧、電流、時間経過に伴うコンデンサの充電 | AKSOLVER, AKCSV |
| [cadastro](registration/cadastro.akdl) | SQLite の顧客データ：作成、一覧、変更、削除、送金 | AKDB, AKJSON |
| [financeira](finance/financeira.akdl) | 利息、Price 方式と SAC 方式の返済、内部収益率を厳密な金額で計算 | AKMAG |
| [cliente-rest](rest-client/rest.akdl) | JSON を使用する HTTP サーバー上のタスク | AKNET, AKJSON |
| [imagens](images/imagens.akdl) | フィルタ、切り抜き、回転、形式変換 | AKPIXEL |
| [sinais](signals/sinais.akdl) | 測定値、主要な周波数、ローパスフィルタ | AKFFT, AKSIGNAL |
| [relatorios](reports/relatorio.akdl) | CSV をグループ化して Markdown の表を書き出す | AKCSV, AKSTAT |
| [biblioteca-propria](custom-library/boletim.akdl) | `LIB` で記述されたライブラリを使う成績表 | `IMPORT_LIB` |

## 使用方法と期待される結果

**orbital**: `orbital CORPO PERIGEU_KM APOGEU_KM PASSOS [saida.csv]`. 天体：mercurio、venus、terra、lua、marte、jupiter、saturno。`terra 400 35786 200` の場合、周期は 634.675 分、近地点での速度は 10,071.94 m/s です。積分結果がケプラーの解と一致しない場合はコード 3 を返します。摩擦や摂動を含まない二体問題です。

**circuitos**: `circuitos circuito.csv [tempo_s passos no]`. ファイルの列は `tipo,a,b,valor` で、型は R、C、V、I、節点 0 はグラウンドです。`divisor.csv` では節点 2 が 3.333333 V です。`rc.csv 0.005 1000 2` はコンデンサの充電を示します。未知数は最大 40 個です。

**cadastro**: `cadastro banco.db criar NOME EMAIL CENTAVOS`, `listar [TRECHO]`, `alterar CODIGO NOME EMAIL CENTAVOS`, `transferir ORIGEM DESTINO CENTAVOS`, `excluir CODIGO`. 残高はセント単位の整数です。送金はトランザクションとして扱われ、両方の口座が更新されるか、どちらも更新されません。

**financeira**: `financeira juros|price|sac VALOR TAXA_POR_CENTO MESES`; `financeira tir FLUXO0 FLUXO1 ...`. 小数点にはピリオドを使用します。`price 10000 1.5 6` の返済額は R$ 1,755.25 です。半セントは切り上げ、最終回の返済でセント単位の差を調整します。正式な契約計算に代わるものではありません。

**cliente-rest**: `rest URL listar|criar TITULO|concluir CODIGO|excluir CODIGO`. サーバーは `/tarefas` と `/tarefas/CODIGO` に対応し、`id`、`titulo`、`feita` を扱う必要があります。トークンは `API_TOKEN` から取得し、表示しません。一時的な失敗時には読み取りだけを再試行します。`testar.py` にサンプルサーバーがあります。

**imagens**: `imagens entrada saida OPERACAO ...`; `imagens --teste saida`. PNG と JPEG に対応します。演算は指定順に適用します： `cinza inverter bordas nitidez espelhar virar girar=1 brilho=20 contraste=1.2 limiar=128 desfocar=1.5 tamanho=48x32 recortar=X,Y,L,A`.

**sinais**: `sinais dados.csv COLUNA TAXA_HZ [CORTE_HZ filtrado.csv]`. 8～4096 サンプル。フィルタは 101 個の係数を持ち、信号を 50 サンプル分遅延させます。

**relatorios**: `relatorio dados.csv COLUNA_GRUPO COLUNA_VALOR saida.md [SEPARADOR]`. `vendas.csv regiao valor` では 3 グループ、合計 1,850.25 です。最大 8192 行です。

**biblioteca-propria**: `boletim NOME NOTA1 NOTA2 NOTA3`. 重みは 2、3、5 です。`boletim "maria DA silva" 7 8.5 9` では平均 8.45、評価 B となります。ライブラリは [estatistica-escolar.akdl](custom-library/estatistica-escolar.akdl) です。

## テスト

```bash
python3 applications/testar.py
```

145 項目を検証します。期待値は数式、Python の `decimal`、`sqlite3`、`statistics`、独自の PNG 読み取り処理から得られます。過去のプログラム出力は期待値として使用しません。
