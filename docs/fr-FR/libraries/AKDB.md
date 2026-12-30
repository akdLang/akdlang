# AKDB

[🇺🇸 English](../../en/libraries/AKDB.md) · [🇧🇷 Português (Brasil)](../../libraries/AKDB.md) · [🇪🇸 Español](../../es-ES/libraries/AKDB.md) · [🇫🇷 Français](AKDB.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKDB.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKDB.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKDB.md)

Accès à SQLite, PostgreSQL, MySQL/MariaDB, MongoDB et Redis via les clients de chaque base de données. Aucun protocole n’a été réimplémenté.

| Base de données | Nom dans `DBOPEN` | Connexion | Composant |
|---|---|---|---|
| SQLite | `sqlite` | Chemin du fichier ou `:memory:` | `libsqlite3.so.0` |
| PostgreSQL | `postgresql` | `host=... port=... user=... password=... dbname=...` et les autres options de libpq, telles que `sslmode` | `libpq.so.5` |
| MySQL et MariaDB | `mysql` ou `mariadb` | `host port user password dbname socket sslca` | `libmariadb.so.3` |
| MongoDB | `mongodb` | `mongodb://servidor:porta/banco` | `libmongoc-1.0.so.0` |
| Redis | `redis` | `host port user password dbname` | `libhiredis.so` |

**Requêtes**

- Les bases SQL utilisent `DBEXEC` et `DBQUERY`. Les valeurs sont placées dans un tableau Json, séparées de la commande, et ne sont jamais interprétées comme du SQL. Le marqueur est `?`, et `$1`, `$2` avec PostgreSQL.
- Chaque appel accepte une commande.
- MongoDB et Redis utilisent `DBCOMMAND`, qui reçoit et renvoie Json : `{"find":"produto","filter":{}}` ou `["SET","chave","valor"]`.
- `DBBEGIN`, `DBCOMMIT` et `DBROLLBACK` prennent en charge les cinq bases. Avec MongoDB, elles nécessitent un jeu de réplicas.
- Les nombres décimaux de la base arrivent sous forme de texte dans `DBTEXT` sans perte de chiffres. Les contenus binaires arrivent en hexadécimal.

**Échecs.** `DBOPEN` et `DBQUERY` renvoient `NULL`, tandis que `DBEXEC` renvoie -1. `DBERR` indique la raison et ne répète jamais le texte de connexion. Le délai maximal, en millisecondes, s’applique à la connexion et à chaque commande.

**Sécurité**

- N’écrivez pas de mots de passe dans le code. Lisez-les au moyen de `Fcc_ENV`, d’AKSYS.
- Validé avec MySQL Community Server 8.4 d’Oracle : `qa/test-mysql.py` exécute dessus les cas de la suite qui utilise MariaDB, avec l’authentification `caching_sha2_password`.
- MySQL n’utilise TLS avec vérification du certificat que si `sslca` est indiqué. Avec PostgreSQL, utilisez `sslmode=verify-full`. Avec MongoDB, `tls=true` dans l’adresse.
- **L’accès à Redis s’effectue sans TLS.** Utilisez-le sur un réseau local de confiance.

**Limites.** Le résultat entier est conservé en mémoire, jusqu’à 256 Mio cumulés avec les autres objets. Le traitement ligne par ligne, les pools de connexions et les `BLOB` sous forme d’octets sont prévus pour la bêta.

[Exemple exécutable](../../../examples/libraries/akdb.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_DBOPEN(Str Banco, Str Conexao, Int Milissegundos)` | Database | Ouvre sqlite, postgresql, mysql, mariadb, mongodb ou redis. NULL en cas d'échec |
| `Fcc_DBCLOSE(Database Banco)` | Void | Ferme la connexion et annule la transaction ouverte |
| `Fcc_DBAVAILABLE(Str Banco)` | Bool | Indique si le client de la base est installé |
| `Fcc_DBERR()` | Str | Motif du dernier échec |
| `Fcc_DBEXEC(Database Banco, Str Sql, Json Parametros)` | Int | Exécute une commande SQL et renvoie le nombre de lignes modifiées, ou -1 |
| `Fcc_DBQUERY(Database Banco, Str Sql, Json Parametros)` | DbResult | Exécute une requête SQL, ou renvoie NULL |
| `Fcc_DBCOMMAND(Database Banco, Json Comando)` | Json | Commande MongoDB en objet ou Redis en tableau, ou NULL en cas d'échec |
| `Fcc_DBBEGIN(Database Banco)` | Bool | Démarre une transaction |
| `Fcc_DBCOMMIT(Database Banco)` | Bool | Valide la transaction |
| `Fcc_DBROLLBACK(Database Banco)` | Bool | Annule la transaction |
| `Fcc_DBROWS(DbResult Resultado)` | Int | Nombre de lignes |
| `Fcc_DBCOLS(DbResult Resultado)` | Int | Nombre de colonnes |
| `Fcc_DBCOLNAME(DbResult Resultado, Int Coluna)` | Str | Nom de la colonne |
| `Fcc_DBCOLUMN(DbResult Resultado, Str Nome)` | Int | Position de la colonne portant ce nom, ou -1 |
| `Fcc_DBISNULL(DbResult Resultado, Int Linha, Int Coluna)` | Bool | Indique si la cellule est NULL |
| `Fcc_DBTEXT(DbResult Resultado, Int Linha, Int Coluna)` | Str | Cellule en texte |
| `Fcc_DBINT(DbResult Resultado, Int Linha, Int Coluna)` | Int | Cellule entière |
| `Fcc_DBDOUBLE(DbResult Resultado, Int Linha, Int Coluna)` | Double | Cellule numérique |
| `Fcc_DBJSON(DbResult Resultado)` | Json | Tableau avec un objet par ligne |
<!-- fim -->
