#!/usr/bin/env python3
"""Fail the APHRODITE build unless all three starter patches are present."""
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

for symbol, label in (("SPECIES_BULBASAUR", "LUNIO"),
                      ("SPECIES_SQUIRTLE", "ROCCIOLO"),
                      ("SPECIES_CHARMANDER", "ELETTINO")):
    expected = f'[{symbol}] = _("{label}")'
    if expected not in names:
        raise SystemExit(f"Starter name patch missing: {symbol} should be {label}")
    if label not in dialogue:
        raise SystemExit(f"Professor Oak dialogue missing {label}")
    checks.append(f"name+dialogue:{label}")

for species_name in ("bulbasaur", "squirtle", "charmander"):
    folder = root / "graphics/pokemon" / species_name
    for filename in ("front.png", "back.png", "icon.png"):
        path = folder / filename
        if not path.is_file() or path.stat().st_size == 0:
            raise SystemExit(f"Starter sprite missing: {path}")
        checks.append(f"sprite:{species_name}/{filename}")

for label in ("TYPE_DARK, TYPE_FAIRY", "TYPE_GROUND, TYPE_ROCK", "TYPE_ELECTRIC, TYPE_ELECTRIC"):
    if label not in species:
        raise SystemExit(f"Expected starter typing not found: {label}")

if not rom.is_file() or rom.stat().st_size != 16 * 1024 * 1024:
    raise SystemExit("Compiled ROM missing or has unexpected size")

report = {
    "rom": rom.name,
    "rom_size": rom.stat().st_size,
    "rom_sha256": hashlib.sha256(rom.read_bytes()).hexdigest(),
    "checks": checks,
    "scope": "starter names, front/back sprites, and generated 32x32 party icon source files verified before ROM upload; palette appearance and emulator rendering not yet verified"
}
out = project / "APHRODITE_BUILD_VERIFICATION.json"
out.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report, indent=2))
