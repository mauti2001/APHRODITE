# Technical status — Nintendo DS migration

## Active target
The active target for this branch is Pokémon Platinum (Nintendo DS), using the pret/pokeplatinum project as the intended technical upstream. The original game ROM must remain outside this public repository.

## Verified repository state
- The Nintendo DS migration branch is `nintendo-ds-platinum`.
- The intended DS target is recorded in `config/nds-target.json`.
- The migration and completion gates are documented in `docs/PLATINUM_MIGRATION_PLAN.md` and `docs/NDs_IMPLEMENTATION_TRACK.md`.
- The upstream INSTALL instructions specify a Linux toolchain and a matching North American Platinum revision; the documented Rev 1 output is `build/pokeplatinum.us.nds` with SHA-1 `0862ec35b24de5c7e2dcb88c9eea0873110d755c`.

## Not yet completed
- The pret/pokeplatinum source has not yet been integrated into this repository or built by its Actions workflow.
- The exact base ROM has not been verified for this branch.
- Existing GBA-specific scripts and 4bpp assets have not been ported to DS.
- The 400-species planning table is not a registered in-game Pokédex.
- No APHRODITE Nintendo DS ROM or tested patch currently exists.
- No gameplay features are claimed as implemented.

## Required next steps
1. Establish a reproducible clean upstream Platinum build in a controlled CI job, with a legally obtained matching base supplied securely and never committed.
2. Port or rewrite asset conversion and data integration for the DS source.
3. Implement and test a small complete playable opening slice.
4. Expand the species, world, story, events, battles and progression.
5. Produce and test a patch against the exact supported base revision.

## Workflow warning
The existing `prepare-aphrodite-workspace.yml` workflow is a FireRed/GBA workflow. It is not a Nintendo DS build and must not be used to claim a Platinum ROM was built. The data-validation workflow checks planning data only.

A successful planning-data check is not a game build.
