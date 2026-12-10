<div align="center">
<h1>Zobra — Python Library of Zanop OS</h1>
</div>

<div align="center">
<a href="https://github.com/private09773/Zobra"><img src="https://img.shields.io/badge/License-GPL--3.0--or--later-green" alt="GPL 3 or later Badge" /></a>
<br />
</div>

## About Zobra
Zobra is a Python Library for the [Zanop Kernel](https://github.com/Zanop-Technologies/zanop-kernel). Apps can be built into two modes such as TUI (Terminal User Interface) and GUI (Graphical User Interface).

## Documentation
Documentation can be viewed at the `docs/` directory but it is only examples, code, and short explanations. Main docs is at our wiki which is at <https://wiki.zanop-technologies.cc.cd>.

## Contributing 
You can contribute to this project by making issues, pull requests or forking this project/cloning it. See `CODE_OF_CONDUCT.md` and `CONTRIBUTING.md`.

## Installation

**Github Method:** <br />
Install directly via the Github Method.

```bash
pip install git+https://github.com/private09773/Zobra
```

**PyPI Method:** <br />
Recommended methon on installing this.

```bash
pip install Zobra
```

## License
This project is authored by John Adman and licensed under `GPL-3.0-or-later` which you can view at the LICENSE file: [View the LICENSE file](LICENSE).

## Usage
Zobra talks to the [Zanop Kernel](https://github.com/Zanop-Technologies/zanop-kernel) (the sibling `zanop-kernel` folder) over the kernel's COM1 serial line. When the kernel runs in QEMU (`-serial tcp:127.0.0.1:444,server,nowait`), Zobra connects over TCP; otherwise it falls back to a built-in loopback simulation so apps still run.

```python
from Zobra import Zobra

app = Zobra()
print(app.ext("sys").uname())       # kernel identity
print(app.ext("fs").list_dir())    # 'con' on the kernel volume
```

Each sub-library can also be imported directly:

```python
from Zobra import Zobra.ext.tui
```

> Note: dotted names are not valid in a `from ... import ...` statement in Python itself, so each `Zobra/ext/<name>/__init__.py` carries the canonical `from Zobra import Zobra.ext.<name>` line as its documented import contract, and `Zobra.ext` re-exports every sub-library so `Zobra.ext.tui` resolves as an attribute after `import Zobra.ext`.

## Changes
<!-- DEV NOTE: Add your changes here in this README.md file -->

### v0.1.0 — library implementation
- **New package layout (uncluttered, folder-per-area):**
  - `Zobra/core/` — the `Zobra` application facade and shared exceptions (`ZobraError`, `KernelNotAvailableError`, `SublibNotFoundError`).
  - `Zobra/kernel/` — communication with the Zanop Kernel:
    - `transport.py`: `QemuSerial` (COM1/0x3F8 forwarded to a TCP socket by QEMU), `Loopback` (in-process simulated kernel), and `find_kernel_source()` which locates the sibling `zanop-kernel` folder.
    - `protocol.py`: `KernelConnection` (request/response framing, ECMXS commands) and `KernelResponse`.
  - `Zobra/ext/<sublib>/` — seven extension sub-libraries, each in its own folder: `tui`, `gui`, `sys`, `fs`, `net`, `pkg`, `usr`.
- **Sub-libraries (all wrapped around ECMXS kernel commands):**
  - `Zobra.ext.tui` — terminal app loop (`App`, `run`, `clear`, `title`), stdlib only.
  - `Zobra.ext.gui` — GUI apps on Tkinter (bundled with CPython; matches Zanop's LXQt/Budgie desktop direction).
  - `Zobra.ext.sys` — `sy stat`, `sy tsk`, `sdown`, `lg`.
  - `Zobra.ext.fs` — `con`, `cre`, `cre dir`, `del`, `del --dir` on the kernel's FatFs volume.
  - `Zobra.ext.net` — `curl --int/--dd`, `frt` ping, `icom` interface/WIFI/IP commands.
  - `Zobra.ext.pkg` — `sft check pkg`, `lis app`.
  - `Zobra.ext.usr` — `usr --adm --cre [--pas]`, `usr --adm --del`, `usr --sy --info`.
- **Dependencies:** none — only the Python standard library (socket, pathlib, tkinter). `requirements.txt` updated accordingly.
- **Packaging:** `pyproject.toml` now discovers the `Zobra*` packages for setuptools.
- **Testing:** verified on Python 3.13 — all seven sub-libraries import, the loopback kernel answers `sy stat`, `con`, `lis app`, and the sibling `zanop-kernel` folder is auto-detected.