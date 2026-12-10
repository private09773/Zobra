"""The :class:`Zobra` application facade.

Every Zobra application starts from a single :class:`Zobra` object. It
owns the kernel connection and hands out the ``Zobra.ext.*``
sub-libraries, each of which can also be imported directly as::

    from Zobra import Zobra.ext.tui
"""

from __future__ import annotations

import importlib
from typing import Optional

from Zobra.core.errors import KernelNotAvailableError, SublibNotFoundError
from Zobra.kernel.protocol import KernelConnection

# Sub-libraries shipped under Zobra.ext.
SUBLIBS = ("tui", "gui", "sys", "fs", "net", "pkg", "usr")


class Zobra:
    """Main entry point for Zanop OS applications."""

    def __init__(self, connection: Optional[KernelConnection] = None,
                 auto_connect: bool = True) -> None:
        self._connection = connection
        self._auto_connect = auto_connect
        self._ext_cache: dict[str, object] = {}

    # -- kernel connection ----------------------------------------------
    @property
    def kernel(self) -> KernelConnection:
        if self._connection is None:
            if not self._auto_connect:
                raise KernelNotAvailableError(
                    "no kernel connection configured")
            self._connection = KernelConnection()
        return self._connection

    def connect(self) -> None:
        """Force a (re)connection to the Zanop Kernel."""
        self._connection = KernelConnection()
        self._auto_connect = True

    def close(self) -> None:
        if self._connection is not None:
            self._connection.close()

    # -- sub-libraries ----------------------------------------------------
    def ext(self, name: str):
        """Return the ``Zobra.ext.<name>`` sub-library module."""
        if name not in SUBLIBS:
            raise SublibNotFoundError(f"no such sub-library: {name!r}")
        if name not in self._ext_cache:
            self._ext_cache[name] = importlib.import_module(
                f"Zobra.ext.{name}")
        return self._ext_cache[name]

    def __repr__(self) -> str:
        state = "connected" if self._connection is not None else "lazy"
        return f"<Zobra {state}>"
