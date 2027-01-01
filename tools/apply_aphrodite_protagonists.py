#!/usr/bin/env python3
"""Install APHRODITE player frames in FireRed's 9-frame horizontal sheets."""
from pathlib import Path
from PIL import Image

FRAME_W, FRAME_H = 16, 32
FRAME_COUNT = 9

def replace(source: Path, target: Path) -> None:
    if not source.is_file() or not target.is_file():
        raise SystemExit(f"Missing player asset or upstream target: {source} / {target}")

    with Image.open(source) as src:
        rgba = src.convert("RGBA")

    # APHRODITE source sheets are arranged as 2 columns x 4 rows of
    # 16x32 frames. FireRed expects 9 frames in one horizontal row.
    if rgba.width % FRAME_W or rgba.height % FRAME_H:
        raise SystemExit(
            f"Unexpected source sheet size {rgba.size}; expected multiples "
            f"of {FRAME_W}x{FRAME_H}"
        )

    frames = []
    for y in range(0, rgba.height, FRAME_H):
        for x in range(0, rgba.width, FRAME_W):
            frames.append(rgba.crop((x, y, x + FRAME_W, y + FRAME_H)))

    if len(frames) != 8:
        raise SystemExit(
            f"Unexpected APHRODITE frame count: {len(frames)}; expected 8 "
            "frames in a 2x4 sheet"
        )

    # Keep all authored poses and fill FireRed's ninth slot with the
    # first neutral pose rather than stretching the entire sheet.
    frames.append(frames[0].copy())
    sheet = Image.new("RGBA", (FRAME_W * FRAME_COUNT, FRAME_H), (0, 0, 0, 0))
    for index, frame in enumerate(frames):
        sheet.alpha_composite(frame, (index * FRAME_W, 0))

    # Preserve the upstream player palette so the generated 4bpp graphics
    # use the palette expected by FireRed's player object-event definition.
    with Image.open(target) as old:
        if old.size != (FRAME_W * FRAME_COUNT, FRAME_H):
            raise SystemExit(
                f"Unexpected FireRed target size {old.size}; expected "
                f"{(FRAME_W * FRAME_COUNT, FRAME_H)}"
            )
        old_p = old.convert("P")
        palette = Image.new("P", (1, 1))
        palette.putpalette(old_p.getpalette())
        transparent_index = old.info.get("transparency", 0)

    rgb = sheet.convert("RGB")
    indexed = rgb.quantize(palette=palette, dither=Image.Dither.NONE)
    alpha = sheet.getchannel("A")
    indexed.paste(transparent_index, mask=alpha.point(lambda a: 255 if a < 128 else 0))
    indexed.info["transparency"] = transparent_index
    target.parent.mkdir(parents=True, exist_ok=True)
    indexed.save(target, optimize=True)

def main() -> None:
    import sys
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "upstream/pokefirered")
    assets = Path("assets/protagonists")
    replace(
        assets / "male_fire_red_overworld.png",
        root / "graphics/object_events/pics/people/red_normal.png",
    )
    replace(
        assets / "female_fire_red_overworld.png",
        root / "graphics/object_events/pics/people/green_normal.png",
    )
    print("APHRODITE male/female overworld frames installed in FireRed layout.")

if __name__ == "__main__":
    main()
