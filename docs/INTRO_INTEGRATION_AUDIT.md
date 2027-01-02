# APHRODITE intro integration audit — Pokémon Platinum DS

## Verified integration seam

The pinned upstream source is `pret/pokeplatinum` at
`dcc2b8959392b45488aa1266f8792f2c66f9485f`.

The new-game and continue paths are distinct in upstream
`src/game_start.c`:

- `GameStartNewSave_Exit` enqueues `gFieldSystemNewGameTemplate`.
- `GameStartLoadSave_Exit` enqueues `gFieldSystemContinueTemplate`.
- The new-save path initializes a fresh save before entering the field system.
- The main menu's New Game option selects the game-intro application, while
  Continue selects the load-save application.

This is the correct high-level place to distinguish first-time prologue from
Continue. The intro must not be attached to a generic map transition, because
that risks replaying it on loaded saves.

## Why the current overlay is not yet mounted

The current `ds-overlay/res/field/scripts/aphrodite_intro.s` is a draft field
script. It is not part of the upstream source tree, and its text identifiers
are not generated into the upstream text-bank registry. A script file alone
does not register a map event or become reachable from the new-game flow.

The current intro header is likewise not registered as a text bank. No new
save flag has been allocated in the upstream constants/data, and there is no
verified application or field-event registration that invokes this script.

## Required implementation sequence

1. Add APHRODITE dialogue to the upstream text-bank source in the format
   expected by its text-bank generator; regenerate the bank identifiers.
2. Allocate a persistent save flag using an unused, verified flag slot and
   expose it through the project's generated/constants conventions.
3. Add an APHRODITE intro application or field event with verified upstream
   script commands and a real transition into the first playable map.
4. Enqueue that application only from the new-game path. Keep Continue on the
   existing load-save path and test both flows.
5. Wire companion selection after the prologue, then run the DS build and
   emulator tests for new game, save/reload, and Continue.

## Status

This audit records a verified integration seam; it does not claim that the
prologue is mounted or playable. The existing overlay remains a draft until
the text-bank, save-flag, application/event registration, and build changes
are implemented together.
