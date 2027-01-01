#!/usr/bin/env python3
"""Rename the three existing FireRed starter slots for the APHRODITE prototype."""
from pathlib import Path
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
names_path = root / "src/data/text/species_names.h"
lab_path = root / "data/maps/PalletTown_ProfessorOaksLab/scripts.inc"
text_path = root / "data/maps/PalletTown_ProfessorOaksLab/text.inc"
species_path = root / "src/data/pokemon/species_info.h"
mapping = {
    "SPECIES_BULBASAUR": "LUNIO",
    "SPECIES_SQUIRTLE": "ROCCIOLO",
    "SPECIES_CHARMANDER": "ELETTINO",
}
for path in (names_path, lab_path, text_path, species_path):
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

dialogue = text_path.read_text()
for old, new in {"CHARMANDER": "ELETTINO", "SQUIRTLE": "ROCCIOLO", "BULBASAUR": "LUNIO"}.items():
    if old not in dialogue:
        raise SystemExit(f"Expected starter name {old} not found in Professor Oak dialogue")
    dialogue = dialogue.replace(old, new)
text_path.write_text(dialogue)


# Replace the underlying Gen III species data in the three starter slots.
# The existing IDs are reused for the prototype; new Pokédex IDs are not created here.
import re
species_data = {
    "SPECIES_BULBASAUR": {
        "stats": (45, 48, 45, 62, 65, 55),
        "types": ("TYPE_DARK", "TYPE_FAIRY"),
        "abilities": ("ABILITY_SYNCHRONIZE", "ABILITY_KEEN_EYE"),
        "color": "BODY_COLOR_BLACK",
    },
    "SPECIES_SQUIRTLE": {
        "stats": (55, 70, 75, 35, 50, 35),
        "types": ("TYPE_GROUND", "TYPE_ROCK"),
        "abilities": ("ABILITY_ROCK_HEAD", "ABILITY_STURDY"),
        "color": "BODY_COLOR_BROWN",
    },
    "SPECIES_CHARMANDER": {
        "stats": (42, 48, 40, 72, 60, 48),
        "types": ("TYPE_ELECTRIC", "TYPE_ELECTRIC"),
        "abilities": ("ABILITY_STATIC", "ABILITY_LIGHTNING_ROD"),
        "color": "BODY_COLOR_YELLOW",
    },
}
source = species_path.read_text()
for symbol, data in species_data.items():
    pattern = rf"(\\[{symbol}\\] =\\s*\\{{)(.*?)(\\n    \\}},)"
    match = re.search(pattern, source, flags=re.S)
    if not match:
        raise SystemExit(f"Could not locate species data block for {symbol}")
    block = match.group(2)
    hp, attack, defense, speed, sp_attack, sp_defense = data["stats"]
    replacements = {
        r"\\.baseHP = \\d+": f".baseHP = {hp}",
        r"\\.baseAttack = \\d+": f".baseAttack = {attack}",
        r"\\.baseDefense = \\d+": f".baseDefense = {defense}",
        r"\\.baseSpeed = \\d+": f".baseSpeed = {speed}",
        r"\\.baseSpAttack = \\d+": f".baseSpAttack = {sp_attack}",
        r"\\.baseSpDefense = \\d+": f".baseSpDefense = {sp_defense}",
        r"\\.types = \\{TYPE_[A-Z_]+, TYPE_[A-Z_]+\\}": f".types = {{{data['types'][0]}, {data['types'][1]}}}",
        r"\\.abilities = \\{ABILITY_[A-Z_]+, ABILITY_[A-Z_]+\\}": f".abilities = {{{data['abilities'][0]}, {data['abilities'][1]}}}",
        r"\\.bodyColor = BODY_COLOR_[A-Z]+": f".bodyColor = {data['color']}",
    }
    for regex, value in replacements.items():
        block, count = re.subn(regex, value, block, count=1)
        if count != 1:
            raise SystemExit(f"Expected one field matching {regex} in {symbol}; found {count}")
    source = source[:match.start(2)] + block + source[match.end(2):]
species_path.write_text(source)

print("APHRODITE starter names, dialogue, base stats, types and abilities applied.")
print("Prototype limitation: existing species IDs, Pokédex numbers, icons and evolution tables are reused.")
