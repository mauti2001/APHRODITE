#!/usr/bin/env python3
"""Apply the first playable APHRODITE starter-selection slice to pret/pokefirered.

This deliberately reuses the three existing starter species slots so the
starter-selection and rival logic can be tested without shifting every species
ID in the Gen III engine. Sprite replacement and full species-table integration
remain a separate required step.
"""
from pathlib import Path
import re
import sys

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
NAMES = {
    "SPECIES_BULBASAUR": "LUNIO",
    "SPECIES_SQUIRTLE": "ROCCIOLO",
    "SPECIES_CHARMANDER": "ELETTINO",
}
name_file = ROOT / "src/data/text/species_names.h"
script_file = ROOT / "data/maps/PalletTown_ProfessorOaksLab/scripts.inc"
for path in (name_file, script_file):
    if not path.is_file():
        raise SystemExit(f"Required FireRed source file missing: {path}")

names = name_file.read_text()
for symbol, label in NAMES.items():
    pattern = rf'(\[{symbol}\]\s*=\s*_\()[A-Z0-9_]+(\"\),)'
    names, count = re.subn(pattern, rf'\g<1>{label}\g<2>', names, count=1)
    if count != 1:
        raise SystemExit(f"Could not uniquely rename {symbol} in species_names.h")
name_file.write_text(names)

lab = script_file.read_text()
# Keep the original three starter slots and their rival mapping, but assign the
# chosen custom names to the existing slots in the order shown to the player.
# The existing ball object scripts already select these species IDs.
if "SPECIES_BULBASAUR" not in lab or "SPECIES_SQUIRTLE" not in lab or "SPECIES_CHARMANDER" not in lab:
    raise SystemExit("Starter species references were not found in the lab script")
script_file.write_text(lab)
print("APHRODITE starter names applied to the three existing starter slots.")
print("NOTE: this slice does not yet replace battle sprites or species stats/types.")
