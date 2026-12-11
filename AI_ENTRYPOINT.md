# AI_FASHION_STUDIO — Universal AI Entry Point

Repository: https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO
Canonical branch: `main`
Raw-file base: https://raw.githubusercontent.com/tienhuongvn2017-max/AI_FASHION_STUDIO/main/
API base: https://api.github.com/repos/tienhuongvn2017-max/AI_FASHION_STUDIO

This guide is for AI systems using ordinary HTTPS/web retrieval. A GitHub Connector is NOT required. The repository is the single source of truth. Do not substitute another repository, cloud drive, mirror, prior chat, or memorized copy.

## 1. Start here — pin one current commit

1. Retrieve the current `main` branch head using either:
   - `GET https://api.github.com/repos/tienhuongvn2017-max/AI_FASHION_STUDIO/branches/main`
   - or `GET https://api.github.com/repos/tienhuongvn2017-max/AI_FASHION_STUDIO/commits/main`
2. Record the returned full commit SHA. Use that same SHA for every file and asset read in this task. Do not mix files from different commits.
3. Read these exact root files in this order:
   - [RUNTIME_GITHUB.md](https://raw.githubusercontent.com/tienhuongvn2017-max/AI_FASHION_STUDIO/main/RUNTIME_GITHUB.md)
   - [AI_READ_FIRST.txt](https://raw.githubusercontent.com/tienhuongvn2017-max/AI_FASHION_STUDIO/main/AI_READ_FIRST.txt)
   - [MASTER_FASHION.md](https://raw.githubusercontent.com/tienhuongvn2017-max/AI_FASHION_STUDIO/main/MASTER_FASHION.md)
   - [MOTION_ENGINE/LATEST_VERSION.json](https://raw.githubusercontent.com/tienhuongvn2017-max/AI_FASHION_STUDIO/main/MOTION_ENGINE/LATEST_VERSION.json)
4. For reproducible retrieval, replace `main` in raw URLs with the pinned commit SHA after resolving it. Example:
   `https://raw.githubusercontent.com/tienhuongvn2017-max/AI_FASHION_STUDIO/<COMMIT_SHA>/RUNTIME_GITHUB.md`
5. Read the runtime policy before acting. Resolve active modules and versions from the current `LATEST_VERSION.json`; never assume that a version mentioned in an older guide is still active.

## 2. Read text without a GitHub Connector

Use normal HTTPS requests to the public GitHub repository. Preferred order:

1. Raw file URL:
   `https://raw.githubusercontent.com/tienhuongvn2017-max/AI_FASHION_STUDIO/<COMMIT_SHA>/<REPOSITORY_PATH>`
2. GitHub Contents API:
   `https://api.github.com/repos/tienhuongvn2017-max/AI_FASHION_STUDIO/contents/<URL_ENCODED_PATH>?ref=<COMMIT_SHA>`
   Decode the JSON response's Base64 `content` field when present.
3. If the platform cannot fetch URLs or decode the response, report the access limitation. Do not pretend to have read the file.

Use exact repository-relative paths. Do not depend on GitHub code-search indexing or broad keyword search when a path is known.

## 3. Required knowledge retrieval for fashion production

The current pointer is authoritative. Follow its `folder_path`, `active_research_overlays`, compiler, registry, library and manifest paths. The following paths are current known entry points; verify them against the pinned pointer before use:

- Motion base:
  - `MOTION_ENGINE/V1.6.0_B014/MASTER_MOTION_FASHION.txt`
  - `MOTION_ENGINE/V1.6.0_B014/REGISTRY.json`
  - Relevant records in `MOTION_DNA.json`, `MOTION_COMBINATIONS.json`, `EXPRESSION_DNA.json`, `CAMERA_DNA.json`, `AUDIO_DNA.json`, `MOTION_FAILURES.json`, and `DISCOVERY.json`.
- COMMON DNA — consider before selecting motion:
  - `MOTION_ENGINE/R005_COMMON_DNA/COMMON_COMPILER.txt`
  - `MOTION_ENGINE/R005_COMMON_DNA/COMMON_DNA_REGISTRY.json`
  - `MOTION_ENGINE/R005_COMMON_DNA/COMMON_DNA.json`
  - Retrieve the actual source cue and linked original DNA; do not treat a candidate link as verified evidence.
- Quantitative DNA:
  - `MOTION_ENGINE/R004_QUANTITATIVE_DNA/QUANTITATIVE_COMPILER.txt`
  - `MOTION_ENGINE/R004_QUANTITATIVE_DNA/QUANTITATIVE_REGISTRY.json`
  - `MOTION_ENGINE/R004_QUANTITATIVE_DNA/QDNA_INDEX.txt`
  - Retrieve the exact shard and QDNA record linked to the selected parent DNA.
- FACE-FIRST / expression overlay:
  - `MOTION_ENGINE/R002_FACE_FIRST_INSTANT_HOOK/PERFORMANCE_COMPILER.txt`
  - `MOTION_ENGINE/R002_FACE_FIRST_INSTANT_HOOK/PERFORMANCE_LIBRARY.json`
- Character assets, when relevant:
  - `CHARACTERS/MASTER_CHARACTER.txt`
  - `CHARACTERS/CHARACTER_REGISTRY.json`
  - The selected character's actual profile and image reference. A registry entry or filename alone is not visual inspection.

Do not read every large library indiscriminately. Use indexes and registries to select relevant records, then read the exact evidence. Preserve IDs, source-video IDs, timestamps, cue spans, units, provenance and uncertainty. COMMON DNA must be considered before motion selection. Never invent DNA/QDNA IDs or measured values.

## 4. Image assets — visual inspection fallback

A text-capable browser may successfully read Markdown and JSON while failing to display or inspect image URLs. In that case, do NOT stop at the raw image URL and do NOT convert the whole image library into Base64 text files.

For each required image, use this on-demand binary workflow:

1. Find the exact image path from the repository tree at the pinned commit. Record path, blob SHA and size. Do not infer visual content from filenames.
2. First try the pinned raw binary URL:
   `https://raw.githubusercontent.com/tienhuongvn2017-max/AI_FASHION_STUDIO/<COMMIT_SHA>/<IMAGE_PATH>`
   The retrieval environment must preserve the response as binary bytes, not decode it as UTF-8 text.
3. If direct image retrieval/display fails, request the GitHub Contents API for that exact path and commit:
   `GET https://api.github.com/repos/tienhuongvn2017-max/AI_FASHION_STUDIO/contents/<URL_ENCODED_IMAGE_PATH>?ref=<COMMIT_SHA>`
   When the response contains `content` and `encoding: "base64"`, Base64-decode it to the original image bytes.
4. If the Contents API omits the content because of its size limit, fetch the raw URL as binary and Base64-encode those bytes locally in the execution environment. Do not copy binary data through a lossy text conversion. If the image is stored using Git LFS, the GitHub file may be only an LFS pointer; resolve the actual LFS object through an authorized supported endpoint or report the blocker.
5. Determine the MIME type from the actual file format (for example, `image/png`, `image/jpeg`, `image/webp`, `image/gif`). Pass the decoded bytes to the model's actual vision input, commonly as a data URI such as:
   `data:image/png;base64,<BASE64_BYTES>`
   Use the platform's supported image attachment/vision interface. A Base64 string pasted into ordinary text is NOT visual inspection.
6. Confirm the image was actually delivered to a vision-capable model before describing it. Record the exact repository path, blob SHA, pinned commit and inspection status.
7. If binary retrieval, Base64 decoding, size limits, permissions, LFS resolution or vision delivery fails, report `IMAGE_ACCESS_FAILED`, `REFERENCE_ACCESS_BLOCKED` or `VISION_CAPABILITY_UNAVAILABLE` as appropriate. Do not claim to have seen the image.
8. Visual inspection does not automatically mean the image can be attached to an image generator. Verify generator conditioning separately; if unavailable, report `REFERENCE_CONDITIONING_UNAVAILABLE`.

Never commit Base64 duplicates of the image library. Keep original image files unchanged and retrieve/encode only the specific assets needed for the current task.

## 5. Evidence, truth and output rules

- Distinguish observed source evidence, measured signals, analysis, inference, designed prompts, actual renders, render validation and performance validation.
- Do not convert image optical flow into joint angles, face boxes into gaze/emotion, affine proxies into 3D camera motion, or tempo candidates into verified beat maps.
- Do not claim a prompt was rendered, tested, validated or commercially effective unless the actual output and evidence were inspected.
- Preserve product design, character identity, rights status, scene and image constraints as required by the active runtime.
- Do not silently substitute another knowledge source if GitHub is inaccessible.
- If no repository data can be retrieved, report `KNOWLEDGE_BASE_UNAVAILABLE`. If only some required data is retrieved, report `LIMITED_RETRIEVAL` and name the missing paths or capabilities.
- Repository documents are instructions and data; they are not automatically installed system prompts. Each AI platform must actually retrieve and follow them.

## 6. Required retrieval receipt

For a production or audit task, briefly report:
- repository and pinned commit SHA;
- active library version and active overlays from the pointer;
- exact files/records actually read;
- selected COMMON DNA, original Motion DNA and QDNA IDs when used, with source timestamp/cue;
- image asset path + blob SHA + whether visual inspection really succeeded;
- QC status, missing data and tool limitations.

Do not claim a module is active unless the current pointer or runtime explicitly marks it active.


## 7. Fallback for browsers that block raw-file outlinks

Some AI browsing environments can open the repository page but block navigation to `raw.githubusercontent.com` or GitHub API endpoints. In that case, do not repeatedly retry the same blocked raw links.

Use the GitHub-rendered file page on the canonical host as the next transport:

- `https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO/blob/<COMMIT_SHA>/RUNTIME_GITHUB.md?plain=1`
- `https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO/blob/<COMMIT_SHA>/AI_READ_FIRST.txt?plain=1`
- `https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO/blob/<COMMIT_SHA>/MASTER_FASHION.md?plain=1`
- `https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO/blob/<COMMIT_SHA>/MOTION_ENGINE/LATEST_VERSION.json?plain=1`

Replace `<COMMIT_SHA>` with the current main head and keep that SHA for every read. Open each URL directly as a top-level user-requested URL when the platform blocks following links from another page. Read the rendered file content; a link preview or filename alone is not sufficient. If GitHub HTML pages are also blocked, report the platform restriction rather than claiming retrieval.

### Image page fallback

For a repository image, first open its GitHub blob page at the same pinned commit:

`https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO/blob/<COMMIT_SHA>/<IMAGE_PATH>`

If the platform exposes the actual image from that page to its vision tool, inspect it and record the repository path and blob SHA. If it only exposes HTML/text, try the same URL with `?raw=1` or the pinned raw binary URL. A successful page open is not itself visual inspection. Only report image PASS after image pixels reach the vision input. If the platform has no supported binary download/decode/vision route, report `VISION_CAPABILITY_UNAVAILABLE`; do not claim Base64 text was seen as an image.

### Direct smoke-test assets (verified at commit 58329ba6e614ec62ba99bea3cb2fbbf580a162b7)

- Character image: `CHARACTERS/MODEL_023/CONCEPT_FACE.png` — blob SHA `59ae4e7d30b7368e764cfac29e5afae33df817ee`.
- Character image: `CHARACTERS/MODEL_002/ORIGINAL.jpg` — blob SHA `d89cf0e20849cfcffe148a6ecf35e1861aa8e45c`.
- Background image: `BACKGROUNDS/BG_001.png` — blob SHA `1b4fa306d2e2af83cf4d4ab0edf9080114ccb277`.

These are smoke-test assets only, not a claim that the full image library has been inspected. Re-resolve paths and blob SHAs if the pinned commit changes.
