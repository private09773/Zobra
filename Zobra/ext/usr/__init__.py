# from Zobra import Zobra.ext.usr  <- canonical import of this sublib
"""Zobra.ext.usr — user management via the Zanop Kernel (``usr``)."""

from __future__ import annotations

from typing import Optional

from Zobra.core.zobra import Zobra

__all__ = ["create", "create_with_password", "delete", "info"]


def _kernel(app: Optional[Zobra] = None):
    return (app or Zobra()).kernel


def create(username: str, app: Optional[Zobra] = None) -> str:
    """``usr --adm --cre <username>`` — create a user."""
    return _kernel(app).send(f"usr --adm --cre {username}").text


def create_with_password(username: str, password: str,
                         app: Optional[Zobra] = None) -> str:
    """``usr --adm --cre --pas <username> <password>``."""
    return _kernel(app).send(
        f"usr --adm --cre --pas {username} {password}").text


def delete(username: str, app: Optional[Zobra] = None) -> str:
    """``usr --adm --del <username> > /acc`` — delete a user."""
    return _kernel(app).send(f"usr --adm --del {username} > /acc").text


def info(username: str, app: Optional[Zobra] = None) -> str:
    """``usr --sy --info <username>`` — info of a user."""
    return _kernel(app).send(f"usr --sy --info {username}").text
