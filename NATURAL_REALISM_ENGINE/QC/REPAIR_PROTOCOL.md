# Targeted Repair Protocol — R001

1. Preserve the original output and its hash. Never overwrite the only source.
2. Create a defect ticket with exact domain, severity, frame/time/region, audible interval, symptom and evidence method.
3. Separate observed symptom from likely cause. Mark causal explanation HYPOTHESIS unless tested.
4. Choose the smallest repair surface:
   - still image: local inpaint/edit only if reference and mask are reliable;
   - video: regenerate/repair only the affected shot/segment when continuity and tool support permit;
   - audio: localized edit, de-click/de-noise/EQ/dynamics only when justified by measurement/listening;
   - AV: correct source timing/ADR/edit only after confirming sync error.
5. Protect invariants: identity, product/SKU, garment, character, scene, camera intent, rights, voice authorization and unaffected sound.
6. Do not “repair” by adding grain/noise, blur, sharpening, fake skin pores, random blemishes, loudness pumping or unsupported foley.
7. Re-run the complete affected gate plus all dependent gates. An image repair requires image QC again; video repair requires temporal and product QC; audio repair requires audio and AV QC.
8. If tool cannot perform a reliable localized repair, block and recommend source regeneration or human post-production. Do not claim repaired.
9. Record before/after hashes, tool/version/settings, exact region, prompt/edit, reviewer and recheck. Keep both versions.
