#!/usr/bin/env python3
"""Install the real .deb in a PTY with 80 columns and 24 rows."""
import errno
import fcntl
import os
import pty
import select
import signal
import struct
import subprocess
import termios
import time

import pyte

version = subprocess.check_output(
    ["dpkg-deb", "-f", "/pacote/akdlang.deb", "Version"], text=True
).strip().replace("~", "-")
size = struct.pack("HHHH", 24, 80, 0, 0)
screen = pyte.Screen(80, 24)
stream = pyte.ByteStream(screen)
pid, fd = pty.fork()
if pid == 0:
    fcntl.ioctl(0, termios.TIOCSWINSZ, size)
    os.environ.update(TERM="xterm", LANG="pt_BR.UTF-8",
                      LC_ALL="pt_BR.UTF-8", DEBIAN_FRONTEND="dialog")
    os.execvp("apt-get", ["apt-get", "install", "-y", "/pacote/akdlang.deb"])

fcntl.ioctl(fd, termios.TIOCSWINSZ, size)
deadline = time.monotonic() + 180
selected = False
capture = None
required = ["akdLang SE " + version, "Standard Edition",
            "Academic Knowledge Development Language",
            "akdlang config set language <your_lang>",
            "Language of the akdLang messages:", "en-US English", "pt-BR"]
try:
    while time.monotonic() < deadline:
        if not select.select([fd], [], [], 0.2)[0]:
            continue
        try:
            data = os.read(fd, 8192)
        except OSError as exc:
            if exc.errno != errno.EIO:
                raise
            break
        if not data:
            break
        stream.feed(data)
        view = "\n".join(screen.display)
        if not selected and all(word in view for word in required):
            capture = view
            print("INSTALLER SCREEN 80x24:\n" + view, flush=True)
            # Default en-US; five downward movements select Japanese.
            # xterm application cursor mode uses SS3, otherwise CSI.
            cursor = b"\x1bOB" if (1 << 5) in screen.mode else b"\x1b[B"
            for _ in range(5):
                os.write(fd, cursor)
                time.sleep(0.15)
            os.write(fd, b"\r")
            selected = True
    else:
        raise RuntimeError("Installer did not finish within 180 seconds")
    _, status = os.waitpid(pid, 0)
    pid = None
    if capture is None:
        print("LAST SCREEN 80x24:\n" + "\n".join(screen.display))
        raise AssertionError("The real dialog did not display all required text")
    assert os.waitstatus_to_exitcode(status) == 0, status
    print("PASS INSTALLER 80x24: text visible and dialog completed")
finally:
    os.close(fd)
    if pid is not None:
        try:
            os.kill(pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
        os.waitpid(pid, 0)
