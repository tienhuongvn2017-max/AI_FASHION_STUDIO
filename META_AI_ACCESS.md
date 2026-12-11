# Meta AI — direct GitHub retrieval route

**Purpose:** test direct file-level access from Meta AI without a GitHub Connector. Canonical knowledge remains on `main`; this is an isolated adapter branch.

- Repository: https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO
- Canonical branch: `main`
- Adapter branch: `feature/meta-github-html-access-fallback`
- Pinned source commit for this pilot: `58329ba6e614ec62ba99bea3cb2fbbf580a162b7`
- [Machine-readable index](https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO/blob/feature/meta-github-html-access-fallback/META_AI_EXPORT/v1/INDEX.json?plain=1)
- Raw index: https://raw.githubusercontent.com/tienhuongvn2017-max/AI_FASHION_STUDIO/feature/meta-github-html-access-fallback/META_AI_EXPORT/v1/INDEX.json

## Open this page directly

https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO/blob/feature/meta-github-html-access-fallback/META_AI_ACCESS.md?plain=1

If Meta blocks raw/API navigation, open GitHub-rendered file pages directly using `/blob/<REF>/<PATH>?plain=1`. If GitHub HTML works but raw links fail, use the HTML page for text. Do not count a repository home page, filename, link preview or title as a body read.

## Exact record-level pilot

The index lists six small, record-specific JSON exports: COMMON DNA, Motion DNA, QDNA, Expression DNA, Camera DNA and Audio DNA for V321. Each file includes the exact source record plus its source path, source blob SHA and pinned commit. The source object is not rewritten. These exports are retrieval caches, **not canonical replacements**, and this six-record pilot is not the full library.

Use the index to open each record URL on the adapter branch. Verify that the embedded `record_id` matches the requested ID and that `generated_from_commit`, `source_path` and `source_blob_sha` are present. If the body is truncated, report PARTIAL; do not claim BODY_READ.

## Image test

- [BG_001 background](https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO/blob/58329ba6e614ec62ba99bea3cb2fbbf580a162b7/BACKGROUNDS/BG_001.png)
- Raw image: https://raw.githubusercontent.com/tienhuongvn2017-max/AI_FASHION_STUDIO/58329ba6e614ec62ba99bea3cb2fbbf580a162b7/BACKGROUNDS/BG_001.png

The index also lists two character image smoke tests. Report `PIXELS_REACHED_VISION` only if the actual image pixels reach the vision input. A GitHub page opening is not visual inspection.

## Copy-ready instruction for Meta AI

> Read this page fully. Open META_AI_EXPORT/v1/INDEX.json from the adapter branch. Fetch all six record URLs in source_records. For each, report record_id, generated_from_commit, source_path, source_blob_sha, and whether the complete JSON body was read. Confirm the embedded record_id equals the requested ID. Then open BACKGROUNDS/BG_001.png and report PIXELS_REACHED_VISION only if actual pixels reach your vision input; otherwise report VISION_CAPABILITY_UNAVAILABLE. For text, use PAGE_BODY_READ, PAGE_OPEN_ONLY or ACCESS_BLOCKED. Do not create a video prompt during this test.

## Isolation and limits

- This branch does not change `main`, canonical DNA, source images, GitHub permissions, connected accounts, tokens, webhooks, repository settings or GitHub Pages.
- PR #3 remains draft until Meta is tested by actually opening the URLs.
- If the pinned source commit differs from current `main`, the export is stale and must not be used as current production knowledge.
- No Meta-side success, full-library access, image vision pass, render validation or commercial performance is claimed.
