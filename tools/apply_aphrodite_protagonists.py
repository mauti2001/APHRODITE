#!/usr/bin/env python3
"""Install APHRODITE player overworld sheets into the FireRed player slots.

The source art is converted to the exact canvas and indexed-PNG mode expected
by the upstream object-event graphics pipeline. Existing movement animation
tables are retained; only the player image data is replaced.
"""
from pathlib import Path
from PIL import Image

def replace(source: Path, target: Path) -> None:
    if not source.is_file() or not target.is_file():
        raise SystemExit(f"Missing player asset: {source} or FireRed target: {target}")
    with Image.open(source) as im:
        im = im.convert("RGBA")
        with Image.open(target) as old:
            size = old.size
            # Keep the engine's exact frame-sheet canvas to avoid corrupting
            # the object-event image table. Fit the custom sheet to that canvas.
            im = im.resize(size, Image.Resampling.NEAREST)
        # FireRed's PNG-to-4bpp pipeline consumes indexed PNGs.
        pal = Image.new("P", (1, 1))
        pal.putpalette([
            c for rgb in [(0,0,0),(255,255,255),(180,40,40),(220,170,70),
                          (70,100,150),(70,140,90),(120,80,150),(170,120,90),
                          (40,40,40),(230,190,150),(130,130,130),(240,220,120),
                          (80,160,180),(180,100,120),(100,70,50),(240,240,240)]
            for c in rgb
        ] + [0] * (768 - 48))
        im = im.quantize(palette=pal, dither=Image.Dither.NONE)
        target.parent.mkdir(parents=True, exist_ok=True)
        im.save(target, optimize=True)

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
