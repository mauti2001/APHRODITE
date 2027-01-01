# FireRed Rev 1 integration foundation

## Decision

APHRODITE targets the uploaded Pokémon FireRed USA Rev 1 image (BPRE), SHA-1:
`dd5945db9b930750cb39d00c84da8571feebf417`.

The other SHA-1 supplied during verification (`41cb23d8dccc8ebd7c649cd8fbb58eeace6e2fdc`) is Rev 0 and is not the selected target.

## Upstream source

Use the public decompilation project:
https://github.com/pret/pokefirered

Its Rev 1 build target is `pokefirered_rev1.gba`. Keep APHRODITE changes in a separate fork/branch rather than changing the upstream project directly.

## Base-ROM rule

Before any local build, verify the user's own legally obtained ROM against the SHA-1 in `config/base-rom.json`. If it does not match, stop. Never commit the ROM or distribute it.

## First implementation slice

Do not attempt all 400 creatures and nine regions in one pass. The first playable vertical slice should be:
1. Replace the three starter species with LUNÌO, ROCCIÒLO and ELETTINO.
2. Integrate their FireRed-compatible front and back battle sprites and palettes.
3. Add their starter selection text and party/Pokédex names.
4. Add one small APHRODITE starting map and one adjacent route.
5. Test starter selection, party display, wild encounter, capture, battle, save/load and map transition.

Only after this slice builds and runs should the project expand to the full evolution lines, Mega Evolutions, Pokédex, cities and League.

## Asset compatibility gate

The current PNG and generic 4bpp sprite candidates are not yet proven compatible with FireRed Rev 1. Convert and validate them against the exact upstream sprite dimensions, palette/index format, compression and data tables before inserting them. A front sprite alone is not sufficient.

## Build environment constraint

The user works from an iPhone. A practical workflow therefore needs a cloud build (for example a GitHub Actions workflow in a fork) or another browser-accessible environment. The existing APHRODITE repository is not yet a fork of the decompilation source and does not contain its C source tree, so its current validation workflow cannot compile a ROM.

## Status

This document and `config/base-rom.json` lock the revision and define the first integration milestone. They do not claim that a ROM has been built or tested.
