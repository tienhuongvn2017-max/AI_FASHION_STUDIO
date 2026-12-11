# Meta AI — direct GitHub retrieval route

**Purpose:** test direct file-level access from Meta AI without a GitHub Connector. Canonical knowledge remains on `main`; this is an isolated adapter branch.

- Repository: https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO
- Canonical branch: `main`
- Adapter branch: `feature/meta-github-html-access-fallback`
- Pinned source commit for this pilot: `58329ba6e614ec62ba99bea3cb2fbbf580a162b7`
- [Machine-readable index](https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO/blob/feature/meta-github-html-access-fallback/META_AI_EXPORT/v1/INDEX.json?plain=1)
- Raw index: https://raw.githubusercontent.com/tienhuongvn2017-max/AI_FASHION_STUDIO/feature/meta-github-html-access-fallback/META_AI_EXPORT/v1/INDEX.json

## Important: one-URL delivery for Meta

The previous test established that Meta could read user-supplied page URLs but could not open six record URLs derived from `path` in the index (`NO_STORED_COPY`). Do not repeat that failing multi-open procedure.

**Paste this exact URL directly into Meta AI as a user-supplied URL:**

https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO/blob/feature/meta-github-html-access-fallback/META_AI_EXPORT/v1/RECORD_BUNDLE.json?plain=1

This single JSON file contains all six complete record export objects inline. It is designed to avoid follow-up URL derivation. The bundle is a transport cache, not canonical knowledge; the source records on `main` remain authoritative.

Raw alternative (only if the GitHub-rendered page fails):
https://raw.githubusercontent.com/tienhuongvn2017-max/AI_FASHION_STUDIO/feature/meta-github-html-access-fallback/META_AI_EXPORT/v1/RECORD_BUNDLE.json

## Bundle verification contract

Read the entire JSON body. For each of the six items in `records`, report:
- `record_id` and matching embedded source object's ID field (`COMMON_ID`, `DNA_ID`, `QDNA_ID`, `EXPRESSION_ID`, `CAMERA_ID` or `AUDIO_ID`, as applicable).
- `generated_from_commit`, `source_path`, and `source_blob_sha`.
- Whether the JSON closing and all six records were visible.

Do not infer a record body from the index. If the bundle body is truncated or unavailable, report `BUNDLE_BODY_NOT_READ`; do not claim `BODY_READ`.

## Image test

Try the raw binary image URL first (paste it directly as a user-supplied URL):
https://raw.githubusercontent.com/tienhuongvn2017-max/AI_FASHION_STUDIO/58329ba6e614ec62ba99bea3cb2fbbf580a162b7/BACKGROUNDS/BG_001.png

GitHub blob page:
https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO/blob/58329ba6e614ec62ba99bea3cb2fbbf580a162b7/BACKGROUNDS/BG_001.png

Report `PIXELS_REACHED_VISION` only if actual image pixels reach vision input and the image is visually inspected. A URL opening, filename, HTML preview or Base64 text is not visual inspection. If unavailable, report `VISION_CAPABILITY_UNAVAILABLE` / `REFERENCE_ACCESS_BLOCKED`.

## Isolation and limits

- This branch does not change `main`, canonical DNA, source images, GitHub permissions, connected accounts, tokens, webhooks, repository settings or GitHub Pages.
- PR #3 remains draft until Meta is retested.
- The six-record bundle is only a V321 transport pilot, not a full-library mirror.
- If the pinned source commit differs from current `main`, the bundle is stale and must not be used as current production knowledge.
- No Meta-side success, full-library access, image vision pass, render validation or commercial performance is claimed.
