"""Generate slot symbols with Gemini Nano Banana.

Usage:
    GEMINI_API_KEY=... python3 generate.py [name ...]

Without arguments every job from prompts.py is generated. Raw model output goes
to raw/<name>.png; transparent, trimmed results go to out/<name>.png.
"""
import base64
import io
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import requests
from PIL import Image

import prompts
from cutout import cutout

MODEL = os.environ.get("GEMINI_IMAGE_MODEL", "gemini-nano-banana-2.1")
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
HERE = os.path.dirname(os.path.abspath(__file__))


def _image_part(path, max_side=1536):
    img = Image.open(path).convert("RGB")
    img.thumbnail((max_side, max_side))
    buf = io.BytesIO()
    img.save(buf, "PNG")
    return {"inline_data": {"mime_type": "image/png", "data": base64.b64encode(buf.getvalue()).decode()}}


def generate(name, prompt, refs, retries=4):
    parts = [{"text": prompt}] + [_image_part(os.path.join(HERE, r)) for r in refs]
    body = {
        "contents": [{"role": "user", "parts": parts}],
        "generationConfig": {
            "responseModalities": ["IMAGE"],
            "imageConfig": {"aspectRatio": "1:1", "imageSize": "2K"},
        },
    }
    for attempt in range(retries):
        r = requests.post(URL, params={"key": os.environ["GEMINI_API_KEY"]}, json=body, timeout=300)
        if r.ok:
            for cand in r.json().get("candidates", []):
                for part in cand.get("content", {}).get("parts", []):
                    data = part.get("inline_data") or part.get("inlineData")
                    if data:
                        raw = os.path.join(HERE, "raw", f"{name}.png")
                        Image.open(io.BytesIO(base64.b64decode(data["data"]))).save(raw)
                        cutout(raw, os.path.join(HERE, "out", f"{name}.png"), holes=name.startswith(("frame_", "low_")))
                        print(f"[ok] {name}")
                        return True
            print(f"[no image] {name}: {r.text[:300]}")
        else:
            print(f"[http {r.status_code}] {name}: {r.text[:300]}")
        time.sleep(4 * 2 ** attempt)
    return False


def main():
    os.makedirs(os.path.join(HERE, "raw"), exist_ok=True)
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    names = sys.argv[1:] or list(prompts.JOBS)
    with ThreadPoolExecutor(max_workers=6) as pool:
        results = list(pool.map(lambda n: generate(n, *prompts.JOBS[n.split('@')[0]]), names))
    if not all(results):
        sys.exit(1)


if __name__ == "__main__":
    main()
