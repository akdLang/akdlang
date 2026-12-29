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
    calls = []

    def absent(folder, env, home):
        calls.append(home)
        servidores.tool('akd-servidor-inexistente')
    start(absent, d, env, failed)
    check('ausente-nao-repete', (len(calls), failed['absent']), (1, 'servidor de teste ausente: akd-servidor-inexistente'))

    servidores.stop()
    try:
        socket.create_connection(('127.0.0.1', ports[0]), 1).close()
        check('encerramento', False)
    except OSError:
        check('encerramento', True)

print(f'{checks-failures}/{checks} verificacoes dos servidores de teste')
sys.exit(bool(failures))
