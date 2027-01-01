# Starter integration — current implementation status

## Confirmed starter roster
- LUNÌO → LUNAVRA → NOCTILUME — DARK/FAIRY
- ROCCIÒLO → CRAGORNO → GEMMADRAGO — GROUND/ROCK
- ELETTINO → SAETTIX → FULGARIS — ELECTRIC

The nine project records are stored in `data/starter_species.json`. Their APHRODITE IDs (APH001–APH009) are project identifiers, not FireRed internal species IDs.

## Assets now present in GitHub
The following files were committed under `assets/starters/` in commit `d1a46fb053213cc036b2cd0b0b61525ce162012a`:
- 9 front PNG candidates
- 9 generic 4bpp binary exports
- `MANIFEST.json` and `README.txt`

A GitHub Actions validation workflow checks that all nine PNG/BIN pairs exist, that PNGs are 64×64, and that each generic BIN is 2048 bytes. Passing this check validates packaging only; it does not prove FireRed engine compatibility.

## Still not integrated into a playable ROM
These files have **not** been inserted into FireRed's species tables or graphics/palette tables. The current APHRODITE repository does not contain the FireRed decompilation source tree. The existing Rev 1 workflow builds an unmodified upstream baseline in a temporary runner.

## Required next implementation steps
1. Fork or vendor a pinned FireRed Rev 1 decompilation source tree into a dedicated source repository/branch.
2. Convert each candidate to the exact FireRed front/back sprite dimensions, palette indexing and compression.
3. Create back sprites and party icons.
4. Assign internal species constants and complete stats, abilities, learnsets and evolution parameters.
5. Update species, graphics, palette, starter selection and evolution tables.
6. Compile the modified Rev 1 build and test starter selection, party, battles, evolution, save/load and map transitions.

Do not label the ROM integration complete until the modified Rev 1 build compiles and the starters are verified in-game.
