# from Zobra import Zobra.ext.tui  <- canonical import of this sublib
"""Zobra.ext.tui — Terminal User Interface apps for Zanop OS."""

from __future__ import annotations

from typing import List, Optional

__all__ = ["App", "run", "clear", "line", "title"]


class App:
    """A minimal TUI application loop."""

    def __init__(self, name: str = "Zobra TUI App",
                 prompt: str = "> ") -> None:
        self.name = name
        self.prompt = prompt
        self.running = False
        self.commands: dict[str, callable] = {}

    def command(self, name: str):
        """Register a handler with ``@app.command("name")``."""
        def decorator(fn):
            self.commands[name] = fn
            return fn
        return decorator

    def on_start(self) -> None:
        """Override for start-up logic."""

    def on_command(self, cmd: str, args: List[str]) -> Optional[bool]:
        """Override to handle a command; return False to exit."""
        handler = self.commands.get(cmd)
        if handler is not None:
            return handler(*args)
        print(f"unknown command: {cmd}")
        return None

    def run(self) -> None:
        self.running = True
        title(self.name)
        self.on_start()
        try:
            while self.running:
                try:
                    raw = input(self.prompt).strip()
                except (EOFError, KeyboardInterrupt):
                    break
                if not raw:
                    continue
                cmd, *args = raw.split()
                if cmd in ("exit", "quit"):
                    break
                result = self.on_command(cmd, args)
                if result is False:
                    break
        finally:
            self.running = False


def clear() -> None:
    """Clear the terminal (ANSI)."""
    print("\033[2J\033[H", end="")


def line(char: str = "-", width: int = 60) -> str:
    return char * width


def title(text: str) -> None:
    print(line("="), f" {text} ", line("="), sep="\n")
