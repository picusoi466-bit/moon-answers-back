"""The Moon answers back: writes one line to /output/entry.txt."""

import os

LINE = "You keep howling your wishes at me like I'm a vending machine. I am a rock. A very tired, very beautiful rock."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
assert 1 <= len(LINE) <= 240, "line must be 1-240 characters"
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
