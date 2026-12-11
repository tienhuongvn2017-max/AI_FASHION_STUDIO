# AI_FASHION_STUDIO — ID-based retrieval pilot

Status: **PILOT / NOT ACTIVE ON MAIN**  
Source snapshot: `58329ba6e614ec62ba99bea3cb2fbbf580a162b7`  
Branch: `feature/ai-retrieval-by-id-r001`

## Purpose

Provide small, directly readable JSON files for exact-ID retrieval when a client cannot display large GitHub Blob files.

## Retrieval procedure

1. Read `manifest.json` and confirm `source_commit`.
2. Look up the exact ID in `index.json`.
3. Open the returned `records/by-id/<ID>.json` path directly.
4. Verify `record_id` exactly matches the requested ID.
5. Verify `source_path`, `source_blob_sha`, and `generated_from_commit`.
6. Read the complete `record` object. Preserve original nulls, UNKNOWN, NOT_MEASURED, evidence statuses, timestamps, units, and nested fields.
7. If the ID is absent, report `NOT_EXPORTED`; do not infer or substitute.

## Pilot records exported

- COMMON DNA: `CDNA-R005-001`
- Motion DNA: `DNA-V321-SAMPLE01`, `DNA-V321-DENSE01`
- Quantitative DNA: `Q-DNA-V321-SAMPLE01`, `Q-DNA-V321-DENSE01`

The file `records/by-source-video/V321.json` is a grouped convenience copy. Prefer the smaller single-record files for Meta/browser retrieval.

## Evidence and integrity rules

These files are verbatim transport copies of source JSON entries. They are not new DNA records, do not add evidence, and do not replace the authoritative source libraries. The source blob SHA identifies the original source file, not the exported single-record file. This pilot does not claim complete library export or render/performance validation.

## Isolation guarantee

This pilot exists only on `feature/ai-retrieval-by-id-r001`, based on main commit `58329ba6e614ec62ba99bea3cb2fbbf580a162b7`. No file on `main` was edited, no existing file was deleted or replaced, and no merge was performed. Clients configured to read `main` continue to see the unchanged main branch.

## Extension

To add another ID, retrieve the authoritative source at a pinned commit, copy its exact record without semantic edits, add a direct ID mapping, and record source path + blob SHA. Never overwrite the source library.
