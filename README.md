# APHRODITE — Nintendo DS

APHRODITE's active target is a Nintendo DS game based on the Pokémon Platinum decompilation workflow. The intended presentation is top-down 2D with original APHRODITE art, maps, characters, creatures and story.

## Project contents
- `docs/PLATINUM_MIGRATION_PLAN.md`: migration rules and technical phases.
- `docs/PROJECT_BIBLE.md`, `docs/STORY_AND_CAST.md`, `docs/WORLD_AND_MISSIONS.md`: design material to audit and adapt for DS.
- `data/`: planning tables; these are not yet integrated into a DS game.
- `assets/`: original art experiments; formats and compatibility must be verified before integration.
- `config/nds-target.json`: intended DS target and build constraints.

## World target
Nine regions inspired by Rome, Paris, Tokyo, Cairo, London, Washington, Brasilia, Bangkok and Athens. The final League is in New York, at the Empire State Building.

## Technical status
This branch is the Nintendo DS migration track. The previous FireRed/GBA workflow is not a DS build and must not be used to produce an APHRODITE Nintendo DS ROM. No playable APHRODITE .nds build or distributable patch is claimed to exist yet.

The next technical gate is to connect and verify the Pokémon Platinum source/decompilation and its exact supported base-ROM revision, then add a DS-specific build workflow. Never commit or distribute the copyrighted base ROM. A patch can be generated only after a modified build exists and has been tested.

## Validation
Project-data validation checks planning data only. It does not compile a ROM.
