"""Request/response protocol spoken over a :class:`KernelTransport`.

Commands are ECMXS (Zanop Shell) command lines, e.g. ``sy stat`` or
``con``; the kernel's terminal echoes its output on COM1. Zobra wraps
each command in a request frame and collects the response lines into a
:class:`KernelResponse`.
"""

from __future__ import annotations

from typing import List, Optional

from Zobra.kernel.transport import KernelTransport, auto_transport

FRAME_BEGIN = "\x02"  # STX
FRAME_END = "\x03"    # ETX


class ZobraError(RuntimeError):
    """Raised when the kernel reports an error or communication fails."""


class KernelResponse:
    """Result of one kernel command."""

    def __init__(self, command: str, lines: List[str]) -> None:
        self.command = command
        self.lines = lines

    def __str__(self) -> str:
        return "\n".join(self.lines)

    def __repr__(self) -> str:
        return f"<KernelResponse {self.command!r} ({len(self.lines)} lines)>"

    @property
    def ok(self) -> bool:
        return not any(line.startswith("err:") for line in self.lines)

    @property
    def text(self) -> str:
        return "\n".join(self.lines)


class KernelConnection:
    """High-level connection to the Zanop Kernel."""

    def __init__(self, transport: Optional[KernelTransport] = None,
                 auto_open: bool = True) -> None:
        self.transport = transport or auto_transport()
        self._open = False
        if auto_open:
            self.open()

    def open(self) -> None:
        if not self._open:
            self.transport.open()
            self._open = True

    def close(self) -> None:
        if self._open:
            self.transport.close()
            self._open = False

    def __enter__(self) -> "KernelConnection":
        self.open()
        return self

    def __exit__(self, *exc) -> None:
        self.close()

    # -- raw ------------------------------------------------------------
    def send(self, command: str, lines: int = 8,
             timeout: float = 2.0) -> KernelResponse:
        """Send one command and read up to ``lines`` response lines."""
        if not self._open:
            raise ZobraError("connection is closed")
        self.transport.write(FRAME_BEGIN + command + FRAME_END)
        collected: List[str] = []
        for _ in range(lines):
            line = self.transport.read_line(timeout=timeout).strip()
            if not line:
                if collected:
                    break
                continue
            collected.append(line)
            if "\x03" in line or line.startswith("ok:") or line.startswith("err:"):
                break
        return KernelResponse(command, collected)

    # -- convenience commands (ECMXS vocabulary) -------------------------
    def list_dir(self, path: str = "") -> KernelResponse:
        return self.send(f"con {path}".strip())

    def system_stats(self) -> KernelResponse:
        return self.send("sy stat")

    def list_apps(self) -> KernelResponse:
        return self.send("lis app")

    def ping(self) -> KernelResponse:
        return self.send("frt -i -p 1 127.0.0.1")
