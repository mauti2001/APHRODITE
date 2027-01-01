#!/usr/bin/env python3
"""Install APHRODITE overworld sheets into the FireRed player image slots."""
from pathlib import Path
from PIL import Image

def replace(source: Path, target: Path) -> None:
    if not source.is_file() or not target.is_file():
        raise SystemExit(f"Missing player asset or upstream target: {source} / {target}")
    with Image.open(source) as src:
        rgba = src.convert("RGBA")
    with Image.open(target) as old:
        size = old.size
    rgba = rgba.resize(size, Image.Resampling.NEAREST)
    # Convert RGB (Pillow requires RGB/L input for palette quantization).
    # Reserve palette index 0 for transparent pixels.
    rgb = Image.new("RGB, size, (0, 0, 0))
    rgb.paste(rgba.convert("RGB"))
    palette = Image.new("P", (1, 1))
    colors = [(0,0,0),(255,255,255),(180,40,40),(220,170,70),
              (70,100,150),(70,140,90),(120,80,150),(170,120,90),
              (40,40,40),(230,190,150),(130,130,130),(240,220,120),
              (80,160,180),(180,100,120),(100,70,50),(240,240,240)]
    palette.putpalette([v for c in colors for v in c] + [0] * (768 - 48))
    indexed = rgb.quantize(palette=palette, dither=Image.Dither.NONE)
    alpha = rgba.getchannel("A")
    indexed.paste(0, mask=alpha.point(lambda a: 255 if a < 128 else 0))
    indexed.info["transparency"] = 0
    target.parent.mkdir(parents=True, exist_ok=True)
    indexed.save(target, optimize=True)

def main() -> None:
    import sys
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "upstream/pokefirered")
    assets = Path("assets/protagonists")
    replace(assets / "male_fire_red_overworld.png",
            root / "graphics/object_events/pics/people/red_normal.png")
    replace(assets / "female_fire_red_overworld.png",
            root / "graphics/object_events/pics/people/leaf_normal.png")
    print("APHRODITE male/female overworld player graphics installed.")

if __name__ == "__main__":
    main()
