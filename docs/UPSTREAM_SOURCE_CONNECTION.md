# Upstream source connection

The GitHub Actions workflow `.github/workflows/prepare-firered-source.yml` checks out the official `pret/pokefirered` source into the temporary cloud runner at `upstream/pokefirered`.

This is a safe first integration step that avoids copying or claiming ownership of the upstream source. The upstream source is fetched when the workflow runs; it is not permanently copied into the APHRODITE repository.

## Selected build target

- Game: Pokémon FireRed USA
- Revision: 1
- Game code: BPRE
- Upstream make target: `make firered_rev1`

The upstream project documents `make firered_rev1` as its FireRed 1.1 build target. See https://github.com/pret/pokefirered/blob/master/INSTALL.md.

## Current limitation

The workflow currently checks out and verifies the upstream source only. It does not yet build an APHRODITE ROM, integrate custom species/maps/assets, or publish a ROM artifact. Those changes require a separate, tested integration and build pipeline.
