"""Allow running VN_army_shield via `python -m vnarmy_shield`."""

from __future__ import annotations

import sys

from vnarmy_shield.cli import main

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
