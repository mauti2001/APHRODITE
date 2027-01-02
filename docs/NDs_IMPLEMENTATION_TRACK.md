# APHRODITE Nintendo DS — implementation track

## Scope
Build APHRODITE as a top-down Nintendo DS game using the Pokémon Platinum source project as the technical base. This is a migration and implementation specification, not a claim that the game is already playable.

## Non-negotiable safeguards
- Do not run FireRed/BPRE scripts against Platinum files.
- Keep the user's original Platinum ROM outside GitHub and CI.
- Verify the exact supported revision before attempting a build or patch.
- Preserve upstream source licensing and notices.
- Do not publish a ROM. Distribute only original assets and a legally appropriate patch after validation.

## Work packages
1. **Upstream and build audit** — verify current pret/pokeplatinum build instructions, toolchain, expected revision, and clean baseline build.
2. **Data model** — define species, forms, types, stats, abilities, learnsets, evolutions, Mega forms, trainers and encounter tables in DS-compatible formats.
3. **Visual asset pipeline** — convert original sprites, portraits, tilesets, palettes and UI assets to formats supported by the selected DS toolchain; validate dimensions and palettes.
4. **World and events** — implement the nine capital-inspired regions, routes, interiors, NPCs, missions and progression.
5. **Core gameplay** — integrate party, Pokédex, capture, battle, save/load, dialogue and event flags.
6. **Story and League** — implement ECLISSI and the approved story, then the New York League at the Empire State Building.
7. **Build and QA** — compile in GitHub Actions only after the clean upstream build is reproducible; boot and test with a DS emulator, publish logs and a patch artifact only after successful verification.

## Completion criteria
The project is not complete until the resulting patched game boots, the opening sequence and first route are playable, core battle/capture/save functions work, all nine regions and planned story progression are implemented, and the final patch is tested against the exact supported clean base.

## Current blockers
- Upstream source checkout/build not yet connected to this branch.
- Exact Platinum revision and its supported hash not yet verified.
- Existing assets and scripts were prepared partly for GBA; each must be audited and converted or rewritten.
- The 400-species CSV is planning data, not a registered Pokédex.
