# from Zobra import Zobra.ext.gui  <- canonical import of this sublib
"""Zobra.ext.gui — GUI apps for Zanop OS.

Zanop's GUI direction is modified LXQt / Budgie style desktops, so the
GUI layer is built on Tkinter: it is bundled with every CPython build,
needs no extra packages, and runs everywhere Zanop apps are developed.
"""

from __future__ import annotations

import tkinter as tk
from typing import Optional

__all__ = ["Window", "run", "available"]


def available() -> bool:
    """Whether a Tkinter display can be used right now."""
    try:
        tk.Tk().destroy()
        return True
    except tk.TclError:
        return False


class Window:
    """Thin, friendly wrapper around ``tk.Tk``."""

    def __init__(self, title: str = "Zobra GUI App",
                 width: int = 640, height: int = 480) -> None:
        self.root = tk.Tk()
        self.root.title(title)
        self.root.geometry(f"{width}x{height}")

    def label(self, text: str, **kwargs) -> tk.Label:
        w = tk.Label(self.root, text=text, **kwargs)
        w.pack(padx=8, pady=8)
        return w

    def button(self, text: str, command, **kwargs) -> tk.Button:
        w = tk.Button(self.root, text=text, command=command, **kwargs)
        w.pack(padx=8, pady=4)
        return w

    def mainloop(self) -> None:
        self.root.mainloop()


def run(window: Optional[Window] = None) -> None:
    """Start the event loop (creates a default window when omitted)."""
    (window or Window()).mainloop()
