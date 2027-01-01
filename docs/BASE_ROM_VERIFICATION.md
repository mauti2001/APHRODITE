# Base ROM verification

The user-provided file was inspected locally.

- File name: `Pokemon-FireRed(1).gba`
- Size: 16,777,216 bytes (16 MiB)
- Internal title: `POKEMON FIRE`
- Game code: `BPRE`
- Maker code: `01`
- ROM revision byte: `1`
- SHA-1: `dd5945db9b930750cb39d00c84da8571feebf417`
- SHA-256: `729041b940afe031302d630fdbe57c0c145f3f7b6d9b8eca5e98678d0ca4d059`

The SHA-1 exactly matches the FireRed revision 1 image identified by the upstream `pret/pokefirered` decompilation project. This is a strong compatibility match for the English FireRed Rev 1 target.

## What this confirms

- The supplied ROM is a FireRed BPRE revision 1 image.
- The intended upstream decompilation target is `pokefirered_rev1.gba`.
- The project can now target the correct revision instead of guessing between revisions.

## What this does not mean

- No gameplay changes have been applied to the ROM.
- No new Pokémon, maps, evolutions, Mega Evolutions, characters, or graphics have been inserted.
- This repository still contains APHRODITE design/data files, not a complete FireRed source tree or a compiled playable hack.
- The original ROM must remain private and must not be committed to this repository.

## Next technical step

Bring the matching `pret/pokefirered` source tree into a development environment, configure its base-ROM verification against the user's own Rev 1 copy, then implement APHRODITE changes in source files and build/test the resulting ROM. The upstream project documents its source build and the Rev 1 target in its README and INSTALL guide.
