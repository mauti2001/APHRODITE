# APHRODITE — Gameplay design

## Core experience
APHRODITE is a top-down, single-player monster-catching adventure designed around the technical limits and presentation of a Game Boy Advance RPG. The visual target is original, colorful GBA pixel art with readable environments and expressive creature sprites. A true 3D camera is outside the scope of this FireRed-based build.

## Main gameplay loop
1. Explore a route, city, forest, cave or desert.
2. Meet wild creatures, trainers and story characters.
3. Catch creatures and build a balanced team.
4. Complete local missions and collect progression rewards.
5. Challenge the region's gym and unlock the next travel route.
6. Disrupt the antagonists' plans and uncover the mystery connecting the nine regions.
7. Reach New York and challenge the League inside the Empire State Building.

## Player controls
- D-pad: move in four directions.
- A: interact, confirm and talk.
- B: cancel or open the context action where supported.
- Start: main menu.
- Select: optional registered-item shortcut, subject to engine support.

The game uses the standard GBA control scheme; a touchscreen joystick is not part of the original GBA ROM interface.

## Battle format
- Turn-based, one-on-one or multi-creature trainer battles.
- Type effectiveness, status conditions, held items and switching.
- Trainer teams should have roles and coherent move coverage.
- Difficulty should increase gradually; avoid unfair level spikes.
- Mega Evolution is reserved for defined story and high-level battle moments.

## Progression
- Eight gym challenges are planned.
- The League consists of four members and a Champion.
- Side missions reward items, access, story information or rare encounters.
- Optional areas should reward exploration without blocking the main story.

## League challenge rule
The requested rule is that the player cannot save inside the League challenge and, after a loss, must restart the challenge from its beginning. This must be implemented carefully around normal save data so it never corrupts the player's save. Exact reset behavior needs an in-game test before release.

## Scope boundary
The first playable milestone should be a small vertical slice: starting town, one route, one forest section, three starter choices, a few wild encounters, one trainer, one mission and one working Pokémon-style battle. The full nine-region campaign comes after this slice is stable.
