"""Real servers for the tests of AKDB and AKNET, only on the loopback address and
in a temporary directory. Passwords are random and reach the programs through the
environment, so none appears in a source, a report or a log."""
import atexit
import http.server
import json
import os
import pathlib
import random
import re
import secrets
import shutil
import signal
import socket
import socketserver
import ssl
import subprocess
import sys
import tempfile
import threading
import time

lock = threading.Lock()
lock_port = threading.Lock()
ready = None
processes = []


ATTEMPTS = 3
WAIT = 40  # seconds for a server to answer
LIMIT = 90  # no other attempt after these seconds
used = set()


class Missing(AssertionError):
    """The server is not installed: another attempt would not help."""


def free_port():
    """A free port that no other server here received. Those of the temporary range
    are left out: any connection could take one before the server opens it."""
    start = int(pathlib.Path('/proc/sys/net/ipv4/ip_local_port_range').read_text().split()[0])
    with lock_port:
        for _ in range(500):
            # Few ports are left when that range starts low. Then the system chooses.
            port = random.SystemRandom().randrange(10000, start) if start >= 15000 else 0
            with socket.socket() as s:
                try:
                    s.bind(('127.0.0.1', port))
                except OSError:
                    continue
                port = s.getsockname()[1]
            if port not in used:
                used.add(port)
                return port
    raise AssertionError('nenhuma porta livre')


def tool(name, *places):
    found = os.environ.get('AKD_' + name.upper().replace('-', '_')) or shutil.which(name) or next((p for p in places if os.path.exists(p)), None)
    if not found:
        raise Missing(f'servidor de teste ausente: {name}')
    return found


def finish(p):
    """Ends the server and what it started: each one has its own session."""
    def send(way):
        try:
            os.killpg(p.pid, way)
        except ProcessLookupError:
            pass
    send(signal.SIGTERM)
    try:
        p.wait(10)
    except subprocess.TimeoutExpired:
        pass
    send(signal.SIGKILL)  # also what ignored the first signal
    p.wait()


def quiet(command, wait=60, **kw):
    # A file, not a pipe: a process left behind would keep the pipe open.
    with tempfile.TemporaryFile() as out:
        p = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT, start_new_session=True, **kw)
        try:
            code = p.wait(wait)
        except subprocess.TimeoutExpired:
            code = f'sem resposta em {wait} s'
        if code:
            finish(p)
            out.seek(0)
            text = out.read().decode(errors='replace')
            errors = [line for line in text.splitlines() if 'ERROR' in line]
            raise AssertionError(f'{command[0]}: {code}: ' + '\n'.join([*errors[:5], text[-600:]]))


def launch(command, port, log, wait=None, **kw):
    wait = wait or WAIT
    with open(log, 'wb') as out:
        p = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=out, stderr=out, start_new_session=True, **kw)
    processes.append(p)
    end = time.monotonic() + wait
    reason = f'sem resposta em {wait} s'
    while time.monotonic() < end:
        if p.poll() is not None:
            reason = f'encerrou com codigo {p.returncode}'
            break
        try:
            socket.create_connection(('127.0.0.1', port), 1).close()
            return
        except OSError:
            time.sleep(.05)
    finish(p)
    processes.remove(p)
    raise AssertionError(f'{command[0]} nao iniciou, {reason}: {pathlib.Path(log).read_text(errors="replace")[-1500:]}')


class Handler(http.server.BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'

    def log_message(self, *_):
        pass

    def reply(self, code, body=b'', **headers):
        self.send_response(code)
        for name, value in headers.items():
            self.send_header(name.replace('_', '-'), value)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        if self.command != 'HEAD':
            self.wfile.write(body)

    def answer(self):
        body = self.rfile.read(int(self.headers.get('Content-Length', 0)))
        path = self.path
        if path.startswith('/echo'):
            self.reply(200, json.dumps({'method': self.command, 'path': path, 'x': self.headers.get('X-Teste'), 'type': self.headers.get('Content-Type'), 'body': body.decode()}, ensure_ascii=False).encode(), Content_Type='application/json', X_Eco='  sim ')
        elif path.startswith('/status/'):
            self.reply(int(path[8:]), b'erro')
        elif path == '/lento':
            time.sleep(1.5)
            self.reply(200)
        elif path == '/grande':
            self.reply(200, b'x' * 300000)
        elif path == '/binario':
            self.reply(200, bytes(range(256)))
        elif path == '/desvio':
            self.reply(302, b'desvio', Location='/echo')
        elif path == '/arquivo':
            self.reply(302, Location='file:///etc/hostname')
        elif path == '/corte':
            self.send_response(200)
            self.send_header('Content-Length', '100')
            self.end_headers()
            self.wfile.write(b'pouco')
            self.close_connection = True
        else:
            self.reply(404)

    do_GET = do_POST = do_PUT = do_PATCH = do_DELETE = do_HEAD = do_OPTIONS = answer


class Quiet(http.server.ThreadingHTTPServer):
    daemon_threads = True

    def handle_error(self, *_):
        pass


class Echo(socketserver.StreamRequestHandler):
    def handle(self):
        for line in self.rfile:
            command = line.strip()
            if command == b'fim':
                return
            if command == b'partes':  # a character of three bytes in two pieces
                self.wfile.write(b'a\xe2')
                time.sleep(.1)
                self.wfile.write(b'\x82\xac\n')
            elif command == b'nul':
                self.wfile.write(b'a\0b\n')
            elif command == b'incompleto':
                self.wfile.write(b'\xe2\x82')
                return
            elif command != b'silencio':
                self.wfile.write(line)


class Threads(socketserver.ThreadingMixIn, socketserver.TCPServer):
    daemon_threads = True
    allow_reuse_address = True

    def handle_error(self, *_):
        pass


def certificates(d):
    def make(name, subject, alt, issuer=None, days='2'):
        extra = ['-addext', f'subjectAltName={alt}'] if alt else []
        sign = ['-CA', str(d/f'{issuer}.pem'), '-CAkey', str(d/f'{issuer}.key'), '-addext', 'basicConstraints=critical,CA:FALSE'] if issuer else []
        quiet(['openssl', 'req', '-x509', '-newkey', 'ec', '-pkeyopt', 'ec_paramgen_curve:prime256v1', '-nodes', '-subj', subject, '-days', days, '-keyout', str(d/f'{name}.key'), '-out', str(d/f'{name}.pem'), *extra, *sign])
    make('ca', '/CN=AKD Teste CA', '')
    make('outra', '/CN=Outra CA', '')
    make('certo', '/CN=localhost', 'DNS:localhost,IP:127.0.0.1', 'ca')
    make('nome', '/CN=outro.invalid', 'DNS:outro.invalid', 'ca')


def serve(server):
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return str(server.server_address[1])


def web(d, env, home):
    env['AKD_HTTP'] = 'http://127.0.0.1:' + serve(Quiet(('127.0.0.1', 0), Handler))
    for name, key in [('certo', 'AKD_HTTPS'), ('nome', 'AKD_HTTPS_NOME')]:
        server = Quiet(('127.0.0.1', 0), Handler)
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        context.load_cert_chain(d/f'{name}.pem', d/f'{name}.key')
        server.socket = context.wrap_socket(server.socket, server_side=True, do_handshake_on_connect=False)
        env[key] = 'https://localhost:' + serve(server)
    env['AKD_CA'] = str(d/'ca.pem')
    env['AKD_CA_OUTRA'] = str(d/'outra.pem')
    env['AKD_ECO'] = serve(Threads(('127.0.0.1', 0), Echo))


def postgres(d, env, home):
    port, password = free_port(), secrets.token_hex(16)
    initdb = tool('initdb', *sorted(map(str, pathlib.Path('/usr/lib/postgresql').glob('*/bin/initdb')), reverse=True))
    (home/'senha').write_text(password)
    user = []
    if os.getuid() == 0:  # the server refuses to run as root
        shutil.chown(home, 'postgres')
        shutil.chown(home/'senha', 'postgres')
        user = ['runuser', '-u', 'postgres', '--']
    quiet([*user, initdb, '-D', str(home/'dados'), '-U', 'akd', '--pwfile', str(home/'senha'), '-A', 'scram-sha-256', '-E', 'UTF8', '--locale', 'C', '-N'], cwd='/')
    launch([*user, str(pathlib.Path(initdb).with_name('postgres')), '-D', str(home/'dados'), '-p', str(port), '-h', '127.0.0.1', '-k', '', '-F'], port, home/'log', cwd='/')
    env['AKD_PG'] = f'host=127.0.0.1 port={port} user=akd dbname=postgres password={password}'
    env['AKD_PG_ERRADO'] = f'host=127.0.0.1 port={port} user=akd dbname=postgres password=errada-{password}'


def oracle(image, home, port, password, env):
    """MySQL of Oracle, in a container. The same cases run on it."""
    settings = home/'senha'
    settings.touch(0o600)
    settings.write_text(f'MYSQL_RANDOM_ROOT_PASSWORD=1\nMYSQL_DATABASE=akd\nMYSQL_USER=akd\nMYSQL_PASSWORD={password}\n')
    for name in ['certo.pem', 'certo.key']:
        shutil.copy(home.parent/name, home/name)
        shutil.chown(home/name, 999, 999)  # the user mysql of the image
    launch(['docker', 'run', '--rm', '--network', 'host', '--env-file', str(settings), '-v', f'{home}:/certos:ro', image, f'--port={port}',
            '--mysqlx=OFF', '--bind-address=127.0.0.1', '--ssl-cert=/certos/certo.pem', '--ssl-key=/certos/certo.key'], port, home/'log')
    env['AKD_MYSQL'] = f'host=127.0.0.1 port={port} user=akd dbname=akd password={password}'


def mysql(d, env, home):
    port, password = free_port(), secrets.token_hex(16)
    if os.environ.get('AKD_MYSQL_IMAGEM'):
        return oracle(os.environ['AKD_MYSQL_IMAGEM'], home, port, password, env)
    (home/'inicio.sql').write_text("CREATE DATABASE akd CHARACTER SET utf8mb4;\n" + ' '.join(f"CREATE USER 'akd'@'{h}' IDENTIFIED BY '{password}';\nGRANT ALL ON akd.* TO 'akd'@'{h}';\n" for h in ['localhost', '127.0.0.1']))
    # At the start, the server removes the temporary tables of any other one in the same folder.
    (home/'tmp').mkdir()
    user = []
    for name in ['certo.pem', 'certo.key']:
        shutil.copy(d/name, home/name)
    if os.getuid() == 0:
        user = ['--user=mysql']
        for p in [home, *home.iterdir()]:
            shutil.chown(p, 'mysql')
    quiet([tool('mariadb-install-db', '/usr/bin/mariadb-install-db'), '--no-defaults', f'--datadir={home}/dados', f'--tmpdir={home}/tmp', '--auth-root-authentication-method=normal', '--skip-test-db', *user])
    launch([tool('mariadbd', '/usr/sbin/mariadbd'), '--no-defaults', f'--datadir={home}/dados', f'--tmpdir={home}/tmp', f'--socket={home}/s', f'--port={port}', '--bind-address=127.0.0.1', f'--init-file={home}/inicio.sql', f'--ssl-cert={home}/certo.pem', f'--ssl-key={home}/certo.key', *user], port, home/'log')
    env['AKD_MYSQL'] = f'host=127.0.0.1 port={port} user=akd dbname=akd password={password}'


def redis(d, env, home):
    port, password = free_port(), secrets.token_hex(16)
    (home/'conf').write_text(f'port {port}\nbind 127.0.0.1\nrequirepass {password}\nsave ""\ndir {home}\n')
    launch([tool('redis-server'), str(home/'conf')], port, home/'log')
    env['AKD_REDIS'] = f'port={port} password={password}'


def mongo(d, env, home):
    port = free_port()
    (home/'dados').mkdir()
    launch([tool('mongod'), '--dbpath', str(home/'dados'), '--port', str(port), '--bind_ip', '127.0.0.1', '--replSet', 'akd'], port, home/'log')
    env['AKD_MONGO'] = f'mongodb://127.0.0.1:{port}/akd?directConnection=true'
    # Transactions need a replica set. The library under test starts it.
    config = json.dumps({'replSetInitiate': {'_id': 'akd', 'members': [{'_id': 0, 'host': f'127.0.0.1:{port}'}]}})
    source = ('CALL_LIB AKDB;\nCALL_LIB AKJSON;\nCALL_LIB AKTIME;\nInt Fcc_MAIN() ::\n'
              f' Database $VR_D=Fcc_DBOPEN("mongodb","mongodb://127.0.0.1:{port}/admin?directConnection=true",20000); IF !($VR_D!=NULL) :: Psh >> Fcc_DBERR(); ret 9; ::EIF\n'
              f' IF !(Fcc_DBCOMMAND($VR_D,Fcc_JSONPARSE({json.dumps(config)}))!=NULL) :: Psh >> Fcc_DBERR(); ret 9; ::EIF\n'
              ' Int $VR_I; FOR $VR_I=0; $VR_I<400; $VR_I++ :: IF Fcc_JSONBOOL(Fcc_JSONGET(Fcc_DBCOMMAND($VR_D,Fcc_JSONPARSE("{\\"hello\\":1}")),"isWritablePrimary")) :: ret 0; ::EIF Fcc_SLEEP(50); ::EFOR ret 1;\n::EFcc\n')
    (home/'inicio.akdl').write_text(source)
    quiet([str(pathlib.Path(__file__).parents[2]/'akdlangc'), str(home/'inicio.akdl'), '-o', str(home/'inicio')])
    quiet([str(home/'inicio')])


def stop():
    # The number of one that already ended may belong to another program.
    running = [p for p in processes if p.poll() is None]
    for p in running:
        p.terminate()
    for p in running:
        finish(p)
    processes.clear()
    if ready is not None and 'AKD_DIR' in ready:
        shutil.rmtree(ready['AKD_DIR'], ignore_errors=True)


def start(function, d, env, failures):
    """Starts one server. Each attempt has its own folder and port, and says why it failed."""
    begin = time.monotonic()
    for attempt in range(1, ATTEMPTS + 1):
        home = pathlib.Path(tempfile.mkdtemp(prefix=function.__name__ + '-', dir=d))
        home.chmod(0o755)
        try:
            function(d, env, home)
            failures.pop(function.__name__, None)
            return
        except Exception as e:  # reported by the cases that need this server
            failures[function.__name__] = str(e)
            print(f'servidor de teste {function.__name__}, tentativa {attempt} de {ATTEMPTS}: {e!r}', flush=True)
            for p in [p for p in processes if str(home) in ' '.join(map(str, p.args))]:
                finish(p)
                processes.remove(p)
            if isinstance(e, Missing) or time.monotonic() - begin > LIMIT:
                return


def environment(source):
    """The environment of a program: with the servers when the source asks for them."""
    global ready
    if source.startswith('// LD_LIBRARY_PATH=.'):  # components beside the program hide those of the system
        return {**os.environ, 'LD_LIBRARY_PATH': '.'}
    memory = re.search(r'// AKDLANG_MEMORY=(\S*)', source)
    if memory:
        return {**os.environ, 'AKDLANG_MEMORY': memory[1]}
    if 'Fcc_ENV("AKD_' not in source:
        return None
    with lock:
        if ready is None:
            d = pathlib.Path(tempfile.mkdtemp(prefix='akd-srv-'))
            d.chmod(0o755)
            ready = {'AKD_DIR': str(d)}
            atexit.register(stop)
            # The servers are in other sessions, which the signal does not reach.
            if threading.current_thread() is threading.main_thread() and signal.getsignal(signal.SIGTERM) == signal.SIG_DFL:
                signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))
            certificates(d)
            failures = {}

            threads = [threading.Thread(target=start, args=(f, d, ready, failures)) for f in (web, postgres, mysql, redis, mongo)]
            for t in threads:
                t.start()
            for t in threads:
                t.join()
            ready['AKD_FALHAS'] = json.dumps(failures, ensure_ascii=False)
            if failures:
                print('servidores de teste com falha:', failures, flush=True)
    base = {k: v for k, v in os.environ.items() if not k.lower().endswith('_proxy')}
    return {**base, **ready}
