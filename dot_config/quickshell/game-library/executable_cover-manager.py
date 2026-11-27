#!/usr/bin/env python3
import re
import shutil
import sys
from pathlib import Path

COVER_DIR = Path.home() / ".cache/caelestia-game-library/custom-covers"
VALID = {".jpg", ".jpeg", ".png", ".webp"}

if len(sys.argv) < 4:
    raise SystemExit("Usage: cover-manager.py set|reset SOURCE GAME_ID [IMAGE]")

action, source, game_id = sys.argv[1:4]

if source not in {"Steam", "Lutris"}:
    raise SystemExit("Invalid source")

if not re.fullmatch(r"[A-Za-z0-9_-]+", game_id):
    raise SystemExit("Invalid game ID")

COVER_DIR.mkdir(parents=True, exist_ok=True)
prefix = f"{source.lower()}-{game_id}"

for old in COVER_DIR.glob(prefix + ".*"):
    if old.suffix.lower() in VALID:
        old.unlink()

if action == "set":
    if len(sys.argv) != 5:
        raise SystemExit("Image path required")

    image = Path(sys.argv[4]).expanduser().resolve()

    if not image.is_file() or image.suffix.lower() not in VALID:
        raise SystemExit("Choose a JPG, PNG, or WebP image")

    destination = COVER_DIR / (prefix + image.suffix.lower())
    shutil.copy2(image, destination)
    print(f"Saved: {destination}")

elif action == "reset":
    print(f"Reset cover for {source} {game_id}")

else:
    raise SystemExit("Unknown action")
