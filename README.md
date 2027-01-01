# APHRODITE

Original monster-catching adventure planned as a Pokémon FireRed-inspired GBA project (BPRE), with original creatures, maps, characters and story.

## Project contents
- `docs/GAME_DESIGN.md`: gameplay loop, controls, battles and progression.
- `docs/WORLD_AND_MISSIONS.md`: nine-region world framework and mission types.
- `docs/STORY_AND_CAST.md`: story premise and cast requirements.
- `docs/TECHNICAL_ROADMAP.md`: implementation milestones and technical limits.
- `docs/STARTERS.md`: confirmed starter evolution lines.
- `data/`: editable planning tables, including 400 Pokédex planning slots.
- `tools/validate_project.py`: checks planning CSV structure.
- `.github/workflows/validate-data.yml`: validates project data on relevant pushes and pull requests.

## Confirmed starters
- LUNÌO → LUNAVRA → NOCTILUME (Buio/Folletto)
- ROCCIÒLO → CRAGORNO → GEMMADRAGO (Terra/Roccia)
- ELETTINO → SAETTIX → FULGARIS (Elettro)

## Current status
This repository is a project workspace, not a finished playable ROM. The earlier title-preview IPS changes only the internal ROM title; it does not add maps, creatures, graphics or gameplay. Do not upload or redistribute the copyrighted base ROM; use a legally obtained matching base locally when a real patch is built.

## Validation
Run `python tools/validate_project.py` to validate planning data. A successful check does not mean a ROM has been compiled.
