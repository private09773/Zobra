# from Zobra import Zobra.ext.sys  <- canonical import of this sublib
"""Zobra.ext.sys — system information and tasks via the Zanop Kernel."""

from __future__ import annotations

from typing import Optional

from Zobra.core.zobra import Zobra

__all__ = ["stats", "tasks", "uname", "shutdown", "logout"]


def _kernel(app: Optional[Zobra] = None):
    return (app or Zobra()).kernel


def stats(app: Optional[Zobra] = None) -> str:
    """``sy stat`` — stats of the computer."""
    return _kernel(app).system_stats().text


def tasks(app: Optional[Zobra] = None) -> str:
    """``sy tsk`` — task manager output."""
    return _kernel(app).send("sy tsk").text


def uname(app: Optional[Zobra] = None) -> str:
    """Kernel identity string."""
    resp = _kernel(app).send("sy ver")
    return resp.text or "Zanop Kernel (unknown version)"


def shutdown(app: Optional[Zobra] = None) -> str:
    """``sdown`` — shut the computer down."""
    return _kernel(app).send("sdown").text


def logout(app: Optional[Zobra] = None, all_sessions: bool = False) -> str:
    """``lg`` / ``lg --all`` — log out."""
    return _kernel(app).send("lg --all" if all_sessions else "lg").text
