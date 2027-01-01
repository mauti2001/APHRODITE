# Source workspace preparation

The workflow `.github/workflows/prepare-aphrodite-workspace.yml` checks out the official `pret/pokefirered` source and `pret/agbcc` in a temporary GitHub Actions runner, configures the Rev 1 build, and stages APHRODITE's current starter data and candidate assets under:

`upstream/pokefirered/aphrodite-project/`

This avoids committing a second full copy of the upstream decompilation into this project and keeps the user's copyrighted base ROM out of GitHub.

## Important boundary

The staging step is **not** a game integration. The current workflow compiles the clean upstream FireRed Rev 1 baseline. APHRODITE species constants, sprite/palette tables, starter selection, evolution data and battle/party graphics still need source-code changes before a modified ROM can be built. Candidate generic 4bpp assets must be converted to the exact format expected by FireRed first.

The workflow does not publish or distribute a ROM artifact.
