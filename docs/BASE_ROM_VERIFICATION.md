# Base ROM verification — revision mismatch

Two different FireRed revisions have been identified. Do not configure or build APHRODITE against one until the intended base is confirmed.

## ROM file uploaded to this conversation

- File: `Pokemon-FireRed(1).gba`
- Size: 16,777,216 bytes (16 MiB)
- SHA-1 (computed from the uploaded file): `dd5945db9b930750cb39d00c84da8571feebf417`
- SHA-256: `729041b940afe031302d630fdbe57c0c145f3f7b6d9b8eca5e98678d0ca4d059`
- Matching upstream target: FireRed Rev 1 (`pokefirered_rev1.gba`)

## SHA-1 supplied separately by the user

- SHA-1: `41cb23d8dccc8ebd7c649cd8fbb58eeace6e2fdc`
- Matching upstream target: FireRed Rev 0 (`pokefirered.gba`)

The upstream `pret/pokefirered` README and `firered.sha1` identify the latter as Rev 0, while `firered_rev1.sha1` identifies the uploaded file's SHA-1 as Rev 1.

## Decision required before implementation

The uploaded ROM is Rev 1, but the separately supplied SHA-1 is Rev 0. These cannot be treated as the same base. To avoid a mismatched build, choose one:
1. Keep the uploaded ROM and target Rev 1; or
2. Use a Rev 0 base ROM whose computed SHA-1 is `41cb23d8dccc8ebd7c649cd8fbb58eeace6e2fdc`.

## Current implementation status

- No changes have been applied to a playable ROM.
- No FireRed source tree has been imported into this repository.
- The APHRODITE repository contains design documents and starter planning data only.
- Do not upload the original ROM to GitHub. Keep it private.
