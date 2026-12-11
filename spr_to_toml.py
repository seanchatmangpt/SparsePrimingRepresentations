#!/usr/bin/env python3
"""spr_to_toml — thin wrapper: validate an SPR file and emit deterministic TOML.

Equivalent to `sprtool.py toml <file>`. Exit 0 on success, 1 on violations or
unreadable input. Intake schema beyond the [spr]/[[statement]]/[[context]]
tables is BLOCKED on an operator decision; voice transcription is BLOCKED on
the operator's engine choice.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import sprtool


def main(argv):
    if len(argv) != 2:
        print("usage: spr_to_toml.py <file>", file=sys.stderr)
        return 1
    return sprtool.main([argv[0], "toml", argv[1]])


if __name__ == "__main__":
    sys.exit(main(sys.argv))
