
from pathlib import Path
import csv
import subprocess
from PIL import Image
import cv2
import numpy as np

ROOT = Path.home() / "Pictures/Wallpapers"
REPORT = Path.home() / "Pictures/wallpaper-audit.csv"
MOVE_LIST = Path.home() / "Pictures/Wallpaper-Audit/move-candidates.txt"

EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".mp4"}
MIN_WIDTH = 1920
MIN_HEIGHT = 1080
RATIO = 16 / 9
RATIO_TOLERANCE = 0.005
BLUR_THRESHOLD = 20.0

def blur_score(image):
    image.thumbnail((1200, 1200))
    gray = cv2.cvtColor(
        np.array(image.convert("RGB")), cv2.COLOR_RGB2GRAY
    )
    return round(cv2.Laplacian(gray, cv2.CV_64F).var(), 2)

def video_dimensions(path):
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=width,height",
         "-of", "csv=s=x:p=0", str(path)],
        capture_output=True, text=True
    )
    if result.returncode != 0 or not result.stdout.strip():
        raise ValueError("Could not read video dimensions")
    return map(int, result.stdout.strip().split("x"))

rows = []

for path in ROOT.rglob("*"):
    if not path.is_file() or path.suffix.lower() not in EXTENSIONS:
        continue

    try:
        score = ""
        blur_status = "Not assessed"
        separate_review = False

        if path.suffix.lower() == ".mp4":
            width, height = video_dimensions(path)
            separate_review = True
            blur_status = "Video - separate review"
        else:
            with Image.open(path) as image:
                width, height = image.size
                if getattr(image, "n_frames", 1) > 1:
                    separate_review = True
                    blur_status = "Animated - separate review"
                else:
                    score = blur_score(image.copy())
                    blur_status = (
                        "Possible blur" if score < BLUR_THRESHOLD
                        else "Sharp enough"
                    )

        ratio = width / height
        reasons = []

        if abs(ratio - RATIO) > RATIO_TOLERANCE:
            reasons.append("Not 16:9")
        if width < MIN_WIDTH or height < MIN_HEIGHT:
            reasons.append("Below 1920x1080")
        if score != "" and float(score) < BLUR_THRESHOLD:
            reasons.append("Blur score below 20")

        if separate_review:
            status = "SEPARATE REVIEW"
        elif reasons:
            status = "MOVE CANDIDATE"
        else:
            status = "KEEP"

        rows.append([
            str(path), width, height, round(ratio, 4),
            score, blur_status, status, "; ".join(reasons)
        ])

    except Exception as error:
        rows.append([
            str(path), "", "", "", "", "Read error",
            "SEPARATE REVIEW", str(error)
        ])

with REPORT.open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow([
        "File", "Width", "Height", "Aspect Ratio",
        "Blur Score", "Blur Assessment", "Status", "Reason"
    ])
    writer.writerows(rows)

move_candidates = [
    row[0] for row in rows if row[6] == "MOVE CANDIDATE"
]

MOVE_LIST.parent.mkdir(parents=True, exist_ok=True)
MOVE_LIST.write_text(
    "\n".join(move_candidates) + ("\n" if move_candidates else ""),
    encoding="utf-8"
)

for status in ("KEEP", "MOVE CANDIDATE", "SEPARATE REVIEW"):
    print(f"{status}: {sum(row[6] == status for row in rows)}")

print(f"\nScanned: {len(rows)} files")
print(f"Report: {REPORT}")
print(f"Move candidate list: {MOVE_LIST}")
print("\nNo files have been moved or deleted.")
