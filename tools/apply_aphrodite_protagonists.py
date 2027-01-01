#!/usr/bin/env python3
"""Convert APHRODITE's 4x4 directional sheet to FireRed's native player strip."""
from pathlib import Path
from PIL import Image

W, H = 16, 32

def fit_frame(frame: Image.Image) -> Image.Image:
    # Fill the native GBA cell more fully; nearest-neighbor keeps pixel edges crisp.
    bbox = frame.getbbox()
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if bbox is None:
        return out
    art = frame.crop(bbox)
    scale = min(15 / art.width, 31 / art.height)
    size = (max(1, round(art.width * scale)),
            max(1, round(art.height * scale)))
    art = art.resize(size, Image.Resampling.NEAREST)
    out.alpha_composite(art, ((W-size[0]) // 2, H-size[1]))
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
    if sheet.height != 128 or sheet.width not in (32, 64):
        raise SystemExit(f"Expected a 4x4 APHRODITE sheet 32x128 or 64x128, got {sheet.size}")

    # The male source is 32px wide (8px per cell); the female source is
    # 64px wide (16px per cell). Normalize both into the same 16x32 GBA frames.
    source_cell_width = sheet.width // 4
    rows = [[fit_frame(sheet.crop((c*source_cell_width, r*H,
                                   (c+1)*source_cell_width, (r+1)*H)))
             for c in range(4)] for r in range(4)]

    # APHRODITE source order is documented in assets/protagonists/README.txt:
    # front, right profile, left profile, back. FireRed stores the west/left
    # profile and flips it for east/right, so use the THIRD source row here.
    front, right_profile, left_profile, back = rows
    # FireRed slots: 0 front idle, 1 back idle, 2 left idle,
    # 3/4 front walk, 5/6 back walk, 7/8 left walk.
    # Use the left-facing source row in all west-facing slots.
    frames = [
        front[0], back[0], left_profile[0],
        front[1], front[3],
        back[1], back[3],
        left_profile[1], left_profile[3],
    ]
    strip = Image.new("RGBA", (144, 32), (0, 0, 0, 0))
    for i, frame in enumerate(frames):
        strip.alpha_composite(frame, (i*W, 0))

    indexed = strip.convert("RGB").quantize(
        palette=palette_image, dither=Image.Dither.NONE)
    indexed.paste(transparency_index, mask=strip.getchannel("A").point(
        lambda a: 255 if a < 128 else 0))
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
    print("APHRODITE: normalized male/female sprite sheets and enlarged player within native GBA frames.")

if __name__ == "__main__":
    main()
