# from Zobra import Zobra.ext.fs  <- canonical import of this sublib
"""Zobra.ext.fs — file and directory operations via the Zanop Kernel.

Backed by the kernel's FatFs volume and the ECMXS commands ``con``,
``cre``, ``cre dir``, ``del`` and ``rm``.
"""

from __future__ import annotations

from typing import List, Optional

from Zobra.core.zobra import Zobra

__all__ = ["list_dir", "create_file", "create_dir", "remove_file",
           "remove_dir"]


def _kernel(app: Optional[Zobra] = None):
    return (app or Zobra()).kernel


def list_dir(path: str = "", app: Optional[Zobra] = None) -> List[str]:
    """``con`` — list the contents of a directory."""
    return _kernel(app).list_dir(path).lines


def create_file(path: str, app: Optional[Zobra] = None) -> str:
    """``cre <file>`` — create a file."""
    return _kernel(app).send(f"cre {path}").text


def create_dir(path: str, app: Optional[Zobra] = None) -> str:
    """``cre dir <directory>`` — create a new directory."""
    return _kernel(app).send(f"cre dir {path}").text


def remove_file(path: str, app: Optional[Zobra] = None) -> str:
    """``del <file>`` — remove a file."""
    return _kernel(app).send(f"del {path}").text


def remove_dir(path: str, app: Optional[Zobra] = None) -> str:
    """``del --dir <directory>`` — delete a directory."""
    return _kernel(app).send(f"del --dir {path}").text
