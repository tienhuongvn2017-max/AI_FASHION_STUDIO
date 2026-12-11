# Natural Realism & AI Artifact Elimination Engine — R001

Status: **ACTIVE DESIGN / FAIL-CLOSED PROMPT GATES; AUTOMATED DETECTION, REPAIR AND RENDER VALIDATION NOT YET ENABLED.**

This module adds an operational quality-control overlay. It does not replace COMMON DNA R005, Motion DNA V1.6.0_B014, FACE-FIRST R002, Quantitative DNA R004.1, product truth, approved character references or existing image hard gates.

## Non-negotiable truth
- “AI smell” is not one defect and cannot be eliminated by a single negative prompt.
- Never promise zero defects or perfect realism. The system must prevent avoidable failures, detect observable defects, stop unsafe/low-confidence handoffs, repair only with suitable tools, then re-inspect.
- Separate measured signal, visual observation, model/tool inference, hypothesis and unverified claim.
- A prompt-only review is DESIGN_QC, never RENDER_QC.
- No hidden detail can be marked PASS. Use PASS / FAIL / UNKNOWN / N/A with evidence.
- No automatic beautification, skin blur, added grain, fake pores, fake film damage or sharpening as a substitute for realism.

## Load order
1. Read RUNTIME_GITHUB.md, AI_READ_FIRST.txt, MASTER_FASHION.md and MOTION_ENGINE/LATEST_VERSION.json at one pinned commit.
2. Read this README, MASTER_REALISM.md, REALISM_COMPILER.txt and REALISM_REGISTRY.json.
3. Read only the gate(s) relevant to the task: IMAGE, VIDEO, AUDIO, AUDIOVISUAL.
4. Preserve and apply existing COMMON/MOTION/QDNA/CHARACTER/product evidence. This module does not invent DNA IDs.

## Four coordinated domains
- IMAGE: human appearance/anatomy, skin, eyes/teeth, hair, garment/material, optics, lighting, geometry, product/reference fidelity.
- VIDEO: temporal identity/anatomy, motion plausibility, contact/occlusion, cloth/hair dynamics, camera/lighting continuity, flicker/warp/ghosting.
- AUDIO: voice/speech, breath, music, ambience, foley, spatial/acoustic plausibility, signal integrity and loudness.
- AUDIOVISUAL: lip-sync, event-to-sound correspondence, spatial/source consistency, continuity and edit boundaries.

## Release states
- BLOCKED: any critical defect, provenance failure or required UNKNOWN.
- CONDITIONAL: only explicitly accepted non-critical issues; no product/identity/audio safety conflict.
- PASS_DESIGN: prompt/plan passes textual and feasibility review; no render claim.
- PASS_RENDER: actual output inspected with applicable tests and evidence.
- NOT_TESTABLE: required source/tool/measurement unavailable. Never silently downgrade to PASS.

## Current capability boundary
R004.1 confirms FFmpeg 7.1.5, OpenCV 4.13.0 and SciPy signal tests for defined proxy tasks. MediaPipe and validated pose/hand/face landmark weights are blocked; render validation is NOT_RUN. Audio beat candidates are not beat maps; existing Q-AUD records do not establish voice naturalness, lip-sync or sound-quality acceptance. This module therefore defines conservative manual/available-tool gates and explicit blocked checks. It does not claim automated AI-detector accuracy or automatic repair.
