"""Remove the flat magenta (#FF00FF) backdrop the prompts ask for.

Only backdrop-coloured pixels connected to the image border are removed, so
magenta-ish details inside the symbol survive. Edges are un-mixed from the
backdrop colour to avoid a pink halo.
"""
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

BG = np.array([255.0, 0.0, 255.0])
OUT_SIZE = 1024


def cutout(src, dst, holes=False):
    rgb = np.asarray(Image.open(src).convert("RGB")).astype(np.float32)
    dist = np.linalg.norm(rgb - BG, axis=2)

    near = dist < 140
    labels, _ = ndimage.label(near)
    border = np.unique(np.concatenate([labels[0], labels[-1], labels[:, 0], labels[:, -1]]))
    bg = near if holes else np.isin(labels, border[border > 0])

    # soft edge: inside the background region alpha ramps with colour distance
    alpha = np.ones(dist.shape, np.float32)
    ramp = np.clip((dist - 60) / 80, 0, 1)
    alpha[bg] = ramp[bg]
    edge = ndimage.binary_dilation(bg, iterations=2) & ~bg
    alpha[edge] = np.minimum(alpha[edge], np.clip((dist[edge] - 40) / 100, 0, 1) * 0.5 + 0.5)
    alpha = ndimage.gaussian_filter(alpha, 0.6)
    alpha[~ndimage.binary_dilation(bg, iterations=3)] = 1.0

    a = alpha[..., None]
    fg = np.where(a > 0.02, (rgb - (1 - a) * BG) / np.maximum(a, 0.02), rgb)
    fg = np.clip(fg, 0, 255)
    # kill remaining magenta spill on semi-transparent pixels
    spill = (alpha < 0.98)[..., None]
    g = fg[..., 1:2]
    fg = np.where(spill, np.concatenate([np.minimum(fg[..., :1], g + 60), g, np.minimum(fg[..., 2:], g + 60)], 2), fg)

    out = np.dstack([fg, alpha * 255]).astype(np.uint8)
    img = Image.fromarray(out, "RGBA")
    bbox = img.getchannel("A").point(lambda v: 255 if v > 10 else 0).getbbox()
    if bbox:
        img = img.crop(bbox)
    side = max(img.size)
    canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    canvas.paste(img, ((side - img.width) // 2, (side - img.height) // 2))
    canvas.resize((OUT_SIZE, OUT_SIZE), Image.LANCZOS).save(dst, optimize=True)


if __name__ == "__main__":
    cutout(sys.argv[1], sys.argv[2])
