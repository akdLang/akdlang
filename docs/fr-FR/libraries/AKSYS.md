# AKSYS

[🇺🇸 English](../../en/libraries/AKSYS.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSYS.md) · [🇪🇸 Español](../../es-ES/libraries/AKSYS.md) · [🇫🇷 Français](AKSYS.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSYS.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSYS.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSYS.md)

Informations sur le système et le processus.

- Aucune fonction n’exécute un autre programme. `SETENV` et `CHDIR` ne modifient que le processus.
- `ARG(0)` représente le premier argument. Le nom du programme ne compte pas : utilisez `PROGRAMPATH`.
- `ENV` pour une variable absente renvoie un texte vide. `HASENV` distingue une variable absente d’une variable vide.
- La mémoire et le disque sont exprimés en octets, `UPTIME` en secondes et `CPUTIME` en secondes de processeur.
- Dans un conteneur, les valeurs sont celles du système et non les limites du conteneur.

**Erreurs.** Argument hors limites et nom de variable non valide. Les autres échecs sont indiqués dans `SYSERR`.

[Exemple exécutable](../../../examples/libraries/aksys.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_OSNAME()` | Str | Nom du système d'exploitation |
| `Fcc_OSVERSION()` | Str | Version du noyau |
| `Fcc_OSARCH()` | Str | Architecture de la machine |
| `Fcc_HOSTNAME()` | Str | Nom de la machine |
| `Fcc_CPUCOUNT()` | Int | Processeurs actifs |
| `Fcc_PAGESIZE()` | Int | Octets d'une page mémoire |
| `Fcc_MEMTOTAL()` | Int | Octets de mémoire de la machine |
| `Fcc_MEMFREE()` | Int | Octets de mémoire disponibles |
| `Fcc_MEMUSED()` | Int | Octets de mémoire du programme |
| `Fcc_DISKFREE(Str Caminho)` | Int | Octets libres sur le disque du chemin, ou -1 |
| `Fcc_UPTIME()` | Int | Secondes depuis le démarrage de la machine |
| `Fcc_CPUTIME()` | Double | Secondes de processeur utilisées par le programme |
| `Fcc_PID()` | Int | Numéro du processus |
| `Fcc_PARENTPID()` | Int | Numéro du processus parent |
| `Fcc_USERID()` | Int | Numéro de l'utilisateur |
| `Fcc_PROGRAMPATH()` | Str | Chemin du programme |
| `Fcc_ARGCOUNT()` | Int | Nombre d'arguments, sans le nom du programme |
| `Fcc_ARG(Int Indice)` | Str | Argument à la position, à partir de 0 |
| `Fcc_HASENV(Str Nome)` | Bool | Indique si la variable d'environnement existe |
| `Fcc_ENV(Str Nome)` | Str | Variable d'environnement, ou texte vide |
| `Fcc_SETENV(Str Nome, Str Valor)` | Bool | Modifie la variable seulement dans ce programme |
| `Fcc_CWD()` | Str | Dossier actuel |
| `Fcc_CHDIR(Str Caminho)` | Bool | Change le dossier actuel |
| `Fcc_SYSERR()` | Str | Motif du dernier échec |
<!-- fim -->
