# Starter integration — implementation status

## What is prepared
- Nine named species records are defined in `data/starter_species.json`.
- The three selectable first-stage species are LUNÌO, ROCCIÒLO and ELETTINO.
- Their confirmed evolution lines and types are preserved.
- Front sprite candidate filenames and generic 4bpp data filenames are mapped in the records.

## Why these are not yet in the ROM
The current GitHub repository does not contain a FireRed decompilation/source tree or a configured build system. It contains planning data and documentation only. A binary sprite file cannot safely be inserted into a ROM by guessing offsets: FireRed needs matching species tables, sprite/palette pointers, compressed graphics formats, back sprites, icons and battle data.

The current candidate set also lacks production-ready back sprites, party icons, validated palettes, stats, abilities, learnsets and confirmed evolution levels.

## Required next input
To perform real integration, the project needs a compatible Pokémon FireRed decompilation source tree (commonly a BPRE-compatible `pokefirered` project) or a user-provided source archive. Do not upload the copyrighted base ROM. Once the source tree is available, integration can be implemented against its actual structures and tested through its build.

## Honest deliverable boundary
The JSON file is a structured project-data draft, not a compiled ROM patch. No ROM has been modified by this commit.
