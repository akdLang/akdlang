# Erreurs et messages

[🇺🇸 English](../en/errors.md) · [🇧🇷 Português (Brasil)](../pt-BR/errors.md) · [🇪🇸 Español](../es-ES/errors.md) · [🇫🇷 Français](../fr-FR/errors.md) · [🇩🇪 Deutsch](../de-DE/errors.md) · [🇯🇵 日本語](../ja-JP/errors.md) · [🇨🇳 简体中文](../zh-CN/errors.md)

Cette page est générée à partir des catalogues de messages.

## Codes de l’éditeur

L’extension regroupe les erreurs de compilation sous ces codes.

| Code | Groupe | Que faire |
|---|---|---|
| AKD101 | Lexical | Utilisez :: pour ouvrir et fermer les blocs, par exemple ::EFcc. |
| AKD102 | Lexical | Fermez le texte par des guillemets doubles avant la fin de la ligne. |
| AKD103 | Lexical | Échappements autorisés : \n, \L, \t, \" et \\. |
| AKD104 | Lexical | Utilisez un exposant avec des chiffres, par exemple 1.2e-3. |
| AKD105 | Lexical | Utilisez 0x avec des chiffres hexadécimaux ou 0b avec 0 et 1, sans séparateurs ni suffixes. |
| AKD106 | Lexical | La magnitude maximale d'un littéral Int est 0x7FFFFFFFFFFFFFFF. Le signe est un opérateur séparé. |
| AKD107 | Lexical | Fermez le commentaire par */. Les commentaires de bloc ne s'imbriquent pas. |
| AKD199 | Compilation | Toute autre erreur de compilation. |
| AKD201 | Syntaxe | Un élément attendu par la grammaire manque. Le message l’identifie. |
| AKD202 | Syntaxe | Le préfixe Fcc_ est réservé au langage. Choisissez un autre nom après lui, par exemple Fcc_SOMME. |
| AKD203 | Syntaxe | Vérifiez les mots-clés, opérateurs et délimiteurs ; akdLang distingue majuscules et minuscules. |
| AKD301 | Sémantique | Déclarez la variable avant de l'utiliser et vérifiez son orthographe et son préfixe. |
| AKD302 | Sémantique | Utilisez un autre nom ou retirez la déclaration répétée. |
| AKD303 | Sémantique | Importez la bibliothèque indiquée au début du fichier. |
| AKD304 | Types | Utilisez Type(valeur) avec l'un des types d'origine indiqués. Une valeur qui a déjà le type n'a pas besoin de conversion. |
| AKD305 | Dimensions | Utilisez des tailles positives et vérifiez le nombre d'initialiseurs. Un tableau accepte une expression Int et jusqu'à deux dimensions. Matrix et Vector exigent des littéraux, jusqu'à 8192 éléments. En paramètre, utilisez [] ou [][]. |
| AKD306 | Bibliothèque | La bibliothèque n’existe pas. `akdlangc --libs` répertorie les bibliothèques. |
| AKD307 | Sémantique | Déclarez Int Fcc_MAIN () :: ... ::EFcc, sans paramètres. |
| AKD308 | Numérique | Vérifiez l'intervalle représentable par le type numérique. |
| AKD309 | Sémantique | BREAK et CONTINUE ne sont valables que dans FOR, WHILE ou DO. Un SWITCH seul n'est pas une boucle. |
| AKD310 | Sémantique | SWITCH accepte Int, Char ou ENUM. Utilisez des constantes du même type sans répétition, et DEFAULT facultatif en dernier. |
| AKD311 | Sémantique | Déclarez CONST dans la fonction, avec un littéral de son type, et ne la modifiez pas ensuite. |
| AKD312 | Sémantique | Déclarez ENUM avant les fonctions, avec des noms uniques dans le fichier. Les valeurs ne se comparent que par == et != dans le même ENUM. |
| AKD313 | Sémantique | Déclarez STRUCT avant les fonctions, avec des champs Type $VR_NOM; de types déjà déclarés. Lisez, comparez et affichez les champs, pas la structure entière. Seul LIVE STRUCT accepte ==, NULL, un champ de son propre type, Matrix et Vector. |
| AKD314 | Syntaxe | Utilisez ASSERT condition; ou ASSERT condition, "message";. Le message est un texte littéral entre guillemets doubles, sans variable ni expression. |
| AKD315 | Sémantique | Écrivez REF dans le paramètre et dans l'appel : Void Fcc_F(REF Int $VR_X) et Fcc_F(REF $VR_A). L'argument est une variable, un champ ou un élément de tableau, pas une expression. Un tableau entier est déjà partagé, sans REF. |
| AKD316 | Sémantique | Déclarez FBACK Type Nom(paramètres); avant les fonctions et n'utilisez Nom qu'en paramètre. Passez le nom d'une fonction de même signature, sans guillemets ni parenthèses. Le paramètre ne peut être qu'appelé ou transmis. |
| AKD317 | Modules | Le chemin est relatif au dossier de ce fichier. Utilisez IMPORT pour un source ordinaire et IMPORT_LIB pour un fichier avec LIB. Chaque fichier importe directement ce qu'il utilise, sans cycle ni nom répété. |
| AKD318 | Sémantique | Déclarez les membres de CLASS avec PUBLIC, PRIVATE ou PROTECTED. Le constructeur exige PUBLIC. Pour un accès externe, utilisez une méthode publique. |
| AKD319 | Sémantique | Écrivez List&lt;Type>, avec un type d’élément accepté. Lisez ou remplacez un élément à la fois ; REF accepte la liste, pas l’élément. Fcc_SORT d’objets, d’ENUM et de Bool reçoit le nom d’une fonction Int(Type, Type). |
| AKD320 | Syntaxe | Fermez TRY avec ::ETRY, puis écrivez CATCH Error $VR_NOM :: ... ::ECATCH. Utilisez THROW avec un texte Str pour créer une erreur. |
| AKD321 | Sémantique | Écrivez Map&lt;Clé, Valeur>, avec une clé Str, Int, Char, Byte, Bool ou ENUM, et parcourez List ou Map avec FOREACH Type $VR_NOM IN collection :: ... ::EFOREACH. Pour une Map, FOREACH donne les clés. REF accepte la map, pas l’élément. |
| AKD900 | Éditeur | Le compilateur n’a pas pu être exécuté. |

## Compilateur

Code de sortie 1. `{0}` est remplacé par un nom de votre programme. L’identifiant se trouve dans le champ `id` de `AKD_DIAG`.

| ID | Message |
|---|---|
| C001 | ligne {0} : {1} |
| C002 |  (trouvé : {0}) |
| C003 | commentaire non fermé |
| C004 | littéral Char vide ou non valide |
| C005 | échappement Char incomplet |
| C006 | échappement Char non valide |
| C007 | UTF-8 non valide dans Char |
| C008 | un seul scalaire et la fermeture du Char sont attendus |
| C009 | chaîne non fermée |
| C010 | échappement de chaîne non valide |
| C011 | littéral entier non valide |
| C012 | littéral entier hors limites |
| C013 | exposant décimal non valide |
| C014 | caractère non reconnu : {0} |
| C015 | étiquette en double |
| C016 | étiquette non résolue |
| C017 | ';' attendu |
| C018 | '{0}' attendu |
| C019 | identificateur attendu : {0} |
| C020 | identificateur non valide |
| C021 | nom répété entre modules : {0} dans {1} et {2} |
| C022 | {0} est dans {1}, qui importe ce fichier |
| C023 | {0} est dans {1} ; importez "{2}" |
| C024 | {0} est dans {1} ; importez avec IMPORT_LIB "{2}" |
| C025 | REF n'est permis que dans un paramètre et dans son argument |
| C026 | Void n'est permis que comme résultat de fonction |
| C027 | type attendu |
| C028 | FBACK n'est permis que comme type de paramètre |
| C029 | nom de {0} non valide ou réservé : {1} |
| C030 | alias en double : {0} |
| C031 | la base de DEFINITION doit être un type déclarable ou un alias antérieur |
| C032 | ENUM en double : {0} |
| C033 | valeur d'ENUM répétée : {0} |
| C034 | valeur d'ENUM |
| C035 | STRUCT en double : {0} |
| C036 | un champ de STRUCT exige un type déjà déclaré : {0} |
| C037 | un champ de LIVE STRUCT exige Int, Float, Double, Bool, Byte, Char, Str, ENUM, STRUCT, LIVE STRUCT, Matrix ou Vector ; reçu {0} |
| C038 | un champ de STRUCT exige Int, Float, Double, Bool, Byte, Char, Str, ENUM ou STRUCT ; reçu {0} |
| C039 | champ de STRUCT répété : {0} |
| C040 | un champ de STRUCT n'accepte pas de tableau |
| C041 | un champ de STRUCT n'accepte pas de valeur initiale |
| C042 | limite de 8192 champs par STRUCT dépassée |
| C043 | STRUCT exige au moins un champ |
| C044 | FBACK en double : {0} |
| C045 | paramètre de FBACK répété : {0} |
| C046 | {0} avant LIB |
| C047 | une seule LIB par fichier, après CALL_LIB, IMPORT et IMPORT_LIB et avant toute déclaration |
| C048 | CALL_LIB doit précéder DEFINITION et ENUM ou STRUCT |
| C049 | {0} doit précéder DEFINITION, ENUM, STRUCT, FBACK et les fonctions |
| C050 | variable non déclarée : {0} |
| C051 | CONST ne peut pas être modifiée : {0} |
| C052 | un paramètre FBACK peut seulement être appelé ou transmis : {0} |
| C053 | limite de mémoire locale dépassée |
| C054 | variable en double : {0} |
| C055 | l'accès à un champ exige une STRUCT ; reçu {0} |
| C056 | champ inexistant dans {0} : {1} |
| C057 | pile de métadonnées déséquilibrée |
| C058 | un identificateur $VT_ doit être en majuscules |
| C059 | l'indice doit être Int |
| C060 | la variable n'est pas un tableau |
| C061 | indice en trop pour le tableau {0} |
| C062 | Str n'accepte pas l'octet NUL |
| C063 | types incompatibles : {0} attendu, {1} reçu |
| C064 | condition numérique attendue |
| C065 | AKSOLVER exige Int pour MaxIter |
| C066 | AKSOLVER exige le nom littéral d'une fonction Vector(Vector) |
| C067 | {0} exige le nom littéral d'une fonction Double(Double) |
| C068 | AKSOLVER exige Int pour les itérations |
| C069 | AKFLUX exige Int pour les subdivisions |
| C070 | le paramètre exige un tableau {0}, sans indice |
| C071 | un paramètre REF exige REF aussi dans l'appel |
| C072 | REF exige une variable, un champ ou un élément de tableau, sans expression |
| C073 | REF n'accepte pas un élément de Matrix ou Vector |
| C074 | REF exige un élément du tableau. Le tableau entier est déjà partagé |
| C075 | FBACK exige le nom d'une fonction du programme ou un paramètre FBACK, sans parenthèses |
| C076 | signature incompatible avec {0} : {1} attendu, {2} reçu |
| C077 | REF dans l'appel exige un paramètre REF |
| C078 | pour accéder à un champ du résultat, placez-le d'abord dans une variable STRUCT |
| C079 | {0} exige {1} ; reçu {2} |
| C080 | Char exige Int |
| C081 | Int, Float, Double ou Byte |
| C082 | Char, Int, Float, Double, Bool, Byte ou ENUM |
| C083 | Char, Float, Double, Bool, Byte, Str ou ENUM |
| C084 | Int, Float, Double, Bool, Byte ou Str |
| C085 | un alias n'est pas un constructeur : {0} |
| C086 | Byte exige Int |
| C087 | l'accès à un champ exige une variable STRUCT |
| C088 | décimal hors limites |
| C089 | décimal non valide |
| C090 | entier hors limites |
| C091 | entier non valide |
| C092 | un appel Void n'a pas de valeur : utilisez-le comme instruction |
| C093 | READLINE exige une variable Str |
| C094 | fonction inexistante : {0} |
| C095 | fonction inexistante : {0} ; importez CALL_LIB {1}; |
| C096 | expression numérique attendue |
| C097 | CONST exige une valeur littérale {0} |
| C098 | CONST exige une valeur littérale, sans expression |
| C099 | CONST exige Int, Float, Double, Bool, Char, Str ou ENUM ; reçu {0} |
| C100 | l'opérateur unaire exige un nombre |
| C101 | opérateur incompatible avec les types |
| C102 | l'opérateur % exige Int |
| C103 | la dimension doit être un entier constant |
| C104 | dimension entre 1 et 8192 |
| C105 | plus d'initialiseurs que la dimension |
| C106 | plus d'initialiseurs que de lignes |
| C107 | plus d'initialiseurs que de colonnes |
| C108 | affectation composée non valide dans une déclaration |
| C109 | affectation composée non valide dans l'initialisation de FOR |
| C110 | l'affectation composée exige une cible Int, Float ou Double |
| C111 | taille de tableau obligatoire dans la déclaration |
| C112 | la taille du tableau doit être supérieure à zéro |
| C113 | la taille du tableau doit être Int |
| C114 | un tableau a au plus deux dimensions |
| C115 | plus d'initialiseurs que la taille du tableau |
| C116 | limite de 8192 éléments Matrix/Vector |
| C117 | le tableau doit avoir un type numérique |
| C118 | l'incrément exige un nombre |
| C119 | affectation attendue |
| C120 | {0} hors d'une boucle |
| C121 | échec de l'ASSERT |
| C122 | ASSERT exige un texte littéral comme message |
| C123 | CASE exige une valeur d'ENUM {0} |
| C124 | CASE exige une constante Char |
| C125 | CASE exige une constante Int |
| C126 | SWITCH exige Int ou Char ; reçu {0} (ENUM est aussi accepté) |
| C127 | constante CASE répétée |
| C128 | DEFAULT doit être unique et venir en dernier |
| C129 | CASE, DEFAULT ou ::ESWITCH attendu |
| C130 | {0} doit précéder les fonctions |
| C131 | Psh n'affiche ni File ni NULL |
| C132 | Psh n'affiche pas un objet de bibliothèque : {0} |
| C133 | Psh n'affiche pas LIVE STRUCT : {0} |
| C134 | Psh n'affiche pas STRUCT : {0} |
| C135 | Psh n'affiche pas ENUM : {0} |
| C136 | Scn exige une variable numérique ou Char |
| C137 | ret dans Void n'accepte que ';' |
| C138 | ret sans valeur exige une fonction Void |
| C139 | instruction non prise en charge |
| C140 | CONST n'est permis que dans une fonction |
| C141 | REF ne s'applique pas à FBACK |
| C142 | REF ne s'applique pas à un tableau, qui est déjà partagé |
| C143 | un paramètre tableau utilise [] sans taille |
| C144 | le nom d'une fonction ne peut pas répéter le préfixe Fcc_ : {0} |
| C145 | un fichier importé ne peut pas avoir Fcc_MAIN |
| C146 | une LIB ne peut pas avoir Fcc_MAIN |
| C147 | Int Fcc_MAIN sans argument est obligatoire |
| C148 | fonction en double ou réservée |
| C149 | rien ne peut suivre ::ELIB |
| C150 | type C non accepté dans le prototype : {0} |
| C151 | le prototype C diffère de la déclaration : {0} pour {1} |
| C152 | prototype C non valide : {0} |
| C153 | prototype C non valide ou avec un autre nombre de paramètres : {0} |
| C154 | une fonction de bibliothèque compilée n'est permise que dans une LIB |
| C155 | type non accepté dans une fonction de bibliothèque compilée : {0} |
| C156 | nom de la fonction compilée attendu entre guillemets |
| C157 | LIB sans bibliothèque compilée : il manque IMPORT_LIB d'un fichier .so |
| C158 | fonction dans plus d'une bibliothèque compilée : {0} dans {1} et {2} |
| C159 | fonction absente de la bibliothèque compilée : {0} |
| C160 | résultat {0} obligatoire sur tous les chemins |
| C161 | nom de LIB non valide ou réservé : {0} |
| C162 | LIB répétée : {0} dans {1} et {2} |
| C163 | bibliothèque inconnue |
| C164 | bibliothèque compilée introuvable : {0} |
| C165 | bibliothèques compilées du même nom : {0} et {1} |
| C166 | bibliothèque compilée illisible : {0} |
| C167 | bibliothèque compilée non valide ou sans fonction pour Linux x86-64 : {0} |
| C168 | {0} exige un chemin relatif entre guillemets |
| C169 | bibliothèque compilée : utilisez IMPORT_LIB "{0}" dans un fichier avec LIB |
| C170 | fichier sans LIB : utilisez IMPORT "{0}" |
| C171 | fichier avec LIB {0} : utilisez IMPORT_LIB "{1}" |
| C172 | fichier importé introuvable : {0} |
| C173 | fichier importé illisible : {0} |
| C174 | importation circulaire : {0}{1} |
| C175 | le nom importé est en conflit avec un CALL_LIB de ce fichier : {0} dans {1} |
| C176 | IMPORT_LIB d'une bibliothèque compilée n'est permis que dans un fichier avec LIB |
| C177 | une LIB n'est pas un programme : utilisez IMPORT_LIB dans un fichier avec Fcc_MAIN |
| C178 | runtime ELF sans segment disponible |
| C179 | impossible de créer l'exécutable |
| C180 | impossible d'écrire le fichier ou de le rendre exécutable |
| C181 | akdLang : erreur : {0} |
| C182 | astronomie : orbites, coordonnées et distances |
| C183 | nombres complexes |
| C184 | conversions, bases numériques et bits |
| C185 | hachage, HMAC, dérivation de clé et AES |
| C186 | lecture et écriture de CSV |
| C187 | SQLite, PostgreSQL, MySQL, MariaDB, MongoDB et Redis |
| C188 | transformée de Fourier |
| C189 | fichiers et dossiers |
| C190 | dérivée, intégrale et interpolation |
| C191 | mise en forme des nombres, montants et textes |
| C192 | géométrie, coordonnées et rotations |
| C193 | lecture, écriture et modification de JSON |
| C194 | entiers et fractions exacts |
| C195 | fonctions mathématiques élémentaires |
| C196 | TCP, UDP, DNS, HTTP et HTTPS |
| C197 | équations différentielles ordinaires |
| C198 | formules et constantes physiques |
| C199 | traitement d'images |
| C200 | probabilités et combinatoire |
| C201 | nombres aléatoires |
| C202 | expressions régulières |
| C203 | signaux, fenêtres et filtres |
| C204 | racines et systèmes d'équations |
| C205 | texte Unicode et listes de textes |
| C206 | informations sur le système et le processus |
| C207 | dates, heures et fuseaux horaires |
| C208 | matrices et vecteurs |
| C209 | unités de mesure |
| C210 | Utilisation : akdlang fichier.akdl -o programme \| akdlang exec fichier.akdl \| akdlang --check fichier.akdl \| akdlang --debug fichier.akdl -o programme \| akdlang --help |
| C211 | langue inconnue : {0} ; acceptées :{1} |
| C212 | compile et écrit l'exécutable |
| C213 | compile et exécute, sans laisser de fichier |
| C214 | vérifie jusqu'à la première erreur, sans rien écrire |
| C215 | vérifie et affiche jusqu'à 20 erreurs |
| C216 | idem, avec le texte sur l'entrée standard |
| C217 | compile pour le débogueur de VS Code |
| C218 | liste les bibliothèques |
| C219 | affiche la version |
| C220 | affiche cette aide |
| C221 | enregistre la langue des messages |
| C222 | affiche la langue enregistrée |
| C223 | revient à la langue de l'installation |
| C224 | utilise la langue pour cette commande seulement |
| C225 | Commandes : |
| C226 | Langues : |
| C227 | Codes de sortie : 0 succès, 1 erreur de compilation ou de fichier, 2 commande non valide. |
| C228 | Avec exec, le code est celui du programme, ou 128 plus le numéro du signal qui l'a terminé. |
| C229 | dossier personnel inconnu : définissez HOME |
| C230 | impossible d'écrire la configuration : {0} |
| C231 | impossible d'ouvrir le fichier source |
| C232 | la sortie est le fichier source |
| C233 | la sortie est un fichier importé |
| C234 | impossible d'écrire la table de débogage |
| C235 | impossible de créer le dossier temporaire |
| C236 | impossible de lancer le programme |
| C237 | akdLang : compilé vers {0} |
| C238 | optimisation |
| C239 | statistiques |
| C241 | le fichier source doit utiliser l’extension .akdl : {0} |
| C240 | tests et rapports de qualité |
| C243 | {0} n'est pas encore accepté dans cette version |
| C245 | graphie non valide : {0} ; utilisez {1} |
| C246 | un attribut de CLASS exige Int, Float, Double, Bool, Byte, Char, Str, Matrix, Vector, Complex, BigInt, BigRat, ENUM, STRUCT, LIVE STRUCT ou CLASS ; reçu {0} |
| C247 | attribut de CLASS répété : {0} |
| C248 | un attribut de CLASS n'accepte pas de tableau |
| C249 | un attribut de CLASS n'accepte pas de valeur initiale |
| C250 | limite de 8192 attributs par CLASS dépassée |
| C251 | CLASS en double : {0} |
| C252 | CLASS non fermée : {0} ; ::ECLASS attendu |
| C255 | un attribut de CLASS exige PUBLIC, PRIVATE ou PROTECTED |
| C257 | une déclaration à l'intérieur de CLASS n'est pas acceptée : {0} |
| C258 | le nom d'une CLASS n'est pas une valeur : {0} ; utilisez NEW pour créer l'objet |
| C259 | la CLASS doit être déclarée avant cet usage : {0} |
| C260 | attribut inexistant dans {0} : {1} |
| C261 | l'accès à un attribut exige une variable |
| C262 | NEW exige une CLASS ; reçu {0} |
| C263 | NEW exige des parenthèses : NEW {0}() |
| C265 | Psh n'affiche pas un objet de CLASS : {0} |
| C266 | l'objet créé par NEW doit être conservé : {0} |
| C267 | this seulement dans une méthode ou un constructeur de CLASS |
| C268 | {0} seulement au début d'un membre de CLASS |
| C269 | un constructeur de CLASS n'a pas de retour : {0} |
| C270 | une méthode de CLASS exige PUBLIC, PRIVATE ou PROTECTED : {0} |
| C271 | Fcc_MAIN ne peut pas être une méthode de CLASS |
| C272 | une CLASS n'accepte qu'un constructeur : {0} |
| C273 | méthode de CLASS répétée : {0} |
| C274 | une CLASS exige au moins un attribut, une méthode ou un constructeur |
| C275 | this ne peut pas être modifié |
| C276 | FBACK exige une méthode sans parenthèses: {0} |
| C277 | l'appel d'une méthode exige un objet de CLASS, reçu {0} |
| C278 | méthode inexistante dans {0} : {1} |
| C279 | l'appel d'une méthode exige une variable ou this |
| C280 | EXTENDS exige une CLASS, reçu {0} |
| C281 | la CLASS de base doit être déclarée avant : {0} |
| C282 | une CLASS n'accepte qu'une seule base : {0} |
| C283 | l'attribut existe déjà dans la base {0} : {1} |
| C284 | la méthode existe déjà dans la base {0} : {1} |
| C285 | SUPER uniquement dans le constructeur d'une CLASS avec EXTENDS |
| C286 | SUPER doit être la première instruction du constructeur |
| C287 | le constructeur de la base {0} exige des arguments : utilisez SUPER(...) dans le constructeur de {1} |
| C288 | EXTENDS uniquement après le nom d'une CLASS |
| C289 | la méthode {0} existe déjà dans la base {1} : {2} ; utilisez OVRD |
| C290 | OVRD sans méthode VIRT ou ABSTRACT dans la base : {0} |
| C291 | la signature d'OVRD diffère de celle de la base {0} : {1} |
| C292 | méthode FINAL dans la classe {0} : {1} |
| C293 | une CLASS FINAL n'accepte pas EXTENDS : {0} |
| C294 | une CLASS ABSTRACT n'accepte pas NEW : {0} |
| C295 | CLASS {0} doit définir avec OVRD la méthode ABSTRACT de {1} : {2} |
| C296 | une méthode ABSTRACT exige une ABSTRACT CLASS : {0} |
| C297 | une méthode ABSTRACT n'a pas de corps : {0} |
| C298 | {0} uniquement dans une méthode de CLASS |
| C299 | {0} uniquement dans une CLASS ou une méthode de CLASS |
| C300 | FINAL sur une méthode exige OVRD : {0} |
| C301 | combinaison de modificateurs non valide : {0} |
| C302 | une méthode ABSTRACT ne peut pas être appelée avec SUPER : {0} |
| C303 | SUPER.Fcc_ uniquement dans une CLASS avec EXTENDS |
| C304 | SUPER ne donne pas accès aux attributs ; utilisez this |
| C305 | Fcc_MAIN ne peut pas être déclarée dans NAMESPACE |
| C306 | les fonctions natives dans NAMESPACE ne sont pas encore prises en charge |
| C313 | le constructeur de CLASS exige PUBLIC |
| C314 | OVRD ne peut pas réduire la visibilité : {0} |
| C307 | accès refusé au membre {0} : {1}.{2} |
| C308 | IMPL exige une INTF déjà déclarée et non répétée : {0} |
| C309 | INTF exige une signature de méthode publique |
| C310 | NEW refuse INTF : {0} |
| C311 | {0} exige une méthode publique pour {1} |
| C312 | signature incompatible avec {0} |
| C315 | imbrication au-delà de la limite de {0} niveaux |
| C316 | REF n’accepte pas un élément de {0} |
| C317 | un élément de {0} n’est pas accepté ici ; utilisez une variable |
| C318 | Psh n’affiche pas une List : {0} |
| C319 | List exige Int, Float, Double, Bool, Byte, Char, Str, ENUM, CLASS ou LIVE STRUCT, reçu {0} |
| C320 | indice en trop pour {0} |
| C321 | Fcc_SORT de {0} exige une fonction de comparaison : Int Fcc_X({1}, {1}) |
| C322 | List exige le type de ses éléments : List&lt;Int> |
| C323 | TRY exige CATCH Error $VR_NOM :: après ::ETRY |
| C324 | CATCH une seule fois, après ::ETRY |
| C325 | Map exige une clé Str, Int, Char, Byte, Bool ou ENUM, reçu {0} |
| C326 | Map exige une valeur Int, Float, Double, Bool, Byte, Char, Str, ENUM, CLASS ou LIVE STRUCT, reçu {0} |
| C327 | Map exige les types de la clé et de la valeur : Map&lt;Str, Int> |
| C328 | Psh n’affiche pas une Map : {0} |
| C329 | FOREACH exige une List ou une Map, reçu {0} |
| C330 | FOREACH exige Type $VR_NOM IN collection |

## Programme en cours d’exécution et bibliothèques

Code de sortie 2 lorsque le message arrête le programme. Les autres sont renvoyés par des fonctions telles que `Fcc_FILEERR()`. Les spécificateurs comme `%s` et `%d` sont remplacés par des valeurs.

| ID | Message |
|---|---|
| R001 | échec de l'ASSERT |
| R002 | limite de métadonnées du GC dépassée |
| R003 | mémoire du GC insuffisante |
| R004 | pile du GC non valide |
| R005 | le débogage exige l'adaptateur akdLang dans VS Code |
| R006 | métadonnées de débogage non valides |
| R007 | conversion en Int hors limites |
| R008 | opérateur non valide |
| R009 | division Int par zéro |
| R010 | dépassement Int |
| R011 | opérateur Int non valide |
| R012 | exposant Int négatif ; utilisez Double |
| R013 | Byte hors de 0..255 |
| R014 | limite de mémoire LIVE STRUCT dépassée |
| R015 | accès à un champ d'une LIVE STRUCT NULL : %.255s |
| R016 | indice de tableau hors limites |
| R017 | taille de tableau inférieure à 1 |
| R018 | limite de mémoire des tableaux dépassée |
| R019 | tableau non initialisé |
| R020 | plus d'initialiseurs que la taille du tableau |
| R021 | limite de mémoire Str dépassée |
| R022 | FILE contient un octet NUL ; texte uniquement |
| R023 | Char hors du domaine Unicode |
| R024 | Char NUL non représentable dans Str |
| R025 | échec de la sortie Char |
| R026 | erreur de lecture dans Scn Char |
| R027 | UTF-8 tronqué dans Scn Char |
| R028 | EOF dans Scn Char |
| R029 | UTF-8 non valide dans Scn Char |
| R030 | Str trop longue |
| R031 | File nul ou fermé |
| R032 | mémoire insuffisante |
| R033 | le fichier dépasse la limite de Str |
| R034 | erreur de lecture |
| R035 | erreur d'écriture FILE |
| R036 | opération FILE non valide |
| R037 | la ligne dépasse la limite de Str |
| R038 | texte décimal non valide |
| R039 | texte Int non valide |
| R040 | texte décimal hors limites |
| R041 | texte Int hors limites |
| R042 | erreur d'écriture |
| R043 | entrée absente |
| R044 | entrée trop longue |
| R045 | entrée Int non valide |
| R046 | entrée décimale non valide |
| R047 | profondeur maximale dépassée |
| R048 | impossible d'enregistrer les indicateurs numériques |
| R049 | impossible de restaurer les indicateurs numériques |
| R050 | impossible d'isoler l'underflow de l'opération |
| R051 | impossible de restaurer l'underflow de l'opération |
| R052 | callback sans contexte |
| R053 | impossible d'isoler l'underflow |
| R054 | impossible de restaurer l'underflow |
| R055 | limite d'évaluations |
| R056 | échantillon non fini |
| R057 | underflow dans l'échantillon |
| R058 | pas non valide |
| R059 | dérivée nulle ou mal conditionnée |
| R060 | divergence par dépassement |
| R061 | underflow dans le pas |
| R062 | stagnation |
| R063 | divergence cyclique |
| R064 | divergence du résidu |
| R065 | pas de convergence |
| R066 | intervalle non valide |
| R067 | intervalle sans changement de signe |
| R068 | stagnation de la bissection |
| R069 | estimations égales |
| R070 | dénominateur de la sécante nul ou mal conditionné |
| R071 | stagnation de la sécante |
| R072 | tolérance non valide |
| R073 | paramètre non fini |
| R074 | limite d'itérations non valide |
| R075 | subdivisions non valides |
| R076 | maillage sans résolution |
| R077 | résultat hors limites |
| R078 | underflow dans AKFLUX (ABI sans métadonnées) |
| R079 | fonction mathématique non valide |
| R080 | Matrix/Vector non initialisé |
| R081 | dimension Matrix/Vector non valide |
| R082 | limite de mémoire AKTRIX dépassée |
| R083 | indice Matrix/Vector hors limites |
| R084 | mémoire de métadonnées insuffisante |
| R085 | underflow dans une dépendance numérique |
| R086 | cellule sans propriétaire |
| R087 | dimensions AKTRIX incompatibles |
| R088 | AKTRIX exige une matrice carrée |
| R089 | mémoire AKTRIX insuffisante |
| R090 | AKTRIX exige des valeurs finies |
| R091 | résultat AKTRIX non fini |
| R092 | matrice singulière |
| R093 | matrice numériquement singulière (pivot proche de zéro) |
| R094 | matrice singulière, système incompatible |
| R095 | matrice singulière, système indéterminé (infinité de solutions) |
| R096 | solution hors des limites de Double |
| R097 | résidu excessif |
| R098 | dimensions incompatibles |
| R099 | système numériquement incompatible |
| R100 | système numériquement indéterminé, variable libre [%zu] |
| R101 | Gauss-Jordan hors des limites numériques |
| R102 | le produit vectoriel exige 3 éléments |
| R103 | opération AKTRIX non valide |
| R104 | AKSTAT/AKRAND exige des valeurs finies |
| R105 | résultat scientifique non fini |
| R106 | percentile hors de 0..100 |
| R107 | quartile hors de 0..4 |
| R108 | la moyenne exige des valeurs positives |
| R109 | l'échantillon exige au moins 2 valeurs |
| R110 | corrélation indéfinie |
| R111 | régression indéfinie |
| R112 | opération AKSTAT non valide |
| R113 | intervalle aléatoire non valide |
| R114 | paramètres normaux non valides |
| R115 | opération AKRAND non valide |
| R116 | la factorielle exige n >= 0 |
| R117 | la combinatoire exige 0 &lt;= k &lt;= n |
| R118 | paramètres binomiaux non valides |
| R119 | paramètres de Poisson non valides |
| R120 | paramètres gaussiens non valides |
| R121 | opération AKPROB non valide |
| R122 | type du GC non valide |
| R123 | limite d'objets AKMAG/AKCOMPLEX dépassée |
| R124 | Complex non initialisé |
| R125 | BigInt non initialisé |
| R126 | BigRat non initialisé |
| R127 | résultat Complex non fini |
| R128 | limite de précision AKMAG dépassée |
| R129 | division AKMAG par zéro |
| R130 | littéral BigInt non valide ou trop long |
| R131 | littéral BigRat non valide ou trop long |
| R132 | littéral BigRat non valide |
| R133 | décimales AKMAG entre 0 et 4096 |
| R134 | valeur AKMAG/AKCOMPLEX non initialisée |
| R135 | type AKMAG non valide |
| R136 | division Complex par zéro |
| R137 | logarithme Complex de zéro |
| R138 | opération AKCOMPLEX non valide |
| R139 | factorielle AKMAG hors des limites 0 à 2000 |
| R140 | exposant BigInt hors limites |
| R141 | opération BigInt non valide |
| R142 | opération BigRat non valide |
| R143 | dimension LU non valide |
| R144 | taille LU non valide |
| R145 | alignement LU non valide |
| R146 | LU hors des limites de Double |
| R147 | factorisation LU non valide |
| R148 | permutation LU modifiée |
| R149 | facteurs LU modifiés |
| R150 | LU exige des valeurs finies |
| R151 | matrice singulière dans LU |
| R152 | matrice numériquement singulière dans LU |
| R153 | reconstruction LU imprécise |
| R154 | dimensions LU incompatibles |
| R155 | déterminant hors des limites de Double |
| R156 | opération LU non valide |
| R157 | exige des coefficients finis |
| R158 | diagonale nulle |
| R159 | diagonale numériquement non sûre |
| R160 | exige des vecteurs finis |
| R161 | dépassement ou divergence |
| R162 | stagnation sans convergence |
| R163 | oscillation de période deux |
| R164 | pas de convergence en MaxIter |
| R165 | dimensions Gauss-Seidel incompatibles |
| R166 | dimensions Jacobi incompatibles |
| R167 | exige une tolérance positive finie |
| R168 | exige un MaxIter positif |
| R169 | limite de mémoire Gauss-Seidel dépassée |
| R170 | limite de mémoire Jacobi dépassée |
| R171 | résultat Vector non valide ou de dimension incorrecte |
| R172 | dimension incorrecte dans le callback |
| R173 | le callback a modifié son entrée |
| R174 | composante non finie dans le callback |
| R175 | underflow possible dans le callback |
| R176 | perturbation hors des limites de Double |
| R177 | perturbations indiscernables |
| R178 | dérivée non finie |
| R179 | jacobienne singulière ou différences sans résolution |
| R180 | la dimension de X0 doit être entre 1 et 90 |
| R181 | une tolérance positive finie est obligatoire |
| R182 | MaxIter doit être positif |
| R183 | mémoire insuffisante pour Newton |
| R184 | X0 non fini |
| R185 | jacobienne singulière ou numériquement non sûre |
| R186 | résidu excessif dans la résolution de la jacobienne |
| R187 | dépassement dans la mise à jour de Newton |
| R188 | underflow dans la mise à jour de Newton |
| R189 | Newton : stagnation sans convergence |
| R190 | Newton : oscillation de période deux |
| R191 | Newton : pas de convergence en MaxIter |
| R192 | au moins deux points |
| R193 | la requête exige une valeur finie |
| R194 | les données doivent être finies |
| R195 | X doit être strictement croissant |
| R196 | requête hors de l'intervalle |
| R197 | underflow dans l'interpolation |
| R198 | limite de points de Lagrange dépassée |
| R199 | nœuds répétés dans Lagrange |
| R200 | résultat hors des limites numériques de Lagrange |
| R201 | limite de précision de Lagrange dépassée |
| R202 | underflow dans Lagrange |
| R203 | bibliothèque introuvable |
| R204 | impossible de charger la bibliothèque |
| R205 | mémoire insuffisante pour la bibliothèque |
| R206 | fonction absente de la bibliothèque |
| R207 | la fonction de bibliothèque a renvoyé une Str nulle : %s |
| R208 | valeur hors de l'int de 32 bits du C : %s |
| R209 | corps inconnu : %.40s |
| R210 | le Soleil n'a pas d'orbite dans la table |
| R211 | un décalage spectral supérieur à -1 est obligatoire |
| R212 | rayon hors de l'orbite |
| R213 | un demi-axe positif et une excentricité entre 0 et 1 sont obligatoires |
| R214 | des périodes positives et différentes sont obligatoires |
| R215 | valeurs hors du domaine |
| R216 | une excentricité entre 0 et 1 est obligatoire |
| R217 | une période positive est obligatoire |
| R218 | une orbite elliptique et un GM positif sont obligatoires |
| R219 | état orbital dégénéré |
| R220 | une orbite elliptique est obligatoire |
| R221 | latitude ou déclinaison hors de -PI/2 à PI/2 |
| R222 | heure, minute ou seconde non valide |
| R223 | minute ou seconde d'arc non valide |
| R224 | base numérique entre 2 et 36 |
| R225 | texte Int non valide pour la base |
| R226 | nombre de chiffres entre 0 et 64 |
| R227 | texte Bool non valide |
| R228 | limites inversées |
| R229 | chiffres significatifs entre 0 et 17 |
| R230 | échec de l'opération OpenSSL |
| R231 | AKCRYPTO exige un texte hexadécimal avec un nombre pair de chiffres |
| R232 | clé vide |
| R233 | nombre d'octets entre 1 et 1024 |
| R234 | itérations entre 1 et 100000000 |
| R235 | paramètres scrypt non valides |
| R236 | scrypt au-delà de 256 MiB |
| R237 | clé AES de 16 ou 32 octets |
| R238 | texte chiffré mal formé |
| R239 | le contenu a un octet NUL et ne tient pas dans Str |
| R240 | échec de l'authentification : clé, données ou contexte incorrects |
| R241 | limite de mémoire des objets de bibliothèque dépassée |
| R242 | le séparateur CSV exige un caractère ASCII, sauf guillemets et fin de ligne |
| R243 | le fichier contient un octet NUL |
| R244 | document vide |
| R245 | guillemets non fermés |
| R246 | texte après les guillemets |
| R247 | guillemets au milieu du champ |
| R248 | nombre de colonnes différent |
| R249 | ligne %zu : %s |
| R250 | cellule CSV hors limites |
| R251 | nombre de colonnes CSV entre 1 et 16384 |
| R252 | colonne CSV hors limites |
| R253 | cellule CSV non numérique : ligne %lu, colonne %lu |
| R254 | CSV sans ligne |
| R255 | échec sans description du client de base de données |
| R256 | base de données : sqlite, postgresql, mysql, mariadb, mongodb ou redis |
| R257 | connexion à la base de données fermée |
| R258 | texte de connexion non valide : nom=valeur attendu |
| R259 | texte de connexion non valide : guillemets non fermés |
| R260 | option de connexion inconnue ; acceptées :%s |
| R261 | port de connexion non valide |
| R262 | délai refusé |
| R263 | adresse MongoDB non valide : mongodb://serveur:port/base attendu |
| R264 | délai entre 1 et 86400000 millisecondes |
| R265 | la base a renvoyé un texte avec NUL ou hors UTF-8 |
| R266 | contenu binaire trop grand |
| R267 | commande SQL vide |
| R268 | une seule commande SQL par appel |
| R269 | le nombre de paramètres diffère de la commande SQL |
| R270 | délai dépassé |
| R271 | trop de paramètres |
| R272 | COPY n'est pas pris en charge |
| R273 | transaction annulée par une erreur antérieure |
| R274 | contenu tronqué |
| R275 | MongoDB et Redis utilisent Fcc_DBCOMMAND |
| R276 | réponse Redis non prise en charge |
| R277 | une commande Redis n'accepte pas NULL |
| R278 | commande Redis vide |
| R279 | écriture refusée par MongoDB |
| R280 | réponse MongoDB non valide |
| R281 | Fcc_DBCOMMAND sert MongoDB et Redis ; pour SQL, utilisez Fcc_DBQUERY ou Fcc_DBEXEC |
| R282 | transaction annulée : une clé observée a changé |
| R283 | une transaction est déjà ouverte |
| R284 | aucune transaction ouverte |
| R285 | cellule du résultat hors limites |
| R286 | colonne du résultat hors limites |
| R287 | la cellule du résultat est NULL |
| R288 | la cellule du résultat n'est pas entière |
| R289 | la cellule du résultat n'est pas numérique |
| R290 | Vector obligatoire |
| R291 | le spectre exige une Matrix à deux colonnes |
| R292 | limite de 4096 échantillons dépassée |
| R293 | le spectre n'est pas celui d'un signal réel ; utilisez Fcc_IFFT |
| R294 | nombre d'échantillons ou fréquence d'échantillonnage non valide |
| R295 | fréquence hors du spectre |
| R296 | permission entre 0 et 511 (0777 en octal) |
| R297 | mode de fichier : r, w, a, r+, w+ ou a+ |
| R298 | nombre d'octets supérieur au tableau |
| R299 | position de fichier négative |
| R300 | décimales entre 0 et 100 |
| R301 | le remplissage exige un caractère |
| R302 | largeur de champ non valide |
| R303 | nombre de chiffres entre 0 et 200 |
| R304 | Vector de %zu coordonnées obligatoire |
| R305 | Vector de %zu à %zu coordonnées obligatoire |
| R306 | points de dimensions différentes |
| R307 | direction nulle ou hors limites |
| R308 | des points alignés ne définissent pas un plan |
| R309 | plan à normale nulle |
| R310 | droite parallèle au plan |
| R311 | droites parallèles |
| R312 | rayon négatif |
| R313 | la droite ne coupe pas le cercle ou la sphère |
| R314 | rayon ou angle non valide |
| R315 | demi-axe négatif |
| R316 | mesure négative |
| R317 | les côtés ne forment pas un triangle |
| R318 | le polygone exige une Matrix d'au moins 3 lignes et 2 colonnes |
| R319 | polygone sans aire |
| R320 | rayon du tube entre 0 et le grand rayon |
| R321 | Matrix 3x3 obligatoire |
| R322 | dimensions de la transformation et du point incompatibles |
| R323 | point à l'infini |
| R324 | quaternion nul |
| R325 | échappement \u non valide |
| R326 | texte non fermé |
| R327 | caractère de contrôle dans le texte |
| R328 | UTF-8 non valide |
| R329 | échappement de texte non valide |
| R330 | paire de substitution Unicode incomplète |
| R331 | paire de substitution Unicode non valide |
| R332 | caractère NUL non représentable dans Str |
| R333 | nombre non valide |
| R334 | nombre avec un zéro en tête |
| R335 | nombre hors des limites de Double |
| R336 | valeur attendue |
| R337 | limite de 256 niveaux dépassée |
| R338 | nom de propriété attendu |
| R339 | ':' attendu |
| R340 | ',' ou ']' attendu |
| R341 | ',' ou '}' attendu |
| R342 | contenu après le document |
| R343 | ligne %zu, colonne %zu : %s |
| R344 | Json de type %s, %s attendu |
| R345 | limite de 256 niveaux de Json dépassée |
| R346 | Json exige un texte UTF-8 valide |
| R347 | indentation de Json entre 1 et 16 |
| R348 | Json sans éléments : array ou object attendu |
| R349 | indice Json hors limites |
| R350 | le chemin Json doit être vide ou commencer par / |
| R351 | chemin Json non valide après ~ |
| R352 | Socket fermé |
| R353 | l'opération exige une connexion TCP |
| R354 | port hors limites |
| R355 | l'opération exige un serveur TCP |
| R356 | nombre d'octets entre 1 et 16777216 |
| R357 | limite de texte d'au moins 4 octets |
| R358 | les données ont un octet NUL : utilisez Fcc_NETRECVBYTES |
| R359 | connexion fermée au milieu d'un caractère |
| R360 | ligne au-delà de la limite |
| R361 | nombre d'octets supérieur au tableau |
| R362 | octet hors de 0 à 255 |
| R363 | l'opération exige un Socket UDP |
| R364 | %s : adresse d'une autre famille IP |
| R365 | le datagramme a un octet NUL |
| R366 | méthode HTTP : GET, POST, PUT, PATCH, DELETE, HEAD ou OPTIONS |
| R367 | l'en-tête HTTP exige du texte |
| R368 | en-tête HTTP non valide |
| R369 | option refusée par libcurl |
| R370 | réponse au-delà de la limite de %ld octets |
| R371 | le corps HTTP a un octet NUL : utilisez Fcc_HTTPSAVE |
| R372 | limite HTTP entre 1 et 134217728 octets |
| R373 | redirections entre 0 et 20 |
| R374 | la fonction a renvoyé une dimension différente de celle de l'état |
| R375 | la fonction a renvoyé une valeur non finie |
| R376 | la solution est sortie des limites de Double |
| R377 | intervalle hors de Double |
| R378 | un état initial de 1 à 1000 composantes est obligatoire |
| R379 | pas inférieur à la précision de T |
| R380 | nombre de pas entre 1 et 10000000 |
| R381 | la trajectoire exige des instants différents |
| R382 | une tolérance entre 1e-14 et 1 est obligatoire |
| R383 | limite de pas atteinte avant la fin de l'intervalle |
| R384 | pas inférieur à la précision de T ; le problème peut être raide ou singulier |
| R385 | limite d'itérations entre 1 et 10000000 |
| R386 | gradient de dimension différente de celle du point |
| R387 | gradient non fini |
| R388 | un Vector initial de 1 à 100 composantes est obligatoire |
| R389 | un intervalle croissant est obligatoire |
| R390 | convergé |
| R391 | limite d'itérations atteinte |
| R392 | aucune direction de descente trouvée |
| R393 | aucune réduction de la valeur à la précision disponible |
| R394 | aucune recherche exécutée |
| R395 | constante inconnue : %.40s |
| R396 | le mobile s'arrête avant ce déplacement |
| R397 | vitesse, angle ou gravité non valides |
| R398 | masse négative |
| R399 | coefficient ou force normale négatifs |
| R400 | angle, frottement ou gravité non valides |
| R401 | constante de raideur négative |
| R402 | densité, coefficient ou aire négatifs |
| R403 | des valeurs positives sont obligatoires |
| R404 | des masses positives sont obligatoires |
| R405 | un temps positif est obligatoire |
| R406 | masses ou distance non valides |
| R407 | masse ou distance non valide |
| R408 | un rayon positif est obligatoire |
| R409 | une masse et une constante de raideur positives sont obligatoires |
| R410 | une longueur et une gravité positives sont obligatoires |
| R411 | densité ou profondeur négative |
| R412 | densité ou volume négatif |
| R413 | quantité, température ou volume non valides |
| R414 | masse ou chaleur massique négative |
| R415 | longueur négative |
| R416 | températures absolues non valides |
| R417 | conductivité, aire ou épaisseur non valide |
| R418 | émissivité, aire ou température non valide |
| R419 | température ou masse molaire non valide |
| R420 | pression, volumes ou exposant non valides |
| R421 | quantité, température ou volumes non valides |
| R422 | une température absolue positive est obligatoire |
| R423 | une distance positive est obligatoire |
| R424 | résistance négative |
| R425 | capacité négative |
| R426 | permittivité relative, aire ou distance non valide |
| R427 | résistance, capacité ou temps non valide |
| R428 | densité de spires négative |
| R429 | spires ou temps non valide |
| R430 | fréquence négative |
| R431 | une vitesse et une fréquence positives sont obligatoires |
| R432 | une vitesse inférieure à celle de la lumière est obligatoire |
| R433 | dimensions d'image hors limites |
| R434 | en-tête PPM ou PGM non valide, ou canal différent de 8 bits |
| R435 | fichier PPM ou PGM incomplet |
| R436 | en-tête BMP non valide |
| R437 | seulement BMP de 24 ou 32 bits sans compression |
| R438 | fichier BMP incomplet |
| R439 | format non reconnu : utilisez PNG, JPEG, BMP, PPM ou PGM |
| R440 | extension non reconnue : utilisez .png, .jpg, .bmp ou .ppm |
| R441 | dimensions entre 1 et 32768, avec au plus 67108864 pixels |
| R442 | pixel hors de l'image |
| R443 | couleur hors de 0xRRGGBBAA |
| R444 | canal hors de 0 à 255 |
| R445 | canal entre 0 et 3 |
| R446 | contraste négatif |
| R447 | découpe hors de l'image |
| R448 | un noyau de dimensions impaires jusqu'à 63 est obligatoire |
| R449 | écart type du flou entre 0 et 10 |
| R450 | expression de plus de 65536 octets |
| R451 | position %zu : %s |
| R452 | expression régulière non valide : %s |
| R453 | limite de traitement dépassée |
| R454 | nombre d'échantillons entre 1 et 8192 |
| R455 | une fréquence d'échantillonnage positive est obligatoire |
| R456 | un signal nul ne peut pas être normalisé |
| R457 | convolution au-delà de 8192 échantillons |
| R458 | fenêtre rect, hann, hamming ou blackman |
| R459 | nombre impair de coefficients entre 3 et 8191 |
| R460 | coupure entre 0 et la moitié de la fréquence d'échantillonnage |
| R461 | une bande croissante est obligatoire |
| R462 | premier coefficient A nul |
| R463 | un facteur Q positif est obligatoire |
| R464 | une Matrix 2x3 de coefficients est obligatoire |
| R465 | une fenêtre impaire entre 1 et 8191 est obligatoire |
| R466 | facteur entre 1 et la taille du signal |
| R467 | indice StrList hors limites |
| R468 | texte UTF-8 non valide |
| R469 | position de texte hors limites |
| R470 | nombre de caractères négatif |
| R471 | texte recherché vide |
| R472 | nombre de répétitions négatif |
| R473 | nom de variable d'environnement non valide |
| R474 | arguments du programme indisponibles |
| R475 | argument du programme hors limites |
| R476 | horloge du système indisponible |
| R477 | année entre 1 et 9999 |
| R478 | mois entre 1 et 12 |
| R479 | instant hors des années 1 à 9999 |
| R480 | date hors limites |
| R481 | jour non valide pour le mois |
| R482 | heure non valide |
| R483 | heure locale inexistante |
| R484 | partie de date : year, month, day, hour, minute, second, weekday ou yearday |
| R485 | le format de date accepte %Y %m %d %H %M %S %j %w %z et %% |
| R486 | la lecture de date accepte %Y %m %d %H %M %S %z et %% |
| R487 | date non valide pour le format |
| R488 | temps d'attente négatif |
| R489 | unité non valide : %.80s |
| R490 | exposant non valide : %.80s |
| R491 | unité inconnue : %s |
| R492 | degC et degF n'entrent pas dans une unité composée ; utilisez K ou degR |
| R493 | unité hors limites : %.80s |
| R494 | %.80s et %.80s mesurent des grandeurs différentes |
| R495 | température inférieure au zéro absolu |
| R496 | %s nul ou non initialisé |
| R497 | objet de bibliothèque non valide |
| R498 | %s exige des valeurs finies |
| R499 | résultat %s non fini |
| R500 | composant du système absent : %.*s ; installez le paquet %s |
| R501 | version incompatible de %.*s : il manque %s |
| R502 | texte invalide ou trop long |
| R503 | limite de cas dépassée |
| R504 | nom de cas dupliqué |
| R505 | limite de mémoire des objets dépassée |
| R506 | accès à un attribut d'un objet NULL : %.255s |
| R507 | appel d'une méthode sur un objet NULL : %.255s |
| R508 | Fcc_SIGN n'accepte pas NaN |
| R509 | %s exige un nombre supérieur à zéro |
| R510 | %s : tableau plus petit que les %lu résultats |
| R511 | Fcc_PRIMES accepte jusqu'à %d nombres par appel |
| R512 | Fcc_ISQRT exige un nombre non négatif |
| R513 | Fcc_MODPOW exige un exposant non négatif et un module supérieur à zéro |
| R514 | Fcc_MODINV exige un module supérieur à 1 |
| R515 | Fcc_MODINV exige des nombres premiers entre eux |
| R516 | %s exige un nombre non négatif |
| R517 | Fcc_BIGMODPOW exige un exposant non négatif et un module supérieur à zéro |
| R518 | Fcc_BIGMODINV exige un module supérieur à 1 |
| R519 | Fcc_BIGMODINV exige des nombres premiers entre eux |
| R520 | AKDLANG_MEMORY exige des MiB entre 1 et 1048576 |
| R521 | List non initialisée |
| R522 | une List ne peut pas être utilisée pendant Fcc_SORT |
| R523 | indice de List hors limites |
| R524 | limite de mémoire de List dépassée |
| R525 | Map non initialisé |
| R526 | clé absente de Map : %.255s |
| R527 | limite de mémoire de Map dépassée |
| R528 | collection modifiée pendant FOREACH |
