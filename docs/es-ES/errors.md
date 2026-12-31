# Errores y mensajes

[🇺🇸 English](../en/errors.md) · [🇧🇷 Português (Brasil)](../pt-BR/errors.md) · [🇪🇸 Español](../es-ES/errors.md) · [🇫🇷 Français](../fr-FR/errors.md) · [🇩🇪 Deutsch](../de-DE/errors.md) · [🇯🇵 日本語](../ja-JP/errors.md) · [🇨🇳 简体中文](../zh-CN/errors.md)

Esta página se genera a partir de los catálogos de mensajes.

## Códigos del editor

La extensión agrupa los errores de compilación en estos códigos.

| Código | Grupo | Qué hacer |
|---|---|---|
| AKD101 | Léxico | Use :: para abrir y cerrar bloques; por ejemplo, ::EFcc. |
| AKD102 | Léxico | Cierre el texto con comillas dobles antes del fin de la línea. |
| AKD103 | Léxico | Escapes permitidos: \n, \L, \t, \" y \\. |
| AKD104 | Léxico | Use un exponente con dígitos, por ejemplo 1.2e-3. |
| AKD105 | Léxico | Use 0x con dígitos hexadecimales o 0b con 0 y 1, sin separadores ni sufijos. |
| AKD106 | Léxico | La magnitud máxima del literal Int es 0x7FFFFFFFFFFFFFFF. El signo es un operador aparte. |
| AKD107 | Léxico | Cierre el comentario con */. Los comentarios de bloque no se anidan. |
| AKD199 | Compilación | Cualquier otro error de compilación. |
| AKD201 | Sintaxis | Falta un elemento esperado por la gramática. El mensaje lo identifica. |
| AKD202 | Sintaxis | El prefijo Fcc_ es exclusivo del lenguaje. Elija otro nombre después de él, por ejemplo Fcc_SUMAR. |
| AKD203 | Sintaxis | Compruebe palabras clave, operadores y delimitadores; akdLang distingue mayúsculas y minúsculas. |
| AKD301 | Semántica | Declare la variable antes de usarla y compruebe su grafía y su prefijo. |
| AKD302 | Semántica | Use un nombre distinto o quite la declaración repetida. |
| AKD303 | Semántica | Importe la biblioteca indicada al inicio del archivo. |
| AKD304 | Tipos | Use Tipo(valor) con uno de los tipos de origen indicados. Un valor que ya tiene el tipo no necesita conversión. |
| AKD305 | Dimensiones | Use tamaños positivos y compruebe la cantidad de inicializadores. Un array acepta una expresión Int y hasta dos dimensiones. Matrix y Vector exigen literales, hasta 8192 elementos. En parámetros, use [] o [][]. |
| AKD306 | Biblioteca | La biblioteca no existe. `akdlangc --libs` enumera las bibliotecas. |
| AKD307 | Semántica | Declare Int Fcc_MAIN () :: ... ::EFcc, sin parámetros. |
| AKD308 | Numérico | Compruebe el intervalo que admite el tipo numérico. |
| AKD309 | Semántica | BREAK y CONTINUE solo valen dentro de FOR, WHILE o DO. Un SWITCH solo no es un bucle. |
| AKD310 | Semántica | SWITCH acepta Int, Char o ENUM. Use constantes del mismo tipo sin repetir, y DEFAULT opcional al final. |
| AKD311 | Semántica | Declare CONST dentro de la función, con un literal de su propio tipo, y no la cambie después. |
| AKD312 | Semántica | Declare ENUM antes de las funciones, con nombres únicos en el archivo. Los valores solo se comparan con == y != dentro del mismo ENUM. |
| AKD313 | Semántica | Declare STRUCT antes de las funciones, con campos Tipo $VR_NOMBRE; de tipos ya declarados. Lea, compare e imprima los campos, no la estructura entera. Solo LIVE STRUCT acepta ==, NULL, un campo de su propio tipo, Matrix y Vector. |
| AKD314 | Sintaxis | Use ASSERT condición; o ASSERT condición, "mensaje";. El mensaje es un texto literal entre comillas dobles, sin variables ni expresiones. |
| AKD315 | Semántica | Escriba REF en el parámetro y en la llamada: Void Fcc_F(REF Int $VR_X) y Fcc_F(REF $VR_A). El argumento es una variable, un campo o un elemento de array, sin expresión. Un array entero ya se comparte, sin REF. |
| AKD316 | Semántica | Declare FBACK Tipo Nombre(parámetros); antes de las funciones y use Nombre solo en un parámetro. Pase el nombre de una función con la misma firma, sin comillas ni paréntesis. El parámetro solo se puede llamar o reenviar. |
| AKD317 | Módulos | La ruta es relativa a la carpeta de este archivo. Use IMPORT para código común e IMPORT_LIB para un archivo con LIB. Cada archivo importa directamente lo que usa, sin ciclos ni nombres repetidos. |
| AKD318 | Semántica | Declare los miembros de CLASS con PUBLIC, PRIVATE o PROTECTED. El constructor requiere PUBLIC. Use un método público para el acceso externo. |
| AKD319 | Semántica | Escriba List&lt;Tipo>, con un tipo de elemento aceptado. Lea o cambie un elemento cada vez; REF acepta la lista, no el elemento. Fcc_SORT de objetos, ENUM y Bool recibe el nombre de una función Int(Tipo, Tipo). |
| AKD320 | Sintaxis | Cierre TRY con ::ETRY y escriba después CATCH Error $VR_NOMBRE :: ... ::ECATCH. Use THROW con un texto Str para crear un error. |
| AKD321 | Semántica | Escriba Map&lt;Clave, Valor>, con una clave Str, Int, Char, Byte, Bool o ENUM, y recorra List o Map con FOREACH Tipo $VR_NOMBRE IN colección :: ... ::EFOREACH. En un Map, FOREACH da las claves. REF acepta el mapa, no el elemento. |
| AKD900 | Editor | No se pudo ejecutar el compilador. |

## Compilador

Código de salida 1. `{0}` se sustituye por un nombre de su programa. El identificador se encuentra en el campo `id` de `AKD_DIAG`.

| ID | Mensaje |
|---|---|
| C001 | línea {0}: {1} |
| C002 |  (encontrado: {0}) |
| C003 | comentario sin cerrar |
| C004 | literal Char vacío o no válido |
| C005 | escape Char incompleto |
| C006 | escape Char no válido |
| C007 | UTF-8 no válido en Char |
| C008 | se esperaba un único escalar y el cierre de Char |
| C009 | cadena sin cerrar |
| C010 | escape de cadena no válido |
| C011 | literal entero no válido |
| C012 | literal entero fuera de rango |
| C013 | exponente decimal no válido |
| C014 | carácter no reconocido: {0} |
| C015 | etiqueta duplicada |
| C016 | etiqueta sin resolver |
| C017 | se esperaba ';' |
| C018 | se esperaba '{0}' |
| C019 | se esperaba un identificador: {0} |
| C020 | identificador no válido |
| C021 | nombre repetido entre módulos: {0} en {1} y {2} |
| C022 | {0} está en {1}, que importa este archivo |
| C023 | {0} está en {1}; importe "{2}" |
| C024 | {0} está en {1}; importe con IMPORT_LIB "{2}" |
| C025 | REF solo se admite en un parámetro y en su argumento |
| C026 | Void solo se admite como resultado de una función |
| C027 | se esperaba un tipo |
| C028 | FBACK solo se admite como tipo de parámetro |
| C029 | nombre de {0} no válido o reservado: {1} |
| C030 | alias duplicado: {0} |
| C031 | la base de DEFINITION debe ser un tipo declarable o un alias anterior |
| C032 | ENUM duplicado: {0} |
| C033 | valor de ENUM repetido: {0} |
| C034 | valor de ENUM |
| C035 | STRUCT duplicada: {0} |
| C036 | el campo de STRUCT requiere un tipo ya declarado: {0} |
| C037 | el campo de LIVE STRUCT requiere Int, Float, Double, Bool, Byte, Char, Str, ENUM, STRUCT, LIVE STRUCT, Matrix o Vector; recibido {0} |
| C038 | el campo de STRUCT requiere Int, Float, Double, Bool, Byte, Char, Str, ENUM o STRUCT; recibido {0} |
| C039 | campo de STRUCT repetido: {0} |
| C040 | un campo de STRUCT no admite array |
| C041 | un campo de STRUCT no admite valor inicial |
| C042 | límite de 8192 campos por STRUCT superado |
| C043 | STRUCT exige al menos un campo |
| C044 | FBACK duplicado: {0} |
| C045 | parámetro de FBACK repetido: {0} |
| C046 | {0} antes de LIB |
| C047 | una sola LIB por archivo, después de CALL_LIB, IMPORT e IMPORT_LIB y antes de cualquier declaración |
| C048 | CALL_LIB debe ir antes de DEFINITION y de ENUM o STRUCT |
| C049 | {0} debe ir antes de DEFINITION, ENUM, STRUCT, FBACK y las funciones |
| C050 | variable no declarada: {0} |
| C051 | CONST no se puede modificar: {0} |
| C052 | un parámetro FBACK solo se puede llamar o pasar: {0} |
| C053 | límite de memoria local superado |
| C054 | variable duplicada: {0} |
| C055 | el acceso a un campo requiere STRUCT; recibido {0} |
| C056 | campo inexistente en {0}: {1} |
| C057 | pila de metadatos desequilibrada |
| C058 | un identificador $VT_ debe ir en mayúsculas |
| C059 | el índice debe ser Int |
| C060 | la variable no es un array |
| C061 | sobra un índice en el array {0} |
| C062 | Str no admite el byte NUL |
| C063 | tipos incompatibles: se esperaba {0}, recibido {1} |
| C064 | se esperaba una condición numérica |
| C065 | AKSOLVER requiere Int para MaxIter |
| C066 | AKSOLVER requiere el nombre literal de una función Vector(Vector) |
| C067 | {0} requiere el nombre literal de una función Double(Double) |
| C068 | AKSOLVER requiere Int para las iteraciones |
| C069 | AKFLUX requiere Int para las subdivisiones |
| C070 | el parámetro requiere un array {0}, sin índice |
| C071 | un parámetro REF exige REF también en la llamada |
| C072 | REF requiere una variable, un campo o un elemento de array, sin expresión |
| C073 | REF no admite un elemento de Matrix o Vector |
| C074 | REF requiere un elemento del array. El array entero ya se comparte |
| C075 | FBACK requiere el nombre de una función del programa o un parámetro FBACK, sin paréntesis |
| C076 | firma incompatible con {0}: se esperaba {1}, recibido {2} |
| C077 | REF en la llamada exige un parámetro REF |
| C078 | para acceder a un campo del resultado, guárdelo antes en una variable STRUCT |
| C079 | {0} requiere {1}; recibido {2} |
| C080 | Char requiere Int |
| C081 | Int, Float, Double o Byte |
| C082 | Char, Int, Float, Double, Bool, Byte o ENUM |
| C083 | Char, Float, Double, Bool, Byte, Str o ENUM |
| C084 | Int, Float, Double, Bool, Byte o Str |
| C085 | un alias no es un constructor: {0} |
| C086 | Byte requiere Int |
| C087 | el acceso a un campo requiere una variable STRUCT |
| C088 | decimal fuera de rango |
| C089 | decimal no válido |
| C090 | entero fuera de rango |
| C091 | entero no válido |
| C092 | una llamada Void no tiene valor: úsela como instrucción |
| C093 | READLINE requiere una variable Str |
| C094 | función inexistente: {0} |
| C095 | función inexistente: {0}; importe CALL_LIB {1}; |
| C096 | se esperaba una expresión numérica |
| C097 | CONST exige un valor literal {0} |
| C098 | CONST exige un valor literal, sin expresión |
| C099 | CONST requiere Int, Float, Double, Bool, Char, Str o ENUM; recibido {0} |
| C100 | el operador unario requiere un número |
| C101 | operador incompatible con los tipos |
| C102 | el operador % requiere Int |
| C103 | la dimensión debe ser un entero constante |
| C104 | dimensión entre 1 y 8192 |
| C105 | más inicializadores que la dimensión |
| C106 | más inicializadores que filas |
| C107 | más inicializadores que columnas |
| C108 | asignación compuesta no válida en una declaración |
| C109 | asignación compuesta no válida en la inicialización de FOR |
| C110 | la asignación compuesta requiere un destino Int, Float o Double |
| C111 | tamaño de array obligatorio en la declaración |
| C112 | el tamaño del array debe ser mayor que cero |
| C113 | el tamaño del array debe ser Int |
| C114 | un array admite como máximo dos dimensiones |
| C115 | más inicializadores que el tamaño del array |
| C116 | límite de 8192 elementos Matrix/Vector |
| C117 | el array debe tener un tipo numérico |
| C118 | el incremento requiere un número |
| C119 | se esperaba una asignación |
| C120 | {0} fuera de un bucle |
| C121 | ASSERT falló |
| C122 | ASSERT requiere un texto literal como mensaje |
| C123 | CASE requiere un valor de ENUM {0} |
| C124 | CASE requiere una constante Char |
| C125 | CASE requiere una constante Int |
| C126 | SWITCH requiere Int o Char; recibido {0} (también se admite ENUM) |
| C127 | constante CASE repetida |
| C128 | DEFAULT debe ser único e ir al final |
| C129 | se esperaba CASE, DEFAULT o ::ESWITCH |
| C130 | {0} debe ir antes de las funciones |
| C131 | Psh no imprime File ni NULL |
| C132 | Psh no imprime un objeto de biblioteca: {0} |
| C133 | Psh no imprime LIVE STRUCT: {0} |
| C134 | Psh no imprime STRUCT: {0} |
| C135 | Psh no imprime ENUM: {0} |
| C136 | Scn requiere una variable numérica o Char |
| C137 | ret en Void solo admite ';' |
| C138 | ret sin valor requiere una función Void |
| C139 | instrucción no admitida |
| C140 | CONST solo se admite dentro de una función |
| C141 | REF no se aplica a FBACK |
| C142 | REF no se aplica a un array, que ya se comparte |
| C143 | un parámetro array usa [] sin tamaño |
| C144 | el nombre de una función no puede repetir el prefijo Fcc_: {0} |
| C145 | un archivo importado no puede tener Fcc_MAIN |
| C146 | una LIB no puede tener Fcc_MAIN |
| C147 | Int Fcc_MAIN sin argumentos es obligatoria |
| C148 | función duplicada o reservada |
| C149 | nada puede ir después de ::ELIB |
| C150 | tipo C no admitido en el prototipo: {0} |
| C151 | el prototipo C difiere de la declaración: {0} para {1} |
| C152 | prototipo C no válido: {0} |
| C153 | prototipo C no válido o con otra cantidad de parámetros: {0} |
| C154 | una función de biblioteca compilada solo se admite dentro de LIB |
| C155 | tipo no admitido en una función de biblioteca compilada: {0} |
| C156 | se esperaba el nombre de la función compilada entre comillas |
| C157 | LIB sin biblioteca compilada: falta IMPORT_LIB de un archivo .so |
| C158 | función en más de una biblioteca compilada: {0} en {1} y {2} |
| C159 | función ausente en la biblioteca compilada: {0} |
| C160 | resultado {0} obligatorio en todos los caminos |
| C161 | nombre de LIB no válido o reservado: {0} |
| C162 | LIB repetida: {0} en {1} y {2} |
| C163 | biblioteca desconocida |
| C164 | biblioteca compilada inexistente: {0} |
| C165 | bibliotecas compiladas con el mismo nombre: {0} y {1} |
| C166 | biblioteca compilada ilegible: {0} |
| C167 | biblioteca compilada no válida o sin funciones para Linux x86-64: {0} |
| C168 | {0} requiere una ruta relativa entre comillas |
| C169 | biblioteca compilada: use IMPORT_LIB "{0}" en un archivo con LIB |
| C170 | archivo sin LIB: use IMPORT "{0}" |
| C171 | archivo con LIB {0}: use IMPORT_LIB "{1}" |
| C172 | archivo importado inexistente: {0} |
| C173 | archivo importado ilegible: {0} |
| C174 | importación circular: {0}{1} |
| C175 | el nombre importado choca con un CALL_LIB de este archivo: {0} en {1} |
| C176 | IMPORT_LIB de una biblioteca compilada solo se admite en un archivo con LIB |
| C177 | una LIB no es un programa: use IMPORT_LIB en un archivo con Fcc_MAIN |
| C178 | runtime ELF sin segmento disponible |
| C179 | no se pudo crear el ejecutable |
| C180 | no se pudo grabar el archivo o hacerlo ejecutable |
| C181 | akdLang: error: {0} |
| C182 | astronomía: órbitas, coordenadas y distancias |
| C183 | números complejos |
| C184 | conversiones, bases numéricas y bits |
| C185 | hash, HMAC, derivación de claves y AES |
| C186 | lectura y escritura de CSV |
| C187 | SQLite, PostgreSQL, MySQL, MariaDB, MongoDB y Redis |
| C188 | transformada de Fourier |
| C189 | archivos y carpetas |
| C190 | derivada, integral e interpolación |
| C191 | formato de números, dinero y texto |
| C192 | geometría, coordenadas y rotaciones |
| C193 | lectura, escritura y edición de JSON |
| C194 | enteros y fracciones exactos |
| C195 | funciones matemáticas elementales |
| C196 | TCP, UDP, DNS, HTTP y HTTPS |
| C197 | ecuaciones diferenciales ordinarias |
| C198 | fórmulas y constantes físicas |
| C199 | procesamiento de imágenes |
| C200 | probabilidad y combinatoria |
| C201 | números aleatorios |
| C202 | expresiones regulares |
| C203 | señales, ventanas y filtros |
| C204 | raíces y sistemas de ecuaciones |
| C205 | texto Unicode y listas de texto |
| C206 | información del sistema y del proceso |
| C207 | fechas, horas y husos horarios |
| C208 | matrices y vectores |
| C209 | unidades de medida |
| C210 | Uso: akdlang archivo.akdl -o programa \| akdlang exec archivo.akdl \| akdlang --check archivo.akdl \| akdlang --debug archivo.akdl -o programa \| akdlang --help |
| C211 | idioma desconocido: {0}; admitidos:{1} |
| C212 | compila y graba el ejecutable |
| C213 | compila y ejecuta, sin dejar archivos |
| C214 | comprueba hasta el primer error, sin grabar |
| C215 | comprueba y muestra hasta 20 errores |
| C216 | lo mismo, con el texto en la entrada estándar |
| C217 | compila para el depurador de VS Code |
| C218 | enumera las bibliotecas |
| C219 | muestra la versión |
| C220 | muestra esta ayuda |
| C221 | guarda el idioma de los mensajes |
| C222 | muestra el idioma guardado |
| C223 | vuelve al idioma de la instalación |
| C224 | usa el idioma solo en este comando |
| C225 | Comandos: |
| C226 | Idiomas: |
| C227 | Códigos de salida: 0 éxito, 1 error de compilación o de archivo, 2 comando no válido. |
| C228 | Con exec, vale el código del programa, o 128 más el número de la señal que lo terminó. |
| C229 | carpeta personal desconocida: defina HOME |
| C230 | no se pudo grabar la configuración: {0} |
| C231 | no se pudo abrir el archivo fuente |
| C232 | la salida es el archivo fuente |
| C233 | la salida es un archivo importado |
| C234 | no se pudo grabar el mapa de depuración |
| C235 | no se pudo crear la carpeta temporal |
| C236 | no se pudo iniciar el programa |
| C237 | akdLang: compilado en {0} |
| C238 | optimización |
| C239 | estadística |
| C241 | el archivo fuente debe usar la extensión .akdl: {0} |
| C240 | pruebas e informes de calidad |
| C243 | {0} aún no se admite en esta versión |
| C245 | grafía no válida: {0}; use {1} |
| C246 | el atributo de CLASS requiere Int, Float, Double, Bool, Byte, Char, Str, Matrix, Vector, Complex, BigInt, BigRat, ENUM, STRUCT, LIVE STRUCT o CLASS; recibido {0} |
| C247 | atributo de CLASS repetido: {0} |
| C248 | un atributo de CLASS no admite array |
| C249 | un atributo de CLASS no admite valor inicial |
| C250 | límite de 8192 atributos por CLASS superado |
| C251 | CLASS duplicada: {0} |
| C252 | CLASS sin cierre: {0}; se esperaba ::ECLASS |
| C255 | un atributo de CLASS exige PUBLIC / PRIVATE / PROTECTED |
| C257 | no se admite una declaración dentro de CLASS: {0} |
| C258 | el nombre de una CLASS no es un valor: {0}; use NEW para crear el objeto |
| C259 | la CLASS debe declararse antes de este uso: {0} |
| C260 | atributo inexistente en {0}: {1} |
| C261 | el acceso a un atributo requiere una variable |
| C262 | NEW requiere una CLASS; recibido {0} |
| C263 | NEW requiere paréntesis: NEW {0}() |
| C265 | Psh no imprime un objeto de CLASS: {0} |
| C266 | el objeto creado por NEW debe guardarse: {0} |
| C267 | this solo en un método o constructor de CLASS |
| C268 | {0} solo al inicio de un miembro de CLASS |
| C269 | el constructor de CLASS no tiene retorno: {0} |
| C270 | un método de CLASS exige PUBLIC / PRIVATE / PROTECTED: {0} |
| C271 | Fcc_MAIN no puede ser un método de CLASS |
| C272 | CLASS acepta un solo constructor: {0} |
| C273 | método de CLASS repetido: {0} |
| C274 | CLASS exige al menos un atributo, método o constructor |
| C275 | this no se puede modificar |
| C276 | FBACK requiere un método sin paréntesis: {0} |
| C277 | la llamada a un método requiere un objeto de CLASS; recibido {0} |
| C278 | método inexistente en {0}: {1} |
| C279 | la llamada a un método requiere una variable o this |
| C280 | EXTENDS requiere una CLASS, se recibió {0} |
| C281 | la CLASS base debe declararse antes: {0} |
| C282 | una CLASS admite una sola base: {0} |
| C283 | el atributo ya existe en la base {0}: {1} |
| C284 | el método ya existe en la base {0}: {1} |
| C285 | SUPER solo en el constructor de una CLASS con EXTENDS |
| C286 | SUPER debe ser la primera instrucción del constructor |
| C287 | el constructor de la base {0} exige argumentos: use SUPER(...) en el constructor de {1} |
| C288 | EXTENDS solo después del nombre de una CLASS |
| C289 | el método {0} ya existe en la base {1}: {2}; use OVRD |
| C290 | OVRD sin método VIRT o ABSTRACT en la base: {0} |
| C291 | la firma de OVRD es distinta de la de la base {0}: {1} |
| C292 | método FINAL en la clase {0}: {1} |
| C293 | una CLASS FINAL no admite EXTENDS: {0} |
| C294 | una CLASS ABSTRACT no admite NEW: {0} |
| C295 | CLASS {0} necesita OVRD para el método ABSTRACT de {1}: {2} |
| C296 | un método ABSTRACT exige una ABSTRACT CLASS: {0} |
| C297 | un método ABSTRACT no tiene cuerpo: {0} |
| C298 | {0} solo en un método de CLASS |
| C299 | {0} solo en una CLASS o en un método de CLASS |
| C300 | FINAL en un método exige OVRD: {0} |
| C301 | combinación de modificadores no válida: {0} |
| C302 | un método ABSTRACT no puede llamarse con SUPER: {0} |
| C303 | SUPER.Fcc_ solo en una CLASS con EXTENDS |
| C304 | SUPER no da acceso a atributos; use this |
| C305 | Fcc_MAIN no puede declararse dentro de NAMESPACE |
| C306 | las funciones nativas dentro de NAMESPACE aún no son compatibles |
| C313 | el constructor de CLASS requiere PUBLIC |
| C314 | OVRD no puede reducir la visibilidad: {0} |
| C307 | acceso denegado al miembro {0}: {1}.{2} |
| C308 | IMPL requiere una INTF anterior y no repetida: {0} |
| C309 | INTF requiere la firma de un método público |
| C310 | NEW no admite INTF: {0} |
| C311 | {0} requiere un método público para {1} |
| C312 | firma incompatible con {0} |
| C315 | anidamiento por encima del límite de {0} niveles |
| C316 | REF no acepta un elemento de {0} |
| C317 | un elemento de {0} no se acepta aquí; use una variable |
| C318 | Psh no imprime List: {0} |
| C319 | List requiere Int, Float, Double, Bool, Byte, Char, Str, ENUM, CLASS o LIVE STRUCT, recibido {0} |
| C320 | índice de más para {0} |
| C321 | Fcc_SORT de {0} requiere una función de comparación: Int Fcc_X({1}, {1}) |
| C322 | List requiere el tipo de sus elementos: List&lt;Int> |
| C323 | TRY requiere CATCH Error $VR_NOMBRE :: después de ::ETRY |
| C324 | CATCH solo una vez, después de ::ETRY |
| C325 | Map requiere una clave Str, Int, Char, Byte, Bool o ENUM, recibido {0} |
| C326 | Map requiere un valor Int, Float, Double, Bool, Byte, Char, Str, ENUM, CLASS o LIVE STRUCT, recibido {0} |
| C327 | Map requiere los tipos de la clave y del valor: Map&lt;Str, Int> |
| C328 | Psh no imprime Map: {0} |
| C329 | FOREACH requiere List o Map, recibido {0} |
| C330 | FOREACH requiere Tipo $VR_NOMBRE IN colección |

## Programa en ejecución y bibliotecas

Código de salida 2 cuando el mensaje detiene el programa. Los demás son devueltos por funciones como `Fcc_FILEERR()`. Los especificadores como `%s` y `%d` se sustituyen por valores.

| ID | Mensaje |
|---|---|
| R001 | ASSERT falló |
| R002 | límite de metadatos del GC |
| R003 | memoria del GC insuficiente |
| R004 | pila del GC no válida |
| R005 | la depuración requiere el adaptador akdLang en VS Code |
| R006 | metadatos de depuración no válidos |
| R007 | conversión a Int fuera de rango |
| R008 | operador no válido |
| R009 | división Int por cero |
| R010 | desbordamiento Int |
| R011 | operador Int no válido |
| R012 | exponente Int negativo; use Double |
| R013 | Byte fuera del rango 0..255 |
| R014 | límite de memoria LIVE STRUCT superado |
| R015 | acceso a un campo de LIVE STRUCT NULL: %.255s |
| R016 | índice de array fuera de los límites |
| R017 | tamaño de array menor que 1 |
| R018 | límite de memoria de arrays superado |
| R019 | array no inicializado |
| R020 | más inicializadores que el tamaño del array |
| R021 | límite de memoria Str superado |
| R022 | FILE contiene un byte NUL; solo texto |
| R023 | Char fuera del dominio Unicode |
| R024 | Char NUL no representable en Str |
| R025 | fallo en la salida Char |
| R026 | error de lectura en Scn Char |
| R027 | UTF-8 truncado en Scn Char |
| R028 | EOF en Scn Char |
| R029 | UTF-8 no válido en Scn Char |
| R030 | Str demasiado larga |
| R031 | File nulo o cerrado |
| R032 | memoria insuficiente |
| R033 | el archivo supera el límite de Str |
| R034 | error de lectura |
| R035 | error de escritura FILE |
| R036 | operación FILE no válida |
| R037 | la línea supera el límite de Str |
| R038 | texto decimal no válido |
| R039 | texto Int no válido |
| R040 | texto decimal fuera de rango |
| R041 | texto Int fuera de rango |
| R042 | error de escritura |
| R043 | falta la entrada |
| R044 | entrada demasiado larga |
| R045 | entrada Int no válida |
| R046 | entrada decimal no válida |
| R047 | profundidad superada |
| R048 | no se pudieron guardar los indicadores numéricos |
| R049 | no se pudieron restaurar los indicadores numéricos |
| R050 | no se pudo aislar el underflow de la operación |
| R051 | no se pudo restaurar el underflow de la operación |
| R052 | callback sin contexto |
| R053 | no se pudo aislar el underflow |
| R054 | no se pudo restaurar el underflow |
| R055 | límite de evaluaciones |
| R056 | muestra no finita |
| R057 | underflow en la muestra |
| R058 | paso no válido |
| R059 | derivada nula o mal condicionada |
| R060 | divergencia por desbordamiento |
| R061 | underflow en el paso |
| R062 | estancamiento |
| R063 | divergencia cíclica |
| R064 | divergencia del residuo |
| R065 | sin convergencia |
| R066 | intervalo no válido |
| R067 | intervalo sin cambio de signo |
| R068 | estancamiento de la bisección |
| R069 | estimaciones iguales |
| R070 | denominador de la secante nulo o mal condicionado |
| R071 | estancamiento de la secante |
| R072 | tolerancia no válida |
| R073 | parámetro no finito |
| R074 | límite de iteraciones no válido |
| R075 | subdivisiones no válidas |
| R076 | malla sin resolución |
| R077 | resultado fuera de rango |
| R078 | underflow en AKFLUX (ABI sin metadatos) |
| R079 | función matemática no válida |
| R080 | Matrix/Vector no inicializado |
| R081 | dimensión Matrix/Vector no válida |
| R082 | límite de memoria AKTRIX superado |
| R083 | índice Matrix/Vector fuera de los límites |
| R084 | memoria de metadatos insuficiente |
| R085 | underflow en una dependencia numérica |
| R086 | celda sin propietario |
| R087 | dimensiones AKTRIX incompatibles |
| R088 | AKTRIX requiere una matriz cuadrada |
| R089 | memoria AKTRIX insuficiente |
| R090 | AKTRIX requiere valores finitos |
| R091 | resultado AKTRIX no finito |
| R092 | matriz singular |
| R093 | matriz numéricamente singular (pivote próximo a cero) |
| R094 | matriz singular, sistema incompatible |
| R095 | matriz singular, sistema indeterminado (infinitas soluciones) |
| R096 | solución fuera del rango Double |
| R097 | residuo excesivo |
| R098 | dimensiones incompatibles |
| R099 | sistema numéricamente incompatible |
| R100 | sistema numéricamente indeterminado, variable libre [%zu] |
| R101 | Gauss-Jordan fuera del rango numérico |
| R102 | el producto vectorial requiere 3 elementos |
| R103 | operación AKTRIX no válida |
| R104 | AKSTAT/AKRAND requiere valores finitos |
| R105 | resultado científico no finito |
| R106 | percentil fuera de 0..100 |
| R107 | cuartil fuera de 0..4 |
| R108 | la media requiere valores positivos |
| R109 | la muestra requiere al menos 2 valores |
| R110 | correlación indefinida |
| R111 | regresión indefinida |
| R112 | operación AKSTAT no válida |
| R113 | intervalo aleatorio no válido |
| R114 | parámetros normales no válidos |
| R115 | operación AKRAND no válida |
| R116 | el factorial requiere n >= 0 |
| R117 | la combinatoria requiere 0 &lt;= k &lt;= n |
| R118 | parámetros binomiales no válidos |
| R119 | parámetros de Poisson no válidos |
| R120 | parámetros gaussianos no válidos |
| R121 | operación AKPROB no válida |
| R122 | tipo del GC no válido |
| R123 | límite de objetos AKMAG/AKCOMPLEX superado |
| R124 | Complex no inicializado |
| R125 | BigInt no inicializado |
| R126 | BigRat no inicializado |
| R127 | resultado Complex no finito |
| R128 | límite de precisión AKMAG superado |
| R129 | división AKMAG por cero |
| R130 | literal BigInt no válido o demasiado largo |
| R131 | literal BigRat no válido o demasiado largo |
| R132 | literal BigRat no válido |
| R133 | decimales AKMAG entre 0 y 4096 |
| R134 | valor AKMAG/AKCOMPLEX no inicializado |
| R135 | tipo AKMAG no válido |
| R136 | división Complex por cero |
| R137 | logaritmo Complex de cero |
| R138 | operación AKCOMPLEX no válida |
| R139 | factorial AKMAG fuera de los límites 0 a 2000 |
| R140 | exponente BigInt fuera de los límites |
| R141 | operación BigInt no válida |
| R142 | operación BigRat no válida |
| R143 | dimensión LU no válida |
| R144 | tamaño LU no válido |
| R145 | alineación LU no válida |
| R146 | LU fuera del rango Double |
| R147 | factorización LU no válida |
| R148 | permutación LU modificada |
| R149 | factores LU modificados |
| R150 | LU requiere valores finitos |
| R151 | matriz singular en LU |
| R152 | matriz numéricamente singular en LU |
| R153 | reconstrucción LU imprecisa |
| R154 | dimensiones LU incompatibles |
| R155 | determinante fuera del rango Double |
| R156 | operación LU no válida |
| R157 | requiere coeficientes finitos |
| R158 | diagonal nula |
| R159 | diagonal numéricamente insegura |
| R160 | requiere vectores finitos |
| R161 | desbordamiento o divergencia |
| R162 | estancamiento sin convergencia |
| R163 | oscilación de período dos |
| R164 | sin convergencia en MaxIter |
| R165 | dimensiones Gauss-Seidel incompatibles |
| R166 | dimensiones Jacobi incompatibles |
| R167 | requiere una tolerancia positiva finita |
| R168 | requiere MaxIter positivo |
| R169 | límite de memoria Gauss-Seidel superado |
| R170 | límite de memoria Jacobi superado |
| R171 | resultado Vector no válido o de dimensión incorrecta |
| R172 | dimensión incorrecta en el callback |
| R173 | el callback modificó la entrada |
| R174 | componente no finita en el callback |
| R175 | posible underflow en el callback |
| R176 | perturbación fuera del rango Double |
| R177 | perturbaciones indistinguibles |
| R178 | derivada no finita |
| R179 | jacobiana singular o diferencias sin resolución |
| R180 | la dimensión de X0 debe estar entre 1 y 90 |
| R181 | se requiere una tolerancia positiva finita |
| R182 | MaxIter debe ser positivo |
| R183 | memoria insuficiente para Newton |
| R184 | X0 no finito |
| R185 | jacobiana singular o numéricamente insegura |
| R186 | residuo excesivo al resolver la jacobiana |
| R187 | desbordamiento en la actualización de Newton |
| R188 | underflow en la actualización de Newton |
| R189 | Newton: estancamiento sin convergencia |
| R190 | Newton: oscilación de período dos |
| R191 | Newton: sin convergencia en MaxIter |
| R192 | al menos dos puntos |
| R193 | la consulta requiere un valor finito |
| R194 | los datos deben ser finitos |
| R195 | X debe ser estrictamente creciente |
| R196 | consulta fuera del intervalo |
| R197 | underflow en la interpolación |
| R198 | límite de puntos de Lagrange superado |
| R199 | nodos repetidos en Lagrange |
| R200 | resultado fuera del rango numérico de Lagrange |
| R201 | límite de precisión de Lagrange superado |
| R202 | underflow en Lagrange |
| R203 | biblioteca no encontrada |
| R204 | no se pudo cargar la biblioteca |
| R205 | memoria insuficiente para la biblioteca |
| R206 | función ausente en la biblioteca |
| R207 | la función de biblioteca devolvió una Str nula: %s |
| R208 | valor fuera del int de 32 bits de C: %s |
| R209 | cuerpo desconocido: %.40s |
| R210 | el Sol no tiene órbita en la tabla |
| R211 | se requiere un desplazamiento al rojo mayor que -1 |
| R212 | radio fuera de la órbita |
| R213 | se requiere un semieje positivo y una excentricidad entre 0 y 1 |
| R214 | se requieren períodos positivos y diferentes |
| R215 | valores fuera del dominio |
| R216 | se requiere una excentricidad entre 0 y 1 |
| R217 | se requiere un período positivo |
| R218 | se requieren una órbita elíptica y un GM positivo |
| R219 | estado orbital degenerado |
| R220 | se requiere una órbita elíptica |
| R221 | latitud o declinación fuera de -PI/2 a PI/2 |
| R222 | hora, minuto o segundo no válido |
| R223 | minuto o segundo de arco no válido |
| R224 | base numérica entre 2 y 36 |
| R225 | texto Int no válido para la base |
| R226 | cantidad de dígitos entre 0 y 64 |
| R227 | texto Bool no válido |
| R228 | límites invertidos |
| R229 | dígitos significativos entre 0 y 17 |
| R230 | fallo en la operación de OpenSSL |
| R231 | AKCRYPTO requiere texto hexadecimal con una cantidad par de dígitos |
| R232 | clave vacía |
| R233 | cantidad de bytes entre 1 y 1024 |
| R234 | iteraciones entre 1 y 100000000 |
| R235 | parámetros scrypt no válidos |
| R236 | scrypt por encima de 256 MiB |
| R237 | clave AES de 16 o 32 bytes |
| R238 | texto cifrado mal formado |
| R239 | el contenido tiene un byte NUL y no cabe en Str |
| R240 | autenticación fallida: clave, datos o contexto incorrectos |
| R241 | límite de memoria de objetos de biblioteca superado |
| R242 | el separador CSV requiere un carácter ASCII, excepto comillas y fin de línea |
| R243 | el archivo contiene un byte NUL |
| R244 | documento vacío |
| R245 | comillas sin cerrar |
| R246 | texto después de las comillas |
| R247 | comillas en medio del campo |
| R248 | cantidad de columnas diferente |
| R249 | línea %zu: %s |
| R250 | celda CSV fuera de los límites |
| R251 | cantidad de columnas CSV entre 1 y 16384 |
| R252 | columna CSV fuera de los límites |
| R253 | celda CSV no numérica: línea %lu, columna %lu |
| R254 | CSV sin filas |
| R255 | fallo sin descripción del cliente de la base de datos |
| R256 | base de datos: sqlite, postgresql, mysql, mariadb, mongodb o redis |
| R257 | conexión de base de datos cerrada |
| R258 | texto de conexión no válido: se esperaba nombre=valor |
| R259 | texto de conexión no válido: comillas sin cerrar |
| R260 | opción de conexión desconocida; admitidas:%s |
| R261 | puerto de conexión no válido |
| R262 | tiempo límite rechazado |
| R263 | dirección MongoDB no válida: se esperaba mongodb://servidor:puerto/base |
| R264 | tiempo límite entre 1 y 86400000 milisegundos |
| R265 | la base de datos devolvió texto con NUL o fuera de UTF-8 |
| R266 | contenido binario demasiado grande |
| R267 | comando SQL vacío |
| R268 | solo un comando SQL por llamada |
| R269 | la cantidad de parámetros difiere del comando SQL |
| R270 | tiempo límite superado |
| R271 | demasiados parámetros |
| R272 | COPY no se admite |
| R273 | transacción deshecha por un error anterior |
| R274 | contenido truncado |
| R275 | MongoDB y Redis usan Fcc_DBCOMMAND |
| R276 | respuesta Redis no admitida |
| R277 | un comando Redis no admite NULL |
| R278 | comando Redis vacío |
| R279 | escritura rechazada por MongoDB |
| R280 | respuesta MongoDB no válida |
| R281 | Fcc_DBCOMMAND atiende MongoDB y Redis; para SQL use Fcc_DBQUERY o Fcc_DBEXEC |
| R282 | transacción cancelada: cambió una clave observada |
| R283 | ya hay una transacción abierta |
| R284 | no hay ninguna transacción abierta |
| R285 | celda del resultado fuera de los límites |
| R286 | columna del resultado fuera de los límites |
| R287 | la celda del resultado es NULL |
| R288 | la celda del resultado no es entera |
| R289 | la celda del resultado no es numérica |
| R290 | se requiere un Vector |
| R291 | el espectro requiere una Matrix de dos columnas |
| R292 | límite de 4096 muestras superado |
| R293 | el espectro no es de una señal real; use Fcc_IFFT |
| R294 | cantidad o frecuencia de muestreo no válida |
| R295 | frecuencia fuera del espectro |
| R296 | permiso entre 0 y 511 (0777 en octal) |
| R297 | modo de archivo: r, w, a, r+, w+ o a+ |
| R298 | cantidad de bytes mayor que el array |
| R299 | posición de archivo negativa |
| R300 | decimales entre 0 y 100 |
| R301 | el relleno requiere un carácter |
| R302 | ancho de campo no válido |
| R303 | cantidad de dígitos entre 0 y 200 |
| R304 | se requiere un Vector de %zu coordenadas |
| R305 | se requiere un Vector de %zu a %zu coordenadas |
| R306 | puntos de dimensiones diferentes |
| R307 | dirección nula o fuera de rango |
| R308 | los puntos alineados no definen un plano |
| R309 | plano con normal nula |
| R310 | recta paralela al plano |
| R311 | rectas paralelas |
| R312 | radio negativo |
| R313 | la recta no corta la circunferencia o esfera |
| R314 | radio o ángulo no válido |
| R315 | semieje negativo |
| R316 | medida negativa |
| R317 | los lados no forman un triángulo |
| R318 | el polígono requiere una Matrix de al menos 3 filas y 2 columnas |
| R319 | polígono sin área |
| R320 | radio del tubo entre 0 y el radio mayor |
| R321 | se requiere una Matrix 3x3 |
| R322 | dimensiones de la transformación y del punto incompatibles |
| R323 | punto en el infinito |
| R324 | cuaternión nulo |
| R325 | escape \u no válido |
| R326 | texto sin cerrar |
| R327 | carácter de control en el texto |
| R328 | UTF-8 no válido |
| R329 | escape de texto no válido |
| R330 | par sustituto Unicode incompleto |
| R331 | par sustituto Unicode no válido |
| R332 | carácter NUL no representable en Str |
| R333 | número no válido |
| R334 | número con cero a la izquierda |
| R335 | número fuera del rango de Double |
| R336 | se esperaba un valor |
| R337 | límite de 256 niveles superado |
| R338 | se esperaba un nombre de propiedad |
| R339 | se esperaba ':' |
| R340 | se esperaba ',' o ']' |
| R341 | se esperaba ',' o '}' |
| R342 | contenido después del documento |
| R343 | línea %zu, columna %zu: %s |
| R344 | Json de tipo %s; se esperaba %s |
| R345 | límite de 256 niveles de Json superado |
| R346 | Json requiere texto UTF-8 válido |
| R347 | sangría de Json entre 1 y 16 |
| R348 | Json sin elementos: se esperaba array u object |
| R349 | índice Json fuera de los límites |
| R350 | la ruta Json debe estar vacía o empezar por / |
| R351 | ruta Json no válida después de ~ |
| R352 | Socket cerrado |
| R353 | la operación requiere una conexión TCP |
| R354 | puerto fuera de los límites |
| R355 | la operación requiere un servidor TCP |
| R356 | cantidad de bytes entre 1 y 16777216 |
| R357 | límite de texto a partir de 4 bytes |
| R358 | los datos tienen un byte NUL: use Fcc_NETRECVBYTES |
| R359 | conexión cerrada en medio de un carácter |
| R360 | línea por encima del límite |
| R361 | cantidad de bytes por encima del array |
| R362 | byte fuera de 0 a 255 |
| R363 | la operación requiere un Socket UDP |
| R364 | %s: dirección de otra familia IP |
| R365 | el datagrama tiene un byte NUL |
| R366 | método HTTP: GET, POST, PUT, PATCH, DELETE, HEAD u OPTIONS |
| R367 | el encabezado HTTP requiere texto |
| R368 | encabezado HTTP no válido |
| R369 | opción rechazada por libcurl |
| R370 | respuesta por encima del límite de %ld bytes |
| R371 | el cuerpo HTTP tiene un byte NUL: use Fcc_HTTPSAVE |
| R372 | límite HTTP entre 1 y 134217728 bytes |
| R373 | redirecciones entre 0 y 20 |
| R374 | la función devolvió una dimensión diferente de la del estado |
| R375 | la función devolvió un valor no finito |
| R376 | la solución salió del rango de Double |
| R377 | intervalo fuera de Double |
| R378 | se requiere un estado inicial de 1 a 1000 componentes |
| R379 | paso menor que la precisión de T |
| R380 | cantidad de pasos entre 1 y 10000000 |
| R381 | la trayectoria requiere instantes diferentes |
| R382 | se requiere una tolerancia entre 1e-14 y 1 |
| R383 | límite de pasos alcanzado antes del fin del intervalo |
| R384 | paso menor que la precisión de T; el problema puede ser rígido o singular |
| R385 | límite de iteraciones entre 1 y 10000000 |
| R386 | gradiente de dimensión diferente de la del punto |
| R387 | gradiente no finito |
| R388 | se requiere un Vector inicial de 1 a 100 componentes |
| R389 | se requiere un intervalo creciente |
| R390 | convergió |
| R391 | límite de iteraciones alcanzado |
| R392 | no se encontró una dirección de descenso |
| R393 | sin reducción del valor con la precisión disponible |
| R394 | no se ejecutó ninguna búsqueda |
| R395 | constante desconocida: %.40s |
| R396 | el móvil se detiene antes de este desplazamiento |
| R397 | velocidad, ángulo o gravedad no válidos |
| R398 | masa negativa |
| R399 | coeficiente o fuerza normal negativos |
| R400 | ángulo, rozamiento o gravedad no válidos |
| R401 | constante elástica negativa |
| R402 | densidad, coeficiente o área negativos |
| R403 | se requieren valores positivos |
| R404 | se requieren masas positivas |
| R405 | se requiere un tiempo positivo |
| R406 | masas o distancia no válidas |
| R407 | masa o distancia no válida |
| R408 | se requiere un radio positivo |
| R409 | se requieren masa y constante elástica positivas |
| R410 | se requieren longitud y gravedad positivas |
| R411 | densidad o profundidad negativa |
| R412 | densidad o volumen negativo |
| R413 | cantidad, temperatura o volumen no válidos |
| R414 | masa o calor específico negativo |
| R415 | longitud negativa |
| R416 | temperaturas absolutas no válidas |
| R417 | conductividad, área o espesor no válido |
| R418 | emisividad, área o temperatura no válida |
| R419 | temperatura o masa molar no válida |
| R420 | presión, volúmenes o exponente no válidos |
| R421 | cantidad, temperatura o volúmenes no válidos |
| R422 | se requiere una temperatura absoluta positiva |
| R423 | se requiere una distancia positiva |
| R424 | resistencia negativa |
| R425 | capacitancia negativa |
| R426 | permitividad relativa, área o distancia no válida |
| R427 | resistencia, capacitancia o tiempo no válido |
| R428 | densidad de espiras negativa |
| R429 | espiras o tiempo no válido |
| R430 | frecuencia negativa |
| R431 | se requieren velocidad y frecuencia positivas |
| R432 | se requiere una velocidad menor que la de la luz |
| R433 | dimensiones de imagen fuera de los límites |
| R434 | encabezado PPM o PGM no válido, o canal distinto de 8 bits |
| R435 | archivo PPM o PGM incompleto |
| R436 | encabezado BMP no válido |
| R437 | solo BMP de 24 o 32 bits sin compresión |
| R438 | archivo BMP incompleto |
| R439 | formato no reconocido: use PNG, JPEG, BMP, PPM o PGM |
| R440 | extensión no reconocida: use .png, .jpg, .bmp o .ppm |
| R441 | dimensiones entre 1 y 32768, con un máximo de 67108864 píxeles |
| R442 | píxel fuera de la imagen |
| R443 | color fuera de 0xRRGGBBAA |
| R444 | canal fuera de 0 a 255 |
| R445 | canal entre 0 y 3 |
| R446 | contraste negativo |
| R447 | recorte fuera de la imagen |
| R448 | se requiere un núcleo de dimensiones impares hasta 63 |
| R449 | desviación del desenfoque entre 0 y 10 |
| R450 | expresión de más de 65536 bytes |
| R451 | posición %zu: %s |
| R452 | expresión regular no válida: %s |
| R453 | límite de procesamiento superado |
| R454 | cantidad de muestras entre 1 y 8192 |
| R455 | se requiere una frecuencia de muestreo positiva |
| R456 | una señal nula no se puede normalizar |
| R457 | convolución por encima de 8192 muestras |
| R458 | ventana rect, hann, hamming o blackman |
| R459 | cantidad impar de coeficientes entre 3 y 8191 |
| R460 | corte entre 0 y la mitad de la frecuencia de muestreo |
| R461 | se requiere una banda creciente |
| R462 | primer coeficiente A nulo |
| R463 | se requiere un factor Q positivo |
| R464 | se requiere una Matrix 2x3 de coeficientes |
| R465 | se requiere una ventana impar entre 1 y 8191 |
| R466 | factor entre 1 y el tamaño de la señal |
| R467 | índice StrList fuera de los límites |
| R468 | texto UTF-8 no válido |
| R469 | posición de texto fuera de los límites |
| R470 | cantidad de caracteres negativa |
| R471 | texto buscado vacío |
| R472 | cantidad de repeticiones negativa |
| R473 | nombre de variable de entorno no válido |
| R474 | argumentos del programa no disponibles |
| R475 | argumento del programa fuera de los límites |
| R476 | reloj del sistema no disponible |
| R477 | año entre 1 y 9999 |
| R478 | mes entre 1 y 12 |
| R479 | instante fuera de los años 1 a 9999 |
| R480 | fecha fuera de rango |
| R481 | día no válido para el mes |
| R482 | hora no válida |
| R483 | hora local inexistente |
| R484 | parte de fecha: year, month, day, hour, minute, second, weekday o yearday |
| R485 | el formato de fecha admite %Y %m %d %H %M %S %j %w %z y %% |
| R486 | la lectura de fecha admite %Y %m %d %H %M %S %z y %% |
| R487 | fecha no válida para el formato |
| R488 | tiempo de espera negativo |
| R489 | unidad no válida: %.80s |
| R490 | exponente no válido: %.80s |
| R491 | unidad desconocida: %s |
| R492 | degC y degF no pueden formar parte de una unidad compuesta; use K o degR |
| R493 | unidad fuera de rango: %.80s |
| R494 | %.80s y %.80s miden magnitudes diferentes |
| R495 | temperatura por debajo del cero absoluto |
| R496 | %s nulo o no inicializado |
| R497 | objeto de biblioteca no válido |
| R498 | %s requiere valores finitos |
| R499 | resultado %s no finito |
| R500 | componente del sistema ausente: %.*s; instale el paquete %s |
| R501 | versión incompatible de %.*s: falta %s |
| R502 | texto inválido o demasiado largo |
| R503 | límite de casos superado |
| R504 | nombre de caso duplicado |
| R505 | límite de memoria de objetos superado |
| R506 | acceso a un atributo de un objeto NULL: %.255s |
| R507 | llamada a un método de un objeto NULL: %.255s |
| R508 | Fcc_SIGN no acepta NaN |
| R509 | %s requiere un número mayor que cero |
| R510 | %s: array menor que los %lu resultados |
| R511 | Fcc_PRIMES acepta hasta %d números por llamada |
| R512 | Fcc_ISQRT requiere un número no negativo |
| R513 | Fcc_MODPOW requiere un exponente no negativo y un módulo mayor que cero |
| R514 | Fcc_MODINV requiere un módulo mayor que 1 |
| R515 | Fcc_MODINV requiere números coprimos |
| R516 | %s requiere un número no negativo |
| R517 | Fcc_BIGMODPOW requiere un exponente no negativo y un módulo mayor que cero |
| R518 | Fcc_BIGMODINV requiere un módulo mayor que 1 |
| R519 | Fcc_BIGMODINV requiere números coprimos |
| R520 | AKDLANG_MEMORY requiere MiB entre 1 y 1048576 |
| R521 | List no inicializada |
| R522 | una List no se puede usar durante Fcc_SORT |
| R523 | índice de List fuera de los límites |
| R524 | límite de memoria de List excedido |
| R525 | Map no inicializado |
| R526 | clave ausente en Map: %.255s |
| R527 | límite de memoria de Map excedido |
| R528 | colección modificada durante FOREACH |
