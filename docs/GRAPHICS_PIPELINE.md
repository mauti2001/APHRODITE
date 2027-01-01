# Graphics pipeline

## Approved visual direction
Colorful, readable GBA-era pixel art inspired by the visual density and clarity of classic handheld monster RPGs. Maintain consistent outlines, palette discipline, tile scale and UI framing.

## Starter assets
The nine approved creature names are recorded in `data/starter_roster.csv`.

## Required production assets per species
- Front battle sprite
- Back battle sprite
- Party/menu icon
- Palette
- Optional animation frames and footprint

## Integration warning
Generic 64×64 indexed PNG and 4bpp tile exports are not automatically FireRed-ready. The target project's compression, tile ordering, palette format, sprite dimensions and pointer tables must be confirmed before import.