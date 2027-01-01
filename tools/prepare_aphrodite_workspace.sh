#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
UPSTREAM="$ROOT/upstream/pokefirered"
DEST="$UPSTREAM/aphrodite-project"

test -d "$UPSTREAM"
test -f "$ROOT/data/starter_species.json"
test -f "$ROOT/assets/starters/MANIFEST.json"

rm -rf "$DEST"
mkdir -p "$DEST/assets" "$DEST/data" "$DEST/docs"
cp -R "$ROOT/assets/starters" "$DEST/assets/starters"
cp "$ROOT/data/starter_species.json" "$DEST/data/starter_species.json"
cp "$ROOT/docs/FIRERED_REV1_INTEGRATION.md" "$DEST/docs/FIRERED_REV1_INTEGRATION.md"

python3 "$ROOT/tools/validate_starter_assets.py"

echo "APHRODITE overlay staged at: $DEST"
echo "This stages project data and candidate assets only; it does not patch FireRed engine tables."
