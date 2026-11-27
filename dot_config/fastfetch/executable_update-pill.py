#!/usr/bin/env python3
from pathlib import Path
import json
import sys

path = Path(sys.argv[1])
fg = sys.argv[2].lstrip("#")
bg = sys.argv[3].lstrip("#")

def rgb(value):
    return tuple(int(value[i:i+2], 16) for i in (0, 2, 4))

fr, fg_g, fg_b = rgb(fg)
br, bg_g, bg_b = rgb(bg)

fmt = (
    f"\x1b[38;2;{br};{bg_g};{bg_b}m"
    f"\x1b[1;38;2;{fr};{fg_g};{fg_b};48;2;{br};{bg_g};{bg_b}m"
    " 󰊠 ritom@Behemoth-666 󰊠 "
    f"\x1b[49;38;2;{br};{bg_g};{bg_b}m\x1b[0m"
)

lines = path.read_text().splitlines()
i = next(i for i, line in enumerate(lines) if "ritom@" in line)
indent = lines[i][:len(lines[i]) - len(lines[i].lstrip())]
q = chr(34)
lines[i] = indent + q + "format" + q + ": " + json.dumps(fmt) + ","
path.write_text(chr(10).join(lines) + chr(10))
