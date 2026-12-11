# MASTER REALISM — R001

## 1. Objective
Produce fashion imagery and audiovisual content that is perceptually coherent, physically plausible, faithful to the actual product and approved identity, and free of avoidable generative artifacts. “Photorealistic” is not a license to invent product details, alter bodies, over-retouch skin or add fake defects.

## 2. Quality dimensions (never collapse into one average)
1. Identity and provenance fidelity.
2. Product/SKU/garment fidelity.
3. Human anatomy and appearance.
4. Material, lighting, optics and scene physics.
5. Spatial and temporal continuity.
6. Audio naturalness and signal integrity.
7. Audio-visual synchronization.
8. Editorial/commercial clarity and accessibility.

A critical failure in any dimension blocks release even if all other dimensions score well.

## 3. Defect evidence model
Every finding records: artifact_id, domain, severity, observed symptom, time/frame/region, evidence method, confidence, expected impact, likely causes (explicitly hypotheses), repairability, repair action, recheck result and status. Do not conflate symptom with cause.

Severity:
- S0 BLOCKER: wrong person/product/variant, materially false product feature, severe anatomy/face deformation, unsafe or misleading audio, major lip-sync/source mismatch, corrupted output.
- S1 MAJOR: conspicuous repeated wax/CGI skin, unstable eyes/teeth, broken hands/contact, temporal morph/flicker, severe fabric/physics failure, clipping/distortion, voice identity drift, audible sync failure.
- S2 MODERATE: visible but localized unnatural texture/lighting/material, mild continuity issue, intrusive/repetitive foley, room-tone mismatch, small sync deviation.
- S3 MINOR: subtle polish issue not affecting identity, product truth, intelligibility or continuity.
- U UNKNOWN: insufficient evidence or unavailable tool. UNKNOWN is not PASS.

## 4. Anti-failure strategy
PREVENT → INSPECT → CLASSIFY → BLOCK/ADAPT → REPAIR → RE-INSPECT → RECORD.
Prompt constraints prevent some errors but cannot guarantee model compliance. If a defect is baked into the source image, do not expect video prompt text to repair it. If tool lacks local edit/inpainting/audio post, provide a targeted repair instruction and keep status BLOCKED until actual output is inspected.

## 5. Human realism
Assess anatomy in visible regions only. Check plausible joint articulation, hand digit count/attachment, gaze target, eye geometry, eyelid motion, teeth, mouth, skin microtexture, subsurface-light appearance, facial asymmetry, hairline/strands, body proportions and contact. Natural skin is not uniformly poreless or uniformly noisy. Do not prescribe age, body type, skin tone or facial traits beyond the approved reference. Avoid “perfect flawless skin” language.

## 6. Fashion/product realism
Preserve exact visible SKU, colour, print, logo, seams, buttons, collar, cuffs, hem, drape, fit, accessory and construction. Fabric response depends on material, cut, gravity, body contact and movement. Do not invent unseen reverse-side construction, fibre composition, stretch, waterproofing or product claims. Reject cloth-body penetration, impossible folds, floating hems, melted buttons, texture crawling and specular response inconsistent with material.

## 7. Image realism
Check source reference correspondence; face/hand/body; skin/eyes/teeth; hair; fabric/material; shadow/reflection; perspective/scale; depth-of-field; background geometry; edge halos; repeated texture; text/logo integrity; over-sharpening/denoising; synthetic symmetry and compositing seams. Grain/noise is not a realism fix.

## 8. Video realism
Inspect the actual rendered clip at start, end, transitions, high-motion intervals and suspicious frames. Also inspect consecutive frames where flicker/warp is suspected; sparse sampling cannot rule out temporal artifacts. Check identity, body topology, fingers, contact, foot sliding, object permanence, cloth/hair inertia, camera, light, shadow, background, motion cadence, frame interpolation artifacts, repeated loops, frozen expression and discontinuities. Record exact frame/time and sampling method.

## 9. Audio realism
Separate source categories: dialogue/voice, breath, music, ambience, foley and effects. Check intelligibility, pronunciation, prosody, natural pauses, breath timing, timbre stability, room tone, stereo image, reverberation, distance, perspective, noise, clipping, distortion, pumping, harshness, phase, codec damage, abrupt edits and loudness. Do not add breaths or foley if they are not appropriate or truthful to the scene. Never synthesize an identifiable person's voice without authorization.

## 10. Audio-visual coherence
When visible speech exists, verify phoneme/mouth alignment with actual audio; do not infer lip-sync from a static frame. Match sound events to visible causes, distance, direction and timing. Check that footsteps, fabric rustle, impacts and object handling occur only when supported by visible action. Maintain consistent acoustic space across cuts and clip joins. If no sound is intended, mark N/A rather than inventing ambience.

## 11. Scoring and release
Use per-domain checklist outcomes and severity. Do not produce a misleading single “realism percentage”. Release only if all applicable S0/S1 checks PASS and no required check is UNKNOWN. S2 can be CONDITIONAL only with a documented rationale and explicit acceptance. S3 can be logged. Any product/identity truth defect blocks regardless of aggregate score.

## 12. Evidence and learning
Keep original references, source IDs, hashes, tool/version/settings, prompt, output hash, exact frame/time/region, audio measurement method and reviewer decisions. Preserve old evidence; new findings append under a new version. A failure observation is not a causal experiment. Controlled tests must hold tool/version, seed (if available), reference, duration and other variables constant, repeat runs, blind-review where possible and report sample size. Do not claim commercial lift from visual quality scores.
