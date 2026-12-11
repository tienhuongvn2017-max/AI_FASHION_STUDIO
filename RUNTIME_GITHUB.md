# GitHub-first runtime — R006.1 (2026-12-06)
ACTIVE operational override. Applies to ChatGPT and other authorized clients. This changes retrieval and temporary module availability only, not learned DNA, evidence, product truth, rights or image QC.

Repository: tienhuongvn2017-max/AI_FASHION_STUDIO
Universal entry point for AI clients without a GitHub Connector: AI_ENTRYPOINT.md; discovery index: llms.txt. These documents use ordinary HTTPS/raw GitHub URLs and define on-demand Base64 image fallback. Read the current main head on each production request; use that commit consistently throughout the request. Read AI_READ_FIRST.txt, MASTER_FASHION.md and MOTION_ENGINE/LATEST_VERSION.json by exact repository-relative path. Resolve active overlays from the pointer; do not rely on code search indexing, Drive IDs, or old chat memory. Google Drive is historical/explicit fallback only; never silently substitute it. Read JSON directly as UTF-8, parse and filter by IDs; if tool limits apply, use indexed shards or exact line ranges. Do not invent records or claim retrieval without reading them.

Temporary module policy (user approved): AI_DOCS_COMPATIBILITY is excluded; BACKGROUNDS and LOGS are deferred and non-blocking until user explicitly enables them. Do not search Drive or migrate these modules automatically. For video prompting, preserve the actual input image background and character; no new background selection is needed. For new images use user-provided background if available, otherwise an explicitly disclosed newly designed scene when allowed by the user's task; never claim it is a library asset. If the user requires a particular library asset and it cannot be inspected, report the specific blocker. For LOGS, provide a compact handoff/retrieval receipt in the answer instead of committing personal production data; global anti-repetition is unverified. No fake persisted history. Existing files remain untouched. This override supersedes conflicting mandatory Drive/background/log wording in all older operating guides and compilers, including R002A.3 and R005.1. Product fidelity, identity, rights and image hard gates remain mandatory.

Production routing:
- “Tạo prompt video” / “COMMON DNA” + image: inspect actual image first, classify product/crop/pose, consult current pointer and active compilers, choose matching COMMON record(s), inspect exact observed cues, retrieve original Motion DNA and QDNA shard by parent ID, consult relevant expression/camera/failure and FACE-FIRST records. For non-dance use compatible motion without forcing gestures. Adapt to visible pose, protect garment, preserve scene and framing. Hard image defects block normal animation; unknown product/identity provenance is disclosed, not automatically passed. No unseen detail invention.
- “Tạo ảnh”: inspect product, choose compatible approved character if needed, verify actual profile and image, then verify actual ability to attach/condition the generator. If unavailable, output a resolved image prompt with limitation; never claim image conditioning. Use temporary background policy above. No automatic selection of held/conflicting/unapproved references.
- “Học video” / audit: use master learning/audit rules, keep new evidence and version separate, do not claim render or performance validation.
- Output standalone copy-ready prompt, no internal codes/placeholders in prompt, concise receipt outside: commit, files actually read, common/parent/QDNA IDs, exact source span and cue, adaptation, reference/QC and limitations. No user form for normal creative choices. No fabricated beat, anatomy, metrics, or execution.

Runtime status labels: RETRIEVAL_PASS only when actual records read and IDs/spans match; LIMITED_RETRIEVAL / KNOWLEDGE_BASE_UNAVAILABLE when incomplete; DESIGN_READY only after relevant design gate; RENDER_NOT_RUN until video exists; REFERENCE_CONDITIONING_UNAVAILABLE when binary/image input cannot be passed. Repository files are operating instructions, not a running service or automatic system prompt. For new ChatGPT chats, configure the project instruction from CHATGPT_PROJECT_INSTRUCTIONS.txt; GitHub connector access must be available in that chat. Never claim project settings were changed unless actually verified.

Public repository: do not publish private images, source videos, production logs, tokens or secrets. Updates must preserve prior commits and evidence; no force push. Existing manifest-protected knowledge files are immutable for this operational change.

## Binary image retrieval protocol — required for visual inspection

GitHub text retrieval is not visual inspection. For repository image assets (`.png`, `.jpg`, `.jpeg`, `.webp`, `.gif`):
1. Discover exact image paths from the repository tree (Git Trees API, recursive when appropriate); retain path, blob SHA, size and commit ref. Do not infer images from filenames alone.
2. Retrieve the exact repository file at the same pinned commit used for text/registry reads. With a GitHub Connector, use `fetch_file` with `encoding: "base64"`. Without a connector, use the GitHub Contents API for the exact path and commit, decode its Base64 `content` field, or fetch the raw pinned URL as binary and Base64-encode the bytes locally if the API omits content due to size. Never decode binary image bytes as UTF-8. Resolve Git LFS pointers only through a supported authorized path.
3. Pass the decoded image bytes to the model vision input using the correct MIME type (for example, a `data:image/png;base64,...` data URI) and the platform-supported image interface. Never print or summarize Base64 as if it were image content.
4. Confirm that an actual image was delivered to the vision context before describing visual details. Record the exact path and blob SHA. If decoding, payload size, permissions, Git LFS pointer resolution or image delivery fails, report `REFERENCE_ACCESS_BLOCKED` / `LIMITED_RETRIEVAL`; do not claim visual inspection.
5. For Git LFS pointers, do not treat the pointer text as the image. Resolve the referenced LFS object only through an authorized supported retrieval path; otherwise report the blocker.
6. A GitHub image successfully inspected in the vision context is not automatically an image-generator attachment. Separately verify whether the image-generation tool can accept that binary reference. If not, report `REFERENCE_CONDITIONING_UNAVAILABLE` and do not claim the repository asset was supplied to the generator.

This protocol is the required image-asset path; ordinary UTF-8 `fetch_file`, search excerpts, HTML preview pages, image URLs and filenames alone do not satisfy visual inspection.



## GitHub HTML fallback for restricted AI browsers

If a browser can open github.com repository pages but blocks raw-file outlinks or api.github.com, use the canonical GitHub rendered file route directly:
`https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO/blob/<COMMIT_SHA>/<PATH>?plain=1`.
Pin the current main SHA and open each required file URL as a top-level URL when following links is blocked. Confirm the file body was read; do not count a link preview or filename as retrieval. If GitHub HTML pages are blocked too, report the platform restriction.

For image assets, open the GitHub blob page first, then try `?raw=1` or the pinned raw binary URL if needed. Confirm actual pixels reached the model vision input. HTML access, a filename, or Base64 text alone is not image inspection. Report `VISION_CAPABILITY_UNAVAILABLE` if no supported image-delivery path exists.

Verified smoke-test paths and blob SHAs at commit 58329ba6e614ec62ba99bea3cb2fbbf580a162b7:
- `CHARACTERS/MODEL_023/CONCEPT_FACE.png` — `59ae4e7d30b7368e764cfac29e5afae33df817ee`
- `CHARACTERS/MODEL_002/ORIGINAL.jpg` — `d89cf0e20849cfcffe148a6ecf35e1861aa8e45c`
- `BACKGROUNDS/BG_001.png` — `1b4fa306d2e2af83cf4d4ab0edf9080114ccb277`
