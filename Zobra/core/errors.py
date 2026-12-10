"""Shared exception types."""

from __future__ import annotations


class ZobraError(RuntimeError):
    """Base class for all Zobra errors."""


class KernelNotAvailableError(ZobraError):
    """No running Zanop Kernel could be reached."""


class SublibNotFoundError(ZobraError):
    """The requested ``Zobra.ext.*`` sub-library does not exist."""
