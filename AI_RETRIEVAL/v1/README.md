# AI_FASHION_STUDIO — ID-based retrieval pilot

Status: **PILOT / NOT ACTIVE ON MAIN**  
Source snapshot: `58329ba6e614ec62ba99bea3cb2fbbf580a162b7`  
Branch: `feature/ai-retrieval-by-id-r001`

## Purpose

Provide small, directly readable JSON bundles for clients that cannot display multi-megabyte GitHub Blob files. Resolve an exact DNA ID through `index.json`, then open only its bundle.

## Retrieval procedure

1. Read `manifest.json` and confirm its source commit.
2. Look up the exact requested ID in `index.json`.
3. Open the referenced bundle and select the entry whose ID field exactly matches the requested ID.
4. Read the provenance block and verify the source path and Git blob SHA.
5. If the ID is absent from the index or bundle, report `NOT_EXPORTED`. Do not substitute a similar record or invent fields.
6. Preserve all original nulls, UNKNOWN, NOT_MEASURED, evidence statuses, timestamps, and units.
7. A registry/index entry is not the full record. A record bundle is not the full library.

## Pilot contents

The V321 bundle contains verbatim source entries for:
- COMMON DNA: `CDNA-R005-001`
- Motion DNA: `DNA-V321-SAMPLE01`, `DNA-V321-DENSE01`
- Quantitative DNA: `Q-DNA-V321-SAMPLE01`, `Q-DNA-V321-DENSE01`

This is a retrieval transport copy, not a new DNA record, not a new evidence source, and not a production validation.

## Isolation guarantee

This pilot exists only on `feature/ai-retrieval-by-id-r001`. It is based on main commit `58329ba6e614ec62ba99bea3cb2fbbf580a162b7`. No file on `main` was edited, no existing file was deleted or replaced, and no merge was performed. Existing clients configured to read `main` continue to see the same repository state.

## Extension rule

To export another ID, retrieve the authoritative source file at a pinned commit, copy the exact JSON entry without semantic edits, add the ID-to-bundle mapping, and record source path + blob SHA. Never bulk-overwrite the source libraries.
