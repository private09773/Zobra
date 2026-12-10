# from Zobra import Zobra.ext.pkg  <- canonical import of this sublib
"""Zobra.ext.pkg — package management via the Zanop Kernel (``sft``)."""

from __future__ import annotations

from typing import Optional

from Zobra.core.zobra import Zobra

__all__ = ["check", "list_installed"]


def _kernel(app: Optional[Zobra] = None):
    return (app or Zobra()).kernel


def check(pkg: str, app: Optional[Zobra] = None) -> str:
    """``sft check pkg <name>`` — check a package's info."""
    return _kernel(app).send(f"sft check pkg {pkg}").text


def list_installed(app: Optional[Zobra] = None) -> str:
    """``lis app`` — list installed apps."""
    return _kernel(app).list_apps().text
