"""The startup banner. Kept in its own file so it's trivial to re-skin."""
import sys

from utils.colors import cyan, grey
from version import __version__

_ART = r"""
  __  __                  _____           _ _    _ _
 |  \/  |                |_   _|         | | |  (_) |
 | \  / | ___ _ __  _   _  | | ___   ___ | | | ___| |_
 | |\/| |/ _ \ '_ \| | | | | |/ _ \ / _ \| | |/ / | __|
 | |  | |  __/ | | | |_| |_| | (_) | (_) | |   <| | |_
 |_|  |_|\___|_| |_|\__,_|_____\___/ \___/|_|_|\_\_|\__|
"""


def print_banner() -> None:
    print(cyan(_ART))
    print(grey(f"  Cross-platform network / system / security toolkit  v{__version__}"))
    print(grey(f"  Python {sys.version.split()[0]} on {sys.platform}\n"))
