# Base ROM verification — selected target

## Selected base: Pokémon FireRed USA Rev 1

APHRODITE will target **FireRed USA Rev 1** because this is the revision of the ROM file already uploaded and inspected in this project. This avoids switching to a different base image based only on a separately supplied hash.

### Verified uploaded ROM

- File: `Pokemon-FireRed(1).gba`
- Size: 16,777,216 bytes (16 MiB)
- SHA-1: `dd5945db9b930750cb39d00c84da8571feebf417`
- SHA-256: `729041b940afe031302d630fdbe57c0c145f3f7b6d9b8eca5e98678d0ca4d059`
- Game code: `BPRE`
- ROM revision byte: `1`
- Matching upstream target: `pokefirered_rev1.gba`

### Other hash supplied

The SHA-1 `41cb23d8dccc8ebd7c649cd8fbb58eeace6e2fdc` identifies FireRed USA Rev 0 (`pokefirered.gba`). It does not match the uploaded file and will not be used as the project base.

## Implementation status

This choice establishes the target revision only. It does not mean a playable ROM hack has been built. The repository currently contains APHRODITE planning/data files and a title-preview patch, not an integrated or tested FireRed source build.

Keep the original ROM private; do not commit it to GitHub. Any future build must use a clean Rev 1 base and verify its SHA-1 before applying project changes.
