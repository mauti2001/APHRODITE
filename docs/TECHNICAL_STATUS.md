# Technical status

## Base
The intended base is Pokémon FireRed GBA (game code BPRE). The user's ROM remains local; ROM binaries should not be committed to this public repository.

## What is prepared
- Project identity and visual direction.
- Confirmed three starter evolution lines.
- Initial sprite asset experiments and generic GBA 4bpp conversions.
- A title-only IPS preview was previously generated; it changes only the internal ROM title.

## What is not done
- No complete FireRed source integration.
- No new species registered in the game.
- No new evolution mechanics or Mega Evolution system.
- No new maps, NPCs, dialogue, trainers or story scripts.
- No playable APHRODITE patch has been built or tested.

## Build plan
1. Select and verify a compatible FireRed decompilation/source project and build process.
2. Add and validate creature graphics and palettes.
3. Implement species, Pokédex, evolution and battle data.
4. Implement maps, tilesets, scripts, characters and UI.
5. Compile and test on an emulator.
6. Generate and verify an IPS/BPS patch against the matching clean base ROM.

A patch must not be described as playable until these steps have been completed and tested.