#!/usr/bin/env python3

import json
import re
import subprocess
from pathlib import Path

HOME = Path.home()
STEAM = HOME / ".local/share/Steam"
OUTPUT = HOME / ".cache/caelestia-game-library/games.json"

EXCLUDED = (
    "steam linux runtime",
    "steamworks common redistributables",
    "proton",
)

games = []
libraries = [STEAM]

# Discover registered Steam libraries.
vdf = STEAM / "steamapps/libraryfolders.vdf"

if vdf.exists():
    content = vdf.read_text(errors="replace")

    for path in re.findall(r'"path"\s*"([^"]+)"', content):
        library = Path(path.replace("\\\\", "\\"))

        if library not in libraries:
            libraries.append(library)

# Scan installed Steam games.
for library in libraries:
    steamapps = library / "steamapps"

    for manifest in steamapps.glob("appmanifest_*.acf"):
        content = manifest.read_text(errors="replace")

        appid = re.search(r'"appid"\s*"(\d+)"', content)
        name = re.search(r'"name"\s*"([^"]+)"', content)

        if not appid or not name:
            continue

        appid = appid.group(1)
        title = name.group(1)

        if any(term in title.lower() for term in EXCLUDED):
            continue

        games.append(
            {
                "id": appid,
                "name": title,
                "source": "Steam",
                "launchId": appid,
                "cover": (
                    f"https://cdn.cloudflare.steamstatic.com/"
                    f"steam/apps/{appid}/library_600x900_2x.jpg"
                ),
            }
        )

# Scan Lutris installed games.
try:
    result = subprocess.run(
        ["lutris", "--list-games", "--installed", "--json"],
        capture_output=True,
        text=True,
        check=True,
        timeout=20,
    )

    lutris_games = json.loads(result.stdout)

    for game in lutris_games:
        slug = game.get("slug", "")
        game_id = game.get("id")

        if not slug or not game_id:
            continue

        cover = game.get("coverPath")

        if not cover or not Path(cover).is_file():
            candidates = [
                HOME / f".local/share/lutris/coverart/{slug}.jpg",
                HOME / f".local/share/lutris/coverart/{slug}.png",
                HOME / f".local/share/lutris/banners/{slug}.jpg",
                HOME / f".local/share/lutris/banners/{slug}.png",
            ]

            cover = next(
                (str(p) for p in candidates if p.is_file()),
                "",
            )

        games.append(
            {
                "id": str(game_id),
                "name": game.get("name", slug),
                "source": "Lutris",
                "launchId": str(game_id),
                "cover": str(cover) if cover else "",
            }
        )

except (subprocess.SubprocessError, json.JSONDecodeError) as error:
    print(f"Lutris scan failed: {error}")

# Add Sober (Roblox).
games.append(
    {
        "id": "roblox",
        "name": "Roblox",
        "source": "Sober",
        "launchId": "org.vinegarhq.Sober",
        "cover": "",
    }
)

# Custom artwork takes priority over automatic artwork.
CUSTOM_COVERS = HOME / ".cache/caelestia-game-library/custom-covers"
VALID_COVER_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}

for game in games:
    prefix = f"{game['source'].lower()}-{game['id']}"

    for extension in VALID_COVER_EXTENSIONS:
        custom_cover = CUSTOM_COVERS / f"{prefix}{extension}"
        if custom_cover.is_file():
            game["cover"] = str(custom_cover)
            break

games.sort(key=lambda game: game["name"].lower())

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(json.dumps(games, indent=2))

print(f"Found {len(games)} installed games.")

for game in games:
    print(f"[{game['source']}] {game['name']}")

print(f"\nSaved library to: {OUTPUT}")
