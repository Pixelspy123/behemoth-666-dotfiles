from pathlib import Path
import sys

ROOT = Path.home() / "Pictures/Wallpapers"
DEST = Path.home() / "Pictures/Wallpaper-Audit/Rejected"
LIST = Path.home() / "Pictures/Wallpaper-Audit/move-candidates.txt"

candidates = [
    Path(line.strip())
    for line in LIST.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

targets = []
errors = []

for source in candidates:
    try:
        relative = source.relative_to(ROOT)
    except ValueError:
        errors.append(f"Outside wallpaper folder: {source}")
        continue

    target = DEST / relative

    if not target.is_file():
        errors.append(f"Missing file: {target}")
    else:
        targets.append(target)

extras = [
    p for p in DEST.rglob("*")
    if p.is_file() and p not in targets
]

if errors or len(targets) != 931 or extras:
    print("ABORTED — safety checks failed.")
    print(f"Expected: 931 | Found: {len(targets)}")
    for error in errors:
        print(error)
    for extra in extras:
        print(f"Unexpected file: {extra}")
    sys.exit(1)

print("Safety checks passed.")
print(f"Permanently deleting {len(targets)} static wallpapers...")

for target in targets:
    target.unlink()

print(f"Completed: {len(targets)} files permanently deleted.")
