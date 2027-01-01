#!/usr/bin/env python3
"""Convert the full 4x4 APHRODITE character sheets to FireRed's 9-frame layout."""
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

    # Use the full 64x128 source (4 columns x 4 directional rows), not the
    # reduced 32x128 preview sheet which discards half of the animation poses.
    if sheet.size != (64, 128):
        raise SystemExit(f"Expected full APHRODITE sheet 64x128, got {sheet.size}")

    cells = [[sheet.crop((col * 16, row * 32,
                          (col + 1) * 16, (row + 1) * 32))
              for col in range(4)] for row in range(4)]

    # Full-sheet row order: front, right profile, left profile, back.
    # FireRed slots: 0 front idle, 1 back idle, 2 left idle,
    # 3/4 front steps, 5/6 back steps, 7/8 left-profile steps.
    # Use the left-facing profile row for FireRed west; FireRed mirrors it for east.
    front, _right, side, back = cells[0], cells[1], cells[2], cells[3]
    order = [
        front[0], back[0], side[0],
        front[1], front[0],
        back[1], back[0],
        side[1], side[0],
    ]
    strip = Image.new("RGBA", (144, 32), (0, 0, 0, 0))
    for index, frame in enumerate(order):
        strip.alpha_composite(frame, (index * 16, 0))

    indexed = strip.convert("RGB").quantize(
        palette=palette_image, dither=Image.Dither.NONE)
    indexed.paste(transparency_index, mask=strip.getchannel("A").point(
        lambda alpha: 255 if alpha < 128 else 0))
    indexed.info["transparency"] = transparency_index
    indexed.save(target, optimize=True)

def main() -> None:
    import sys
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "upstream/pokefirered")
    assets = Path("assets/protagonists")
    replace(assets / "male_overworld.png",
            root / "graphics/object_events/pics/people/red_normal.png")
    replace(assets / "female_overworld.png",
            root / "graphics/object_events/pics/people/green_normal.png")
    print("APHRODITE left/right facing corrected; FireRed native east flip retained.")

if __name__ == "__main__":
    main()
