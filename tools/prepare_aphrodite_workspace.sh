#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
UPSTREAM="$ROOT/upstream/pokefirered"
DEST="$UPSTREAM/aphrodite-project"

test -d "$UPSTREAM"
test -f "$ROOT/data/starter_species.json"
test -f "$ROOT/assets/starters/MANIFEST.json"

rm -rf "$DEST"
mkdir -p "$DEST/assets" "$DEST/data" "$DEST/docs" "$DEST/assets/world" "$DEST/assets/protagonists"
cp -R "$ROOT/assets/starters" "$DEST/assets/starters"
if [[ -d "$ROOT/assets/protagonists" ]]; then
  cp -R "$ROOT/assets/protagonists/." "$DEST/assets/protagonists/"
fi
if [[ -f "$ROOT/assets/World/a_detailed_pixel_art_game_tileset_sprite_sheet_on.png" ]]; then
  cp "$ROOT/assets/World/a_detailed_pixel_art_game_tileset_sprite_sheet_on.png" "$DEST/assets/world/aphrodite_tileset_concept.png"
fi
cp "$ROOT/data/starter_species.json" "$DEST/data/starter_species.json"
cp "$ROOT/docs/FIRERED_REV1_INTEGRATION.md" "$DEST/docs/FIRERED_REV1_INTEGRATION.md"

python3 "$ROOT/tools/validate_starter_assets.py"

echo "APHRODITE overlay staged at: $DEST"
echo "Protagonist art staged as source assets; playable gender selection and battle graphics still require engine integration."
