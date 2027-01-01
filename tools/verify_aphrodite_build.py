#!/usr/bin/env python3
"""Verify the APHRODITE starter integration and compiled FireRed ROM."""
from pathlib import Path
import hashlib
import json
import sys

root = Path(sys.argv[1])
rom = Path(sys.argv[2])
project = Path(__file__).resolve().parents[1]
checks = []
names = (root / "src/data/text/species_names.h").read_text()
dialogue = (root / "data/maps/PalletTown_ProfessorOaksLab/text.inc").read_text()
species = (root / "src/data/pokemon/species_info.h").read_text()

# These are the three existing starter slots used by the current APHRODITE patch.
for symbol, label in (("SPECIES_BULBASAUR", "VERDOR"),
                      ("SPECIES_SQUIRTLE", "MARIS"),
                      ("SPECIES_CHARMANDER", "IGNAR")):
    expected = f'[{symbol}] = _("{label}")'
    if expected not in names:
        raise SystemExit(f"Starter name patch missing: {symbol} should be {label}")
    if label not in dialogue:
        raise SystemExit(f"Starter dialogue missing {label}")
    checks.append(f"name+dialogue:{label}")

for species_name in ("bulbasaur", "squirtle", "charmander"):
    folder = root / "graphics/pokemon" / species_name
    for filename in ("front.png", "back.png", "icon.png"):
        path = folder / filename
        if not path.is_file() or path.stat().st_size == 0:
            raise SystemExit(f"Starter sprite missing: {path}")
        checks.append(f"sprite:{species_name}/{filename}")

for symbol, types in (
    ("SPECIES_BULBASAUR", ".types = {TYPE_DARK, TYPE_FAIRY}"),
    ("SPECIES_SQUIRTLE", ".types = {TYPE_GROUND, TYPE_ROCK}"),
    ("SPECIES_CHARMANDER", ".types = {TYPE_ELECTRIC, TYPE_ELECTRIC}"),
):
    start = species.find(f"[{symbol}] =")
    if start < 0:
        raise SystemExit(f"Starter species data missing: {symbol}")
    end = species.find("\n    },", start)
    if end < 0 or types not in species[start:end]:
        raise SystemExit(f"Starter typing check failed for {symbol}: expected {types}")
    checks.append(f"typing:{symbol}")

if not rom.is_file() or rom.stat().st_size != 16 * 1024 * 1024:
    raise SystemExit("Compiled ROM missing or has unexpected size")

report = {
    "rom": rom.name,
    "rom_size": rom.stat().st_size,
    "rom_sha256": hashlib.sha256(rom.read_bytes()).hexdigest(),
    "checks": checks,
    "scope": "starter name/dialogue, source sprite files, starter typing, and 16 MiB ROM file verified; emulator rendering not yet verified"
}
out = project / "APHRODITE_BUILD_VERIFICATION.json"
out.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report, indent=2))
