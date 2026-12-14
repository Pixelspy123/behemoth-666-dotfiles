#!/usr/bin/python3
import subprocess
import sys
from pathlib import Path

command = [
    "/usr/bin/udevadm", "monitor", "--udev",
    "--property", "--subsystem-match=usb"
]

def handle(block):
    props = {}
    for line in block.splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            props[key] = value

    if props.get("DEVTYPE") != "usb_device":
        return

    action = props.get("ACTION")
    sound = {"add": "connect", "remove": "disconnect"}.get(action)
    if sound:
        subprocess.Popen(
            [str(Path.home() / ".local/bin/modern-sound"), sound],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

while True:
    process = subprocess.Popen(
        command, stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL, text=True, bufsize=1
    )
    block = []
    for line in process.stdout:
        if line.strip():
            block.append(line)
        elif block:
            handle("".join(block))
            block = []
    if block:
        handle("".join(block))
    sys.exit(process.wait() or 1)
