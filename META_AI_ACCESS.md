# Meta AI — GitHub Direct Access Smoke Test

This page is a transport diagnostic for Meta AI and similar browser-limited AI clients. The source of truth remains this repository; this page does not duplicate DNA or image data.

Repository: https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO
Branch: main
Known test commit: 58329ba6e614ec62ba99bea3cb2fbbf580a162b7

## 1. Open these GitHub-rendered pages directly

Use the current main commit in place of the known test commit if main has advanced. Do not rely on following raw-file links from another page; open each URL directly in the browser.

- [Runtime](https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO/blob/58329ba6e614ec62ba99bea3cb2fbbf580a162b7/RUNTIME_GITHUB.md?plain=1)
- [Read first](https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO/blob/58329ba6e614ec62ba99bea3cb2fbbf580a162b7/AI_READ_FIRST.txt?plain=1)
- [Master fashion](https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO/blob/58329ba6e614ec62ba99bea3cb2fbbf580a162b7/MASTER_FASHION.md?plain=1)
- [Latest version pointer](https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO/blob/58329ba6e614ec62ba99bea3cb2fbbf580a162b7/MOTION_ENGINE/LATEST_VERSION.json?plain=1)
- [COMMON compiler](https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO/blob/58329ba6e614ec62ba99bea3cb2fbbf580a162b7/MOTION_ENGINE/R005_COMMON_DNA/COMMON_COMPILER.txt?plain=1)
- [COMMON registry](https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO/blob/58329ba6e614ec62ba99bea3cb2fbbf580a162b7/MOTION_ENGINE/R005_COMMON_DNA/COMMON_DNA_REGISTRY.json?plain=1)
- [Quantitative compiler](https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO/blob/58329ba6e614ec62ba99bea3cb2fbbf580a162b7/MOTION_ENGINE/R004_QUANTITATIVE_DNA/QUANTITATIVE_COMPILER.txt?plain=1)
- [Motion registry](https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO/blob/58329ba6e614ec62ba99bea3cb2fbbf580a162b7/MOTION_ENGINE/V1.6.0_B014/REGISTRY.json?plain=1)
- [Character registry](https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO/blob/58329ba6e614ec62ba99bea3cb2fbbf580a162b7/CHARACTERS/CHARACTER_REGISTRY.json?plain=1)

## 2. Image smoke test

Open each image URL directly. If the browser displays the image, use the platform's image/vision capability to inspect the pixels. If it only displays HTML or a filename, the image test has not passed.

- [Character MODEL_023 — concept face](https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO/blob/58329ba6e614ec62ba99bea3cb2fbbf580a162b7/CHARACTERS/MODEL_023/CONCEPT_FACE.png)
  - Blob SHA: `59ae4e7d30b7368e764cfac29e5afae33df817ee`
  - Raw binary fallback: https://raw.githubusercontent.com/tienhuongvn2017-max/AI_FASHION_STUDIO/58329ba6e614ec62ba99bea3cb2fbbf580a162b7/CHARACTERS/MODEL_023/CONCEPT_FACE.png
- [Character MODEL_002 — original](https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO/blob/58329ba6e614ec62ba99bea3cb2fbbf580a162b7/CHARACTERS/MODEL_002/ORIGINAL.jpg)
  - Blob SHA: `d89cf0e20849cfcffe148a6ecf35e1861aa8e45c`
  - Raw binary fallback: https://raw.githubusercontent.com/tienhuongvn2017-max/AI_FASHION_STUDIO/58329ba6e614ec62ba99bea3cb2fbbf580a162b7/CHARACTERS/MODEL_002/ORIGINAL.jpg
- [Background BG_001](https://github.com/tienhuongvn2017-max/AI_FASHION_STUDIO/blob/58329ba6e614ec62ba99bea3cb2fbbf580a162b7/BACKGROUNDS/BG_001.png)
  - Blob SHA: `1b4fa306d2e2af83cf4d4ab0edf9080114ccb277`
  - Raw binary fallback: https://raw.githubusercontent.com/tienhuongvn2017-max/AI_FASHION_STUDIO/58329ba6e614ec62ba99bea3cb2fbbf580a162b7/BACKGROUNDS/BG_001.png

## 3. Required diagnostic result

For every URL, report one of: PAGE_BODY_READ, PAGE_OPEN_ONLY, ACCESS_BLOCKED. For every image, separately report: PIXELS_REACHED_VISION or VISION_CAPABILITY_UNAVAILABLE. Never claim that opening a GitHub HTML page proves image inspection.

If GitHub HTML file pages work but raw/API endpoints fail, continue using the GitHub HTML route for text. If image pages work but pixels do not reach vision, the remaining blocker is image delivery/vision, not repository visibility. If GitHub HTML pages are also blocked, the limitation is in the AI platform's web retrieval policy; changing repository Markdown cannot override that policy.
