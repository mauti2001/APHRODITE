#!/usr/bin/env python3
"""Convert APHRODITE's 2x4 overworld sheet into FireRed's 9-frame strip."""
from pathlib import Path
from PIL import Image

def replace(source: Path, target: Path) -> None:
    if not source.is_file() or not target.is_file():
        raise SystemExit(f"Missing player asset or upstream target: {source} / {target}")
    with Image.open(source) as im:
        sheet = im.convert("RGBA")
    with Image.open(target) as old:
        target_size = old.size
    if sheet.size != (32, 128):
        raise SystemExit(f"Expected APHRODITE sheet 32x128, got {sheet.size}")
    if target_size != (144, 32):
        raise SystemExit(f"Expected FireRed target sheet 144x32, got {target_size}")

    # The source is eight independent 16x32 frames in a 2-column x 4-row grid.
    # Never resize a 32x32 pair: that merges two people/poses into one frame.
    frames = []
    for row in range(4):
        for col in range(2):
            frames.append(sheet.crop((col * 16, row * 32,
                                      (col + 1) * 16, (row + 1) * 32)))
    # FireRed's strip has nine 16x32 cells. Keep all eight source cells intact
    # and repeat the first cell for the ninth slot.
    order = [0, 1, 2, 3, 4, 5, 6, 7, 0]
    out = Image.new("RGBA", (144, 32), (0, 0, 0, 0))
    for i, frame_index in enumerate(order):
        out.alpha_composite(frames[frame_index], (i * 16, 0))

    # Indexed 4bpp-compatible image; preserve transparency as palette index 0.
    opaque = out.convert("RGB")
    indexed = opaque.quantize(colors=15, method=Image.Quantize.MEDIANCUT,
                              dither=Image.Dither.NONE)
    # Shift opaque palette indices by one, reserving index 0 for transparency.
    pal = indexed.getpalette()[:45]
    shifted = [0, 0, 0] + pal + [0] * (768 - 3 - len(pal))
    indexed.putpalette(shifted)
    pixels = indexed.point(lambda value: value + 1)
    pixels.paste(0, mask=out.getchannel("A").point(
        lambda alpha: 255 if alpha < 128 else 0))
    pixels.info["transparency"] = 0
    target.parent.mkdir(parents=True, exist_ok=True)
    pixels.save(target, optimize=True)

def main() -> None:
    import sys
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "upstream/pokefirered")
    assets = Path("assets/protagonists")
    replace(assets / "male_fire_red_overworld.png",
            root / "graphics/object_events/pics/people/red_normal.png")
    replace(assets / "female_fire_red_overworld.png",
            root / "graphics/object_events/pics/people/green_normal.png")
    print("APHRODITE 2x4 protagonist frames converted to FireRed 9-frame strips.")

if __name__ == "__main__":
    main()
