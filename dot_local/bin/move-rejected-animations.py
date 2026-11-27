from pathlib import Path
import shutil
import sys

ROOT = Path.home() / "Pictures/Wallpapers"
DEST = Path.home() / "Pictures/Wallpaper-Audit/Rejected"
LIST = Path.home() / "Pictures/Wallpaper-Audit/animated-move-candidates.txt"

candidates = [
    Path(line.strip())
    for line in LIST.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

moves = []
errors = []

for source in candidates:
    try:
        relative = source.relative_to(ROOT)
    except ValueError:
        errors.append(f"Outside wallpaper folder: {source}")
        continue

    target = DEST / relative

    if not source.is_file():
        errors.append(f"Missing file: {source}")
    elif target.exists():
        errors.append(f"Destination already exists: {target}")
    else:
        moves.append((source, target))

if errors or len(moves) != 9:
    print("ABORTED — safety checks failed.")
    print(f"Expected 9 files; found {len(moves)} ready.")
    for error in errors:
        print(error)
    sys.exit(1)

print(f"Safety checks passed. Moving {len(moves)} files...")

for source, target in moves:
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(source), str(target))

print(f"\nCompleted: {len(moves)} files moved.")
print(f"Destination: {DEST / 'Animated'}")
