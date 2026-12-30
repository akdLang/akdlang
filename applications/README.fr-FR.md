# Applications réelles en akdLang

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

Neuf programmes complets. Toute la logique principale des applications est écrite en akdLang. Python n’est utilisé que dans `testar.py`, qui compile chaque programme et vérifie ses résultats.

```bash
akdlang orbital/orbital.akdl -o orbital-app
./orbital-app terra 400 35786 200 orbita.csv
```

Toutes les applications retournent le code de sortie 0 en cas de réussite, 1 en cas d’erreur prévue (avec un message dans la sortie) et des instructions d’utilisation lorsque des arguments manquent.

| Application | Fonction | Bibliothèques principales |
|---|---|---|
| [orbital](orbital/orbital.akdl) | Orbite d’un satellite, vérifiée avec la solution de Kepler | AKODE, AKASTRO |
| [circuitos](circuits/circuitos.akdl) | Tensions, courants et charge des condensateurs au cours du temps | AKSOLVER, AKCSV |
| [cadastro](registration/cadastro.akdl) | Clients dans SQLite : créer, lister, modifier, supprimer et transférer | AKDB, AKJSON |
| [financeira](finance/financeira.akdl) | Intérêts, amortissements Price et SAC et TRI, avec des montants monétaires exacts | AKMAG |
| [cliente-rest](rest-client/rest.akdl) | Tâches sur un serveur HTTP avec JSON | AKNET, AKJSON |
| [imagens](images/imagens.akdl) | Filtres, recadrage, rotation et conversion de format | AKPIXEL |
| [sinais](signals/sinais.akdl) | Mesures, fréquences dominantes et filtrage passe-bas | AKFFT, AKSIGNAL |
| [relatorios](reports/relatorio.akdl) | Regroupe un CSV et écrit un tableau en Markdown | AKCSV, AKSTAT |
| [biblioteca-propria](custom-library/boletim.akdl) | Bulletin de notes utilisant une bibliothèque écrite avec `LIB` | `IMPORT_LIB` |

## Utilisation et résultats attendus

**orbital**: `orbital CORPO PERIGEU_KM APOGEU_KM PASSOS [saida.csv]`. Corps : mercurio, venus, terra, lua, marte, jupiter, saturno. Avec `terra 400 35786 200`, la période est de 634,675 min et la vitesse au périgée de 10 071,94 m/s. Code 3 si l’intégration ne concorde pas avec Kepler. Deux corps, sans frottement ni perturbations.

**circuitos**: `circuitos circuito.csv [tempo_s passos no]`. Le fichier contient les colonnes `tipo,a,b,valor`, avec les types R, C, V et I ; le nœud 0 est la masse. `divisor.csv` donne 3,333333 V au nœud 2. `rc.csv 0.005 1000 2` montre la charge du condensateur. Limite de 40 inconnues.

**cadastro**: `cadastro banco.db criar NOME EMAIL CENTAVOS`, `listar [TRECHO]`, `alterar CODIGO NOME EMAIL CENTAVOS`, `transferir ORIGEM DESTINO CENTAVOS`, `excluir CODIGO`. Le solde est un entier en centimes. Un transfert constitue une transaction : les deux comptes sont modifiés ou aucun ne l’est.

**financeira**: `financeira juros|price|sac VALOR TAXA_POR_CENTO MESES`; `financeira tir FLUXO0 FLUXO1 ...`. Utilisez un point décimal. `price 10000 1.5 6` donne une échéance de 1 755,25 R$. Un demi-centime est arrondi au supérieur et la dernière échéance ajuste les centimes. Ne remplace pas le calcul officiel d’un contrat.

**cliente-rest**: `rest URL listar|criar TITULO|concluir CODIGO|excluir CODIGO`. Le serveur doit proposer `/tarefas` et `/tarefas/CODIGO`, avec `id`, `titulo` et `feita`. Le jeton provient de `API_TOKEN` et n’est jamais affiché. Seules les lectures sont retentées en cas d’échec transitoire. `testar.py` contient un serveur d’exemple.

**imagens**: `imagens entrada saida OPERACAO ...`; `imagens --teste saida`. PNG et JPEG. Les opérations sont appliquées dans l’ordre indiqué : `cinza inverter bordas nitidez espelhar virar girar=1 brilho=20 contraste=1.2 limiar=128 desfocar=1.5 tamanho=48x32 recortar=X,Y,L,A`.

**sinais**: `sinais dados.csv COLUNA TAXA_HZ [CORTE_HZ filtrado.csv]`. De 8 à 4096 échantillons. Le filtre possède 101 coefficients et retarde le signal de 50 échantillons.

**relatorios**: `relatorio dados.csv COLUNA_GRUPO COLUNA_VALOR saida.md [SEPARADOR]`. Avec `vendas.csv regiao valor`, on obtient trois groupes et une somme de 1 850,25. Jusqu’à 8192 lignes.

**biblioteca-propria**: `boletim NOME NOTA1 NOTA2 NOTA3`. Coefficients 2, 3 et 5. `boletim "maria DA silva" 7 8.5 9` donne une moyenne de 8,45 et la note B. La bibliothèque est [estatistica-escolar.akdl](custom-library/estatistica-escolar.akdl).

## Tests

```bash
python3 applications/testar.py
```

145 vérifications. La valeur attendue provient d’une formule, de `decimal`, `sqlite3` ou `statistics` de Python, ou d’un lecteur PNG propre au projet, jamais d’une sortie antérieure du programme.
