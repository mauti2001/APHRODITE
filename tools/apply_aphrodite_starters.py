#!/usr/bin/env python3
"""Rename the three existing FireRed starter slots for the APHRODITE prototype."""
from pathlib import Path
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
names_path = root / "src/data/text/species_names.h"
lab_path = root / "data/maps/PalletTown_ProfessorOaksLab/scripts.inc"
mapping = {
    "SPECIES_BULBASAUR": "LUNIO",
    "SPECIES_SQUIRTLE": "ROCCIOLO",
    "SPECIES_CHARMANDER": "ELETTINO",
}
for path in (names_path, lab_path):
    if not path.is_file():
        raise SystemExit(f"Required source file missing: {path}")

lines = names_path.read_text().splitlines(keepends=True)
for symbol, label in mapping.items():
    matches = [i for i, line in enumerate(lines) if f"[{symbol}]" in line]
    if len(matches) != 1:
        raise SystemExit(f"Expected exactly one {symbol} entry; found {len(matches)}")
    i = matches[0]
    prefix, sep, rest = lines[i].partition('_("')
    if not sep or '")' not in rest:
        raise SystemExit(f"Unexpected species-name syntax for {symbol}: {lines[i].rstrip()}")
    old = rest.split('")', 1)[0]
    lines[i] = prefix + '_("' + label + '")' + rest.split('")', 1)[1]
names_path.write_text("".join(lines))
print("APHRODITE starter names applied: LUNIO, ROCCIOLO, ELETTINO.")
print("Prototype limitation: existing species IDs, battle graphics, stats and types are not replaced.")
