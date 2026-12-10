"""Communication with the Zanop Kernel.

The kernel lives in the sibling ``zanop-kernel`` folder. It writes its
terminal output to COM1 (0x3F8) and reads input from the same serial
port (``src/drivers/serial.*``). Under QEMU that serial port can be
forwarded to a host TCP socket, which is what :class:`QemuSerial` uses.
When no kernel is running, :class:`Loopback` simulates the kernel so
applications still work.
"""

from Zobra.kernel.transport import (
    KernelTransport,
    QemuSerial,
    Loopback,
    find_kernel_source,
)
from Zobra.kernel.protocol import KernelConnection, KernelResponse

__all__ = [
    "KernelTransport",
    "QemuSerial",
    "Loopback",
    "find_kernel_source",
    "KernelConnection",
    "KernelResponse",
]
