"""Lay out out/<name>.png files on a dark background: python3 sheet.py dst.png name ..."""
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
CELL = 320


def sheet(dst, names, cols=None):
    cols = cols or min(len(names), 5)
    rows = (len(names) + cols - 1) // cols
    img = Image.new("RGBA", (cols * CELL, rows * CELL), (38, 34, 30, 255))
    for i, n in enumerate(names):
        sym = Image.open(os.path.join(HERE, "out", f"{n}.png")).resize((CELL - 20, CELL - 20), Image.LANCZOS)
        img.alpha_composite(sym, ((i % cols) * CELL + 10, (i // cols) * CELL + 10))
    img.convert("RGB").save(dst)


if __name__ == "__main__":
    sheet(sys.argv[1], sys.argv[2:])
