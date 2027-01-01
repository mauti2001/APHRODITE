#!/usr/bin/env python3
"""Build a safe FireRed 9-cell player strip from APHRODITE artwork.

The current APHRODITE source sheets are 32x128, but their frame order and
animation mapping are not yet authored to match FireRed's 3x3 object-event
animation. Until that mapping is defined, use one complete 16x32 pose in all
nine slots. This avoids combining unrelated poses and prevents visual tearing.
"""
from pathlib import Path
from PIL import Image

def replace(source: Path, target: Path) -> None:
    if not source.is_file() or not target.is_file():
        raise SystemExit(f"Missing player asset or upstream target: {source} / {target}")
    with Image.open(source) as im:
        sheet = im.convert("RGBA")
    with Image.open(target) as old:
        if old.size != (144, 32):
            raise SystemExit(f"Expected FireRed target 144x32, got {old.size}")
        if old.mode != "P":
            raise SystemExit(f"Expected indexed FireRed palette, got {old.mode}")
        palette_image = old.copy()
        transparency_index = old.info.get("transparency", 0)
    if sheet.size != (32, 128):
        raise SystemExit(f"Expected APHRODITE sheet 32x128, got {sheet.size}")

    # Take one intact 16x32 cell. Do not resize or combine neighboring cells.
    pose = sheet.crop((0, 0, 16, 32))
    strip = Image.new("RGBA", (144, 32), (0, 0, 0, 0))
    for frame in range(9):
        strip.alpha_composite(pose, (frame * 16, 0))

    # Match the exact palette used by the original FireRed player graphic.
    rgb = strip.convert("RGB")
    indexed = rgb.quantize(palette=palette_image, dither=Image.Dither.NONE)
    alpha = strip.getchannel("A")
    indexed.paste(int(transparency_index), mask=alpha.point(
        lambda value: 255 if value < 128 else 0))
    indexed.info["transparency"] = int(transparency_index)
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
    print("APHRODITE player graphics rebuilt as stable FireRed 9-frame strips.")

if __name__ == "__main__":
    main()
