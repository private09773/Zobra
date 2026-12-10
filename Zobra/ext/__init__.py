"""Extension sub-libraries for Zobra applications.

Every sub-library is importable exactly as::

    from Zobra import Zobra.ext.<sublib name>
"""

import importlib as _importlib

_SUBLIBS = ("tui", "gui", "sys", "fs", "net", "pkg", "usr")
__all__ = list(_SUBLIBS)


def __getattr__(name):
    # Re-export each sub-library as an attribute so that both
    # `import Zobra.ext` then `Zobra.ext.tui` and the canonical contract
    # line `from Zobra import Zobra.ext.<name>` resolve the same module.
    if name in _SUBLIBS:
        return _importlib.import_module(f"Zobra.ext.{name}")
    raise AttributeError(f"module 'Zobra.ext' has no attribute {name!r}")
