#!/usr/bin/env python3
"""Convert APHRODITE world concept art into a deterministic GBA graphics pack."""
from pathlib import Path
from PIL import Image
import json
import sys

project = Path(__file__).resolve().parents[1]
source = project / "assets" / "World" / "a_detailed_pixel_art_game_tileset_sprite_sheet_on.png"
upstream = Path(sys.argv[1] if len(sys.argv) > 1 else "upstream/pokefirered")
out = upstream / "aphrodite-project" / "assets" / "world" / "gba"
out.mkdir(parents=True, exist_ok=True)
if not source.is_file():
    raise SystemExit(f"Missing world art: {source}")

im = Image.open(source).convert("RGBA")
bg = Image.new("RGB", im.size, (255, 0, 255))
bg.paste(im.convert("RGB"), mask=im.getchannel("A"))
q = bg.quantize(colors=15, method=Image.Quantize.MEDIANCUT)
pal = q.getpalette()[:45]
colors = [(255, 0, 255)] + [tuple(pal[i:i+3]) for i in range(0, 45, 3)]
pixels = q.load()
alpha = im.getchannel("A").load()
idx = [[0 if alpha[x,y] < 128 else pixels[x,y]+1 for x in range(im.width)] for y in range(im.height)]

preview = Image.new("P", im.size, 0)
flat = []
for c in colors:
    flat.extend(c)
flat.extend([0] * (768-len(flat)))
preview.putpalette(flat)
p = preview.load()
for y in range(im.height):
    for x in range(im.width):
        p[x,y] = idx[y][x]
preview.save(out / "aphrodite_world_indexed.png")

def rgb555(rgb):
    r,g,b = rgb
    return (r >> 3) | ((g >> 3) << 5) | ((b >> 3) << 10)

(out / "aphrodite_world.pal").write_bytes(b"".join(rgb555(c).to_bytes(2,"little") for c in colors))
tiles = bytearray()
tile_count = 0
for ty in range(0, im.height - 7, 8):
    for tx in range(0, im.width - 7, 8):
        for yy in range(8):
            for xx in range(0, 8, 2):
                lo = idx[ty+yy][tx+xx] & 15
                hi = idx[ty+yy][tx+xx+1] & 15
                tiles.append(lo | (hi << 4))
        tile_count += 1
(out / "aphrodite_world.4bpp").write_bytes(tiles)
(out / "README.md").write_text(
    "# APHRODITE GBA world-art conversion\n\n"
    f"- Source: {source.name} ({im.width}x{im.height})\n"
    "- Output: indexed preview, 16-colour RGB555 palette, row-major 8x8 4bpp tiles.\n"
    f"- Tile count: {tile_count}\n\n"
    "This is a graphics conversion pack, not a playable map patch. The concept "
    "sheet has no authored metatile definitions, collision attributes, or map "
    "layout. Do not overwrite FireRed's native tiles/metatiles until those "
    "are designed and validated.\n",
    encoding="utf-8"
)
(out / "manifest.json").write_text(json.dumps({
    "source": source.name, "width": im.width, "height": im.height,
    "tile_size": 8, "tile_count": tile_count, "palette_entries": 16,
    "format": "GBA 4bpp, low nibble first, RGB555 little-endian"
}, indent=2) + "\n")
print(f"Converted {tile_count} tiles to {out}")
