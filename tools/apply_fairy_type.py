#!/usr/bin/env python3
"""Apply APHRODITE Fairy type to FireRed source; run by build workflow."""
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "upstream" / "pokefirered"

def edit(path, old, new, label):
    p = root / path
    s = p.read_text(encoding="utf-8")
    if new in s:
        print(f"already applied: {label}")
        return
    if old not in s:
        raise SystemExit(f"Cannot safely patch {path}: expected text not found ({label})")
    p.write_text(s.replace(old, new, 1), encoding="utf-8")
    print(f"patched: {label}")

edit(
    "include/constants/pokemon.h",
    "#define TYPE_DARK           17\n#define NUMBER_OF_MON_TYPES 18",
    "#define TYPE_DARK           17\n#define TYPE_FAIRY          18\n#define NUMBER_OF_MON_TYPES 19",
    "Fairy type constant"
)

edit(
    "src/battle_main.c",
    "const u8 gTypeEffectiveness[336] =",
    "const u8 gTypeEffectiveness[372] =",
    "effectiveness table size"
)

needle = """    TYPE_STEEL, TYPE_STEEL, TYPE_MUL_NOT_EFFECTIVE,
    TYPE_FORESIGHT, TYPE_FORESIGHT, TYPE_MUL_NO_EFFECT,"""
insert = """    TYPE_STEEL, TYPE_STEEL, TYPE_MUL_NOT_EFFECTIVE,
    // APHRODITE Fairy type: attacking matchups.
    TYPE_FAIRY, TYPE_FIGHTING, TYPE_MUL_SUPER_EFFECTIVE,
    TYPE_FAIRY, TYPE_DRAGON, TYPE_MUL_SUPER_EFFECTIVE,
    TYPE_FAIRY, TYPE_DARK, TYPE_MUL_SUPER_EFFECTIVE,
    TYPE_FAIRY, TYPE_FIRE, TYPE_MUL_NOT_EFFECTIVE,
    TYPE_FAIRY, TYPE_POISON, TYPE_MUL_NOT_EFFECTIVE,
    TYPE_FAIRY, TYPE_STEEL, TYPE_MUL_NOT_EFFECTIVE,
    // APHRODITE Fairy type: defending matchups.
    TYPE_FIGHTING, TYPE_FAIRY, TYPE_MUL_NOT_EFFECTIVE,
    TYPE_BUG, TYPE_FAIRY, TYPE_MUL_NOT_EFFECTIVE,
    TYPE_DARK, TYPE_FAIRY, TYPE_MUL_NOT_EFFECTIVE,
    TYPE_DRAGON, TYPE_FAIRY, TYPE_MUL_NO_EFFECT,
    TYPE_POISON, TYPE_FAIRY, TYPE_MUL_SUPER_EFFECTIVE,
    TYPE_STEEL, TYPE_FAIRY, TYPE_MUL_SUPER_EFFECTIVE,
    TYPE_FORESIGHT, TYPE_FORESIGHT, TYPE_MUL_NO_EFFECT,"""
edit("src/battle_main.c", needle, insert, "Fairy type effectiveness matchups")

edit(
    "src/battle_main.c",
    '    [TYPE_DARK] = _("DARK"),\n};',
    '    [TYPE_DARK] = _("DARK"),\n    [TYPE_FAIRY] = _("FAIRY"),\n};',
    "Fairy type display name"
)

edit(
    "src/battle_message.c",
    'const u8 gText_ADarkMove[] = _("a DARK move");',
    'const u8 gText_ADarkMove[] = _("a DARK move");\\nconst u8 gText_AFairyMove[] = _("a FAIRY move");',
    "Fairy move text"
)

edit(
    "src/battle_message.c",
    "    [TYPE_DARK]     = gText_ADarkMove\n};",
    "    [TYPE_DARK]     = gText_ADarkMove,\n    [TYPE_FAIRY]    = gText_AFairyMove\n};",
    "Fairy move grammar"
)

# Add a distinct TM-case palette slot; the visual palette artwork itself is
# still a separate graphics task.
edit(
    "src/tm_case.c",
    "    [TYPE_DRAGON]   = 0x100\n};",
    "    [TYPE_DRAGON]   = 0x100,\n    [TYPE_FAIRY]    = 0x110\n};",
    "Fairy TM-case palette slot"
)

print("Fairy type source patch applied.")
