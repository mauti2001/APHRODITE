#!/usr/bin/env python3
"""Apply APHRODITE Fairy type mechanics to the FireRed source checkout."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "upstream" / "pokefirered"

def patch(path, old, new, label):
    file = ROOT / path
    source = file.read_text(encoding="utf-8")
    if new in source:
        print(f"already applied: {label}")
        return
    if old not in source:
        raise SystemExit(f"Patch anchor not found in {path}: {label}")
    file.write_text(source.replace(old, new, 1), encoding="utf-8")
    print(f"applied: {label}")

patch(
    "include/constants/pokemon.h",
    "#define TYPE_DARK           17\n#define NUMBER_OF_MON_TYPES 18",
    "#define TYPE_DARK           17\n#define TYPE_FAIRY          18\n#define NUMBER_OF_MON_TYPES 19",
    "type constant"
)

patch(
    "include/battle_main.h",
    "extern const u8 gTypeEffectiveness[336];",
    "extern const u8 gTypeEffectiveness[372];",
    "effectiveness declaration"
)

patch(
    "src/battle_main.c",
    "const u8 gTypeEffectiveness[336] =",
    "const u8 gTypeEffectiveness[372] =",
    "effectiveness table size"
)

old = """    TYPE_STEEL, TYPE_STEEL, TYPE_MUL_NOT_EFFECTIVE,
    TYPE_FORESIGHT, TYPE_FORESIGHT, TYPE_MUL_NO_EFFECT,"""
new = """    TYPE_STEEL, TYPE_STEEL, TYPE_MUL_NOT_EFFECTIVE,
    // APHRODITE Fairy attacking matchups.
    TYPE_FAIRY, TYPE_FIGHTING, TYPE_MUL_SUPER_EFFECTIVE,
    TYPE_FAIRY, TYPE_DRAGON, TYPE_MUL_SUPER_EFFECTIVE,
    TYPE_FAIRY, TYPE_DARK, TYPE_MUL_SUPER_EFFECTIVE,
    TYPE_FAIRY, TYPE_FIRE, TYPE_MUL_NOT_EFFECTIVE,
    TYPE_FAIRY, TYPE_POISON, TYPE_MUL_NOT_EFFECTIVE,
    TYPE_FAIRY, TYPE_STEEL, TYPE_MUL_NOT_EFFECTIVE,
    // APHRODITE Fairy defending matchups.
    TYPE_FIGHTING, TYPE_FAIRY, TYPE_MUL_NOT_EFFECTIVE,
    TYPE_BUG, TYPE_FAIRY, TYPE_MUL_NOT_EFFECTIVE,
    TYPE_DARK, TYPE_FAIRY, TYPE_MUL_NOT_EFFECTIVE,
    TYPE_DRAGON, TYPE_FAIRY, TYPE_MUL_NO_EFFECT,
    TYPE_POISON, TYPE_FAIRY, TYPE_MUL_SUPER_EFFECTIVE,
    TYPE_STEEL, TYPE_FAIRY, TYPE_MUL_SUPER_EFFECTIVE,
    TYPE_FORESIGHT, TYPE_FORESIGHT, TYPE_MUL_NO_EFFECT,"""
patch("src/battle_main.c", old, new, "Fairy effectiveness triples")

patch(
    "src/battle_main.c",
    '    [TYPE_DARK] = _("DARK"),\n};',
    '    [TYPE_DARK] = _("DARK"),\n    [TYPE_FAIRY] = _("FAIRY"),\n};',
    "type display name"
)

patch(
    "src/battle_message.c",
    'const u8 gText_ADarkMove[] = _("a DARK move");',
    'const u8 gText_ADarkMove[] = _("a DARK move");\nconst u8 gText_AFairyMove[] = _("a FAIRY move");',
    "Fairy battle text"
)

patch(
    "src/battle_message.c",
    "    [TYPE_DARK]     = gText_ADarkMove\n};",
    "    [TYPE_DARK]     = gText_ADarkMove,\n    [TYPE_FAIRY]    = gText_AFairyMove\n};",
    "Fairy move grammar table"
)

print("Fairy type mechanics patch applied. Type badge and TM palette graphics are intentionally not changed.")
