# Kolobok slot — symbol redesign

Symbols regenerated with Gemini **Nano Banana 2.1** (`gemini-nano-banana-2.1`) in the cartoon style of the
references, with materials matching the main reel frame (weathered carved wood, moss).

`final/` — production PNGs, 1024×1024, transparent background:

| File | Symbol |
| --- | --- |
| `high_hare.png`, `high_wolf.png`, `high_bear.png`, `high_fox.png` | high-pay animals, standard frame, no props |
| `low_10.png`, `low_j.png`, `low_q.png`, `low_k.png`, `low_a.png` | low-pay cards, standard frame |
| `wild.png` | Wild — "WILD" lettering, no Kolobok |
| `scatter.png` | Scatter — big Russian stove with "FS" lettering |
| `frame_high.png` | empty standard frame used by all regular symbols |
| `frame_special.png` | empty gold frame used by Wild / Scatter |

`preview/reel_mockup.jpg` shows the symbols on the game screen, `preview/symbols_sheet.jpg` lays them all out.

## Regenerating

```bash
pip install pillow numpy scipy requests
export GEMINI_API_KEY=...
python3 generate.py                  # all jobs from prompts.py -> raw/ (model output), out/ (cut out)
python3 generate.py wild@1 wild@2    # extra variants of one job
python3 mockup.py                    # rebuild preview/reel_mockup.jpg from final/
```

Prompts ask for a flat magenta backdrop, which `cutout.py` removes. Symbols reference the
generated frames (`raw/frame_high.png`, `raw/frame_special.png`) `raw/high_hare.png` and `references/glyph_*.jpg` so the set stays
consistent; generate frames first if you change them. Pick the variants you like and copy them from `out/` to
`final/`.
