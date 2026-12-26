#!/usr/bin/env python3
"""Install the real .deb in a PTY; verify every row of the approved logo."""
import errno
import fcntl
import os
import pty
import select
import signal
import struct
import subprocess
import sys
import termios
import time

import pyte

version = subprocess.check_output(
    ["dpkg-deb", "-f", "/pacote/akdlang.deb", "Version"], text=True
).strip().replace("~", "-")
columns, rows = map(int, sys.argv[1:]) if len(sys.argv) == 3 else (80, 24)
dimensions = f"{columns}x{rows}"
size = struct.pack("HHHH", rows, columns, 0, 0)
screen = pyte.Screen(columns, rows)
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
banner_seen = False
capture = None
raw = bytearray()
# Require the complete approved 10-row alpha in order, on one rendered frame.
logo = ["========      =====","=============    ====","=====     ======  ====","====        ===== ====","====         =========","=====         ========","=====        ========","======     ===== =====","=============   ==========","========      ========"]

def full_logo(view):
    lines = view.splitlines()
    return any(all(row in line for row, line in zip(logo, lines[start:start+len(logo)]))
               for start in range(len(lines)-len(logo)+1))

required = ["akdLang SE " + version, "Standard Edition",
            "Academic Knowledge Development Language",
            "akdlang config set language <your_lang>",
            "Language of the akdLang messages:", "en-US English", "pt-BR"]
try:
    while time.monotonic() < deadline:
        if select.select([fd], [], [], 0.3)[0]:
            try:
                data = os.read(fd, 8192)
            except OSError as exc:
                if exc.errno != errno.EIO:
                    raise
                break
            if not data:
                break
            raw.extend(data)
            stream.feed(data)
            continue
        # Evaluate a settled frame, not a partially rendered dialog.
        view = "\n".join(screen.display)
        banner_visible = all(word in view for word in required[:4]) and full_logo(view)
        menu_visible = all(word in view for word in required[4:])
        if banner_visible and not banner_seen:
            banner_seen = True
            print(f"INSTALLER BANNER {dimensions}:\n" + view, flush=True)
            if rows >= 40:
                assert menu_visible and all(code in view for code in ("en-US", "pt-BR", "es-ES", "fr-FR", "de-DE", "ja-JP", "zh-CN")), "Roomy dialog must show the full logo and all seven options together"
            if not menu_visible:
                # Debconf may use a message box before the language menu.
                os.write(fd, b"\r")
                continue
        if not selected and banner_seen and menu_visible:
            capture = view
            print(f"INSTALLER SCREEN {dimensions}:\n" + view, flush=True)
            # Default en-US; five downward movements select Japanese.
            # xterm application cursor mode uses SS3, otherwise CSI.
            cursor = b"\x1bOB" if (1 << 5) in screen.mode else b"\x1b[B"
            for _ in range(5):
                os.write(fd, cursor)
                time.sleep(0.15)
            os.write(fd, b"\r")
            selected = True
    else:
        print(f"LAST SCREEN {dimensions}:\n" + "\n".join(screen.display), flush=True)
        print("TERMINAL TAIL:", repr(bytes(raw[-16000:])), flush=True)
        raise RuntimeError("Installer did not finish within 180 seconds")
    _, status = os.waitpid(pid, 0)
    pid = None
    if capture is None:
        print(f"LAST SCREEN {dimensions}:\n" + "\n".join(screen.display))
        raise AssertionError("The real dialog did not display all required text")
    assert os.waitstatus_to_exitcode(status) == 0, status
    print(f"PASS INSTALLER {dimensions}: all 10 logo rows visible and dialog completed")
finally:
    os.close(fd)
    if pid is not None:
        try:
            os.kill(pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
        os.waitpid(pid, 0)
