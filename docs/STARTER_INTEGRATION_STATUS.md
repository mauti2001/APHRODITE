# Starter integration — current implementation status

## Confirmed starter roster
The three selectable starter lines are:
- LUNÌO → LUNAVRA → NOCTILUME — DARK/FAIRY
- ROCCIÒLO → CRAGORNO → GEMMADRAGO — GROUND/ROCK
- ELETTINO → SAETTIX → FULGARIS — ELECTRIC

The nine project records are stored in `data/starter_species.json`. These are APHRODITE project IDs (APH001–APH009), not yet FireRed internal species IDs.

## Assets prepared outside the repository
Candidate front PNGs and generic 4bpp exports exist in the working project assets folder. They are not yet tracked in this GitHub repository. The 4bpp files are 64×64 candidate graphics and have not been verified against FireRed's exact sprite compression, tile ordering, palette and pointer conventions.

## What this commit does and does not do
The starter names, lines and type assignments are preserved in project data. This does **not** add the species to FireRed's engine, change the in-game starter selection, or produce an APHRODITE ROM.

## Remaining integration work
1. Add and review the nine front sprites and matching palettes in the repository.
2. Create and validate back sprites, party icons and any required animation frames.
3. Assign FireRed internal species constants and populate stats, abilities, learnsets and evolution parameters.
4. Update species tables, graphics/palette tables, starter selection and evolution data in the decompilation source.
5. Compile and test the modified game, including battle, party and evolution screens.

Do not mark this integration complete until the modified Rev 1 build compiles and the starter selection is verified in-game.
