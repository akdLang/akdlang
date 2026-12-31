# Erros e mensagens

[🇺🇸 English](../en/errors.md) · [🇧🇷 Português (Brasil)](../pt-BR/errors.md) · [🇪🇸 Español](../es-ES/errors.md) · [🇫🇷 Français](../fr-FR/errors.md) · [🇩🇪 Deutsch](../de-DE/errors.md) · [🇯🇵 日本語](../ja-JP/errors.md) · [🇨🇳 简体中文](../zh-CN/errors.md)

Esta página é gerada a partir dos catálogos de mensagens.

## Códigos do editor

A extensão agrupa os erros de compilação nestes códigos.

| Código | Grupo | O que fazer |
|---|---|---|
| AKD101 | Léxico | Use :: para abrir e fechar blocos; por exemplo, ::EFcc. |
| AKD102 | Léxico | Feche o texto com aspas duplas antes do fim da linha. |
| AKD103 | Léxico | Escapes permitidos: \n, \L, \t, \" e \\. |
| AKD104 | Léxico | Use um expoente com dígitos, por exemplo 1.2e-3. |
| AKD105 | Léxico | Use 0x com dígitos hexadecimais ou 0b com 0 e 1, sem separadores nem sufixos. |
| AKD106 | Léxico | A magnitude máxima do literal Int é 0x7FFFFFFFFFFFFFFF. O sinal é um operador separado. |
| AKD107 | Léxico | Feche o comentário com */. Comentários de bloco não aninham. |
| AKD199 | Compilação | Qualquer outro erro de compilação. |
| AKD201 | Sintaxe | Falta um elemento esperado pela gramática. A mensagem o identifica. |
| AKD202 | Sintaxe | O prefixo Fcc_ é exclusivo da linguagem. Escolha outro nome depois dele, por exemplo Fcc_SOMAR. |
| AKD203 | Sintaxe | Verifique palavras-chave, operadores e delimitadores; a akdLang diferencia maiúsculas e minúsculas. |
| AKD301 | Semântica | Declare a variável antes do uso e confira sua grafia e seu prefixo. |
| AKD302 | Semântica | Use um nome diferente ou remova a declaração repetida. |
| AKD303 | Semântica | Importe a biblioteca indicada no início do arquivo. |
| AKD304 | Tipos | Use Tipo(valor) com um dos tipos de origem indicados. Um valor que já tem o tipo não precisa de conversão. |
| AKD305 | Dimensões | Use tamanhos positivos e confira a quantidade de inicializadores. Array aceita expressão Int e até duas dimensões. Matrix e Vector exigem literais, até 8192 elementos. Em parâmetros, use [] ou [][]. |
| AKD306 | Biblioteca | A biblioteca não existe. `akdlangc --libs` lista as bibliotecas. |
| AKD307 | Semântica | Declare Int Fcc_MAIN () :: ... ::EFcc, sem parâmetros. |
| AKD308 | Numérico | Confira o intervalo representável pelo tipo numérico. |
| AKD309 | Semântica | BREAK e CONTINUE só valem dentro de FOR, WHILE ou DO. Um SWITCH sozinho não é um laço. |
| AKD310 | Semântica | SWITCH aceita Int, Char ou ENUM. Use constantes do mesmo tipo sem repetição, e DEFAULT opcional por último. |
| AKD311 | Semântica | Declare CONST dentro da função, com um literal do próprio tipo, e não a altere depois. |
| AKD312 | Semântica | Declare ENUM antes das funções, com nomes únicos no arquivo. Os valores só se comparam com == e != dentro do mesmo ENUM. |
| AKD313 | Semântica | Declare STRUCT antes das funções, com campos Tipo $VR_NOME; de tipos já declarados. Leia, compare e imprima os campos, não a estrutura inteira. Só LIVE STRUCT aceita ==, NULL, campo do próprio tipo, Matrix e Vector. |
| AKD314 | Sintaxe | Use ASSERT condição; ou ASSERT condição, "mensagem";. A mensagem é um texto literal entre aspas duplas, sem variável nem expressão. |
| AKD315 | Semântica | Escreva REF no parâmetro e na chamada: Void Fcc_F(REF Int $VR_X) e Fcc_F(REF $VR_A). O argumento é uma variável, um campo ou um elemento de array, sem expressão. Array inteiro já é compartilhado, sem REF. |
| AKD316 | Semântica | Declare FBACK Tipo Nome(parâmetros); antes das funções e use Nome só em parâmetro. Passe o nome de uma função de mesma assinatura, sem aspas nem parênteses. O parâmetro só pode ser chamado ou repassado. |
| AKD317 | Módulos | O caminho é relativo à pasta deste arquivo. Use IMPORT para fonte comum e IMPORT_LIB para arquivo com LIB. Cada arquivo importa diretamente o que usa, sem ciclos nem nomes repetidos. |
| AKD318 | Semântica | Declare os membros da CLASS com PUBLIC, PRIVATE ou PROTECTED. O construtor exige PUBLIC. Confira a classe que declarou o membro e use um método público para acesso externo. |
| AKD319 | Semântica | Escreva List&lt;Tipo>, com um tipo de item aceito. Leia ou troque um item por vez; REF aceita a lista, não o item. Fcc_SORT de objetos, ENUM e Bool recebe o nome de uma função Int(Tipo, Tipo). |
| AKD320 | Sintaxe | Feche TRY com ::ETRY e escreva depois CATCH Error $VR_NOME :: ... ::ECATCH. Use THROW com um texto Str para criar um erro. |
| AKD321 | Semântica | Escreva Map&lt;Chave, Valor>, com chave Str, Int, Char, Byte, Bool ou ENUM, e percorra List ou Map com FOREACH Tipo $VR_NOME IN coleção :: ... ::EFOREACH. Num Map, FOREACH dá as chaves. REF aceita o mapa, não o item. |
| AKD900 | Editor | Não foi possível executar o compilador. |

## Compilador

Código de saída 1. `{0}` é substituído por um nome do seu programa. O identificador está no campo `id` de `AKD_DIAG`.

| ID | Mensagem |
|---|---|
| C001 | linha {0}: {1} |
| C002 |  (encontrado: {0}) |
| C003 | comentário sem fechamento |
| C004 | literal Char vazio ou inválido |
| C005 | escape Char incompleto |
| C006 | escape Char inválido |
| C007 | UTF-8 inválido em Char |
| C008 | esperado um único escalar e fechamento de Char |
| C009 | string sem fechamento |
| C010 | escape de string inválido |
| C011 | literal inteiro inválido |
| C012 | literal inteiro fora do intervalo |
| C013 | expoente decimal inválido |
| C014 | caractere não reconhecido: {0} |
| C015 | rótulo duplicado |
| C016 | rótulo não resolvido |
| C017 | esperado ';' |
| C018 | esperado '{0}' |
| C019 | identificador esperado: {0} |
| C020 | identificador inválido |
| C021 | nome repetido entre módulos: {0} em {1} e {2} |
| C022 | {0} está em {1}, que importa este arquivo |
| C023 | {0} está em {1}; importe "{2}" |
| C024 | {0} está em {1}; importe com IMPORT_LIB "{2}" |
| C025 | REF apenas em parâmetro e no argumento correspondente |
| C026 | Void apenas como retorno de função |
| C027 | tipo esperado |
| C028 | FBACK apenas como tipo de parâmetro |
| C029 | nome de {0} inválido ou reservado: {1} |
| C030 | alias duplicado: {0} |
| C031 | base de DEFINITION deve ser tipo declarável ou alias anterior |
| C032 | ENUM duplicado: {0} |
| C033 | valor de ENUM repetido: {0} |
| C034 | valor de ENUM |
| C035 | STRUCT duplicada: {0} |
| C036 | campo de STRUCT requer tipo já declarado: {0} |
| C037 | campo de LIVE STRUCT requer Int, Float, Double, Bool, Byte, Char, Str, ENUM, STRUCT, LIVE STRUCT, Matrix ou Vector, recebido {0} |
| C038 | campo de STRUCT requer Int, Float, Double, Bool, Byte, Char, Str, ENUM ou STRUCT, recebido {0} |
| C039 | campo de STRUCT repetido: {0} |
| C040 | campo de STRUCT não aceita array |
| C041 | campo de STRUCT não aceita valor inicial |
| C042 | limite de 8192 campos por STRUCT excedido |
| C043 | STRUCT exige ao menos um campo |
| C044 | FBACK duplicado: {0} |
| C045 | parâmetro de FBACK repetido: {0} |
| C046 | {0} antes de LIB |
| C047 | LIB única no arquivo, depois de CALL_LIB, IMPORT e IMPORT_LIB e antes de qualquer declaração |
| C048 | CALL_LIB antes de DEFINITION e ENUM ou STRUCT |
| C049 | {0} antes de DEFINITION, ENUM, STRUCT, FBACK e funções |
| C050 | variável não declarada: {0} |
| C051 | CONST não pode ser alterada: {0} |
| C052 | parâmetro FBACK só pode ser chamado ou repassado: {0} |
| C053 | limite de memória local excedido |
| C054 | variável duplicada: {0} |
| C055 | acesso a campo requer STRUCT, recebido {0} |
| C056 | campo inexistente em {0}: {1} |
| C057 | pilha de metadados desbalanceada |
| C058 | identificador $VT_ deve usar maiúsculas |
| C059 | índice deve ser Int |
| C060 | variável não é array |
| C061 | índice a mais para array {0} |
| C062 | Str não aceita byte NUL |
| C063 | tipos incompatíveis: esperado {0}, recebido {1} |
| C064 | condição numérica esperada |
| C065 | AKSOLVER requer Int para MaxIter |
| C066 | AKSOLVER requer nome literal de função Vector(Vector) |
| C067 | {0} requer nome literal de função Double(Double) |
| C068 | AKSOLVER requer Int para iterações |
| C069 | AKFLUX requer Int para subdivisões |
| C070 | parâmetro requer array {0}, sem índice |
| C071 | parâmetro REF exige REF também na chamada |
| C072 | REF requer variável, campo ou elemento de array, sem expressão |
| C073 | REF não aceita elemento de Matrix ou Vector |
| C074 | REF requer elemento do array. O array inteiro já é compartilhado |
| C075 | FBACK requer nome de função do programa ou parâmetro FBACK, sem parênteses |
| C076 | assinatura incompatível com {0}: esperado {1}, recebido {2} |
| C077 | REF na chamada exige parâmetro REF |
| C078 | acesso a campo do retorno requer variável STRUCT |
| C079 | {0} requer {1}, recebido {2} |
| C080 | Char requer Int |
| C081 | Int, Float, Double ou Byte |
| C082 | Char, Int, Float, Double, Bool, Byte ou ENUM |
| C083 | Char, Float, Double, Bool, Byte, Str ou ENUM |
| C084 | Int, Float, Double, Bool, Byte ou Str |
| C085 | alias não é construtor: {0} |
| C086 | Byte requer Int |
| C087 | acesso a campo requer variável STRUCT |
| C088 | decimal fora do intervalo |
| C089 | decimal inválido |
| C090 | inteiro fora do intervalo |
| C091 | inteiro inválido |
| C092 | chamada Void sem valor: use como instrução |
| C093 | READLINE requer variável Str |
| C094 | função inexistente: {0} |
| C095 | função inexistente: {0}; importe CALL_LIB {1}; |
| C096 | expressão numérica esperada |
| C097 | CONST exige valor literal {0} |
| C098 | CONST exige valor literal, sem expressão |
| C099 | CONST requer Int, Float, Double, Bool, Char, Str ou ENUM, recebido {0} |
| C100 | operador unário requer número |
| C101 | operador incompatível com tipos |
| C102 | operador % requer Int |
| C103 | dimensão deve ser inteiro constante |
| C104 | dimensão entre 1 e 8192 |
| C105 | inicializadores excedem dimensão |
| C106 | inicializadores excedem linhas |
| C107 | inicializadores excedem colunas |
| C108 | atribuição composta inválida em declaração |
| C109 | atribuição composta inválida na inicialização de FOR |
| C110 | atribuição composta requer alvo numérico Int, Float ou Double |
| C111 | tamanho de array obrigatório na declaração |
| C112 | tamanho de array deve ser maior que zero |
| C113 | tamanho de array deve ser Int |
| C114 | array aceita no máximo duas dimensões |
| C115 | inicializadores excedem tamanho do array |
| C116 | limite de 8192 elementos Matrix/Vector |
| C117 | array deve ter tipo numérico |
| C118 | incremento requer número |
| C119 | atribuição esperada |
| C120 | {0} fora de laço |
| C121 | ASSERT falhou |
| C122 | ASSERT requer mensagem em texto literal |
| C123 | CASE requer valor de ENUM {0} |
| C124 | CASE requer constante Char |
| C125 | CASE requer constante Int |
| C126 | SWITCH requer Int ou Char, recebido {0} (ENUM também é aceito) |
| C127 | constante CASE repetida |
| C128 | DEFAULT deve ser único e vir por último |
| C129 | esperado CASE, DEFAULT ou ::ESWITCH |
| C130 | {0} antes das funções |
| C131 | Psh não imprime File ou NULL |
| C132 | Psh não imprime objeto de biblioteca: {0} |
| C133 | Psh não imprime LIVE STRUCT: {0} |
| C134 | Psh não imprime STRUCT: {0} |
| C135 | Psh não imprime ENUM: {0} |
| C136 | Scn requer variável numérica ou Char |
| C137 | ret em Void exige apenas ';' |
| C138 | ret sem valor requer função Void |
| C139 | instrução não suportada |
| C140 | CONST apenas dentro de função |
| C141 | REF não se aplica a FBACK |
| C142 | REF não se aplica a array, que já é compartilhado |
| C143 | parâmetro array usa [] sem tamanho |
| C144 | nome de função não pode repetir o prefixo Fcc_: {0} |
| C145 | arquivo importado não pode ter Fcc_MAIN |
| C146 | LIB não pode ter Fcc_MAIN |
| C147 | Int Fcc_MAIN sem argumentos obrigatória |
| C148 | função duplicada ou reservada |
| C149 | nada pode vir depois de ::ELIB |
| C150 | tipo C não aceito no protótipo: {0} |
| C151 | protótipo C diferente da declaração: {0} para {1} |
| C152 | protótipo C inválido: {0} |
| C153 | protótipo C inválido ou com outra quantidade de parâmetros: {0} |
| C154 | função de biblioteca compilada só vale dentro de LIB |
| C155 | tipo não aceito em função de biblioteca compilada: {0} |
| C156 | esperado nome da função compilada entre aspas |
| C157 | LIB sem biblioteca compilada: falta IMPORT_LIB de um arquivo .so |
| C158 | função em mais de uma biblioteca compilada: {0} em {1} e {2} |
| C159 | função ausente na biblioteca compilada: {0} |
| C160 | retorno {0} obrigatório em todos os caminhos |
| C161 | nome de LIB inválido ou reservado: {0} |
| C162 | LIB repetida: {0} em {1} e {2} |
| C163 | biblioteca desconhecida |
| C164 | biblioteca compilada inexistente: {0} |
| C165 | bibliotecas compiladas com o mesmo nome: {0} e {1} |
| C166 | biblioteca compilada ilegível: {0} |
| C167 | biblioteca compilada inválida ou sem funções para Linux x86-64: {0} |
| C168 | {0} requer caminho relativo entre aspas |
| C169 | biblioteca compilada: use IMPORT_LIB "{0}" em um arquivo com LIB |
| C170 | arquivo sem LIB: use IMPORT "{0}" |
| C171 | arquivo com LIB {0}: use IMPORT_LIB "{1}" |
| C172 | arquivo importado inexistente: {0} |
| C173 | arquivo importado ilegível: {0} |
| C174 | importação circular: {0}{1} |
| C175 | nome importado conflita com CALL_LIB deste arquivo: {0} em {1} |
| C176 | IMPORT_LIB de biblioteca compilada só vale em arquivo com LIB |
| C177 | LIB não é um programa: use IMPORT_LIB em um arquivo com Fcc_MAIN |
| C178 | runtime ELF sem segmento disponível |
| C179 | não foi possível criar executável |
| C180 | falha ao gravar ou tornar executável |
| C181 | akdLang: erro: {0} |
| C182 | astronomia: órbitas, coordenadas e distâncias |
| C183 | números complexos |
| C184 | conversões, bases numéricas e bits |
| C185 | hash, HMAC, derivação de chave e AES |
| C186 | leitura e escrita de CSV |
| C187 | SQLite, PostgreSQL, MySQL, MariaDB, MongoDB e Redis |
| C188 | transformada de Fourier |
| C189 | arquivos e pastas |
| C190 | derivada, integral e interpolação |
| C191 | formatação de números, dinheiro e texto |
| C192 | geometria, coordenadas e rotações |
| C193 | leitura, escrita e edição de JSON |
| C194 | inteiros e frações exatos |
| C195 | funções matemáticas elementares |
| C196 | TCP, UDP, DNS, HTTP e HTTPS |
| C197 | equações diferenciais ordinárias |
| C198 | fórmulas e constantes físicas |
| C199 | processamento de imagens |
| C200 | probabilidade e combinatória |
| C201 | números aleatórios |
| C202 | expressões regulares |
| C203 | sinais, janelas e filtros |
| C204 | raízes e sistemas de equações |
| C205 | texto Unicode e listas de texto |
| C206 | informações do sistema e do processo |
| C207 | datas, horas e fusos |
| C208 | matrizes e vetores |
| C209 | unidades de medida |
| C210 | Uso: akdlang arquivo.akdl -o executável \| akdlang exec arquivo.akdl \| akdlang --check arquivo.akdl \| akdlang --debug arquivo.akdl -o executável \| akdlang --help |
| C211 | idioma desconhecido: {0}; aceitos:{1} |
| C212 | compila e grava o executável |
| C213 | compila e executa, sem deixar arquivos |
| C214 | verifica até o primeiro erro, sem gravar |
| C215 | verifica e mostra até 20 erros |
| C216 | o mesmo, com o texto na entrada padrão |
| C217 | compila para o depurador do VS Code |
| C218 | lista as bibliotecas |
| C219 | mostra a versão |
| C220 | mostra está ajuda |
| C221 | guarda o idioma das mensagens |
| C222 | mostra o idioma guardado |
| C223 | volta ao idioma da instalação |
| C224 | usa o idioma só neste comando |
| C225 | Comandos: |
| C226 | Idiomas: |
| C227 | Códigos de saída: 0 sucesso, 1 erro de compilação ou de arquivo, 2 comando inválido. |
| C228 | Com exec, vale o código do programa, ou 128 mais o número do sinal que o encerrou. |
| C229 | pasta pessoal desconhecida: defina HOME |
| C230 | falha ao gravar configuração: {0} |
| C231 | não foi possível abrir arquivo fonte |
| C232 | saída igual ao fonte |
| C233 | saída igual a arquivo importado |
| C234 | falha ao gravar mapa de debug |
| C235 | falha ao criar pasta temporária |
| C236 | falha ao iniciar o programa |
| C237 | akdLang: compilado para {0} |
| C238 | otimização |
| C239 | estatística |
| C241 | o arquivo fonte deve usar a extensão .akdl: {0} |
| C240 | testes e relatórios de qualidade |
| C243 | {0} ainda não é aceito nesta versão |
| C245 | grafia inválida: {0}; use {1} |
| C246 | atributo de CLASS requer Int, Float, Double, Bool, Byte, Char, Str, Matrix, Vector, Complex, BigInt, BigRat, ENUM, STRUCT, LIVE STRUCT ou CLASS, recebido {0} |
| C247 | atributo de CLASS repetido: {0} |
| C248 | atributo de CLASS não aceita array |
| C249 | atributo de CLASS não aceita valor inicial |
| C250 | limite de 8192 atributos por CLASS excedido |
| C251 | CLASS duplicada: {0} |
| C252 | CLASS sem fechamento: {0}; esperado ::ECLASS |
| C255 | atributo de CLASS exige PUBLIC, PRIVATE ou PROTECTED |
| C257 | declaração dentro de CLASS não é aceita: {0} |
| C258 | nome de CLASS não é um valor: {0}; use NEW para criar o objeto |
| C259 | CLASS precisa ser declarada antes deste uso: {0} |
| C260 | atributo inexistente em {0}: {1} |
| C261 | acesso a atributo requer variável |
| C262 | NEW requer uma CLASS, recebido {0} |
| C263 | NEW requer parênteses: NEW {0}() |
| C265 | Psh não imprime objeto de CLASS: {0} |
| C266 | objeto criado por NEW precisa ser guardado: {0} |
| C267 | this apenas em método ou construtor de CLASS |
| C268 | {0} apenas no início de um membro de CLASS |
| C269 | construtor de CLASS não tem retorno: {0} |
| C270 | método de CLASS exige PUBLIC, PRIVATE ou PROTECTED: {0} |
| C271 | Fcc_MAIN não pode ser método de CLASS |
| C272 | CLASS aceita um só construtor: {0} |
| C273 | método de CLASS repetido: {0} |
| C274 | CLASS exige ao menos um atributo, método ou construtor |
| C275 | this não pode ser alterado |
| C276 | FBACK requer método sem parênteses: {0} |
| C277 | chamada de método requer objeto de CLASS, recebido {0} |
| C278 | método inexistente em {0}: {1} |
| C279 | chamada de método requer variável ou this |
| C280 | EXTENDS requer uma CLASS, recebido {0} |
| C281 | CLASS base precisa ser declarada antes: {0} |
| C282 | CLASS aceita uma só base: {0} |
| C283 | atributo já existe na base {0}: {1} |
| C284 | método já existe na base {0}: {1} |
| C285 | SUPER apenas em construtor de CLASS com EXTENDS |
| C286 | SUPER precisa ser a primeira instrução do construtor |
| C287 | construtor da base {0} exige argumentos: use SUPER(...) no construtor de {1} |
| C288 | EXTENDS apenas depois do nome de uma CLASS |
| C289 | método {0} já existe na base {1}: {2}; use OVRD |
| C290 | OVRD sem método VIRT ou ABSTRACT na base: {0} |
| C291 | assinatura de OVRD diferente da base {0}: {1} |
| C292 | método FINAL na classe {0}: {1} |
| C293 | CLASS FINAL não aceita EXTENDS: {0} |
| C294 | CLASS ABSTRACT não aceita NEW: {0} |
| C295 | CLASS {0} precisa de OVRD para o método ABSTRACT de {1}: {2} |
| C296 | método ABSTRACT exige ABSTRACT CLASS: {0} |
| C297 | método ABSTRACT não tem corpo: {0} |
| C298 | {0} apenas em método de CLASS |
| C299 | {0} apenas em CLASS ou método de CLASS |
| C300 | FINAL em método exige OVRD: {0} |
| C301 | combinação inválida de modificadores: {0} |
| C302 | método ABSTRACT não pode ser chamado com SUPER: {0} |
| C303 | SUPER.Fcc_ apenas em CLASS com EXTENDS |
| C304 | SUPER não dá acesso a atributo; use this |
| C305 | Fcc_MAIN não pode ser declarada dentro de NAMESPACE |
| C306 | funções nativas dentro de NAMESPACE ainda não são suportadas |
| C313 | construtor de CLASS exige PUBLIC |
| C314 | OVRD nao pode reduzir visibilidade: {0} |
| C307 | acesso negado a membro {0}: {1}.{2} |
| C308 | IMPL exige INTF anterior e não repetida: {0} |
| C309 | INTF exige assinatura de método público |
| C310 | NEW não aceita INTF: {0} |
| C311 | {0} exige método público para {1} |
| C312 | assinatura incompatível com {0} |
| C315 | aninhamento acima do limite de {0} níveis |
| C316 | REF não aceita item de {0} |
| C317 | item de {0} não é aceito aqui; use uma variável |
| C318 | Psh não imprime List: {0} |
| C319 | List requer Int, Float, Double, Bool, Byte, Char, Str, ENUM, CLASS ou LIVE STRUCT, recebido {0} |
| C320 | índice a mais para {0} |
| C321 | Fcc_SORT de {0} requer função de comparação: Int Fcc_X({1}, {1}) |
| C322 | List requer o tipo dos itens: List&lt;Int> |
| C323 | TRY requer CATCH Error $VR_NOME :: depois de ::ETRY |
| C324 | CATCH apenas uma vez, depois de ::ETRY |
| C325 | Map requer chave Str, Int, Char, Byte, Bool ou ENUM, recebido {0} |
| C326 | Map requer valor Int, Float, Double, Bool, Byte, Char, Str, ENUM, CLASS ou LIVE STRUCT, recebido {0} |
| C327 | Map requer os tipos da chave e do valor: Map&lt;Str, Int> |
| C328 | Psh não imprime Map: {0} |
| C329 | FOREACH requer List ou Map, recebido {0} |
| C330 | FOREACH requer Tipo $VR_NOME IN coleção |

## Programa em execução e bibliotecas

Código de saída 2 quando a mensagem interrompe o programa. As demais são retornadas por funções como `Fcc_FILEERR()`. Especificadores como `%s` e `%d` são substituídos por valores.

| ID | Mensagem |
|---|---|
| R001 | ASSERT falhou |
| R002 | limite de metadados GC |
| R003 | memória GC insuficiente |
| R004 | pilha GC inválida |
| R005 | debug requer adaptador akdLang no VS Code |
| R006 | metadados debug inválidos |
| R007 | conversão para Int fora do intervalo |
| R008 | operador inválido |
| R009 | divisão Int por zero |
| R010 | overflow Int |
| R011 | operador Int inválido |
| R012 | expoente Int negativo; use Double |
| R013 | Byte fora do intervalo 0..255 |
| R014 | limite de memória LIVE STRUCT excedido |
| R015 | acesso a campo de LIVE STRUCT NULL: %.255s |
| R016 | índice de array fora dos limites |
| R017 | tamanho de array menor que 1 |
| R018 | limite de memória de arrays excedido |
| R019 | array não inicializado |
| R020 | inicializadores excedem tamanho do array |
| R021 | limite de memória Str excedido |
| R022 | FILE contem byte NUL; apenas texto |
| R023 | Char fora do domínio Unicode |
| R024 | Char NUL não representável em Str |
| R025 | falha na saída Char |
| R026 | erro de leitura em Scn Char |
| R027 | UTF-8 truncado em Scn Char |
| R028 | EOF em Scn Char |
| R029 | UTF-8 inválido em Scn Char |
| R030 | Str muito longa |
| R031 | File nulo ou fechado |
| R032 | memória insuficiente |
| R033 | arquivo excede limite Str |
| R034 | erro de leitura |
| R035 | erro de escrita FILE |
| R036 | operação FILE inválida |
| R037 | linha excede limite Str |
| R038 | texto decimal inválido |
| R039 | texto Int inválido |
| R040 | texto decimal fora do intervalo |
| R041 | texto Int fora do intervalo |
| R042 | erro de escrita |
| R043 | entrada ausente |
| R044 | entrada muito longa |
| R045 | entrada Int inválida |
| R046 | entrada decimal inválida |
| R047 | profundidade excedida |
| R048 | falha ao salvar indicadores numéricos |
| R049 | falha ao restaurar indicadores numéricos |
| R050 | falha ao isolar underflow da operação |
| R051 | falha ao restaurar underflow da operação |
| R052 | callback sem contexto |
| R053 | falha ao isolar underflow |
| R054 | falha ao restaurar underflow |
| R055 | limite de avaliações |
| R056 | amostra não finita |
| R057 | underflow na amostra |
| R058 | passo inválido |
| R059 | derivada nula ou mal condicionada |
| R060 | divergência por overflow |
| R061 | underflow no passo |
| R062 | estagnação |
| R063 | divergência cíclica |
| R064 | divergência do resíduo |
| R065 | sem convergência |
| R066 | intervalo inválido |
| R067 | intervalo sem troca de sinal |
| R068 | estagnação da bisseção |
| R069 | estimativas iguais |
| R070 | denominador da secante nulo ou mal condicionado |
| R071 | estagnação da secante |
| R072 | tolerância inválida |
| R073 | parâmetro não finito |
| R074 | limite de iterações inválido |
| R075 | subdivisões inválidas |
| R076 | malha sem resolução |
| R077 | resultado fora do intervalo |
| R078 | underflow na AKFLUX (ABI sem metadados) |
| R079 | função matemática inválida |
| R080 | Matrix/Vector não inicializado |
| R081 | dimensão Matrix/Vector inválida |
| R082 | limite de memória AKTRIX excedido |
| R083 | índice Matrix/Vector fora dos limites |
| R084 | memória de metadados insuficiente |
| R085 | underflow em dependência numérica |
| R086 | célula sem proprietário |
| R087 | dimensões AKTRIX incompatíveis |
| R088 | AKTRIX requer matriz quadrada |
| R089 | memória AKTRIX insuficiente |
| R090 | AKTRIX requer valores finitos |
| R091 | resultado AKTRIX não finito |
| R092 | matriz singular |
| R093 | matriz numericamente singular (pivô próximo de zero) |
| R094 | matriz singular, sistema incompatível |
| R095 | matriz singular, sistema indeterminado (infinitas soluções) |
| R096 | solução fora do intervalo Double |
| R097 | resíduo excessivo |
| R098 | dimensões incompatíveis |
| R099 | sistema numericamente incompatível |
| R100 | sistema numericamente indeterminado, variável livre [%zu] |
| R101 | Gauss-Jordan fora do intervalo numérico |
| R102 | produto vetorial requer 3 elementos |
| R103 | operação AKTRIX inválida |
| R104 | AKSTAT/AKRAND requer valores finitos |
| R105 | resultado científico não finito |
| R106 | percentil fora de 0..100 |
| R107 | quartil fora de 0..4 |
| R108 | média requer valores positivos |
| R109 | amostra requer ao menos 2 valores |
| R110 | correlação indefinida |
| R111 | regressão indefinida |
| R112 | operação AKSTAT inválida |
| R113 | intervalo aleatório inválido |
| R114 | parâmetros normais inválidos |
| R115 | operação AKRAND inválida |
| R116 | fatorial requer n >= 0 |
| R117 | combinatória requer 0 &lt;= k &lt;= n |
| R118 | parâmetros binomiais inválidos |
| R119 | parâmetros Poisson inválidos |
| R120 | parâmetros Gaussianos inválidos |
| R121 | operação AKPROB inválida |
| R122 | tipo GC inválido |
| R123 | limite de objetos AKMAG/AKCOMPLEX excedido |
| R124 | Complex não inicializado |
| R125 | BigInt não inicializado |
| R126 | BigRat não inicializado |
| R127 | resultado Complex não finito |
| R128 | limite de precisão AKMAG excedido |
| R129 | divisão AKMAG por zero |
| R130 | literal BigInt inválido ou muito longo |
| R131 | literal BigRat inválido ou muito longo |
| R132 | literal BigRat inválido |
| R133 | casas decimais AKMAG entre 0 e 4096 |
| R134 | valor AKMAG/AKCOMPLEX não inicializado |
| R135 | tipo AKMAG inválido |
| R136 | divisão Complex por zero |
| R137 | log Complex de zero |
| R138 | operação AKCOMPLEX inválida |
| R139 | fatorial AKMAG fora do limite 0 a 2000 |
| R140 | expoente BigInt fora do limite |
| R141 | operação BigInt inválida |
| R142 | operação BigRat inválida |
| R143 | dimensão LU inválida |
| R144 | tamanho LU inválido |
| R145 | alinhamento LU inválido |
| R146 | LU fora do intervalo Double |
| R147 | fatoração LU inválida |
| R148 | permutação LU alterada |
| R149 | fatores LU alterados |
| R150 | LU requer valores finitos |
| R151 | matriz singular em LU |
| R152 | matriz numericamente singular em LU |
| R153 | reconstrução LU imprecisa |
| R154 | dimensões LU incompatíveis |
| R155 | determinante fora do intervalo Double |
| R156 | operação LU inválida |
| R157 | requer coeficientes finitos |
| R158 | diagonal nula |
| R159 | diagonal numericamente insegura |
| R160 | requer vetores finitos |
| R161 | overflow ou divergência |
| R162 | estagnação sem convergência |
| R163 | oscilação de período dois |
| R164 | sem convergência em MaxIter |
| R165 | dimensões Gauss-Seidel incompatíveis |
| R166 | dimensões Jacobi incompatíveis |
| R167 | requer tolerância positiva finita |
| R168 | requer MaxIter positivo |
| R169 | limite de memória Gauss-Seidel excedido |
| R170 | limite de memória Jacobi excedido |
| R171 | retorno Vector inválido ou dimensão incorreta |
| R172 | dimensão incorreta no callback |
| R173 | callback alterou a entrada |
| R174 | componente não finita no callback |
| R175 | possível underflow no callback |
| R176 | perturbação fora do intervalo Double |
| R177 | perturbações indistinguíveis |
| R178 | derivada não finita |
| R179 | Jacobiana singular ou diferenças sem resolução |
| R180 | dimensão de X0 deve estar entre 1 e 90 |
| R181 | tolerância positiva finita obrigatória |
| R182 | MaxIter deve ser positivo |
| R183 | memória insuficiente para Newton |
| R184 | X0 não finito |
| R185 | Jacobiana singular ou numericamente insegura |
| R186 | resíduo excessivo na resolução da Jacobiana |
| R187 | overflow na atualização de Newton |
| R188 | underflow na atualização de Newton |
| R189 | Newton: estagnação sem convergência |
| R190 | Newton: oscilação de período dois |
| R191 | Newton: sem convergência em MaxIter |
| R192 | mínimo de dois pontos |
| R193 | consulta requer valor finito |
| R194 | dados devem ser finitos |
| R195 | X deve ser estritamente crescente |
| R196 | consulta fora do intervalo |
| R197 | underflow na interpolação |
| R198 | limite de pontos de Lagrange excedido |
| R199 | nós repetidos em Lagrange |
| R200 | resultado fora do intervalo numérico de Lagrange |
| R201 | limite de precisão de Lagrange excedido |
| R202 | underflow em Lagrange |
| R203 | biblioteca não encontrada |
| R204 | falha ao carregar biblioteca |
| R205 | memória insuficiente para biblioteca |
| R206 | função ausente na biblioteca |
| R207 | função de biblioteca retornou Str nulo: %s |
| R208 | valor fora do int de 32 bits do C: %s |
| R209 | corpo desconhecido: %.40s |
| R210 | o Sol não tem órbita na tabela |
| R211 | desvio espectral acima de -1 obrigatório |
| R212 | raio fora da órbita |
| R213 | semieixo positivo e excentricidade entre 0 e 1 |
| R214 | períodos positivos e diferentes obrigatórios |
| R215 | valores fora do domínio |
| R216 | excentricidade entre 0 e 1 obrigatória |
| R217 | período positivo obrigatório |
| R218 | órbita elíptica e GM positivo obrigatórios |
| R219 | estado orbital degenerado |
| R220 | órbita elíptica obrigatória |
| R221 | latitude ou declinação fora de -PI/2 a PI/2 |
| R222 | hora, minuto ou segundo inválido |
| R223 | minuto ou segundo de arco inválido |
| R224 | base numérica entre 2 e 36 |
| R225 | texto Int inválido para a base |
| R226 | quantidade de dígitos entre 0 e 64 |
| R227 | texto Bool inválido |
| R228 | limites invertidos |
| R229 | dígitos significativos entre 0 e 17 |
| R230 | falha na operação do OpenSSL |
| R231 | AKCRYPTO requer texto hexadecimal com quantidade par de dígitos |
| R232 | chave vazia |
| R233 | quantidade de bytes entre 1 e 1024 |
| R234 | iterações entre 1 e 100000000 |
| R235 | parâmetros scrypt inválidos |
| R236 | scrypt acima de 256 MiB |
| R237 | chave AES de 16 ou 32 bytes |
| R238 | texto cifrado malformado |
| R239 | o conteúdo tem byte NUL e não cabe em Str |
| R240 | autenticação falhou: chave, dados ou contexto incorretos |
| R241 | limite de memória de objetos de biblioteca excedido |
| R242 | separador CSV requer um caractere ASCII, exceto aspas e fim de linha |
| R243 | o arquivo contem byte NUL |
| R244 | documento vazio |
| R245 | aspas sem fechamento |
| R246 | texto depois das aspas |
| R247 | aspas no meio do campo |
| R248 | quantidade de colunas diferente |
| R249 | linha %zu: %s |
| R250 | célula CSV fora dos limites |
| R251 | quantidade de colunas CSV entre 1 e 16384 |
| R252 | coluna CSV fora dos limites |
| R253 | célula CSV não numérica: linha %lu, coluna %lu |
| R254 | CSV sem linhas |
| R255 | falha sem descrição do cliente do banco |
| R256 | banco: sqlite, postgresql, mysql, mariadb, mongodb ou redis |
| R257 | conexão de banco fechada |
| R258 | texto de conexão inválido: esperado nome=valor |
| R259 | texto de conexão inválido: aspas sem fechamento |
| R260 | opção de conexão desconhecida; aceitas:%s |
| R261 | porta de conexão inválida |
| R262 | tempo limite recusado |
| R263 | endereço MongoDB inválido: esperado mongodb://servidor:porta/banco |
| R264 | tempo limite entre 1 e 86400000 milissegundos |
| R265 | o banco devolveu texto com NUL ou fora de UTF-8 |
| R266 | conteúdo binário grande demais |
| R267 | comando SQL vazio |
| R268 | apenas um comando SQL por chamada |
| R269 | quantidade de parâmetros diferente do comando SQL |
| R270 | tempo limite excedido |
| R271 | parâmetros demais |
| R272 | COPY não é suportado |
| R273 | transação desfeita por erro anterior |
| R274 | conteúdo truncado |
| R275 | MongoDB e Redis usam Fcc_DBCOMMAND |
| R276 | resposta Redis não suportada |
| R277 | comando Redis não aceita NULL |
| R278 | comando Redis vazio |
| R279 | escrita recusada pelo MongoDB |
| R280 | resposta MongoDB inválida |
| R281 | Fcc_DBCOMMAND atende MongoDB e Redis; para SQL use Fcc_DBQUERY ou Fcc_DBEXEC |
| R282 | transação cancelada: chave observada mudou |
| R283 | já existe uma transação aberta |
| R284 | nenhuma transação aberta |
| R285 | célula do resultado fora dos limites |
| R286 | coluna do resultado fora dos limites |
| R287 | célula do resultado é NULL |
| R288 | célula do resultado não é inteira |
| R289 | célula do resultado não é numérica |
| R290 | Vector obrigatório |
| R291 | espectro requer Matrix de duas colunas |
| R292 | limite de 4096 amostras excedido |
| R293 | o espectro não é de um sinal real; use Fcc_IFFT |
| R294 | quantidade ou taxa de amostragem inválida |
| R295 | frequência fora do espectro |
| R296 | permissão entre 0 e 511 (0777 em octal) |
| R297 | modo de arquivo: r, w, a, r+, w+ ou a+ |
| R298 | quantidade de bytes maior que o array |
| R299 | posição de arquivo negativa |
| R300 | casas decimais entre 0 e 100 |
| R301 | preenchimento requer um caractere |
| R302 | largura de campo inválida |
| R303 | quantidade de dígitos entre 0 e 200 |
| R304 | Vector de %zu coordenadas obrigatório |
| R305 | Vector de %zu a %zu coordenadas obrigatório |
| R306 | pontos de dimensões diferentes |
| R307 | direção nula ou fora do intervalo |
| R308 | pontos alinhados não definem um plano |
| R309 | plano com normal nula |
| R310 | reta paralela ao plano |
| R311 | retas paralelas |
| R312 | raio negativo |
| R313 | a reta não encontra a circunferência ou esfera |
| R314 | raio ou ângulo inválido |
| R315 | semieixo negativo |
| R316 | medida negativa |
| R317 | lados não formam um triângulo |
| R318 | polígono requer Matrix de pelo menos 3 linhas e 2 colunas |
| R319 | polígono sem área |
| R320 | raio do tubo entre 0 e o raio maior |
| R321 | Matrix 3x3 obrigatória |
| R322 | dimensões da transformação e do ponto incompatíveis |
| R323 | ponto no infinito |
| R324 | quaternion nulo |
| R325 | escape \u inválido |
| R326 | texto sem fechamento |
| R327 | caractere de controle em texto |
| R328 | UTF-8 inválido |
| R329 | escape de texto inválido |
| R330 | par substituto Unicode incompleto |
| R331 | par substituto Unicode inválido |
| R332 | caractere NUL não representável em Str |
| R333 | número inválido |
| R334 | número com zero a esquerda |
| R335 | número fora do intervalo de Double |
| R336 | valor esperado |
| R337 | limite de 256 níveis excedido |
| R338 | nome de propriedade esperado |
| R339 | esperado ':' |
| R340 | esperado ',' ou ']' |
| R341 | esperado ',' ou '}' |
| R342 | conteúdo depois do documento |
| R343 | linha %zu, coluna %zu: %s |
| R344 | Json do tipo %s, esperado %s |
| R345 | limite de 256 níveis de Json excedido |
| R346 | Json requer texto UTF-8 válido |
| R347 | recuo de Json entre 1 e 16 |
| R348 | Json sem itens: esperado array ou object |
| R349 | índice Json fora dos limites |
| R350 | caminho Json deve ser vazio ou começar por / |
| R351 | caminho Json inválido depois de ~ |
| R352 | Socket fechado |
| R353 | operação requer uma conexão TCP |
| R354 | porta fora dos limites |
| R355 | operação requer um servidor TCP |
| R356 | quantidade de bytes entre 1 e 16777216 |
| R357 | limite de texto a partir de 4 bytes |
| R358 | os dados tem byte NUL: use Fcc_NETRECVBYTES |
| R359 | conexão encerrada no meio de um caractere |
| R360 | linha acima do limite |
| R361 | quantidade de bytes acima do array |
| R362 | byte fora de 0 a 255 |
| R363 | operação requer um Socket UDP |
| R364 | %s: endereço de outra familia IP |
| R365 | o datagrama tem byte NUL |
| R366 | método HTTP: GET, POST, PUT, PATCH, DELETE, HEAD ou OPTIONS |
| R367 | cabeçalho HTTP requer texto |
| R368 | cabeçalho HTTP inválido |
| R369 | opção recusada pela libcurl |
| R370 | resposta acima do limite de %ld bytes |
| R371 | o corpo HTTP tem byte NUL: use Fcc_HTTPSAVE |
| R372 | limite HTTP entre 1 e 134217728 bytes |
| R373 | redirecionamentos entre 0 e 20 |
| R374 | a função devolveu dimensão diferente do estado |
| R375 | a função devolveu valor não finito |
| R376 | a solução saiu do intervalo de Double |
| R377 | intervalo fora de Double |
| R378 | estado inicial de 1 a 1000 componentes obrigatório |
| R379 | passo menor que a precisão de T |
| R380 | quantidade de passos entre 1 e 10000000 |
| R381 | trajetória requer instantes diferentes |
| R382 | tolerância entre 1e-14 e 1 obrigatória |
| R383 | limite de passos atingido antes do fim do intervalo |
| R384 | passo menor que a precisão de T; o problema pode ser rígido ou singular |
| R385 | limite de iterações entre 1 e 10000000 |
| R386 | gradiente com dimensão diferente do ponto |
| R387 | gradiente não finito |
| R388 | Vector inicial de 1 a 100 componentes obrigatório |
| R389 | intervalo crescente obrigatório |
| R390 | convergiu |
| R391 | limite de iterações atingido |
| R392 | direção de descida não encontrada |
| R393 | sem redução do valor na precisão disponível |
| R394 | nenhuma busca executada |
| R395 | constante desconhecida: %.40s |
| R396 | o móvel para antes deste deslocamento |
| R397 | velocidade, ângulo ou gravidade inválidos |
| R398 | massa negativa |
| R399 | coeficiente ou força normal negativos |
| R400 | ângulo, atrito ou gravidade inválidos |
| R401 | constante elástica negativa |
| R402 | densidade, coeficiente ou área negativos |
| R403 | valores positivos obrigatórios |
| R404 | massas positivas obrigatórias |
| R405 | tempo positivo obrigatório |
| R406 | massas ou distância inválidas |
| R407 | massa ou distância inválida |
| R408 | raio positivo obrigatório |
| R409 | massa e constante elástica positivas obrigatórias |
| R410 | comprimento e gravidade positivos obrigatórios |
| R411 | densidade ou profundidade negativa |
| R412 | densidade ou volume negativo |
| R413 | quantidade, temperatura ou volume inválidos |
| R414 | massa ou calor específico negativo |
| R415 | comprimento negativo |
| R416 | temperaturas absolutas inválidas |
| R417 | condutividade, área ou espessura inválida |
| R418 | emissividade, área ou temperatura inválida |
| R419 | temperatura ou massa molar inválida |
| R420 | pressão, volumes ou expoente inválidos |
| R421 | quantidade, temperatura ou volumes inválidos |
| R422 | temperatura absoluta positiva obrigatória |
| R423 | distância positiva obrigatória |
| R424 | resistência negativa |
| R425 | capacitância negativa |
| R426 | permissividade relativa, área ou distância inválida |
| R427 | resistência, capacitância ou tempo inválido |
| R428 | densidade de espiras negativa |
| R429 | espiras ou tempo inválido |
| R430 | frequência negativa |
| R431 | velocidade e frequência positivas obrigatórias |
| R432 | velocidade abaixo da luz obrigatória |
| R433 | dimensões de imagem fora dos limites |
| R434 | cabeçalho PPM ou PGM inválido, ou canal diferente de 8 bits |
| R435 | arquivo PPM ou PGM incompleto |
| R436 | cabeçalho BMP inválido |
| R437 | somente BMP de 24 ou 32 bits sem compressão |
| R438 | arquivo BMP incompleto |
| R439 | formato não reconhecido: use PNG, JPEG, BMP, PPM ou PGM |
| R440 | extensão não reconhecida: use .png, .jpg, .bmp ou .ppm |
| R441 | dimensões entre 1 e 32768, com até 67108864 pixels |
| R442 | pixel fora da imagem |
| R443 | cor fora de 0xRRGGBBAA |
| R444 | canal fora de 0 a 255 |
| R445 | canal entre 0 e 3 |
| R446 | contraste negativo |
| R447 | recorte fora da imagem |
| R448 | núcleo com dimensões ímpares até 63 obrigatório |
| R449 | desvio do desfoque entre 0 e 10 |
| R450 | expressão com mais de 65536 bytes |
| R451 | posição %zu: %s |
| R452 | expressão regular inválida: %s |
| R453 | limite de processamento excedido |
| R454 | quantidade de amostras entre 1 e 8192 |
| R455 | taxa de amostragem positiva obrigatória |
| R456 | sinal nulo não pode ser normalizado |
| R457 | convolução acima de 8192 amostras |
| R458 | janela rect, hann, hamming ou blackman |
| R459 | quantidade ímpar de coeficientes entre 3 e 8191 |
| R460 | corte entre 0 e a metade da taxa de amostragem |
| R461 | faixa crescente obrigatória |
| R462 | primeiro coeficiente A nulo |
| R463 | fator Q positivo obrigatório |
| R464 | Matrix 2x3 de coeficientes obrigatória |
| R465 | janela ímpar entre 1 e 8191 obrigatória |
| R466 | fator entre 1 e o tamanho do sinal |
| R467 | índice StrList fora dos limites |
| R468 | texto UTF-8 inválido |
| R469 | posição de texto fora dos limites |
| R470 | quantidade de caracteres negativa |
| R471 | texto procurado vazio |
| R472 | quantidade de repetições negativa |
| R473 | nome de variável de ambiente inválido |
| R474 | argumentos do programa indisponíveis |
| R475 | argumento do programa fora dos limites |
| R476 | relógio do sistema indisponível |
| R477 | ano entre 1 e 9999 |
| R478 | mês entre 1 e 12 |
| R479 | instante fora dos anos 1 a 9999 |
| R480 | data fora do intervalo |
| R481 | dia inválido para o mês |
| R482 | hora inválida |
| R483 | hora local inexistente |
| R484 | parte de data: year, month, day, hour, minute, second, weekday ou yearday |
| R485 | formato de data aceita %Y %m %d %H %M %S %j %w %z e %% |
| R486 | leitura de data aceita %Y %m %d %H %M %S %z e %% |
| R487 | data inválida para o formato |
| R488 | tempo de espera negativo |
| R489 | unidade inválida: %.80s |
| R490 | expoente inválido: %.80s |
| R491 | unidade desconhecida: %s |
| R492 | degC e degF não entram em unidade composta; use K ou degR |
| R493 | unidade fora do intervalo: %.80s |
| R494 | %.80s e %.80s medem grandezas diferentes |
| R495 | temperatura abaixo do zero absoluto |
| R496 | %s nulo ou não inicializado |
| R497 | objeto de biblioteca inválido |
| R498 | %s requer valores finitos |
| R499 | resultado %s não finito |
| R500 | componente do sistema ausente: %.*s; instale o pacote %s |
| R501 | versão incompatível de %.*s: falta %s |
| R502 | texto inválido ou muito longo |
| R503 | limite de casos excedido |
| R504 | nome de caso duplicado |
| R505 | limite de memória de objetos excedido |
| R506 | acesso a atributo de objeto NULL: %.255s |
| R507 | chamada de método em objeto NULL: %.255s |
| R508 | Fcc_SIGN não aceita NaN |
| R509 | %s requer número maior que zero |
| R510 | %s: array menor que os %lu resultados |
| R511 | Fcc_PRIMES aceita até %d números por chamada |
| R512 | Fcc_ISQRT requer número não negativo |
| R513 | Fcc_MODPOW requer expoente não negativo e módulo maior que zero |
| R514 | Fcc_MODINV requer módulo maior que 1 |
| R515 | Fcc_MODINV requer números primos entre si |
| R516 | %s requer número não negativo |
| R517 | Fcc_BIGMODPOW requer expoente não negativo e módulo maior que zero |
| R518 | Fcc_BIGMODINV requer módulo maior que 1 |
| R519 | Fcc_BIGMODINV requer números primos entre si |
| R520 | AKDLANG_MEMORY requer MiB entre 1 e 1048576 |
| R521 | List não inicializada |
| R522 | List não pode ser usada durante Fcc_SORT |
| R523 | índice de List fora dos limites |
| R524 | limite de memória de List excedido |
| R525 | Map não inicializado |
| R526 | chave ausente em Map: %.255s |
| R527 | limite de memória de Map excedido |
| R528 | coleção alterada durante FOREACH |
