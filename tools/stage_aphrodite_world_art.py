#!/usr/bin/env python3
"""Stage the APHRODITE world-art reference without altering FireRed map data.

The current source is an illustrated concept sheet, not a tile-aligned GBA
tileset. This script deliberately preserves it as a reference and refuses to
overwrite native FireRed tiles/metatiles.
"""
from pathlib import Path
from PIL import Image
import shutil
import sys

project = Path(__file__).resolve().parents[1]
upstream = Path(sys.argv[1] if len(sys.argv) > 1 else "upstream/pokefirered")
source = project / "assets" / "World" / "a_detailed_pixel_art_game_tileset_sprite_sheet_on.png"
dest = upstream / "aphrodite-project" / "assets" / "world"
if not source.is_file():
    raise SystemExit(f"Missing world-art source: {source}")
with Image.open(source) as image:
    if image.size != (1536, 1024):
        raise SystemExit(f"Unexpected concept-sheet size: {image.size}")
    image.verify()
dest.mkdir(parents=True, exist_ok=True)
shutil.copy2(source, dest / "aphrodite_tileset_concept.png")
(dest / "INTEGRATION_STATUS.md").write_text(
    "# APHRODITE world graphics status\n\n"
    "The concept sheet is staged as an art reference. It is NOT yet used by "
    "the playable map. Its irregular object layout and large color range mean "
    "it must be manually sliced, palette-optimized, converted to GBA 4bpp "
    "tiles, assembled into metatiles, and assigned to map layouts before "
    "Pallet Town can display it. Native FireRed tiles and map data were not "
    "overwritten by this step.\n",
    encoding="utf-8",
)
print("World art reference staged; native map graphics intentionally unchanged.")
