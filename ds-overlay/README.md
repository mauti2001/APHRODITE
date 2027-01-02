# DS intro overlay — integration status

This directory contains a native-style field-script overlay authored against the command conventions visible in the upstream `pret/pokeplatinum` project. It is not yet a buildable integration.

## Files
- `res/field/scripts/aphrodite_intro.s`: scene dialogue flow using the upstream script command style.
- `res/text/bank/aphrodite_intro.h`: original Italian dialogue strings.

## Remaining integration work
1. Pin and import the upstream `pret/pokeplatinum` source at a verified commit.
2. Add the text bank to the project's generated text-bank pipeline (the header here is a source draft, not a generated bank).
3. Add a dedicated intro map/scene backgrounds and event objects for the ruined temple, village, Orion and ZERO.
4. Define a persistent intro-seen flag and hook the title-screen New Game path to this script. Continue must bypass it.
5. Route the script's final command to the real starter-selection flow and then enable player control.
6. Compile with the exact supported base revision and test on a Nintendo DS emulator.

The current source overlay deliberately does not invent flag IDs, map IDs, generated text-bank IDs, title-screen hooks or starter-selection labels. Those must be taken from the pinned upstream tree to avoid corrupting or breaking the build.
