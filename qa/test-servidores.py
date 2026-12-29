#!/usr/bin/env python3
"""The start of the test servers: ports, attempts, and the reason of a failure.
Uses small fake servers, so that each problem happens every time."""
import contextlib
import io
import os
from pathlib import Path
import socket
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, str(Path(__file__).parent/'libraries'))
import servidores  # noqa: E402

failures = checks = 0
LISTEN = "import socket,sys,time; s=socket.create_server(('127.0.0.1',int(sys.argv[1]))); time.sleep(60)"


class Busy:
    def __enter__(self):
        return self

    def __exit__(self, *_):
        pass

    def bind(self, _):
        raise OSError


def check(name, got, want=True):
    global failures, checks
    checks += 1
    failures += got != want
    print(f'PASS SERVIDORES {name}' if got == want else f'FAIL SERVIDORES {name}: {str(got)[:400]}; esperado {want}')


def raised(function, *args, **kw):
    try:
        function(*args, **kw)
    except AssertionError as e:
        return str(e)
    return ''


def start(function, *args):
    """What the start prints, which here is not a problem of a real server."""
    with contextlib.redirect_stdout(io.StringIO()) as out:
        servidores.start(function, *args)
    return out.getvalue().splitlines()


def alive(mark):
    return subprocess.run(['pgrep', '-f', mark], capture_output=True).returncode == 0


with tempfile.TemporaryDirectory(prefix='akd-servidores-') as folder:
    d = Path(folder)
    log = d/'log'
    first = int(Path('/proc/sys/net/ipv4/ip_local_port_range').read_text().split()[0])
    ports = [servidores.free_port() for _ in range(500)]
    check('portas-distintas', len(set(ports)), 500)
    check('portas-fora-da-faixa-temporaria', all(1024 < p < first for p in ports))

    # A system whose temporary range starts low, and one without free ports.
    read = Path.read_text
    for low in (1024, 5001, 14999, 15000):
        Path.read_text = lambda *_, low=low, **__: f'{low}\t65535\n'
        ports_low = [servidores.free_port() for _ in range(200)]
        check(f'portas-faixa-{low}', len(set(ports_low)) == 200 and min(ports_low) >= 1024)
    Path.read_text = read
    bind, servidores.socket.socket = socket.socket, Busy
    check('sem-porta-livre', raised(servidores.free_port), 'nenhuma porta livre')
    servidores.socket.socket = bind

    servidores.launch([sys.executable, '-c', LISTEN, str(ports[0])], ports[0], log)
    check('servidor-inicia', len(servidores.processes), 1)
    text = raised(servidores.launch, [sys.executable, '-c', 'import sys; print("motivo"); sys.exit(3)'], ports[1], log)
    check('encerrado-diz-o-motivo', 'encerrou com codigo 3' in text and 'motivo' in text)
    mark = f'akd-preso-{os.getpid()}'
    begin = time.monotonic()
    text = raised(servidores.launch, ['sh', '-c', f'echo preso; sleep 60; : {mark}'], ports[2], log, wait=1)
    check('sem-resposta-diz-o-motivo', 'sem resposta em 1 s' in text and 'preso' in text)
    check('sem-resposta-nao-espera-mais', time.monotonic() - begin < 10)
    check('sem-resposta-nao-deixa-processo', alive(mark), False)
    check('so-o-que-iniciou-permanece', len(servidores.processes), 1)

    # The process that stays behind keeps the output open.
    begin = time.monotonic()
    text = raised(servidores.quiet, ['sh', '-c', f'echo ERROR inicio; sh -c "sleep 60; : {mark}" & wait'], wait=1)
    check('comando-preso', 'sem resposta em 1 s' in text and 'ERROR inicio' in text and time.monotonic() - begin < 10)
    check('comando-preso-nao-deixa-processo', alive(mark), False)

    text = raised(servidores.quiet, ['sh', '-c', f'sh -c "trap : TERM; while :; do sleep 1; done; : {mark}" & sleep .3; exit 4'])
    check('comando-com-erro-nao-deixa-processo', (': 4: ' in text, alive(mark)), (True, False))

    homes = []

    def after(n):
        def server(folder, env, home):
            homes.append(home)
            assert len(homes) > n, 'ainda nao'
            env['AKD_FALSO'] = 'pronto'
        return server
    env, failed = {}, {}
    lines = start(after(2), d, env, failed)
    check('tentativas-visiveis', lines, [f"servidor de teste server, tentativa {n} de 3: AssertionError('ainda nao')" for n in (1, 2)])
    check('nova-tentativa', (env, failed, len(homes)), ({'AKD_FALSO': 'pronto'}, {}, 3))
    check('diretorio-por-tentativa', len(set(homes)), 3)
    homes.clear()
    env, failed = {}, {}
    start(after(9), d, env, failed)
    check('desiste-e-registra', (env, failed, len(homes)), ({}, {'server': 'ainda nao'}, servidores.ATTEMPTS))
    # The server starts but its preparation fails.
    def half(folder, env, home):
        port = servidores.free_port()
        servidores.launch([sys.executable, '-c', LISTEN, str(port), str(home), mark], port, home/'log')
        raise AssertionError('preparo')
    start(half, d, env, failed)
    check('preparo-com-erro-nao-deixa-servidor', (failed['half'], len(servidores.processes), alive(mark)), ('preparo', 1, False))
    limit, servidores.LIMIT = servidores.LIMIT, -1
    check('limite-de-tempo', len(start(half, d, env, failed)), 1)
    servidores.LIMIT = limit
    # MariaDB removes the temporary tables of another server in the same folder.
    real, commands = (servidores.quiet, servidores.launch, servidores.tool), []
    servidores.quiet = servidores.launch = lambda command, *_, **__: commands.append(command)
    servidores.tool = lambda name, *_: name
    home = d/'mariadb'
    home.mkdir()
    for name in ('certo.pem', 'certo.key'):
        (d/name).touch()
    os_getuid, os.getuid = os.getuid, lambda: 1
    servidores.mysql(d, {}, home)
    os.getuid = os_getuid
    servidores.quiet, servidores.launch, servidores.tool = real
    check('mariadb-pasta-temporaria-propria', [f'--tmpdir={home}/tmp' in c for c in commands], [True, True])
    calls = []

    def absent(folder, env, home):
        calls.append(home)
        servidores.tool('akd-servidor-inexistente')
    start(absent, d, env, failed)
    check('ausente-nao-repete', (len(calls), failed['absent']), (1, 'servidor de teste ausente: akd-servidor-inexistente'))

    # The suite is interrupted: its servers end with it.
    for way in ('TERM', 'INT'):
        source = f"""import os,signal,sys; sys.path.insert(0,{str(Path(servidores.__file__).parent)!r}); import servidores as s
def fake(d,env,home):
    port=s.free_port(); s.launch([sys.executable,'-c',{LISTEN!r},str(port),{mark!r}],port,home/'log')
s.certificates=lambda d:None
s.web=s.postgres=s.mysql=s.redis=s.mongo=fake
s.environment('Fcc_ENV("AKD_PG")'); print(len(s.processes),flush=True)
os.killpg(0,signal.SIG{way}); import time; time.sleep(30)"""
        p = subprocess.run([sys.executable, '-c', source], capture_output=True, text=True, start_new_session=True, timeout=60)
        check('suite-interrompida-'+way, (p.stdout, alive(mark)), ('5\n', False))

    # One that already ended is not signalled: its number may have another owner.
    gone = subprocess.Popen(['true'])
    gone.wait()
    servidores.processes.append(gone)
    sent, killpg = [], os.killpg
    os.killpg = lambda pid, way: (sent.append(pid), killpg(pid, way))
    servidores.stop()
    os.killpg = killpg
    check('encerrado-nao-recebe-sinal', gone.pid in sent, False)
    try:
        socket.create_connection(('127.0.0.1', ports[0]), 1).close()
        check('encerramento', False)
    except OSError:
        check('encerramento', True)

print(f'{checks-failures}/{checks} verificacoes dos servidores de teste')
sys.exit(bool(failures))
