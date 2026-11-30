"""Prompts and reference images for each generated asset.

JOBS maps asset name -> (prompt, [reference image paths relative to this dir]).
Frames are generated first; symbol jobs reference the generated frames so that
every symbol shares the same frame.
"""

GAME = "references/current_game_screen.png"
STYLE_A = "references/style_ref_symbols.png"
STYLE_B = "references/style_ref_columns.png"
CURRENT = "references/current_assets.png"
FRAME = "raw/frame_high.png"
FRAME_SPECIAL = "raw/frame_special.png"
HARE = "raw/high_hare.png"

COMMON = (
    "You are designing production assets for a cartoon video slot game based on the Russian fairy tale "
    "'Kolobok' (forest animals: hare, wolf, bear, fox; the Russian stove). "
    "Art style: high-quality 2D cartoon game art like the attached cartoon style references - bold clean "
    "dark-brown outlines, soft painterly cel shading, rich saturated colours, expressive funny characters with "
    "big glossy eyes, mobile-game polish. "
    "Materials must match the MAIN REEL FRAME of the attached game screenshot: old weathered dark-brown and "
    "grey carved wood with visible grain, cracks, patches of green moss and tiny leaves, Slavic folk carving. "
    "Render exactly ONE asset, centred, filling about 90% of the square canvas, front view, no perspective tilt. "
    "The background OUTSIDE the asset must be a perfectly flat solid pure magenta #FF00FF with no gradient, "
    "no shadow, no vignette, no texture, no floor. Do not use magenta anywhere in the asset itself. "
    "No watermark, no signature, no UI, no extra text unless explicitly requested."
)

FRAME_DESC = (
    "a square symbol frame for slot reels: chunky rounded-corner frame made of carved weathered dark oak wood "
    "planks matching the main reel frame, with green moss patches and a few small leaves on the corners, "
    "carved Slavic folk ornament along the wood, a tiny red ribbon bow tied at the top-right corner and two small "
    "golden wheat ears at the top-left corner. Frame border thickness about 9% of the width."
)

HIGH_TEMPLATE = (
    COMMON + "\n\nAsset: HIGH-PAY symbol - {who}. "
    "Use EXACTLY the attached generated symbol frame (first image) - same shape, same wood, moss, ribbon and wheat, "
    "same size and position - do not redesign the frame. Inside the frame put a {bg} soft gradient backdrop with "
    "subtle forest silhouettes. The character is shown from the belly up, large and readable at small size, "
    "one paw resting OVER the bottom frame edge and slightly breaking out of the frame for depth. "
    "Character design follows the funny 'hungry animals' cartoon references. "
    "IMPORTANT: no props or accessories at all - nothing in the paws, no food, no napkin, no scarf, no drool, "
    "no crumbs; both paws are empty. No text."
)

LOW_TEMPLATE = (
    COMMON + "\n\nAsset: LOW-PAY card symbol '{glyph}'. "
    "A single big chunky bold rounded cartoon glyph '{glyph}' carved out of wood and painted {color}, thick dark "
    "outline, glossy cartoon highlights, chipped paint edges showing wood grain, a few small green moss tufts "
    "and tiny leaves on it, {motif}. Keep the same glyph design as the attached glyph reference (second image). "
    "Put the glyph inside EXACTLY the attached generated symbol frame (first image) - same shape, same wood, "
    "moss, ribbon and wheat, same size and position - do not redesign the frame. Inside the frame: a dark "
    "weathered wooden plank backdrop like the reel background, slightly darker towards the edges. The glyph is "
    "large, centred, filling most of the frame opening. "
    "Keep the glyph simpler and less detailed than the animal symbols, and make it perfectly legible. "
    "The only text in the image is '{glyph}'."
)

JOBS = {
    "frame_high": (
        COMMON + "\n\nAsset: an EMPTY " + FRAME_DESC + " The inside of the frame is filled with flat pure "
        "magenta #FF00FF (it will be cut out). Nothing inside the frame.",
        [GAME, STYLE_A, CURRENT],
    ),
    "frame_special": (
        COMMON + "\n\nAsset: an EMPTY premium version of the attached symbol frame (first image) for WILD and "
        "SCATTER symbols: same shape and the same carved weathered wood with moss, but richer - decorated with "
        "carved gold-leaf folk ornament inlays, golden corner caps, small glowing amber gems at the corners, and a "
        "warm golden glow along the inner edge. The inside of the frame is filled with flat pure magenta #FF00FF. "
        "Nothing inside the frame.",
        [FRAME, GAME],
    ),
    "high_hare": (
        HIGH_TEMPLATE.format(
            who="the HARE: grey cartoon hare with long ears, big nervous eyes, buck teeth with a chipped tooth, "
            "one paw on his rumbling tummy, the other paw resting on the frame edge, wearing a small green folk vest",
            bg="pale mint-green",
        ),
        [FRAME, STYLE_A, STYLE_B],
    ),
    "high_wolf": (
        HIGH_TEMPLATE.format(
            who="the WOLF: grey cartoon wolf leaning on the frame, tongue hanging out hungrily, "
            "cheeky grin, wearing a small blue folk vest",
            bg="dusty steel-blue",
        ),
        [FRAME, STYLE_A, STYLE_B, HARE],
    ),
    "high_bear": (
        HIGH_TEMPLATE.format(
            who="the BEAR: big round brown cartoon bear with a huge belly, happy satisfied grin, "
            "paws resting on the frame edge, wearing a small beige folk shirt",
            bg="warm honey-amber",
        ),
        [FRAME, STYLE_A, STYLE_B, HARE],
    ),
    "high_fox": (
        HIGH_TEMPLATE.format(
            who="the FOX: sly orange cartoon fox with a fluffy tail curling around, paws resting on the frame edge, sweet "
            "cunning smile with a hint of fang, wearing a small burgundy folk vest",
            bg="deep crimson",
        ),
        [FRAME, STYLE_A, STYLE_B, HARE],
    ),
    "wild": (
        COMMON + "\n\nAsset: WILD symbol. Use EXACTLY the attached premium symbol frame (first image) - same "
        "shape and decoration, do not redesign it. Inside: a deep forest-green to dark emerald radial glow "
        "backdrop with soft magical sparkles and a faint carved sun ornament. In the centre, a big, beautiful, "
        "bold arched title lettering 'WILD' in chunky cartoon fairy-tale letters made of polished gold with "
        "a warm orange inner gradient, thick dark-brown outline, bright glossy highlights, small carved folk "
        "ornament flourishes engraved on the letters, a couple of small leaves at the ends only - nothing crossing or covering the letters. The lettering is so big that its ends overlap the left and right frame edges. The word must be spelled "
        "exactly W-I-L-D, perfectly legible, very large (about 95% of the frame width). No characters, no faces, "
        "no Kolobok, no bun. The only text is 'WILD'.",
        [FRAME_SPECIAL, GAME, STYLE_A],
    ),
    "scatter": (
        COMMON + "\n\nAsset: SCATTER / Free Spins symbol. Use the attached premium symbol frame (first image) - "
        "same shape and decoration. Inside: warm glowing amber backdrop. In front: a BIG cartoon Russian "
        "white-washed clay stove (pech) with a tiled chimney, decorated with blue-and-red folk painted ornaments, "
        "an open arched firebox with bright crackling fire and glowing embers, a little smoke curl, a clay pot "
        "on top. The stove is huge, shown whole and symmetric in a straight front view with the chimney centred on top - nothing is cut off - it fills the whole frame opening and its chimney and top corners break out over the top frame edge. "
        "At the bottom, overlapping the frame, a big beautiful bold title lettering 'FS' in chunky cartoon "
        "fairy-tale letters made of glowing fiery gold with red-orange gradient, thick dark-brown outline, glossy "
        "highlights, sparks around it. The letters must be exactly 'F' and 'S', perfectly legible. "
        "The only text is 'FS'. No characters, no Kolobok.",
        [FRAME_SPECIAL, GAME, CURRENT],
    ),
    "low_10": (
        LOW_TEMPLATE.format(glyph="10", color="leafy green", motif="a small carved hare silhouette on the '1'"),
        [FRAME, "references/glyph_10.jpg", GAME],
    ),
    "low_j": (
        LOW_TEMPLATE.format(glyph="J", color="cool silver-grey", motif="a small carved wolf-tail curl at the hook"),
        [FRAME, "references/glyph_j.jpg", GAME],
    ),
    "low_q": (
        LOW_TEMPLATE.format(glyph="Q", color="light warm caramel-brown with bright glossy highlights, clearly lighter than the dark planks behind it", motif="small carved bear paw prints on it"),
        [FRAME, "references/glyph_q.jpg", GAME],
    ),
    "low_k": (
        LOW_TEMPLATE.format(glyph="K", color="bright fox orange", motif="the leg of the K ends in a fluffy fox tail"),
        [FRAME, "references/glyph_k.jpg", GAME],
    ),
    "low_a": (
        LOW_TEMPLATE.format(glyph="A", color="shiny golden yellow", motif="a small golden crown on top and a carved sun"),
        [FRAME, "references/glyph_a.jpg", GAME],
    ),
}
