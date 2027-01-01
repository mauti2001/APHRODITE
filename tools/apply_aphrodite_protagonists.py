#!/usr/bin/env python3
"""Convert APHRODITE 4x4 walk sheets into FireRed's native 9-frame player strip."""
from pathlib import Path
from PIL import Image

CELL_W, CELL_H = 16, 32

def fit_frame(frame: Image.Image) -> Image.Image:
    # Preserve FireRed's 16x32 hardware cell, but leave a little more breathing
    # room around the custom character so it does not look oversized beside NPCs.
    bbox = frame.getbbox()
    if bbox is None:
        return Image.new("RGBA", (CELL_W, CELL_H), (0, 0, 0, 0))
    content = frame.crop(bbox)
    max_w, max_h = 13, 27
    scale = min(max_w / content.width, max_h / content.height, 1.0)
    size = (max(1, round(content.width * scale)),
            max(1, round(content.height * scale)))
    content = content.resize(size, Image.Resampling.NEAREST)
    out = Image.new("RGBA", (CELL_W, CELL_H), (0, 0, 0, 0))
    out.alpha_composite(content, ((CELL_W-size[0])//2, CELL_H-size[1]))
    return out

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
    if sheet.size != (64, 128):
        raise SystemExit(f"Expected full APHRODITE sheet 64x128, got {sheet.size}")

    cells = [[fit_frame(sheet.crop((col*CELL_W, row*CELL_H,
                                    (col+1)*CELL_W, (row+1)*CELL_H)))
              for col in range(4)] for row in range(4)]

    # Source sheet rows: front, right profile, left profile, back.
    # FireRed expects west-facing profile in slots 2/7/8 and flips it
    # horizontally for east. The previous mapping selected the opposite side,
    # which made the hero look left while walking right.
    front, right_profile, left_profile, back = cells
    # FireRed frame indices: 0 front idle, 1 back idle, 2 west idle,
    # 3/4 front walk, 5/6 back walk, 7/8 west walk.
    # Source columns 0/2 are standing/return poses; 1/3 are alternating steps.
    order = [
        front[0], back[0], left_profile[0],
        front[1], front[3],
        back[1], back[3],
        left_profile[1], left_profile[3],
    ]
    strip = Image.new("RGBA", (144, 32), (0, 0, 0, 0))
    for index, frame in enumerate(order):
        strip.alpha_composite(frame, (index*CELL_W, 0))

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
    print("APHRODITE player: corrected east/west facing, 2-step walk cycle, reduced scale.")

if __name__ == "__main__":
    main()
