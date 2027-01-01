# APHRODITE — Master implementation plan

This document consolidates the current repository state and the remaining game work. It distinguishes committed project material from features that are still planned.

## 1. Technical foundation
- Target: Pokémon FireRed USA Rev 1 (BPRE), matching SHA-1 `dd5945db9b930750cb39d00c84da8571feebf417`.
- Upstream decompilation: `pret/pokefirered`, Rev 1 target `pokefirered_rev1.gba`.
- Keep the user's legally obtained base ROM local. Never commit or redistribute the copyrighted base ROM.
- The current APHRODITE repository is a project workspace with data, assets, documentation, scripts and validation workflows. It is not yet a modified, playable ROM.

## 2. Current repository material
- Project documentation: project bible, game design, story/cast, world/missions, graphics pipeline, technical roadmap and status.
- Starter asset candidates and manifest under `assets/starters/`.
- Protagonist graphics under `assets/protagonists/`.
- World tileset candidate under `assets/World/`.
- Planning data: 400-slot Pokédex template, region template, starter roster and starter species records.
- Python tools for workspace preparation, asset conversion/staging, starter/story integration experiments and project validation.
- GitHub Actions workflows for source preparation and data/asset checks.

## 3. Starter records currently in this repository
The committed roster currently records:
- LUNÌO → LUNAVRA → NOCTILUME (Buio/Folletto), Mega NOCTILUME planned.
- ROCCIÒLO → CRAGORNO → GEMMADRAGO (Terra/Roccia), Mega GEMMADRAGO planned.
- ELETTINO → SAETTIX → FULGARIS (Elettro), Mega FULGARIS planned.

Important: the repository's committed roster is the source of truth for this archive. If a later approved conversation decision replaces these with another starter trio, update the roster, species JSON, artwork, manifest and docs together before integrating it into the ROM.

## 4. Creature and Pokédex work still required
Target requested: at least 400 species/forms counting evolutions and Mega Evolutions. The current CSV is a 400-row planning template, not 400 finished creatures.
For each final species, create and validate:
- Original name, species concept and visual silhouette.
- Type(s), base stats, abilities, learnset and evolution method.
- Front and back battle sprites, party icon, palette and required animation/overworld resources.
- Correct FireRed Rev 1 dimensions, tile ordering, palette indexing, compression and data-table references.
- Pokédex text, encounter locations and balancing tests.
Designs must be visually distinct; recoloring a common template is not an acceptable substitute.

## 5. World and story still required
Planned world: nine capital-inspired regions with explorable cities, routes and natural areas. The current story document lists Rome, Paris, London, Tokyo, Beijing, Cairo, New Delhi, Rio de Janeiro and New York. The region CSV currently contains a different draft list (Rome, Paris, London, Tokyo, Cairo, Rio de Janeiro, Sydney, New York and Athens); reconcile these two lists before building maps.
Required environments: forests, deserts, caves, mountains, urban districts, parks, waterfronts, ruins and secret areas.
Required gameplay content: NPCs, dialogue, side missions, trainer encounters, gyms, antagonist events, story flags and rewards.
The current story draft includes Professor Orion, AETHERION, the Ordine del Caos, ZERO, five commanders (ARES, POSEIDON, HADES, ATHENA, KRONOS), three possible endings and a secret post-game door. Dialogue and event flags still need to be implemented.

## 6. Main progression and League
- Eight gym challenges.
- Four League members and a Champion.
- New York and the Empire State Building are the planned final League destination.
- The League's four members are described in the story draft as Zeus, Poseidon, Hades and Ares.
- Requested rule: no saving during the League challenge; after defeat, restart the challenge from its beginning. Implement with care and test that normal save data is never damaged.
- Add post-game content and optional missions.

## 7. First playable milestone (do this before the full campaign)
1. Pin and build the correct FireRed Rev 1 source.
2. Integrate one complete starter trio with valid front/back sprites, palettes, party icons and species data.
3. Build a small starting town and one adjacent route.
4. Implement starter selection, one wild encounter, catching, party display and one trainer battle.
5. Verify save/load and map transitions in an emulator.
6. Only then scale to the full creature roster, regions, story and League.

## 8. Required validation and release gates
- Verify base-ROM hash locally before building.
- Validate all assets against the exact upstream engine format; generic 64x64 PNG and generic 4bpp exports alone do not prove compatibility.
- Compile the modified source, not merely an unchanged upstream baseline.
- Test on an emulator: boot, map rendering, movement, battle sprites, party/Pokédex, capture, evolution, Mega Evolution, save/load, story progression and League reset behavior.
- Produce an IPS/BPS patch against the exact matching clean base. Do not include the base ROM in this repository or source archive.

## 9. Important limitations of current build artifacts
A successful GitHub Actions artifact or an upstream `pokefirered_rev1.gba` build is not proof that APHRODITE's creatures, maps or mechanics have been integrated. Mark a feature complete only after it exists in the modified source and has been verified in-game.

## 10. Mobile workflow
The project owner primarily uses an iPhone. Keep instructions browser/mobile-friendly and prefer reproducible GitHub Actions cloud builds over requiring a local desktop terminal.
