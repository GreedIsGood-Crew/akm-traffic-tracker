"""Build a reel mockup: python3 mockup.py [--regen-bg]

The empty reel background is produced by asking the model to remove every
symbol from the current game screenshot (cached in raw/empty_reel.png).
"""
import base64
import io
import os
import sys

import requests
from PIL import Image

from generate import URL, _image_part, HERE

SCREEN = os.path.join(HERE, "references/current_game_screen.png")
EMPTY = os.path.join(HERE, "raw/empty_reel.png")
# reel interior in current_game_screen.png pixel coordinates
REEL = (446, 270, 1797, 1338)
GRID = [
    ["low_k", "high_fox", "wild", "high_bear", "low_j"],
    ["high_wolf", "low_q", "high_hare", "scatter", "low_a"],
    ["low_10", "high_bear", "low_k", "high_fox", "high_wolf"],
    ["high_hare", "low_j", "high_wolf", "low_q", "low_10"],
]


def empty_reel():
    prompt = (
        "Edit this slot game screenshot: remove ALL symbols (letters and animal portraits with their frames) from "
        "the 5x4 reel area so the reel is completely empty, showing only the dark weathered wooden planks of the "
        "reel background continuing naturally. Keep everything else (main wooden reel frame, carved totem poles, "
        "forest background) exactly unchanged, same composition and framing."
    )
    body = {
        "contents": [{"role": "user", "parts": [{"text": prompt}, _image_part(SCREEN, 2214)]}],
        "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": "4:3", "imageSize": "2K"}},
    }
    r = requests.post(URL, params={"key": os.environ["GEMINI_API_KEY"]}, json=body, timeout=300)
    r.raise_for_status()
    for part in r.json()["candidates"][0]["content"]["parts"]:
        data = part.get("inline_data") or part.get("inlineData")
        if data:
            Image.open(io.BytesIO(base64.b64decode(data["data"]))).convert("RGB").save(EMPTY)
            return
    raise RuntimeError(r.text[:500])


def main():
    if "--regen-bg" in sys.argv or not os.path.exists(EMPTY):
        empty_reel()
    size = Image.open(SCREEN).size
    img = Image.open(EMPTY).convert("RGBA").resize(size, Image.LANCZOS)
    x0, y0, x1, y1 = REEL
    cw, ch = (x1 - x0) / 5, (y1 - y0) / 4
    side = int(min(cw, ch) * 0.97)
    for r, row in enumerate(GRID):
        for c, name in enumerate(row):
            sym = Image.open(os.path.join(HERE, "final", f"{name}.png")).resize((side, side), Image.LANCZOS)
            img.alpha_composite(sym, (int(x0 + c * cw + (cw - side) / 2), int(y0 + r * ch + (ch - side) / 2)))
    img.convert("RGB").save(os.path.join(HERE, "preview", "reel_mockup.jpg"), quality=90)


if __name__ == "__main__":
    main()
