"""Transport backends between Zobra and the Zanop Kernel."""

from __future__ import annotations

import os
import socket
import time
from pathlib import Path
from typing import Optional

FRAME_BEGIN = "\x02"  # STX - request framing used by KernelConnection
FRAME_END = "\x03"    # ETX

# Default QEMU serial forwarding port used by Zanop's run scripts.
DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 444

DEFAULT_PORTS = (444, 1234)  # common QEMU -serial tcp: ports

KERNEL_REPO_NAME = "zanop-kernel"


class KernelTransport:
    """Base class for a bidirectional byte transport to the kernel.

    A transport only needs to implement ``open``, ``close``, ``write``
    and ``read_line``. The protocol layer
    (:class:`Zobra.kernel.protocol.KernelConnection`) builds commands on
    top of it.
    """

    def open(self) -> None:  # pragma: no cover - interface
        raise NotImplementedError

    def close(self) -> None:  # pragma: no cover - interface
        raise NotImplementedError

    def write(self, data: str) -> None:  # pragma: no cover - interface
        raise NotImplementedError

    def read_line(self, timeout: float = 5.0) -> str:  # pragma: no cover
        raise NotImplementedError

    def __enter__(self) -> "KernelTransport":
        self.open()
        return self

    def __exit__(self, *exc) -> None:
        self.close()


def find_kernel_source(start: Optional[Path] = None) -> Optional[Path]:
    """Locate the sibling ``zanop-kernel`` folder.

    Searches upwards from ``start`` (default: this file's location) for
    a directory named ``zanop-kernel``. Returns ``None`` when absent.
    """
    current = Path(start or Path(__file__).resolve()).resolve()
    for base in [current, *current.parents]:
        candidate = base / KERNEL_REPO_NAME
        if candidate.is_dir() and (candidate / "src").is_dir():
            return candidate
    return None


class QemuSerial(KernelTransport):
    """COM1-over-TCP transport.

    Zanop's serial driver uses COM1 (0x3F8). When the kernel is booted
    with QEMU using e.g. ``-serial tcp:127.0.0.1:444,server,nowait``,
    COM1 bytes travel over that TCP socket, so Zobra can send ECMXS
    shell commands and read kernel output directly.
    """

    def __init__(self, host: str = DEFAULT_HOST, port: int = DEFAULT_PORT,
                 timeout: float = 5.0) -> None:
        self.host = host
        self.port = port
        self.timeout = timeout
        self._sock: Optional[socket.socket] = None

    def open(self) -> None:
        self._sock = socket.create_connection((self.host, self.port),
                                              timeout=self.timeout)
        self._sock.settimeout(self.timeout)

    def close(self) -> None:
        if self._sock is not None:
            try:
                self._sock.close()
            finally:
                self._sock = None

    def write(self, data: str) -> None:
        if self._sock is None:
            raise OSError("transport is not open")
        # The kernel's serial driver expects CRLF line endings; strip the
        # STX/ETX framing bytes the protocol layer adds for the loopback.
        payload = data.strip().replace("\x02", "").replace("\x03", "")
        payload = payload.replace("\n", "\r\n")
        if not payload.endswith("\r\n"):
            payload += "\r\n"
        self._sock.sendall(payload.encode("utf-8"))

    def read_line(self, timeout: float = 5.0) -> str:
        if self._sock is None:
            raise OSError("transport is not open")
        self._sock.settimeout(timeout)
        buf = bytearray()
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            try:
                chunk = self._sock.recv(1)
            except socket.timeout:
                break
            if not chunk:
                break
            ch = chunk[0]
            if ch in (0x0A,):  # \n
                if buf:
                    break
                continue
            if ch == 0x0D:  # \r — the kernel sends \r\n
                continue
            buf.append(ch)
        return buf.decode("utf-8", errors="replace")


class Loopback(KernelTransport):
    """In-process simulated kernel.

    Answers requests without a running kernel so tests and development
    work anywhere. It accepts ECMXS-style commands and returns canned,
    plausible responses; anything unknown yields ``ok:unknown``.
    """

    def __init__(self) -> None:
        self.open()

    def open(self) -> None:
        self._buffer: list[str] = []

    def close(self) -> None:
        self._buffer.clear()

    def write(self, data: str) -> None:
        self._buffer.append(data.strip().replace(FRAME_BEGIN, "").replace(FRAME_END, ""))

    def read_line(self, timeout: float = 5.0) -> str:
        if not self._buffer:
            return ""
        cmd = self._buffer.pop(0)
        parts = cmd.split()
        head = parts[0] if parts else ""
        if head == "sy" and len(parts) > 1 and parts[1] == "stat":
            return ("ok:sy stat --sim "
                    "arch=x86_64 kernel=zanop posix=partial ram=1024M")
        if head == "con":
            return "ok:con acc boot binaries home mount misc temp system"
        if head == "lis" and len(parts) > 1 and parts[1] == "app":
            return "ok:lis app hello calculator"
        if head == "uname" or (head == "sy" and "ver" in parts):
            return "ok:Zanop Kernel 0.0.9 x86_64 (simulated)"
        return f"ok:unknown {cmd}"


def auto_transport(host: str = DEFAULT_HOST,
                   port: int = DEFAULT_PORT) -> KernelTransport:
    """Pick a transport: live kernel over QEMU serial if reachable,
    otherwise a :class:`Loopback` simulation."""
    for candidate in ((host, port), *[(host, p) for p in DEFAULT_PORTS]):
        h, p = candidate
        sock = socket.socket()
        sock.settimeout(0.5)
        try:
            sock.connect((h, p))
            sock.close()
            return QemuSerial(h, p)
        except OSError:
            pass
        finally:
            try:
                sock.close()
            except OSError:
                pass
    return Loopback()
