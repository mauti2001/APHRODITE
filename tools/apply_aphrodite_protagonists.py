#!/usr/bin/env python3
"""Map APHRODITE's directional frames to the exact FireRed walk animation slots."""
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

    # Source: two 16x32 cells per row. Rows are south, north, west, then
    # auxiliary poses. In each directional row, left is the standing pose
    # and right is the alternate stepping pose.
    cells = []
    for row in range(4):
        for col in range(2):
            cells.append(sheet.crop((col * 16, row * 32,
                                     (col + 1) * 16, (row + 1) * 32)))

    # FireRed RedGreenNormal slots:
    # 0 south idle, 1 north idle, 2 west idle,
    # 3/4 south step/idle, 5/6 north step/idle, 7/8 west step/idle.
    # East is produced by the engine's horizontal flip of west.
    order = [cells[0], cells[2], cells[4],
             cells[1], cells[0],
             cells[3], cells[2],
             cells[5], cells[4]]
    strip = Image.new("RGBA", (144, 32), (0, 0, 0, 0))
    for index, frame in enumerate(order):
        strip.alpha_composite(frame, (index * 16, 0))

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
    print("APHRODITE directional frames mapped to FireRed step/idle animation slots.")

if __name__ == "__main__":
    main()
