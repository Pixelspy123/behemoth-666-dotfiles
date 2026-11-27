#!/usr/bin/env python3

import json
import math
import subprocess
from pathlib import Path

HOME = Path.home()
SCHEME = HOME / ".local/state/caelestia/scheme.json"
PALETTES = HOME / "Downloads/material-bibata-cursor/themes.json"
ICONS = HOME / ".icons"
SIZE = "24"


def rgb_to_lab(color):
    h = color.lstrip("#")
    rgb = [int(h[i : i + 2], 16) / 255 for i in (0, 2, 4)]

    def linear(c):
        return ((c + 0.055) / 1.055) ** 2.4 if c > 0.04045 else c / 12.92

    r, g, b = map(linear, rgb)
    x = (r * 0.4124564 + g * 0.3575761 + b * 0.1804375) / 0.95047
    y = r * 0.2126729 + g * 0.7151522 + b * 0.0721750
    z = (r * 0.0193339 + g * 0.1191920 + b * 0.9503041) / 1.08883

    def transform(v):
        return v ** (1 / 3) if v > 0.008856 else 7.787 * v + 16 / 116

    fx, fy, fz = map(transform, (x, y, z))
    return 116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)


def distance(a, b):
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


scheme = json.loads(SCHEME.read_text())
palettes = json.loads(PALETTES.read_text())

mode = scheme.get("mode", "dark").lower()
target = rgb_to_lab("#" + scheme["colours"]["primary"])

candidates = []

for name, data in palettes.items():
    if mode == "light" and not name.endswith("-Light"):
        continue
    if mode != "light" and name.endswith("-Light"):
        continue

    theme = f"Bibata-Material-{name}"
    folder = ICONS / theme

    if not (folder / "manifest.hl").is_file():
        continue

    color = data.get("primary")
    if color:
        candidates.append((distance(target, rgb_to_lab(color)), theme))

if not candidates:
    raise SystemExit("No matching installed Bibata themes found.")

score, theme = min(candidates)

commands = [
    ["hyprctl", "setcursor", theme, SIZE],
    ["gsettings", "set", "org.gnome.desktop.interface", "cursor-theme", theme],
    ["gsettings", "set", "org.gnome.desktop.interface", "cursor-size", SIZE],
]

for command in commands:
    subprocess.run(command, check=True)

print(f"Caelestia mode: {mode}")
print(f"Matched cursor: {theme}")
print(f"Colour distance: {score:.2f}")
print(f"Cursor size: {SIZE}px")
