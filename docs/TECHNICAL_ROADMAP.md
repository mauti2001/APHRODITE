# APHRODITE — Technical roadmap

## Current honest status
The GitHub repository contains project documentation and starter/data templates. A small title-preview IPS was prepared earlier; it changes only the internal ROM title. It is not a playable hack. Sprite candidates exist in the working project assets, but they have not been integrated into a FireRed build.

## Required technical foundation
A real FireRed modification needs a compatible source project/build environment for the exact BPRE revision, plus reproducible build instructions. The original ROM must remain user-owned and must not be committed to this repository.

## Production sequence
### Milestone 1 — playable prototype
- Confirm source revision and build reproducibility.
- Replace starter selection with LUNÌO, ROCCIÒLO and ELETTINO.
- Integrate one valid front/back sprite pair per starter.
- Add a small starting map and one route.
- Verify wild encounters, capture, party display, save/load and battles.

### Milestone 2 — creature system
- Define the first complete creature set.
- Add front/back battle sprites, overworld sprites, icons, palettes and animations.
- Define types, stats, abilities, learnsets, evolution methods and Mega forms.
- Test Pokédex, party, storage and battle rendering.

### Milestone 3 — world and story
- Build cities and routes as reusable map chunks.
- Add NPCs, dialogue, scripts, missions, gyms and antagonist events.
- Add the remaining regions only after the prototype pipeline is stable.

### Milestone 4 — League and release
- Implement the four League members and Champion.
- Implement and test the no-save/restart challenge rule.
- Run a regression checklist for saves, map transitions, battles and progression.
- Build a patch against the exact clean base revision and test it on an emulator.

## Asset requirements
A front PNG or generic 4bpp file alone is not enough for a production creature. Each creature needs correctly sized and indexed front/back sprites, compatible palettes, icons and any required overworld/animation resources. The graphics pipeline must match the chosen FireRed source project's data structures.

## iPhone constraint
The user works from an iPhone. Any future build workflow must be usable from mobile Safari or a supported cloud build service. Do not assume a desktop terminal or local desktop tools are available. GitHub can store source and assets, but GitHub alone does not turn a data folder into a compiled ROM.
