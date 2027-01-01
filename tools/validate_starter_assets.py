#!/usr/bin/env python3
"""Validate APHRODITE starter sprite files without modifying a ROM."""
import json
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "assets" / "starters"
manifest_path = ASSET_DIR / "MANIFEST.json"
manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

errors = []
if len(manifest) != 9:
    errors.append(f"Expected 9 manifest entries, found {len(manifest)}")

for item in manifest:
    for key in ("png", "data"):
        path = ASSET_DIR / item[key]
        if not path.is_file():
            errors.append(f"Missing file: {path.relative_to(ROOT)}")
            continue
        if key == "png":
            raw = path.read_bytes()
            if len(raw) < 24 or raw[:8] != b"\x89PNG\r\n\x1a\n":
                errors.append(f"Invalid PNG: {path.name}")
                continue
            width, height = struct.unpack(">II", raw[16:24])
            if (width, height) != (64, 64):
                errors.append(f"{path.name}: expected 64x64, found {width}x{height}")
        else:
            size = path.stat().st_size
            if size != 2048:
                errors.append(f"{path.name}: expected 2048 bytes, found {size}")

if errors:
    print("\n".join(f"ERROR: {e}" for e in errors))
    raise SystemExit(1)

print("PASS: all 9 starter PNG/BIN pairs exist; PNG dimensions and BIN sizes match the asset manifest.")
print("NOTE: this validates packaging only, not FireRed compression/palette compatibility or in-game rendering.")
