# from Zobra import Zobra.ext.net  <- canonical import of this sublib
"""Zobra.ext.net — networking via the Zanop Kernel.

The kernel provides an IPv4/ARP/DHCP/ICMP/UDP/TCP/DNS stack and the
ECMXS network commands (``curl``, ``frt``, ``icom``).
"""

from __future__ import annotations

from typing import Optional

from Zobra.core.zobra import Zobra

__all__ = ["download", "interact", "ping", "interfaces", "connect_wifi",
           "ip_info"]


def _kernel(app: Optional[Zobra] = None):
    return (app or Zobra()).kernel


def download(url: str, log: bool = False, app: Optional[Zobra] = None) -> str:
    """``curl --dd <URL>`` — download something from the internet."""
    flags = "--dd" + (" --log" if log else "")
    return _kernel(app).send(f"curl {flags} {url}").text


def interact(url: str, log: bool = False, simulate: bool = False,
             app: Optional[Zobra] = None) -> str:
    """``curl --int <URL>`` — interact with something on the internet."""
    flags = "--int"
    if log:
        flags += " --log"
    if simulate:
        flags += " --sim"
    return _kernel(app).send(f"curl {flags} {url}").text


def ping(ip: str, packets: int = 4,
         app: Optional[Zobra] = None) -> str:
    """``frt -i -p <packets> <ip>`` — ping a network."""
    return _kernel(app).send(f"frt -i -p {packets} {ip}").text


def interfaces(app: Optional[Zobra] = None) -> str:
    """``icom --list`` — list available Ethernet/WI-FI devices."""
    return _kernel(app).send("icom --list").text


def connect_wifi(network: str, password: str = "",
                 app: Optional[Zobra] = None) -> str:
    """``icom --init <network:password>`` — connect to a WIFI."""
    creds = network if not password else f"{network}:{password}"
    return _kernel(app).send(f"icom --init {creds}").text


def ip_info(app: Optional[Zobra] = None) -> str:
    """``icom --ip --view`` — view IPv4 and MAC address."""
    return _kernel(app).send("icom --ip --view").text
