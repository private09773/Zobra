"""Zobra — the official Python library of Zanop OS.

Zobra provides the TUI and GUI application APIs of Zanop OS and a
communication layer that talks to the Zanop Kernel (a freestanding
x86-64 kernel) living in the sibling ``zanop-kernel`` folder.

Communication backends (in order of preference):

* ``QemuSerial`` — the kernel writes shell/terminal output to COM1
  (0x3F8) and reads keyboard input from it (see
  ``zanop-kernel/src/drivers/serial.*``). When the kernel runs inside
  QEMU, COM1 is forwarded to a host TCP port (``-serial tcp:...``), so
  Zobra speaks to the kernel over a plain TCP socket.
* ``Loopback`` — an in-process simulated kernel used when the kernel
  is not running. It implements the same request/response protocol so
  applications and tests work on any machine.
"""

from Zobra.core import Zobra, ZobraError
from Zobra.kernel import (
    KernelConnection,
    KernelResponse,
    QemuSerial,
    Loopback,
)

__version__ = "0.1.0"
__all__ = [
    "Zobra",
    "ZobraError",
    "KernelConnection",
    "KernelResponse",
    "QemuSerial",
    "Loopback",
]


def __getattr__(name):  # lazy imports of ext sublibs
    import importlib
    if name in ("ext", "tui", "gui", "sys", "fs", "net", "pkg", "usr"):
        mod = "ext" if name == "ext" else f"ext.{name}"
        return importlib.import_module(f"Zobra.{mod}")
    raise AttributeError(f"module 'Zobra' has no attribute {name!r}")
