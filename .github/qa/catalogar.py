"""Adds to docs/tests the checks of a campaign that are not there yet.

usage: catalogar.py CAMPAIGN THEME TITLE REVISION [NOTES]

CAMPAIGN is the folder that executar.sh wrote for REVISION. The files of the
catalog that already exist only grow: no card is changed or renumbered. What a
card expects comes from the test, never from the output."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

out, theme, title, revision = Path(sys.argv[1]), *sys.argv[2:5]
notes = Path(sys.argv[5]).read_text() if len(sys.argv) > 5 else ''
# The link to a test names the commit, since its line moves when the file changes.
commit = subprocess.run(['git', 'rev-parse', '--verify', revision+'^{commit}'], check=True, capture_output=True, text=True).stdout.strip()
SOURCE = 'https://github.com/akdLang/akdlang/blob/'+commit
if subprocess.run(['git', 'diff', '--quiet', commit, '--', 'qa']).returncode:
    raise SystemExit(f'qa/ não é o de {revision}: as linhas dos links seriam outras')
docs = Path('docs/tests')
proof = docs/'evidence'
# Number of the scenario: name and what it checks.
SCENARIOS = {
    415: ('AKSTR', 'texto Unicode, busca, troca e listas'), 416: ('AKCONVERT', 'conversões, bases e limites'), 417: ('AKFORMAT', 'formatação de números e textos'),
    418: ('AKTIME', 'datas, fusos e durações'), 419: ('AKFILE', 'arquivos, pastas e dados binários'), 420: ('AKJSON', 'leitura, escrita e edição de JSON'),
    421: ('AKCSV', 'leitura, escrita e edição de CSV'), 422: ('AKREGEX', 'expressões regulares'), 423: ('AKDB', 'SQLite, PostgreSQL, MySQL/MariaDB, MongoDB e Redis'),
    424: ('AKNET', 'TCP, UDP, DNS, HTTP e HTTPS em endereços locais'), 425: ('AKCRYPTO', 'vetores publicados e recusas'), 426: ('AKSYS', 'informações do sistema e do processo'),
    427: ('AKGEOMATH', 'geometria, coordenadas e rotações'), 428: ('AKUNIT', 'unidades e dimensões'), 429: ('AKPHYS', 'fórmulas e constantes físicas'),
    430: ('AKASTRO', 'órbitas, coordenadas e distâncias'), 431: ('AKOPT', 'otimização e convergência'), 432: ('AKODE', 'equações diferenciais'),
    433: ('AKFFT', 'transformadas e espectros'), 434: ('AKSIGNAL', 'sinais, janelas e filtros'), 435: ('AKPIXEL', 'imagens, filtros e formatos'),
    436: ('IMPORT_LIB', 'protótipo C e int de 32 bits'), 437: ('Editor', 'arquivos que importam outros'), 438: ('Editor', 'bibliotecas da Sprint 09'), 439: ('Bibliotecas', 'ASan, UBSan e LeakSanitizer'),
    440: ('Runtime', 'falhas de memória, entrada, arquivos e limites numéricos'), 441: ('Bibliotecas', 'falhas em textos, datas, arquivos e dados'), 442: ('Bibliotecas', 'domínios e limites de ciência e sinais'),
    443: ('Bibliotecas', 'falhas de rede, bancos, criptografia e componentes'), 444: ('Compilador', 'programas inválidos, arquivos e falta de memória'),
    445: ('AKMATH', 'arredondamento com casas decimais'), 446: ('Idiomas e comando', 'catálogos, escolha do idioma, mensagens, exec e códigos de saída'),
    448: ('CLASS', 'declarações aceitas'), 449: ('CLASS', 'declarações recusadas, com arquivo e linha'), 450: ('CLASS', 'recursos de orientação a objetos fora da POO-01'),
    451: ('CLASS', 'nomes entre arquivos importados'), 452: ('Editor', 'CLASS em diagnósticos, sugestões, realce e snippet'), 453: ('Idiomas', 'mensagens de CLASS nos sete idiomas'),
    454: ('Objetos', 'criação com NEW'), 455: ('Objetos', 'leitura e escrita de atributos, com marcas de underflow'), 456: ('Objetos', 'isolamento entre instâncias'),
    457: ('Objetos', 'identidade e referências compartilhadas'), 458: ('Objetos', 'referências nulas'), 459: ('Objetos', 'tipos incompatíveis e usos recusados'),
    460: ('Objetos', 'coletor de memória'), 461: ('Objetos', 'classes de arquivos importados'), 462: ('Editor', 'objetos em diagnósticos, sugestões, realce, snippet e depurador'),
    463: ('Objetos', 'tamanho, marcas, ciclos e limite no runtime'), 464: ('Idiomas', 'mensagens de objetos nos sete idiomas'), 465: ('Objetos', 'contadores do coletor, ciclos abandonados e limites de memória'),
    466: ('Métodos', 'parâmetros, retornos, recursão e chamadas'), 467: ('Métodos', 'this e isolamento entre objetos'), 468: ('Métodos', 'construtor'), 469: ('Métodos', 'nomes iguais em classes, funções e bibliotecas'),
    470: ('Métodos', 'chamada em objeto NULL'), 471: ('Métodos', 'ordem de avaliação'), 472: ('Métodos', 'usos recusados'), 473: ('Métodos', 'coletor de memória'),
    474: ('Métodos', 'marcas de underflow em callbacks'), 475: ('Métodos', 'classes de arquivos importados'), 476: ('Editor', 'métodos em diagnósticos, sugestões, realce, snippet e depurador'),
    477: ('Idiomas', 'mensagens de métodos nos sete idiomas'), 478: ('Métodos', 'contadores do coletor, com this e construtor'), 479: ('Métodos', 'chamada em objeto NULL no runtime'),
    480: ('Herança', 'atributos herdados'), 481: ('Herança', 'métodos herdados'), 482: ('Herança', 'compatibilidade entre ancestral e derivada, e identidade'), 483: ('Herança', 'construção com SUPER'),
    484: ('Herança', 'nomes iguais em classes irmãs, funções e bibliotecas'), 485: ('Herança', 'isolamento entre objetos'), 486: ('Herança', 'coletor de memória'), 487: ('Herança', 'marcas de underflow nos blocos da base e da derivada'),
    488: ('Herança', 'classes de arquivos importados'), 489: ('Herança', 'usos recusados'), 490: ('Herança', 'palavras novas como nomes do programa'), 491: ('Editor', 'herança em diagnósticos, sugestões, realce, snippet e depurador'),
    492: ('Idiomas', 'mensagens de herança nos sete idiomas'), 493: ('Herança', 'contadores do coletor e limite de memória'),
    494: ('Herança', 'falta ou atraso de SUPER junto de outros erros'),
    495: ('Polimorfismo', 'versão escolhida pelo objeto'), 496: ('Polimorfismo', 'tipos de parâmetros e retornos'), 497: ('Polimorfismo', 'posições na tabela de métodos e hierarquias aleatórias'), 498: ('Polimorfismo', 'chamada da base com SUPER'),
    499: ('Polimorfismo', 'métodos virtuais nos construtores'), 500: ('Polimorfismo', 'classes e métodos abstratos e finais'), 501: ('Polimorfismo', 'ordem de avaliação e objeto NULL'), 502: ('Polimorfismo', 'coletor de memória'),
    503: ('Polimorfismo', 'marcas de underflow na versão executada'), 504: ('Polimorfismo', 'classes de arquivos importados'), 505: ('Polimorfismo', 'usos recusados'), 506: ('Polimorfismo', 'palavras novas como nomes do programa'),
    507: ('Editor', 'polimorfismo em diagnósticos, sugestões, realce, snippet e depurador'), 508: ('Idiomas', 'mensagens de polimorfismo nos sete idiomas'), 509: ('Polimorfismo', 'contadores do coletor'), 510: ('Polimorfismo', 'métodos recusados junto de outros erros'),
    511: ('Polimorfismo', 'erro na instrução que cria o objeto'), 512: ('Herança', 'SUPER atrasado no limite de erros e com classe de mesmo nome'),
    524: ('AKMATH', 'raízes, logaritmos, sinal, partes do número, hipotenusa e infinito'), 525: ('AKMATH', 'funções hiperbólicas e inversas'),
    526: ('AKMATH', 'números primos, fatores, divisores e totiente'), 527: ('AKMATH', 'divisor e múltiplo comuns, paridade, raiz inteira e aritmética modular'),
    528: ('Código gerado', 'aritmética Int, índices, coletor e linha do erro'), 529: ('Código gerado', 'aritmética e comparações Double e Float'),
    530: ('AKMATH', 'sequências de Fibonacci, por índice e por valor'), 531: ('AKMATH', 'sequências de Lucas, Tribonacci, Pell, Catalan e Bell, números triangulares e harmônicos'),
    532: ('AKMATH', 'funções Gamma, Beta e erro'), 533: ('AKMATH', 'funções de Bessel, zeta de Riemann e W de Lambert'),
    534: ('AKMAG', 'primos, múltiplo comum, aritmética modular e raiz inteira com BigInt'), 535: ('AKMAG', 'Fibonacci, Catalan, combinações e permutações exatas, com limite de tamanho'),
    536: ('AKMAG', 'tamanho recusado antes dos produtos ou a cada fator, com ASan e UBSan'),
    537: ('Memória', 'limites padrão, AKDLANG_MEMORY e lixo perto do limite'),
    538: ('Listas', 'operações, índice e atribuição'), 539: ('Listas', 'tipos dos itens, lugares aceitos e nomes já usados'), 540: ('Listas', 'ordenação estável e função de comparação'),
    541: ('Listas', 'erros de compilação e de execução'), 542: ('Listas', 'coletor e limite de memória'), 543: ('Listas', 'operações sorteadas, comparadas com o Python'),
    544: ('Listas', 'diagnósticos, autocompletar e depurador no editor'),
    545: ('TRY', 'erros da linguagem capturados, com mensagem, linha e código, e o mesmo erro sem TRY'), 546: ('TRY', 'THROW: textos, uso fora de TRY e retorno obrigatório'),
    547: ('TRY', 'saídas por ret, BREAK e CONTINUE, aninhamento e erro que atravessa funções'), 548: ('TRY', 'nomes já usados pelos programas'),
    549: ('TRY', 'erros de compilação'), 550: ('TRY', 'funções chamadas por AKSOLVER, AKFLUX, AKOPT, AKODE, AKSIGNAL, AKQUALY e Fcc_SORT'),
    551: ('TRY', 'memória, coletor e o que é desfeito'), 552: ('TRY', 'programas sorteados, comparados com exceções do Python'),
    553: ('TRY', 'diagnósticos, autocompletar e depurador no editor'),
    554: ('Map', 'criar, trocar, retirar, copiar e percorrer na ordem de inserção'), 555: ('Map', 'tipos de chave e valor, onde cabe e nomes já usados pelos programas'),
    556: ('FOREACH', 'itens, chaves, saídas, conversão e troca de valores durante o laço'), 557: ('Map', 'erros em execução e de compilação, também de FOREACH'),
    558: ('Map', 'memória, coletor e hash comparado com o do Python'), 559: ('Map', 'operações sorteadas, comparadas com o dict do Python'),
    560: ('Map', 'diagnósticos, autocompletar e depurador no editor, também de FOREACH')}
# Where each check of CLASS in the editor is, and what starts its code.
EDITOR = {'qa/test-diagnostics.js': r'^cases\.push', 'qa/test-tools.js': r"pass\('"}
# Harnesses of simulated failures, by scenario.
FAILURES = {440: ['qa/test-falhas.c'], 441: ['qa/test-falhas-bibliotecas.c'], 442: ['qa/test-falhas-ciencia.c'], 443: ['qa/test-falhas-nativas.c'], 444: ['qa/test-comando.py', 'qa/test-falhas-compilador.cpp']}
RUN = {'ampliada': 'python3 qa/suite.py --seed 20261215', 'memoria': 'python3 qa/test-memory.py', 'editor': 'node qa/test-tools.js ./akdlangc', 'sanitizers': './testar-memoria-sanitizada.sh'}


def fence(text, language=''):
    ticks = '`'*max(3, 1+max((len(x) for x in re.findall('`+', text)), default=0))
    return f'{ticks}{language}\n{text.rstrip(chr(10))}\n{ticks}'


def quoted(text, limit=1500):
    if isinstance(text, dict):  # the captures keep bytes in hexadecimal
        try:
            text = bytes.fromhex(text['hex']).decode()
        except UnicodeDecodeError:
            return f'em hexadecimal `{text["hex"][:limit]}`'
    shown = json.dumps(text[:limit], ensure_ascii=False)
    return f'`{shown}`' + (f', início de {len(text)} caracteres; o restante está na captura' if len(text) > limit else '')


def content(data):
    """A file of the case, as text or in hexadecimal."""
    raw = bytes.fromhex(data['hex']) if isinstance(data, dict) else data.encode()
    if len(raw) > 1500:
        return f'{len(raw)} bytes, SHA-256 `{hashlib.sha256(raw).hexdigest()}`. O conteúdo está na captura.'
    try:
        text = raw.decode()
        if text and all(c.isprintable() or c == '\n' for c in text):
            return fence(text)
    except UnicodeDecodeError:
        pass
    return f'Hexadecimal: `{raw.hex()}`' if raw else 'Vazio.'


def expected(case):
    if case['compile_error']:
        return 'Compilação recusada, código 1' + (f', com a mensagem `{case["err"]}`.' if case['err'] else '.')
    parts = [f'Compilação aceita, código de execução {case["rc"]}']
    if case['number'] is not None:
        parts.append(f'stdout com o número `{case["number"]!r}`')
    elif case['expected'] is not None:
        parts.append(f'stdout {quoted(case["expected"])}')
    parts.append(f'stderr com `{case["err"].strip()}`' if case['err'] else 'stderr vazio' if case['rc'] == 0 else 'mensagem em stderr')
    text = ', '.join(parts) + '.'
    for name, data in case['after'].items():
        text += f'\n\nArquivo `{name}` depois da execução:\n\n{content(data)}'
    return text


def suite_card(record):
    case = record['case']
    text = f'`stdin = {json.dumps(case["stdin"], ensure_ascii=False)}`. Arquivo principal `case.akdl`:\n\n{fence(case["source"], "akdl")}'
    for name, data in {**case['files'], **case['native']}.items():
        text += f'\n\nArquivo `{name}`:\n\n{content(data)}'
    got = f'Fase {record["phase"]}, código {record["code"]}, stdout {quoted(record["stdout"])}, stderr {quoted(record["stderr"])}.'
    exact = 'Comparação exata.' if case['number'] is None else 'Margem relativa de `math.isclose` em qa/suite.py.'
    if 'ASSERT Fcc_ABS(' in case['source']:
        exact = 'Margem absoluta escrita em cada ASSERT do programa.'
    return text, expected(case), got, exact


def memory_card(record):
    kw, stress = record['kw'], record['mode'] == 'stress'
    text = f'`stdin = ""`, pois os dados estão no programa. Sem arquivos auxiliares.\n\n{fence(record["source"], "akdl")}'
    if stress:
        text += '\n\n`AKDLANG_GC_STRESS=1`.'
    for key, unit, name in (('limit', 'MiB', 'Memória'), ('stack', 'KiB', 'Pilha')):
        if key in kw:
            text += f'\n\n{name} limitada a {kw[key]} {unit}.'
    if 'error' in kw:
        wanted = [f'Código 2, stderr com `{kw["error"]}`']
    else:
        wanted = [f'Código 0, stdout {quoted(record["out"])}']
        if 'objects' in kw:
            wanted.append(f'{kw["objects"]} objetos alocados' + (f' e {kw["alive"]} vivo no fim' if stress else ''))
        if 'reclaimed' in kw:
            wanted.append(f'ao menos {kw["reclaimed"]} objetos recolhidos')
        if kw.get('noalloc'):
            wanted.append('nenhum objeto no heap')
        wanted[-1] += '. Todo objeto alocado é recolhido ou continua contado'
    got = f'Código {record["code"]}, stdout {quoted(record["stdout"])}, stderr {quoted(record["stderr"])}.'
    return text, ', '.join(wanted)+'.', got, 'Comparação exata das asserções.'


def memory_line(name):
    """The line of a scenario, or of its row in the list of abandoned objects."""
    lines = Path('qa/test-memory.py').read_text().splitlines()
    start = '# Polymorphism' if name.startswith('polimorfismo_') else '# Inheritance' if name.startswith('heranca_') else '# Methods and constructors' if name.startswith('metodo_') else '# Objects of a CLASS'
    begin = next(i for i, x in enumerate(lines) if x.startswith(start))
    key = "('" + re.sub('^(objeto|metodo|heranca|polimorfismo)_abandono_', '', name) + "'"
    return f'qa/test-memory.py#L{next(i for i, x in enumerate(lines) if i > begin and key in x)+1}'


def suite_line(group, name):
    """Where the test is: its name in the module of the group, or the group."""
    for file in sorted(Path('qa').rglob('*.py')):
        lines = file.read_text().splitlines()
        starts = [i for i, x in enumerate(lines) if re.search(rf"\(case, {group},|'(?:LIB|CLASS|GEN){group}'|(?:check|rows)\({group},", x)]
        if starts:
            found = [i for i, x in enumerate(lines) if i >= starts[0] and f"'{name}'" in x]
            return f'{file}#L{(found or starts)[0]+1}'
    raise SystemExit(f'teste do grupo {group} ausente')


def block(file, label, start):
    """The code of a check that is only one PASS: from the previous one to it."""
    lines = file.read_text().splitlines()
    end = next(i for i, x in enumerate(lines) if label in x and re.search(r'pass\(|done\(|puts\(|group\(|printf\("PASS', x))
    first = end
    while first and not re.search(start, lines[first-1]):
        first -= 1
    return f'{file}#L{end+1}', '\n'.join(lines[first:end+1]).strip('\n')


def editor_class(name):
    """A check of CLASS in the editor: one row, one pass() or one snippet."""
    if name.startswith('akdLang '):
        file = Path('qa/snippets/akdlang.json')
        at = next(i for i, x in enumerate(file.read_text().splitlines()) if f'"{name}"' in x)
        return f'{file}#L{at+1}', json.dumps(json.loads(file.read_text())[name], ensure_ascii=False, indent=2)
    for file, start in EDITOR.items():
        lines = Path(file).read_text().splitlines()
        row = next((i for i, x in enumerate(lines) if x.startswith(f" ['{name}',")), None)
        if row is not None:
            shared = '\n'.join(x for x in lines if x.startswith(('const pessoa=', 'const ana=', 'const conta=', 'const nova=', 'const filha=', 'const forma=', 'const quadrado=')))
            return f'{file}#L{row+1}', shared+'\n'+lines[row]
        if any(f"pass('{name}')" in x for x in lines):
            return block(Path(file), f"pass('{name}')", start)
    raise SystemExit('origem ausente: ' + name)


def failure(label):
    """Scenario, file and name of a group of simulated failures."""
    name = re.sub(r'^PASS FALHAS | \(\d+ verificacoes\)$', '', label)
    for number, files in FAILURES.items():
        for file in map(Path, files):
            if re.search(r'''(done|group)\(["']''' + re.escape(name) + r'''["']\)|printf\("PASS FALHAS ''' + re.escape(name), file.read_text()):
                return number, file, name
    raise SystemExit('origem ausente: ' + label)


groups = {}
suite = {'PASS: '+r['case']['cat']+'/'+r['case']['name']: r for r in map(json.loads, (out/'suite.jsonl').read_text().splitlines())}
memory = {f"PASS {r['name']} [{r['mode']}]": r for r in map(json.loads, (out/'test-memory.jsonl').read_text().splitlines())}
for log in RUN:
    known = Counter(x for x in (proof/(log+'.txt')).read_text().splitlines() if x.startswith('PASS'))
    for label in (out/(log+'.log')).read_text().splitlines():
        if not label.startswith('PASS'):
            continue
        if known[label]:
            known[label] -= 1
            continue
        if log == 'ampliada':
            number = int(re.match(r'PASS: (?:LIB|CLASS|GEN)(\d+)/', label)[1])
        elif log == 'memoria':
            number = 509 if label.startswith('PASS polimorfismo_') else 493 if label.startswith('PASS heranca_') else 478 if label.startswith('PASS metodo_') else 465
        elif 'FALHAS textos de terceiros' in label:
            number = 446
        elif label.startswith('PASS FALHAS '):
            number = 537 if 'recusado pelo SQLite' in label or 'array Json' in label else 542 if 'FALHAS listas' in label else 558 if 'FALHAS mapas' in label else 511 if 'instrucao com erro' in label else 512 if 'SUPER atrasado' in label else 510 if 'polimorfismo' in label else 463 if 'objetos de CLASS' in label else 479 if 'metodos de CLASS' in label else 494 if 'heranca' in label else failure(label)[0]
        elif label.startswith('PASS IDIOMAS '):
            number = 545 if 'TRY' in label else 557 if 'Map' in label else 508 if 'polimorfismo' in label else 453 if 'CLASS' in label else 464 if 'objetos' in label else 477 if 'metodos' in label else 492 if 'heranca' in label else 446
        elif log == 'editor' and re.search(r'\bTRY |akdLang try$', label):
            number = 553
        elif log == 'editor' and re.search(r'\b(?:MAP|FOREACH) |akdLang foreach$', label):
            number = 560
        elif log == 'editor' and re.search(r'\bLIST ', label):
            number = 544
        elif log == 'editor' and re.search(r'\bE?CLASS |akdLang class$', label):
            number = 452
        elif log == 'editor' and re.search(r'\bOBJECT |akdLang object$', label):
            number = 462
        elif log == 'editor' and re.search(r'\bMETHOD |akdLang class with methods$', label):
            number = 476
        elif log == 'editor' and re.search(r'\bINHERIT |akdLang derived class$', label):
            number = 491
        elif log == 'editor' and re.search(r'\bVIRTUAL |akdLang abstract class$', label):
            number = 507
        elif label == 'PASS LIBS AKMAG':
            number = 536
        elif label.startswith('PASS GEN537 '):
            number = 537
        elif label.startswith('PASS GEN542 '):
            number = 542
        elif label.startswith('PASS GEN551 '):
            number = 551
        elif label.startswith('PASS GEN558 '):
            number = 558
        elif label.startswith('PASS CLASS463 '):
            number = 463
        else:
            number = 439 if log == 'sanitizers' else 437 if 'MODULES' in label else 438
        groups.setdefault(number, []).append((log, label))
    if +known:
        raise SystemExit(f'{log}: verificações ausentes da campanha: {+known}')

table = proof/'rastreabilidade.tsv'
rows = table.read_text().splitlines()
last = max(int(x.split('\t')[1][3:]) for x in rows[1:])
before = len(rows)-1
index, captures = [], []
for number in sorted(groups):
    scenario = f'CEN-{number}'
    name, what = SCENARIOS[number]
    page = docs/'scenarios'/(scenario+'.md')
    if page.exists():
        raise SystemExit(f'{scenario} já existe')
    cards = [f'# {scenario} · {name} · {what}\n']
    for log, label in groups[number]:
        last += 1
        case = f'CT-{last}'
        short = re.sub(r'^PASS:? ?((?:LIB|CLASS|GEN)\d+/)?', '', label)
        with (proof/(log+'.txt')).open('a') as stream:
            stream.write(label+'\n')
        line = len((proof/(log+'.txt')).read_text().splitlines())
        if log == 'ampliada':
            record = suite[label]
            code = suite_line(number, short)
            given, wanted, got, margin = suite_card(record)
        elif log == 'memoria':
            record = memory[label]
            code = memory_line(record['name'])
            given, wanted, got, margin = memory_card(record)
        else:
            if number in (452, 462, 476, 491, 507, 544, 553, 560):
                code, source = editor_class(short)
                given = 'Trecho do teste:\n\n'+fence(source, 'js')
            elif log == 'editor':
                file = Path('qa/test-modules.js' if number == 437 else 'qa/test-libraries.js')
                code, source = block(file, short, r"pass\('|module\.exports")
                given = 'Trecho do teste, em pasta temporária:\n\n'+fence(source, 'js')
            elif label.startswith('PASS FALHAS '):
                _, file, key = failure(label)
                code, source = block(file, key, r'done\("|^group\(|^static void|^extern "C" int __wrap|^int main')
                given = 'Trecho do teste, com o código do produto compilado com ASan e UBSan:\n\n'+fence(source, {'.c': 'c', '.cpp': 'cpp', '.py': 'python'}[file.suffix])
            elif label.startswith('PASS IDIOMAS '):
                file = Path('qa/test-idiomas.py')
                key = re.sub(r'^PASS IDIOMAS | \(\d+ verificacoes\)$', '', label)
                code, source = block(file, f"group('{key}')", r'^group\(')
                given = 'Trecho do teste, com o compilador instrumentado com ASan e UBSan:\n\n'+fence(source, 'python')
            elif number in (463, 537, 542, 551, 558):
                file = Path('qa/test-memory-sanitized.c')
                code, source = block(file, label.removeprefix('PASS '), r'puts\(')
                given = 'Trecho do teste, compilado com ASan e UBSan:\n\n'+fence(source, 'c')
            else:
                file = Path('qa/test-libraries-sanitized.c')
                key = short.removeprefix('LIBS ')
                code, source = block(file, key, r'done\("|^static void|^int main')
                given = 'Trecho do teste, compilado com ASan e UBSan:\n\n'+fence(source, 'c')
            wanted = 'Todas as asserções do trecho verdadeiras' + ('.' if log != 'sanitizers' else ', sem erro de memória ou comportamento indefinido.' if re.search('FALHAS|IDIOMAS', label) else ', sem erro de memória, comportamento indefinido ou vazamento.')
            got = f'Asserções conjuntas aprovadas, registro {quoted(label)}. O teste só emite PASS ou encerra com erro.'
            margin = 'A que consta no trecho.'
            record = {'name': label, 'source': source}
        captures.append(json.dumps(record, ensure_ascii=False))
        path, at = code.split('#')
        capture = f'{theme}.jsonl#L{len(captures)}'
        cards.append(f'''## {case}

{scenario} · {log} · `{short}` · Status **Aprovado**

- Descrição · {name} · {short}
- Funcionalidade · akdLang · {name}
- Objetivo · Conferir {what}, em `{short}`.
- Pré-condições · Linux x86-64, GCC, GMP, Python 3, Node.js, componentes de docs/SPRINT-09.md e compilação isolada de `{revision}`.
- Reprodução · `./build.sh` e `{RUN[log]}`. Procure `{label}`.
- Código · [{code}]({SOURCE}/{path}#{at})
- Evidências · [{log}.txt#L{line}](../evidence/{log}.txt#L{line}) e [{capture}](../evidence/{capture})
- Tolerância · {margin}

### Entrada

{given}

### Saída esperada

{wanted}

### Saída obtida

{got}
''')
        rows.append('\t'.join([scenario, case, f'scenarios/{scenario}.md#{case.lower()}', code, f'{log}.txt#L{line}', capture]))
        index.append(f'| [{case}](scenarios/{scenario}.md#{case.lower()}) | {scenario} | {log} | `{short}` |')
    page.write_text('\n'.join(cards))
if not captures:
    raise SystemExit('nenhuma verificação nova')
table.write_text('\n'.join(rows)+'\n')
(proof/(theme+'.jsonl')).write_text('\n'.join(captures)+'\n')
with (docs/'indice.md').open('a') as stream:
    stream.write('\n'.join(index)+'\n')

dots = lambda n: f'{n:,}'.replace(',', '.')
total, scenarios = len(rows)-1, len({x.split('\t')[0] for x in rows[1:]})
first = last-len(captures)+1
anchor = re.sub(r'[^\w\s-]', '', title.lower()).replace(' ', '-')
readme = docs/'README.md'
text, changed = re.subn(r'^\*\*[\d.]+ cenários e [\d.]+ verificações\.\*\*', f'**{dots(scenarios)} cenários e {dots(total)} verificações.** [{title}](#{anchor}) acrescenta {len(captures)} casos à base de {dots(before)}.', readme.read_text(), count=1, flags=re.M)
if changed != 1:
    raise SystemExit('total ausente em docs/tests/README.md')
listing = '\n'.join(f'- [CEN-{n} · {SCENARIOS[n][0]} · {SCENARIOS[n][1]}](scenarios/CEN-{n}.md) · {len(groups[n])}' for n in sorted(groups))
readme.write_text(text.rstrip('\n')+f'\n\n## {title}\n\n[Relatório]({theme}.md) · [Capturas](evidence/{theme}.jsonl)\n\n{listing}\n')

metrics = {}
for which in ('base', 'pr'):
    report = json.loads((out/f'coverage-{which}'/'resumo.json').read_text())
    for key, source in (('depois', 'akdlangc.cpp'), ('runtime', 'runtime.c')):
        for kind, prefix in (('linhas', 'Lines executed'), ('branches', 'Taken at least once')):
            metrics[f'{source} {kind}', which] = float(re.search(rf'^{prefix}:([0-9.]+)%', report[key], re.M)[1])
names = [k for k, which in metrics if which == 'base']
percent = lambda v: f'{v:.2f}%'.replace('.', ',')
coverage = '| Cobertura | Base | Esta entrega |\n|---|---:|---:|\n'+'\n'.join(f'| {k} | {percent(metrics[k, "base"])} | {percent(metrics[k, "pr"])} |' for k in names)
cases = '| Cenário | Casos | O que confere |\n|---|---:|---|\n'+'\n'.join(f'| [CEN-{n}](scenarios/CEN-{n}.md) · {SCENARIOS[n][0]} | {len(groups[n])} | {SCENARIOS[n][1][0].upper()+SCENARIOS[n][1][1:]} |' for n in sorted(groups))
(docs/(theme+'.md')).write_text(f'''# {title} · Evidências

Compilação isolada de `{revision}`, com {dots(before)} verificações antes desta entrega. As [capturas](evidence/{theme}.jsonl) vão de CT-{first} a CT-{last}. O [catálogo](README.md#{anchor}) passa a {dots(total)} verificações em {dots(scenarios)} cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv).

{cases}

{coverage}

{notes}'''.rstrip('\n')+'\n')
drops = [k for k in names if metrics[k, 'pr'] < metrics[k, 'base']]
if drops:
    print('Quedas de cobertura que exigem relatório em docs/tests/coverage:', drops)

sums = proof/'SHA256SUMS'
digests = dict(reversed(x.split('  ', 1)) for x in sums.read_text().splitlines())
for name in ['ampliada.txt', 'memoria.txt', 'editor.txt', 'sanitizers.txt', 'rastreabilidade.tsv', theme+'.jsonl']:
    digests[name] = hashlib.sha256((proof/name).read_bytes()).hexdigest()
sums.write_text(''.join(f'{v}  {k}\n' for k, v in digests.items()))
print(f'CT-{first} a CT-{last}: {total} verificações em {scenarios} cenários')
