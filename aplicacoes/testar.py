#!/usr/bin/env python3
"""Compila e testa as aplicações. Uso: python3 aplicacoes/testar.py [COMPILADOR]

Os valores esperados vêm de fórmulas ou da biblioteca padrão do Python, nunca
de uma execução anterior da própria aplicação."""
import concurrent.futures as cf
import csv, json, math, os, sqlite3, struct, subprocess, sys, tempfile, threading, zlib
from decimal import Decimal as D, ROUND_HALF_UP
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
COMPILER = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else str(HERE.parent / 'akdlangc')
ENV = {k: v for k, v in os.environ.items() if k.lower() not in ('http_proxy', 'https_proxy', 'all_proxy')}
ENV['AKDLANG_LANG'] = 'C'


class App:
    def __init__(self, source, folder):
        self.dir = Path(folder)
        self.exe = str(self.dir / 'programa')
        self.lines = []
        self.source = HERE / source
        r = subprocess.run([COMPILER, str(self.source), '-o', self.exe], capture_output=True, text=True, env=ENV)
        self.check('compila', r.returncode, 0, r.stderr)

    def check(self, name, got, want, detail=''):
        ok = got == want
        self.lines.append((ok, f'{"PASS" if ok else "FAIL"} APLICACAO {self.source.stem}: {name}'
                           + ('' if ok else f'\n obtido   {got!r}\n esperado {want!r}\n {detail}')))

    def run(self, *args, env=None):
        r = subprocess.run([self.exe, *map(str, args)], capture_output=True, text=True, cwd=self.dir,
                           env={**ENV, **(env or {})}, timeout=60)
        return r.returncode, r.stdout, r.stderr

    def ok(self, name, args, out, **kw):
        self.check(name, self.run(*args, **kw), (0, out, ''))

    def bad(self, name, args, part, **kw):
        """Um erro previsto: código 1, uma mensagem clara e nenhuma falha do runtime."""
        code, out, err = self.run(*args, **kw)
        self.check(name, (code, part in out, err), (1, True, ''), out)


def near(a, b, tol):
    return abs(float(a) - b) <= tol


def fields(text):
    return dict((line[:26].strip(), line[26:].strip()) for line in text.splitlines())


def orbital(folder):
    a = App('orbital/orbital.akdl', folder)
    gm, radius = 3.98600435507e14, 6371008.4
    rp, ra = radius + 400e3, radius + 35786e3
    axis = (rp + ra) / 2
    period = 2 * math.pi * math.sqrt(axis**3 / gm)
    code, out, err = a.run('terra', 400, 35786, 200, 'orbita.csv')
    f = fields(out)
    a.check('termina bem', (code, err), (0, ''), out)
    a.check('periodo da terceira lei de Kepler', near(f['Periodo (min)'], period / 60, 1e-3), True, out)
    for name, r in (('perigeu', rp), ('apogeu', ra)):
        a.check('velocidade no ' + name, near(f['Velocidade no ' + name].split()[0],
                math.sqrt(gm * (2 / r - 1 / axis)), 0.01), True, out)
    a.check('energia e fechamento', [f[k] for k in ('Erro no apogeu < 1 m', 'Volta fechada < 1 m',
            'Energia conservada')], ['TRUE'] * 3)
    rows = list(csv.DictReader(open(a.dir / 'orbita.csv')))
    a.check('linhas da trajetoria', len(rows), 201)
    # Todo ponto da trajetória fica na elipse com foco na origem.
    e = (ra - rp) / (ra + rp)
    worst = max(abs(math.hypot(float(r['x_km']), float(r['y_km'])) + e * float(r['x_km'])
                    - axis * (1 - e * e) / 1000) for r in rows)
    a.check('trajetoria na elipse', worst < 5, True, f'{worst} km')
    a.check('orbita circular', fields(a.run('lua', 100, 100, 100)[1])['Excentricidade'], '0.000000')
    a.bad('sem argumentos', [], 'Uso:')
    a.bad('corpo desconhecido', ['vulcano', 1, 2, 50], 'Corpo desconhecido')
    a.bad('numero invalido', ['terra', 'x', 2, 50], 'devem ser numeros')
    a.bad('apogeu abaixo do perigeu', ['terra', 500, 400, 50], 'perigeu <= apogeu')
    a.bad('pasta inexistente', ['terra', 400, 500, 50, 'nada/x.csv'], 'Nao foi possivel gravar')
    return a


def circuitos(folder):
    a = App('circuitos/circuitos.akdl', folder)
    data = a.source.parent
    a.ok('divisor de tensao', [data / 'divisor.csv'],
         'V(1) = 10.000000 V\nV(2) = 3.333333 V\nI(fonte 1) = 6.666667 mA\n')

    def circuit(name, *lines):
        (a.dir / name).write_text('tipo,a,b,valor\n' + ''.join(x + '\n' for x in lines))
        return name
    # Ponte de Wheatstone equilibrada: o resistor do meio não conduz.
    a.ok('ponte equilibrada', [circuit('ponte.csv', 'V,1,0,12', 'R,1,2,100', 'R,2,0,200', 'R,1,3,300', 'R,3,0,600',
         'R,2,3,50')], 'V(1) = 12.000000 V\nV(2) = 8.000000 V\nV(3) = 8.000000 V\nI(fonte 1) = 53.333333 mA\n')
    a.ok('fonte de corrente', [circuit('i.csv', 'I,1,0,0.002', 'R,1,0,1500')], 'V(1) = 3.000000 V\n')
    code, out, err = a.run(data / 'rc.csv', 0.005, 10000, 2)
    points = [tuple(map(float, x.split(','))) for x in out.splitlines()[1:]]
    a.check('carga do capacitor', (code, err, len(points), all(near(v, 5 * (1 - math.exp(-t / 1e-3)), 2e-3)
            for t, v in points)), (0, '', 11, True), out)
    a.bad('sem argumentos', [], 'Uso:')
    a.bad('arquivo inexistente', ['nada.csv'], 'Erro:')
    a.bad('tipo desconhecido', [circuit('x.csv', 'L,1,0,1')], 'componente 1: tipo desconhecido L')
    a.bad('resistor negativo', [circuit('n.csv', 'V,1,0,1', 'R,1,0,-5')], 'componente 2: o valor deve ser positivo')
    a.bad('valor invalido', [circuit('v.csv', 'R,1,0,dez')], 'valor nao numerico')
    a.bad('nos iguais', [circuit('s.csv', 'R,1,1,5')], 'nos invalidos')
    a.bad('grande demais', [circuit('g.csv', 'R,41,0,5')], 'de 1 a 40')
    a.bad('no inexistente', [data / 'rc.csv', 1, 100, 9], 'um no do circuito')
    a.bad('no solto', [circuit('solto.csv', 'V,1,0,5', 'R,1,0,10', 'C,2,0,1')], 'sem solucao unica')
    a.bad('fontes em paralelo', [circuit('par.csv', 'V,1,0,5', 'V,1,0,6'), 1, 100, 1], 'sem solucao unica')
    return a


def cadastro(folder):
    a = App('cadastro/cadastro.akdl', folder)
    db = 'clientes.db'
    evil = "Ana'; drop table cliente;--"
    a.ok('criar', [db, 'criar', evil, 'ana@x.org', 12345], 'Cliente criado\n')
    a.ok('criar com acentos', [db, 'criar', '  João Conceição ', 'joao@x.org', 100], 'Cliente criado\n')

    def table():
        with sqlite3.connect(a.dir / db) as c:
            return c.execute('select codigo, nome, email, saldo from cliente order by codigo').fetchall()
    a.check('texto nunca vira SQL', table(), [(1, evil, 'ana@x.org', 12345), (2, 'João Conceição', 'joao@x.org', 100)])
    a.bad('e-mail repetido', [db, 'criar', 'Outro', 'joao@x.org', 1], 'UNIQUE')
    a.bad('saldo negativo', [db, 'criar', 'Outro', 'o@x.org', -1], 'CHECK')
    a.bad('nome vazio', [db, 'criar', ' ', 'o@x.org', 1], 'nome e obrigatorio')
    a.bad('e-mail invalido', [db, 'criar', 'Outro', 'sem-arroba', 1], 'E-mail invalido')
    a.bad('saldo nao numerico', [db, 'criar', 'Outro', 'o@x.org', '1,50'], 'Numero invalido')
    a.ok('transferir', [db, 'transferir', 1, 2, 2345], 'Transferido R$ 23,45\n')
    a.bad('saldo insuficiente', [db, 'transferir', 1, 2, 999999], 'recusada')
    a.bad('destino inexistente', [db, 'transferir', 1, 9, 5], 'recusada')
    a.check('transferencia recusada nao muda nada', [r[3] for r in table()], [10000, 2445])
    a.ok('alterar', [db, 'alterar', 2, 'Maria', 'maria@x.org', 77], 'Cliente alterado\n')
    code, out, err = a.run(db, 'listar', 'MAR')
    a.check('buscar', (code, len(out.splitlines()), out.split()[:3], out.splitlines()[-1]),
            (0, 2, ['2', 'Maria', 'maria@x.org'], '1 cliente(s), saldo total R$ 0,77'))
    a.ok('excluir', [db, 'excluir', 1], 'Cliente excluido\n')
    a.bad('excluir de novo', [db, 'excluir', 1], 'Cliente nao encontrado')
    a.bad('sem argumentos', [], 'Uso:')
    a.bad('acao desconhecida', [db, 'apagar-tudo'], 'Uso:')
    a.bad('pasta inexistente', ['nada/x.db', 'listar'], 'Erro do banco')
    (a.dir / 'falso.db').write_text('isto nao e um banco' * 100)
    a.bad('arquivo que nao e banco', ['falso.db', 'listar'], 'Erro do banco')
    return a


def money(x):
    return 'R$ ' + f'{x:,.2f}'.translate(str.maketrans(',.', '.,'))


def cents(x):
    return x.quantize(D('0.01'), ROUND_HALF_UP)


def financeira(folder):
    a = App('financeira/financeira.akdl', folder)

    def schedule(kind, value, rate, n):
        """A mesma tabela, calculada à parte com decimal."""
        value, i = D(value), D(rate) / 100
        fixed = cents(value / n)
        if kind == 'price' and i:
            fixed = cents(value * i * (1 + i)**n / ((1 + i)**n - 1))
        left, total, rows = value, D(0), []
        for k in range(1, n + 1):
            interest = cents(left * i)
            paid = left + interest if k == n else fixed + (interest if kind == 'sac' else 0)
            left += interest - paid
            total += paid
            rows.append(f'{k:3}{money(paid):>16}{money(interest):>14}{money(left):>16}')
        return rows + [f'Total pago: {money(total)}, juros: {money(total - value)}']
    for case in (('price', '10000', '1.5', 6), ('price', '350000.55', '0.83', 360), ('price', '100', '0', 3),
                 ('sac', '1000', '1', 3), ('sac', '99999.99', '2.75', 48)):
        code, out, err = a.run(*case)
        a.check(' '.join(map(str, case)), (code, out.splitlines()[1:], err), (0, schedule(*case), ''))
    total = cents(D(1000) * D('1.01')**12)
    a.ok('juros compostos', ['juros', 1000, 1, 12], f'Montante: {money(total)}, juros: {money(total - 1000)}\n')
    a.ok('dinheiro exato', ['juros', '0.10', 0, 3], 'Montante: R$ 0,10, juros: R$ 0,00\n')
    a.ok('taxa interna de retorno', ['tir', -1000, 500, 600.5, 13.31], irr(-1000, 500, 600.5, 13.31))
    a.ok('TIR exata', ['tir', -100, 110], 'TIR: 10.0000% por periodo\n')
    a.bad('TIR sem retorno', ['tir', -5, -6], 'entradas e de saidas')
    a.bad('sem argumentos', [], 'Uso:')
    a.bad('virgula decimal', ['price', '10,50', 1, 2], 'devem ser numeros')
    a.bad('notacao cientifica', ['price', '1e5', 1, 2], 'devem ser numeros')
    a.bad('taxa negativa', ['sac', 10, -1, 2], 'taxa de 0 a 100')
    a.bad('meses demais', ['sac', 10, 1, 481], '1 a 480')
    return a


def irr(*flow):
    lo, hi = -0.9, 10.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if sum(v / (1 + mid)**k for k, v in enumerate(flow)) > 0 else (lo, mid)
    return f'TIR: {100 * lo:.4f}% por periodo\n'


def rest(folder):
    a = App('cliente-rest/rest.akdl', folder)
    tasks, seen, lock = {1: {'id': 1, 'titulo': 'Estudar akdLang', 'feita': False}}, [], threading.Lock()
    flaky = [2]

    class Api(BaseHTTPRequestHandler):
        protocol_version = 'HTTP/1.1'

        def log_message(self, *_):
            pass

        def answer(self, status, body, raw=None):
            data = raw if raw is not None else json.dumps(body, ensure_ascii=False).encode()
            self.send_response(status)
            self.send_header('Content-Length', str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def handle_any(self):
            size = int(self.headers.get('Content-Length') or 0)
            body = self.rfile.read(size)
            with lock:
                seen.append((self.command, self.path, self.headers.get('Authorization'), body.decode()))
                root, _, rest_ = self.path[1:].partition('/')
                if root == 'instavel':
                    flaky[0] -= 1
                    return self.answer(*((503, {'erro': 'ocupado'}) if flaky[0] >= 0 else (200, [])))
                if root == 'quebrada':
                    return self.answer(500, {'erro': 'defeito interno'})
                if root == 'invalida':
                    return self.answer(200, None, b'{"id": ')
                if root == 'estranha':
                    return self.answer(200, [{'id': 'um'}])
                if self.headers.get('Authorization') != 'Bearer segredo':
                    return self.answer(401, {'erro': 'token ausente ou errado'})
                parts = rest_.split('/')
                if self.command == 'GET':
                    return self.answer(200, list(tasks.values()))
                if self.command == 'POST':
                    new = max(tasks) + 1
                    tasks[new] = {'id': new, 'titulo': json.loads(body)['titulo'], 'feita': False}
                    return self.answer(201, tasks[new])
                key = int(parts[1])
                if key not in tasks:
                    return self.answer(404, {'erro': 'tarefa inexistente'})
                if self.command == 'PATCH':
                    tasks[key].update(json.loads(body))
                    return self.answer(200, tasks[key])
                del tasks[key]
                self.send_response(204)
                self.end_headers()
        do_GET = do_POST = do_PATCH = do_DELETE = handle_any

    server = ThreadingHTTPServer(('127.0.0.1', 0), Api)
    server.daemon_threads = True
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f'http://127.0.0.1:{server.server_port}/'
    url, token = base + 'v1', {'API_TOKEN': 'segredo'}
    a.ok('listar', [url, 'listar'], '  1 [ ] Estudar akdLang\n1 tarefa(s)\n', env=token)
    title = 'Revisão "final" \\ 日本'
    a.ok('criar', [url, 'criar', title], f'  2 [ ] {title}\n', env=token)
    a.check('corpo em JSON', json.loads(seen[-1][3]), {'titulo': title})
    a.ok('concluir', [url, 'concluir', 2], f'  2 [x] {title}\n', env=token)
    a.ok('excluir', [url, 'excluir', 1], 'Tarefa excluida\n', env=token)
    a.check('estado no servidor', list(tasks), [2])
    a.bad('tarefa inexistente', [url, 'concluir', 9], 'respondeu 404: tarefa inexistente', env=token)
    a.bad('sem token', [url, 'listar'], 'respondeu 401: token')
    code, out, err = a.run(url, 'listar', env={'API_TOKEN': 'errado-e-secreto'})
    a.check('token nao aparece', (code, 'secreto' in out + err), (1, False))
    a.ok('falha passageira', [base + 'instavel', 'listar'], '0 tarefa(s)\n')
    del seen[:]
    a.bad('servidor com defeito', [base + 'quebrada', 'criar', 'x'], 'respondeu 500: defeito interno')
    a.check('POST nao se repete', len(seen), 1)
    a.bad('JSON invalido', [base + 'invalida', 'listar'], 'Resposta invalida')
    a.bad('formato inesperado', [base + 'estranha', 'listar'], 'formato inesperado')
    a.bad('codigo invalido', [url, 'excluir', '../x'], 'Codigo invalido')
    a.bad('sem argumentos', [], 'Uso:')
    port = server.server_port
    server.shutdown()
    server.server_close()
    a.bad('servidor fora do ar', [f'http://127.0.0.1:{port}', 'listar'], 'Falha de rede')
    return a


def png(path):
    """Leitor mínimo de PNG de 8 bits, para não depender da biblioteca testada."""
    data, pos, idat = path.read_bytes(), 8, b''
    while pos < len(data):
        size, kind = struct.unpack('>I4s', data[pos:pos + 8])
        chunk = data[pos + 8:pos + 8 + size]
        if kind == b'IHDR':
            width, height, _, color = struct.unpack('>IIBB', chunk[:10])
        idat += chunk if kind == b'IDAT' else b''
        pos += size + 12
    n = {0: 1, 2: 3, 4: 2, 6: 4}[color]
    raw, rows, last = zlib.decompress(idat), [], bytes(width * n)
    for y in range(height):
        start = y * (width * n + 1)
        mode, line = raw[start], bytearray(raw[start + 1:start + 1 + width * n])
        for i in range(len(line)):
            left = line[i - n] if i >= n else 0
            up, corner = last[i], last[i - n] if i >= n else 0
            p = left + up - corner
            paeth = min((abs(p - left), 0, left), (abs(p - up), 1, up), (abs(p - corner), 2, corner))[2]
            line[i] = (line[i] + (0, left, up, (left + up) // 2, paeth)[mode]) & 255
        rows.append([tuple((line[x:x + 3] if n > 2 else line[x:x + 1] * 3)) for x in range(0, len(line), n)])
        last = line
    return rows


def imagens(folder):
    a = App('imagens/imagens.akdl', folder)
    a.check('imagem de teste', a.run('--teste', 't.png')[0], 0)
    t = png(a.dir / 't.png')
    inside = lambda x, y: (x - 48)**2 + (y - 32)**2 < 400
    a.check('pixels da imagem de teste', t, [[(250, 200, 40) if inside(x, y) else (20, 40, 90) for x in range(96)]
            for y in range(64)])

    def result(*ops):
        code, out, err = a.run('t.png', 'r.png', *ops)
        return png(a.dir / 'r.png') if code == 0 else (code, out, err)
    a.check('inverter', result('inverter'), [[tuple(255 - c for c in p) for p in r] for r in t])
    a.check('espelhar', result('espelhar'), [r[::-1] for r in t])
    a.check('virar', result('virar'), t[::-1])
    a.check('quatro quartos', result(*['girar=1'] * 4), t)
    a.check('recortar', result('recortar=30,20,25,10'), [r[30:55] for r in t[20:30]])
    a.check('brilho satura', result('brilho=20'), [[tuple(min(255, c + 20) for c in p) for p in r] for r in t])
    gray = result('cinza')
    a.check('cinza', all(p[0] == p[1] == p[2] for r in gray for p in r)
            and abs(gray[32][48][0] - (.299 * 250 + .587 * 200 + .114 * 40)) <= 12, True, gray[32][48])
    level = result('cinza', 'limiar=128')
    a.check('limiar', level, [[(255,) * 3 if inside(x, y) else (0,) * 3 for x in range(96)] for y in range(64)])
    small = result('tamanho=48x32')
    a.check('tamanho', (len(small), len(small[0])), (32, 48))
    code, out, err = a.run('t.png', 'r.jpg', 'desfocar=1.5')
    a.check('grava JPEG', (code, (a.dir / 'r.jpg').read_bytes()[:3], out.startswith('r.jpg: 96x64')),
            (0, b'\xff\xd8\xff', True), out + err)
    a.bad('sem argumentos', [], 'Uso:')
    a.bad('arquivo inexistente', ['nada.png', 'r.png'], 'Nao foi possivel ler')
    (a.dir / 'falsa.png').write_text('nao e imagem')
    a.bad('arquivo que nao e imagem', ['falsa.png', 'r.png'], 'Nao foi possivel ler')
    a.bad('pasta inexistente', ['t.png', 'nada/r.png'], 'Nao foi possivel gravar')
    for op in ('sepia', 'tamanho=0x5', 'tamanho=5', 'recortar=90,0,20,5', 'limiar=300', 'desfocar=-1', 'brilho=x',
               'girar=0.5'):
        a.bad('operacao ' + op, ['t.png', 'x.png', op], 'Operacao invalida: ' + op)
    a.check('operacao invalida nao grava', (a.dir / 'x.png').exists(), False)
    return a


def sinais(folder):
    a = App('sinais/sinais.akdl', folder)
    n, rate = 1000, 1000
    x = [1 + 2 * math.sin(2 * math.pi * 50 * k / rate) + .5 * math.sin(2 * math.pi * 200 * k / rate) for k in range(n)]
    (a.dir / 's.csv').write_text('tempo,v\n' + ''.join(f'{k / rate},{v:.12f}\n' for k, v in enumerate(x)))
    code, out, err = a.run('s.csv', 'v', rate, 100, 'f.csv')
    a.check('termina bem', (code, err), (0, ''), out)
    line = {r[:14].strip(): r[14:] for r in out.splitlines()}
    a.check('media', line['Media'], '1.0000')
    a.check('valor eficaz', line['Valor eficaz'], f'{math.sqrt(1 + 2 + .125):.4f}')
    a.check('pico', line['Pico'], f'{max(map(abs, x)):.4f}')
    a.check('frequencias', [' '.join(r.split()) for r in out.splitlines() if ' Hz' in r],
            ['50.000 Hz, amplitude 2.0000', '200.000 Hz, amplitude 0.5000'])
    y = [float(r['v']) for r in csv.DictReader(open(a.dir / 'f.csv'))]

    def amplitude(s, f):
        s = s[200:1000]  # sem o transitório do filtro, e com ciclos inteiros
        c = sum(v * math.cos(2 * math.pi * f * k / rate) for k, v in enumerate(s))
        q = sum(v * math.sin(2 * math.pi * f * k / rate) for k, v in enumerate(s))
        return 2 * math.hypot(c, q) / len(s)
    a.check('filtro conserva 50 Hz', near(amplitude(y, 50), 2, .03), True, amplitude(y, 50))
    a.check('filtro remove 200 Hz', amplitude(y, 200) < .005, True, amplitude(y, 200))
    a.bad('sem argumentos', [], 'Uso:')
    a.bad('coluna inexistente', ['s.csv', 'w', rate], 'Coluna inexistente: w')
    a.bad('taxa invalida', ['s.csv', 'v', 0], 'Taxa invalida')
    a.bad('corte acima do limite', ['s.csv', 'v', rate, 500, 'g.csv'], 'metade da taxa')
    a.bad('arquivo inexistente', ['nada.csv', 'v', 1], 'Erro:')
    (a.dir / 'c.csv').write_text('v\n' + '1\n' * 8 + 'x\n')
    a.bad('amostra invalida', ['c.csv', 'v', 1], 'Amostra 9 nao numerica: x')
    (a.dir / 'p.csv').write_text('v\n1\n2\n')
    a.bad('amostras de menos', ['p.csv', 'v', 1], 'de 8 a 4096')
    return a


def relatorio(folder):
    import statistics as st
    a = App('relatorios/relatorio.akdl', folder)
    source = a.source.parent / 'vendas.csv'
    rows = list(csv.DictReader(open(source)))
    values = [float(r['valor']) for r in rows]
    br = lambda v: money(v)[3:]
    a.ok('resumo', [source, 'regiao', 'valor', 'r.md'], f'6 registros em 3 grupos\nSoma    {br(sum(values))}\n'
         f'Media   {br(st.mean(values))}\nMediana {br(st.median(values))}\nDesvio  {br(st.pstdev(values))}\n')
    table = [[c.strip() for c in x.split('|')[1:-1]] for x in (a.dir / 'r.md').read_text().splitlines()[4:]]
    want = []
    for g in sorted({r['regiao'] for r in rows}):
        v = [float(r['valor']) for r in rows if r['regiao'] == g]
        want.append([g, str(len(v))] + [br(x) for x in (sum(v), st.mean(v), min(v), max(v))])
    a.check('tabela', table, want)
    (a.dir / 'p.csv').write_text('g;v\n"a;b";1\n"São|Paulo";2\n"a;b";3\n')
    code, out, err = a.run('p.csv', 'g', 'v', 'p.md', ';')
    a.check('separador, aspas e acentos', (code, [x[:12] for x in (a.dir / 'p.md').read_text().splitlines()[4:]]),
            (0, ['| São\\|Paulo', '| a;b | 2 | ']), out + err)
    big = ''.join(f'g{k % 100},{k}\n' for k in range(8192))
    (a.dir / 'b.csv').write_text('g,v\n' + big)
    a.check('8192 linhas', a.run('b.csv', 'g', 'v', 'b.md')[1].splitlines()[:2],
            ['8192 registros em 100 grupos', f'Soma    {br(8191 * 4096)}'])
    a.bad('sem argumentos', [], 'Uso:')
    a.bad('coluna inexistente', [source, 'pais', 'valor', 'r.md'], 'Coluna inexistente')
    a.bad('valor invalido', [source, 'regiao', 'produto', 'r.md'], 'Linha 2: valor nao numerico: cafe')
    a.bad('separador invalido', [source, 'regiao', 'valor', 'r.md', '--'], 'Separador invalido')
    a.bad('arquivo inexistente', ['nada.csv', 'a', 'b', 'r.md'], 'Erro:')
    a.bad('pasta inexistente', [source, 'regiao', 'valor', 'nada/r.md'], 'Nao foi possivel gravar')
    return a


def biblioteca(folder):
    a = App('biblioteca-propria/boletim.akdl', folder)
    a.ok('media e nome', [' maria DA silva', 7, 8.5, 9], 'Maria da Silva: media 8.45, conceito B\n')
    a.ok('acentos', ['ÉRICA de ávila', 10, 10, 10], 'Érica de Ávila: media 10.00, conceito A\n')
    a.ok('limite do conceito', ['x', 5, 5, 5], 'X: media 5.00, conceito C\n')
    a.ok('conceito D', ['x', 0, 0, 0], 'X: media 0.00, conceito D\n')
    a.bad('nota invalida', ['x', 'dez', 1, 1], 'Nota invalida: dez')
    a.bad('nota fora da faixa', ['x', 1, 11, 1], 'entre 0 e 10: 11')
    a.bad('sem argumentos', [], 'Uso:')
    # Outro programa usa a mesma biblioteca e viola o contrato dela.
    (a.dir / 'estatistica-escolar.akdl').write_bytes((a.source.parent / 'estatistica-escolar.akdl').read_bytes())
    (a.dir / 'mau.akdl').write_text('IMPORT_LIB "estatistica-escolar.akdl";\nInt Fcc_MAIN() ::\n Double $VR_A[2];\n'
                                    ' Double $VR_B[3];\n Psh >> Fcc_MEDIAPONDERADA($VR_A,$VR_B);\n ret 0;\n::EFcc\n')
    r = subprocess.run([COMPILER, 'exec', 'mau.akdl'], capture_output=True, text=True, cwd=a.dir, env=ENV)
    a.check('contrato da biblioteca', (r.returncode, 'notas e pesos com tamanhos diferentes' in r.stderr), (2, True),
            r.stderr)
    return a


def one(test):
    with tempfile.TemporaryDirectory() as folder:
        return test(folder).lines


if __name__ == '__main__':
    tests = [orbital, circuitos, cadastro, financeira, rest, imagens, sinais, relatorio, biblioteca]
    with cf.ThreadPoolExecutor() as pool:
        lines = [x for r in pool.map(one, tests) for x in r]
    print('\n'.join(x for _, x in lines))
    good = sum(ok for ok, _ in lines)
    print(f'RESULTADO APLICACOES {good}/{len(lines)}')
    sys.exit(good != len(lines))
