#!/usr/bin/env python3
"""Stage APHRODITE starter front/back PNGs and matching JASC palettes into pret/pokefirered.

This first safe integration slice replaces the three selectable starter slots only.
It does not add evolution species or their battle data.
"""
from pathlib import Path
from PIL import Image
import sys

project = Path(__file__).resolve().parents[1]
upstream = Path(sys.argv[1] if len(sys.argv) > 1 else "upstream/pokefirered")
assets = project / "assets" / "starters"

# Reuse the three existing FireRed starter species IDs for the playable prototype.
mapping = {
    "bulbasaur": "lunio",
    "squirtle": "rocciolo",
    "charmander": "elettino",
}

def load_rgb(path):
    if not path.is_file():
        raise SystemExit(f"Missing sprite asset: {path}")
    image = Image.open(path).convert("RGBA")
    if image.size != (64, 64):
        raise SystemExit(f"{path.name}: expected 64x64, got {image.size}")
    # Reserve palette index 0 for transparency and quantize to 15 visible colours.
    rgb = Image.new("RGB", image.size, (255, 0, 255))
    rgb.paste(image.convert("RGB"), mask=image.getchannel("A"))
    quant = rgb.quantize(colors=15, method=Image.Quantize.MEDIANCUT)
    palette = quant.getpalette()[:45]
    palette = [(palette[i], palette[i+1], palette[i+2]) for i in range(0, 45, 3)]
    palette = [(255, 0, 255)] + palette
    # Export an indexed PNG with transparent index 0.
    out = Image.new("P", image.size, 0)
    full = []
    for r, g, b in palette:
        full.extend((r, g, b))
    full.extend([0] * (768 - len(full)))
    out.putpalette(full)
    indices = quant.load()
    out_pixels = out.load()
    alpha = image.getchannel("A").load()
    for y in range(64):
        for x in range(64):
            out_pixels[x, y] = 0 if alpha[x, y] < 128 else indices[x, y] + 1
    return out, palette

def write_jasc(path, palette):
    lines = ["JASC-PAL", "0100", "16"]
    lines.extend(f"{r} {g} {b}" for r, g, b in palette)
    path.write_text("\n".join(lines) + "\n")

for species, stem in mapping.items():
    target = upstream / "graphics" / "pokemon" / species
    target.mkdir(parents=True, exist_ok=True)
    for view in ("front", "back"):
        source = assets / f"{stem}_{view}_64x64.png"
        if view == "front":
            # The front assets use the existing *_front.png naming convention.
            source = assets / f"{stem}_front.png"
        indexed, palette = load_rgb(source)
        indexed.save(target / f"{view}.png", optimize=False)
        if view == "front":
            write_jasc(target / "normal.pal", palette)
            # FireRed party/menu icons are 32x32 indexed PNGs. Derive a compact
            # icon from the custom front sprite so the species slot no longer
            # points at the original Charmander/Bulbasaur/Squirtle artwork.
            icon = indexed.resize((32, 32), Image.Resampling.NEAREST)
            icon.save(target / "icon.png", optimize=False)
    print(f"Staged {stem.upper()} front/back sprites for {species}.")

print("Starter graphics staged. Evolution-line species and battle data remain pending.")
