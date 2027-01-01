#!/usr/bin/env python3
"""Convert APHRODITE's vertical 32x128 character sheet to FireRed's 9-frame layout."""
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

    # APHRODITE artwork is four 32x32 poses stacked vertically.
    # FireRed expects nine 16x32 frames in one horizontal strip.
    poses = []
    for row in range(4):
        frame = sheet.crop((0, row * 32, 32, (row + 1) * 32))
        poses.append(frame.resize((16, 32), Image.Resampling.LANCZOS))
    # Preserve the available poses and fill the nine engine slots without
    # stretching the complete sheet or introducing malformed frame boundaries.
    order = [0, 0, 1, 1, 2, 2, 3, 3, 0]
    out = Image.new("RGBA", (144, 32), (0, 0, 0, 0))
    for i, pose_index in enumerate(order):
        out.alpha_composite(poses[pose_index], (i * 16, 0))

    # Keep transparent pixels transparent; quantize to the 4bpp palette format.
    rgb = out.convert("RGB")
    palette = Image.new("P", (1, 1))
    colors = [(0,0,0),(255,255,255),(180,40,40),(220,170,70),
              (70,100,150),(70,140,90),(120,80,150),(170,120,90),
              (40,40,40),(230,190,150),(130,130,130),(240,220,120),
              (80,160,180),(180,100,120),(100,70,50),(240,240,240)]
    palette.putpalette([v for c in colors for v in c] + [0] * (768 - 48))
    indexed = rgb.quantize(palette=palette, dither=Image.Dither.NONE)
    indexed.paste(0, mask=out.getchannel("A").point(lambda a: 255 if a < 128 else 0))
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
            root / "graphics/object_events/pics/people/green_normal.png")
    print("APHRODITE player sheets converted to FireRed 9-frame layout.")

if __name__ == "__main__":
    main()
