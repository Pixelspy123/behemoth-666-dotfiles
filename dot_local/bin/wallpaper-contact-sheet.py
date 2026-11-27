
import csv
from pathlib import Path
from PIL import Image, ImageDraw, ImageOps
import textwrap

home = Path.home()
report = home / "Pictures/wallpaper-audit.csv"
output = home / "Pictures/Wallpaper-Audit/blur-under-20.jpg"

with report.open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

candidates = [
    r for r in rows
    if r["Reason"] == "Possible blur"
    and r["Blur Score"]
    and float(r["Blur Score"]) < 20
]

candidates.sort(key=lambda r: float(r["Blur Score"]))

cols = 4
thumb_w, thumb_h = 320, 180
label_h = 58
gap = 12
rows_count = (len(candidates) + cols - 1) // cols

sheet = Image.new(
    "RGB",
    (cols * (thumb_w + gap) + gap,
     rows_count * (thumb_h + label_h + gap) + gap),
    "#202020"
)

draw = ImageDraw.Draw(sheet)

for i, item in enumerate(candidates):
    path = Path(item["File"])
    x = gap + (i % cols) * (thumb_w + gap)
    y = gap + (i // cols) * (thumb_h + label_h + gap)

    try:
        with Image.open(path) as source:
            image = ImageOps.fit(
                source.convert("RGB"),
                (thumb_w, thumb_h)
            )
        sheet.paste(image, (x, y))
        name = textwrap.fill(path.name, width=42)
        label = f"Score: {item['Blur Score']}  |  {name}"
        draw.text((x, y + thumb_h + 5), label, fill="white")
    except Exception as error:
        draw.text((x, y + thumb_h + 5), f"Could not load: {path.name}", fill="red")

sheet.save(output, quality=92)

print(f"Contact sheet created: {output}")
print(f"Images included: {len(candidates)}")
