#!/usr/bin/env python3
"""Convert APHRODITE's 2x4 player sheet to FireRed's directional walk layout."""
from pathlib import Path
from PIL import Image

def replace(source: Path, target: Path) -> None:
    if not source.is_file() or not target.is_file():
        raise SystemExit(f"Missing player asset or upstream target: {source} / {target}")
    with Image.open(source) as im:
        sheet = im.convert("RGBA")
    with Image.open(target) as old:
        if old.size != (144, 32) or old.mode != "P":
            raise SystemExit(f"Unexpected FireRed target format: {old.size} {old.mode}")
        palette_image = old.copy()
        transparency_index = int(old.info.get("transparency", 0))
    if sheet.size != (32, 128):
        raise SystemExit(f"Expected 32x128 source sheet, got {sheet.size}")

    # Source sheet: 2 columns x 4 rows, each cell 16x32.
    cells = []
    for row in range(4):
        for col in range(2):
            cells.append(sheet.crop((col * 16, row * 32,
                                     (col + 1) * 16, (row + 1) * 32)))

    # FireRed RedGreenNormal animation indices:
    # 0=face south, 1=face north, 2=face west;
    # 3/4=walk south, 5/6=walk north, 7/8=walk west.
    # The APHRODITE sheet stores two walking poses per direction in row pairs.
    # Use each direction's first pose as its idle frame and alternate both
    # poses while moving. East is mirrored by FireRed's native animation.
    order = [cells[0], cells[2], cells[4],
             cells[0], cells[1],
             cells[2], cells[3],
             cells[4], cells[5]]
    strip = Image.new("RGBA", (144, 32), (0, 0, 0, 0))
    for i, frame in enumerate(order):
        strip.alpha_composite(frame, (i * 16, 0))

    indexed = strip.convert("RGB").quantize(
        palette=palette_image, dither=Image.Dither.NONE)
    alpha = strip.getchannel("A")
    indexed.paste(transparency_index, mask=alpha.point(
        lambda value: 255 if value < 128 else 0))
    indexed.info["transparency"] = transparency_index
    indexed.save(target, optimize=True)

def main() -> None:
    import sys
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "upstream/pokefirered")
    assets = Path("assets/protagonists")
    replace(assets / "male_fire_red_overworld.png",
            root / "graphics/object_events/pics/people/red_normal.png")
    replace(assets / "female_fire_red_overworld.png",
            root / "graphics/object_events/pics/people/green_normal.png")
    print("APHRODITE directional walking frames mapped to FireRed animation indices.")

if __name__ == "__main__":
    main()
