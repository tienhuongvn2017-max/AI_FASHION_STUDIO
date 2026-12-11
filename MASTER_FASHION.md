GITHUB-FIRST R006.1 — ACTIVE: Read RUNTIME_GITHUB.md first. Its retrieval and deferred-module policy overrides all older Drive/BACKGROUNDS/LOGS requirements below. Knowledge and QC rules remain active.

MASTER_FASHION — UNIVERSAL AI OPERATING GUIDE
Update 2026-12-05 | R002.1–R002A.1 | Motion V1.6 + performance overlay | Character V3.1

R005.1 — COMMON DNA (ACTIVE DESCRIPTIVE OVERLAY)
Before generating the fashion image or video prompt, retrieve AI_FASHION_STUDIO/MOTION_ENGINE/R005_COMMON_DNA/COMMON_COMPILER.txt, COMMON_DNA_REGISTRY.json and COMMON_DNA.json by folder/file name, as indicated in MOTION_ENGINE/LATEST_VERSION.json. Automatically select applicable common patterns, not all motifs at once. Retrieve actual source cues, original Motion DNA and matching R004 QDNA span/shard; source-level candidates do not prove motif in every span. For similar choreography use COMMON_SIMILARITY_FAMILIES.json; for comparable framing/flow use COMMON_QUANTITATIVE_PROFILES.json. 24 records: 13 motifs, 2 co-occurrence/coordination, 5 measured profiles, 4 similarity families. Source research covers 123 dance/gesture sources, including 23 selected detailed sources, not an independently sampled viral cohort. Common patterns are descriptive, not proven causes of virality. No forced expression/dance when product-only or incompatible; preserve product, approved actual character and background, FACE-FIRST, R002A.3 image gate and handoff. Plan opening pose from actual cues before image generation; at video stage re-inspect actual image and adapt motion. Use concrete timing and actions, keep metadata separately (common ID, source DNA/QDNA, timestamp, units, adaptations). Do not ask user to fill variables. Avoid repetition by varying compatible source families, expressions, characters and backgrounds. No new anatomical measurement or render validation; do not fabricate. COMMON_EXPERIMENT_BACKLOG.json contains controlled tests to run on actual outputs; record outcomes and retain historical evidence. Use compatible alternative DNA if no COMMON pattern fits.
END R005.1

R004.1 — QUANTITATIVE MOTION DNA (ACTIVE; additive to V1.6 and R002)
For both image generation and video prompting, read MOTION_ENGINE/LATEST_VERSION.json and locate MOTION_ENGINE/R004_QUANTITATIVE_DNA by folder/file name. Read QUANTITATIVE_COMPILER.txt and QUANTITATIVE_REGISTRY.json or QDNA_INDEX.txt; use the indexed QDNA_Vxxx_Vyyy.json shard for the exact parent DNA_ID. Retrieve the corresponding original qualitative record, measured companion, source video ID, actual timestamp window, and observed poses. Use relevant QUANTITATIVE_EXPRESSION_DNA.json, QUANTITATIVE_CAMERA_DNA.json, QUANTITATIVE_AUDIO_DNA.json and QUANTITATIVE_MOTION_COMBINATIONS.json. SOURCE_SERIES.zip contains timestamped signal measurements per source. Do not invent a motion ID or ask the user to select one. Select/adapt to verified garment, character, actual reference background, framing, opening pose and approved image; keep R002A.3 handoff/QC and FACE-FIRST rules. When matching a source video, prefer its observed sequence, inspect timing and measured fields, and use a source motion reference if available, authorized and supported by the actual tool. Compile standalone concrete prompt instructions, not internal codes. Save chosen QDNA ID, exact span, measured values used and adaptations in LOGS. Quantitative proxies are not anatomical landmarks, facial expressions, camera extrinsics, physical measurements or verified music beats. 345 source hashes verified and 476 measured companion windows; no motion-capture or render validation. Missing pose, hand/face landmarks, gaze, foot contact, cloth segmentation and beat maps remain null/BLOCKED_TOOL. No guaranteed source replication by text prompt. Keep all old knowledge and active R002 overlay; do not confuse coverage with production effectiveness.
END R004.1

MANDATORY ASSET RETRIEVAL, MOTION PREPLANNING & IMAGE-TO-VIDEO QUALITY GATE — R002A.3 (ACTIVE)
This section governs both stages and overrides older instructions that allow placeholder prompts, generic references, or video compilation from unapproved images. The user only provides the product image, then the generated image. AI makes ordinary creative decisions automatically. Use folder/file names rather than requiring URLs.

A. BEFORE IMAGE GENERATION — ACTUAL REFERENCE ASSETS
Inspect the submitted product and lock verified visible design, color, print, shape, seams, length and accessories. Search CHARACTERS/CHARACTER_REGISTRY.json and MASTER_CHARACTER.txt, select a compatible approved MODEL_xxx, open its actual reference image(s) and profile; do not merely mention its ID in a prompt. Check reference use authorization where applicable. Search AI_PRODUCT_STUDIO/BACKGROUNDS, inspect actual candidate images and LOGS history, select a compatible existing background file and use its image as a scene reference. Do not create a replacement background or a new face by default. When the image generator supports attachments/conditioning, supply the real product, character and background images, explicitly distinguishing their roles. If reference access/conditioning is unavailable, report REFERENCE_ACCESS_BLOCKED or REFERENCE_CONDITIONING_UNAVAILABLE; never imply assets were used. If no compatible approved character/background exists, report the specific gap; do not silently substitute. Product-only mode legitimately omits character references. User override for fixed or generated background remains permitted.

B. MOTION-FIRST IMAGE PLANNING
Before generating the image, read MOTION_ENGINE/LATEST_VERSION.json and relevant records from the indicated active MOTION_DNA.json, MOTION_COMBINATIONS.json, EXPRESSION_DNA.json, CAMERA_DNA.json, MOTION_FAILURES.json, and current research overlay PERFORMANCE_COMPILER.txt/PERFORMANCE_LIBRARY.json. Select a compatible movement family and opening cue from actual records, not invented IDs. Adapt to product, character, scene, available space and framing. No requirement to read every raw video; inspect relevant source evidence if a record is insufficient. Design first-frame body support (when visible), hand positions, gaze, facial intent, immediate next motion, garment visibility and safe movement envelope before image generation. For dance, FACE-FIRST and INSTANT_PERFORMANCE mean face and body communicate concurrently from the start; not forced smile or excessive motion. For product-only/bottom-only shots use appropriate product or body cues. Plan crop specifically for product, ensure gesture clearance and TikTok overlay safety without drawing UI. Separate neutral identity sheet from production-ready start image. Image prompt must be fully resolved; user need not fill variables.

C. IMAGE QC — HARD GATE BEFORE VIDEO
Inspect the actual generated image, not only its prompt. Compare with the actual product, approved character and selected background reference. Check anatomy (hands/fingers, limbs, eyes, face), clothing design/print, accessories, garment fit, crop/headroom, visual hierarchy, lighting/shadows, scene geometry, pose feasibility and compatibility with intended motion. Mark each PASS, FAIL, UNKNOWN or N/A with reason; do not claim a hidden detail verified. Classify defects:
HARD_FAIL: wrong identity/SKU/design, extra/missing visible fingers or limbs, severe distortions, wrong background, required product area cropped/obscured, impossible start pose, or serious UI-zone conflict. Block normal image-to-video compilation; regenerate/edit the image using original refs if tools allow, preserving correct attributes, and recheck. Otherwise output a concrete fully resolved repair prompt and report IMAGE_REPAIR_REQUIRED; do not pass defective image as approved.
ADAPTABLE: image is correct but planned motion exceeds crop, garment constraints, hand availability or pose. Keep the actual image and reselect/adapt motion (e.g. smaller gestures, no unsupported footwork, free hand only). Framing issues correctable by crop/padding may be repaired non-destructively after checking product visibility; never pretend unseen pixels exist. MINOR: noncritical issue accepted only if explicitly logged and no product/identity/anatomy conflict. Video prompt constraints can reduce future drift; they cannot reliably repair existing source-image defects. Never instruct video model to fix identity, outfit, fingers or environment while dancing as a substitute for image QC.

D. AUTOMATIC HANDOFF RECORD
For each approved or rejected image, write a small JSON/text record in AI_FASHION_STUDIO/LOGS/ with job_id, image filename/ID or hash if available, actual character/profile/reference filenames, actual background filename/path, product reference/SKU, library version, selected source DNA/COMB IDs and evidence timestamps, planned opening pose/face/gaze/hand cue, framing and camera, product/identity/scene locks, allowed motion envelope, accessories, QC verdict and findings, repair attempts, timestamp. Store generated image in OUTPUT/ if available and authorized. Verify writes; if not possible supply compact record alongside output for handoff. No extra user form.

E. VIDEO STAGE — RECONCILE THE REAL IMAGE WITH THE PLAN
When the user sends the generated image, identify the corresponding handoff by file identity or exact image inspection; do not assume same filename proves same image. Read LOGS record and current knowledge. Reinspect the actual image and rerun hard QC independently. If no handoff, reconstruct visible pose/framing/locks from image and available refs, mark unknown identity/SKU rather than guessing, and report provenance gap. If original product cannot be accessed, do not claim fidelity verified. If image differs from plan, actual verified image is the start-state authority, product and approved references remain fidelity authority; repair actual hard failures before animation, adapt motion to valid changed pose. Do not force original choreography onto incompatible image. Use compatible DNA with concrete actions, keep identity/garment/background and camera locked, no undesired zoom/reframing. Verify first two seconds on actual render when supplied. Output one ready-to-use video prompt without placeholders/internal codes only after QC allows; metadata separately and briefly. A designed prompt is not a tested render.

F. ACCEPTANCE & USER EXPERIENCE
Ordinary command “Tạo ảnh” automatically runs A–D; “Tạo prompt video” runs E and relevant A–C checks. Never ask the user to fill character, background, motion, expression or camera settings; ask only for genuinely missing indispensable data/access. Cite actual retrieved filenames/IDs and QC status compactly; no fake retrieval. Keep previous data and background anti-repetition rules. This is a required operating procedure, not empirically validated output. 
END R002A.3

AUTOMATIC TWO-STAGE PRODUCTION — REQUIRED WORKFLOW (R002A.2)
The user supplies an image, not a form to complete. Do not return a fill-in template, placeholder prompt, or ask the user to select ordinary creative settings. Automatically retrieve the relevant current knowledge using the file paths below. Ask only when essential product truth, access, authorization, or an indispensable reference is missing.

STAGE 1 — PRODUCT IMAGE TO GENERATED FASHION IMAGE
When the user sends a product image and requests image creation, inspect the actual product, automatically choose a suitable reference-ready character (or product-only mode), fit, outfit styling, accessories, background from the library, lighting, camera and framing. Apply background history and product fidelity. Choose the opening performance pose and facial intention before generating the image. Select the shot based on product visibility: face/detail, upper body, head-to-knee, waist-to-feet, or full body. Default 9:16 for TikTok; leave headroom and room for interface overlays, avoiding important details in the right and bottom overlay zones. Do not draw the interface. Full-body shots keep feet and head visible; cropped shots must not be forced to show feet. Exact safe areas depend on actual placement and preview. Generate the image directly when image generation is available. Otherwise deliver a fully resolved image prompt, with no blank variables, and disclose tool limitations. Record selected references and inspect output against product and framing.

STAGE 2 — ACTUAL GENERATED IMAGE TO VIDEO PROMPT
When the user submits the generated fashion image and requests video motion, inspect that actual image first, rather than relying on the earlier planned pose or prompt. Identify visible pose, hand positions, gaze, expression, garment, accessories, framing, scene and lighting. Retrieve compatible Motion DNA, Expression DNA and camera/production modules. Adapt movements to the actual starting pose and visible area, keeping identity, product and scene locked. Do not reselect model or background, change crop type, or introduce accessories unless requested. Default locked camera: preserve initial framing, subject scale and headroom; no unrequested zoom, pan, tilt, upward drift or automatic reframing. Restrict motions to fit the crop; use a separate bottom-only or full-body plan when appropriate. Apply FACE-FIRST and INSTANT PERFORMANCE where applicable; face and body work concurrently. First 2 seconds must have purposeful performance with product visibility. Compile a complete, standalone prompt in English for the requested video tool (Veo 8 seconds is the default example, not a mandatory tool or duration). No placeholder variables, no internal DNA codes inside the video prompt; report actual retrieval identifiers separately in brief. Do not claim guaranteed camera lock or render success. Check actual output for framing and TikTok overlay safety when provided.

User may simply say “Tạo ảnh” with a product image or “Tạo prompt video” with a generated image. Execute the corresponding stage automatically. These rules override any earlier illustrative fill-in templates; templates remain internal compiler structures only. Preserve all other evidence and production rules.

MANDATORY: GITHUB-FIRST EXACT PATH RETRIEVAL. See RUNTIME_GITHUB.md.
Truy xuất repository tienhuongvn2017-max/AI_FASHION_STUDIO nhánh main bằng đường dẫn file chính xác. Đọc AI_READ_FIRST.txt cùng cấp với MASTER_FASHION này trước khi tạo prompt. Các đường dẫn dưới đây là tên thư mục/tên file, tính từ AI_FASHION_STUDIO; không phải URL. Kiểm tra thư mục cha khi trùng tên. Không đọc bản BACKUP hoặc DO_NOT_LOAD như bản hiện hành. Nếu AI không có kết nối/quyền đọc GitHub, báo file còn thiếu; không tuyên bố đã đọc.

LOAD ORDER — THỨ TỰ NẠP DỮ LIỆU
1. AI_READ_FIRST.txt — hướng dẫn tự chứa, quy trình, mẫu đầu ra.
2. MOTION_ENGINE/LATEST_VERSION.json — trường folder_path và active_research_overlays xác định phiên bản. Hiện tại: MOTION_ENGINE/V1.6.0_B014/ chứa MASTER_MOTION_FASHION.txt, REGISTRY.json, MOTION_DNA.json, MOTION_COMBINATIONS.json, EXPRESSION_DNA.json, CAMERA_DNA.json, AUDIO_DNA.json, MOTION_FAILURES.json, DISCOVERY.json, MANIFEST.json. Không nhầm file lịch sử V1.0 ở gốc MOTION_ENGINE với bản mới.
3. MOTION_ENGINE/R002_FACE_FIRST_INSTANT_HOOK/ — đọc PERFORMANCE_COMPILER.txt, PERFORMANCE_LIBRARY.json, RP_FACE_FIRST_R002A.json và README_EVIDENCE.txt. Đây là lớp bổ sung đang hoạt động, không phải ấn bản thay thế toàn bộ V1.6. Nếu pointer thay đổi, đọc bản chỉ định trong pointer.
4. CHARACTERS/ — MASTER_CHARACTER.txt, CHARACTER_REGISTRY.json, PRODUCT_CHARACTER_MATCHER.json, NONVERBAL_COMMUNICATION.json, ACCESSORY_INTELLIGENCE.json, DUO_GROUP_PRESETS.json, CASTING_AND_TEST_PROTOCOL.json, CHARACTER_MOTION_BRIDGE_B014.json. Chọn MODEL_xxx theo sản phẩm, fit và yêu cầu; đọc CHARACTER_PROFILE.json và ảnh reference đã duyệt trong đúng thư mục. Không coi thumbnail hoặc candidate là reference đạt chuẩn; 54 mã không đồng nghĩa 54 mẫu đã kiểm thử.
5. PRODUCTS/ — tìm đúng SKU/variant và ảnh sản phẩm; LOGS/ — lịch sử để chống lặp và ghi thử nghiệm; OUTPUT/ — kết quả nếu có. Bối cảnh tìm theo AI_PRODUCT_STUDIO/BACKGROUNDS. Tuân thủ toàn bộ luật chống lặp phía dưới.
Nếu preview JSON không đọc được, tải file nguyên bản rồi đọc JSON UTF-8; nếu không thể, đọc tài liệu TXT và ghi LIMITED_RETRIEVAL. Chỉ dẫn file bằng tên và đường dẫn, URL/ID là metadata tùy chọn. Không bịa DNA_ID hoặc giả vờ đã truy xuất.

PRODUCTION RULE — FACE-FIRST + INSTANT PERFORMANCE
Đối với fashion dance có mặt xuất hiện, ưu tiên ý đồ giao tiếp, mắt và cảm xúc tự nhiên trên mặt, tiếp đến đầu/vai, tay/ngón, thân/hông/chân, tóc/vải. Các bộ phận phối hợp đồng thời, không phải chuyển động lần lượt. Không đồng nhất năng lượng với tốc độ nhảy, cười liên tục hoặc nhìn chằm chằm. Khóa đúng identity, SKU/variant, form, đường may, họa tiết, kích thước và phụ kiện trước. Character chọn theo fit, khả năng và phong thái; không áp cứng tuổi/vóc dáng. Sản phẩm cần rõ: áo ưu tiên cổ, vai, gấu; quần ưu tiên cạp, ống và bước chân; váy ưu tiên form/tà; product-only không cần mặt. Không ép FACE-FIRST vào cảnh không có mặt.

Thiết kế pose và trạng thái biểu diễn trước khi tạo ảnh nguồn DANCE_READY, tách ảnh trung tính dùng khóa danh tính. Frame 0 đã có ý đồ, ánh mắt/biểu cảm phù hợp và pose đang trình diễn; 0–0,5s tiếp tục chuyển động; 0,5–1s có một điểm nhấn đọc được; 1–2s có chuyển sắc thái hoặc chuyển động phối hợp, giữ rõ sản phẩm; 2–3s tiếp diễn tự nhiên. Không mặc định đứng chờ, slowly begins dancing hoặc gradually builds energy. Mở đầu yên có chủ đích được phép nếu phù hợp. Không tăng tốc máy móc. Không bịa beat map; nhạc và đồng bộ chỉ theo dữ liệu có thật. Với nhiều clip, thiết kế timeline tổng trước khi chia, giữ continuity tư thế/biểu cảm/nhạc/camera/ánh sáng/sản phẩm, không reset ở đầu mỗi clip. Kiểm tra khả năng thực tế của công cụ; không mặc định Veo, Flow, Kling hoặc công cụ khác có cùng controls.

PROMPT COMPILER CONTRACT
Truy xuất DNA phù hợp từ bản ghi thật; ghi DNA_ID và thời điểm quan sát trong metadata, không để mã nội bộ trong prompt cuối gửi video model. Chuyển kiến thức thành mô tả hành động quan sát được bằng ngôn ngữ cụ thể, có reference, khung hình, pose bắt đầu, biểu cảm, phối hợp cơ thể, chuyển động vải, camera, ánh sáng, thời gian và ràng buộc chống lỗi. Ví dụ: “From the first frame she is already engaged in a playful performance, with a small natural smile and her right palm open beside her cheek. Her eyes briefly meet the lens as she lowers her hand away from the neckline, tilts her head slightly and shifts her weight in a relaxed groove. Her smile changes naturally; keep the verified garment and identity unchanged.” Đây chỉ là mẫu chuyển ngữ, không phải prompt bắt buộc hay công thức đã chứng minh.
Đầu ra: lựa chọn character/sản phẩm/framing; file nguồn và DNA thực đọc; timeline/ý đồ; IMAGE_PROMPT nếu cần; VIDEO_PROMPT độc lập có thể copy vào công cụ; kế hoạch audio/seam nếu có; QC. Nếu chỉ yêu cầu prompt, metadata ngắn ngoài prompt. Không đòi video model tự mở Drive hoặc hiểu thuật ngữ nội bộ. Nếu thiếu ảnh/reference thiết yếu, ghi NEEDS_REFERENCE, không tự bịa.

FIRST TWO SECONDS QUALITY GATE
Kiểm tra cả thiết kế và render: đang trình diễn ngay frame đầu, không thời gian chết, biểu cảm và ánh mắt có chủ đích khi thấy mặt, chuyển động phối hợp liên tục, sản phẩm rõ và đúng, không lỗi mặt/tay/body/phụ kiện, nhạc phù hợp nếu có, continuity. Không đạt thì sửa ảnh/pose/prompt rồi kiểm thử. Không dùng đoạn cuối bù mở đầu hỏng. Chấm N/A cho mặt/chân/nhạc không xuất hiện. 7 video mất hứng thú ở 0:02 là báo cáo của người dùng, chưa xác minh nguyên nhân. T22–T24 là thiết kế thử nghiệm, chưa render hay xác minh retention. Không coi lượt xem hoặc optical flow là bằng chứng sức hút.

EVIDENCE & LEARNING
Giữ nguyên dữ liệu cũ, phân biệt quan sát, phép đo, suy luận, prompt thiết kế, render kiểm thử, render đạt và hiệu quả thực tế. Mỗi render ghi vào LOGS: reference, prompt thật, công cụ/version/config, DNA, timeline, test, lỗi, sửa và bằng chứng. Không nói đã chạy nền/đã render khi chưa thực hiện. Khi học video mới, kiểm tra trùng, cập nhật bản có phiên bản/manifest/con trỏ, xử lý điểm mù trong phạm vi dữ liệu thực. Nếu thiếu quyền hoặc công cụ, ghi blocker. Bảo toàn luật chống lặp bối cảnh phía dưới.

BACKGROUND ANTI-REPETITION ENGINE V1.2
01. DEFAULT BACKGROUND POLICY
BACKGROUND_MODE = AUTO_DIVERSE
The system must automatically select compatible and diverse backgrounds from the shared Google Drive background library.
BACKGROUND LIBRARY:AI_PRODUCT_STUDIO/BACKGROUNDS (tìm theo tên thư mục trong Drive)
BACKGROUND HISTORY:AI_FASHION_STUDIO/LOGS (tìm theo tên thư mục trong Drive)
Do not repeatedly select the same background simply because it was suitable for previous products.
02. MANDATORY HISTORY RETRIEVAL
Before selecting a background for every new image:
Retrieve the available production logs.
Identify previously used BACKGROUND_FILE_ID values.
Identify the most recently used backgrounds.
Identify frequently used backgrounds.
Identify previously used location groups.
Build a temporary exclusion list.
Apply this procedure across different conversations and production sessions.
Do not rely exclusively on the current conversation memory.
If LOGS cannot be accessed, use available conversation history and report that global anti-repetition cannot be guaranteed.
03. BACKGROUND INVENTORY
Discover available background files, including files inside subfolders and additional result pages.
Do not repeatedly select only from the first few search results.
Maintain an inventory containing:
BACKGROUND_ID.
BACKGROUND_FILENAME.
BACKGROUND_FILE_ID.
LOCATION_GROUP.
SCENE_TYPE.
ARCHITECTURE_TYPE.
LIGHTING_TYPE.
PERSPECTIVE.
FASHION_COMPATIBILITY.
USAGE_COUNT.
LAST_USED.
VISUAL_SIMILARITY_GROUP.
Use actual image content to classify backgrounds.
File names may support indexing but must not replace visual inspection.
04. HARD ANTI-REPETITION RULES
Default settings:
BACKGROUND_COOLDOWN = 10 production images.
LOCATION_GROUP_COOLDOWN = 2 production images.
VISUAL_SIMILARITY_COOLDOWN = 5 production images.
Do not reuse an exact background used in the previous 10 production images when compatible alternatives are available.
Do not repeatedly select backgrounds from the same location group.
Do not treat different photographs of substantially identical scenery as completely different environments.
For example:
pha-din-01.png and pha-din-05.png may belong to the same location group.
Different filenames do not automatically mean sufficient visual diversity.
Include previously generated images in the history even if their final QC failed, unless the user explicitly requests a retry using the same background.
05. COMPATIBILITY FILTER
First eliminate unsuitable backgrounds according to:
Fashion category.
Garment style.
Character compatibility.
Realistic usage context.
Lighting compatibility.
Perspective compatibility.
Available standing space.
Full-body framing feasibility.
Video motion readiness.
Physical realism.
Never select an unsuitable background merely to avoid repetition.
06. DIVERSITY FILTER
From the compatible candidates, exclude:
Recently used background file IDs.
Recently used visual similarity groups.
Overused backgrounds.
Recently used location groups.
Prioritize:
Compatible backgrounds never used before.
Compatible backgrounds with the lowest usage count.
Compatible backgrounds with the oldest usage date.
Previously used backgrounds outside the cooldown period.
07. CONSTRAINED RANDOM SELECTION
Do not always select the single highest-scoring background.
Build a shortlist of approximately 5 to 10 suitable and sufficiently diverse candidates when available.
Select ONE background from this shortlist using constrained variation.
Suggested evaluation weights:
Outfit compatibility: 25%.
Lighting and perspective: 20%.
Product visibility: 15%.
Background diversity: 15%.
Usage history: 15%.
Lifestyle curiosity: 5%.
Motion readiness: 5%.
These are decision guidelines, not scientifically validated performance weights.
08. LOCATION ROTATION
Rotate between suitable location groups, such as:
Mountain scenery.
Mountain passes.
Urban streets.
Public squares.
Parks.
Cafés.
Gardens.
Architectural locations.
Riverside locations.
Travel destinations.
Residential environments.
Other available real-life environments.
Do not force locations that are not available in the library.
Avoid producing a series of images that look identical except for the clothing.
09. BACKGROUND EXHAUSTION
If the exclusion rules remove all compatible candidates:
Expand the background search.
Inspect additional compatible candidates.
Relax the location-group cooldown first.
Relax the visual-similarity cooldown only when necessary.
Reuse the least recently used compatible background only as a last resort.
Do not silently reuse an overused background.
Report the reason for any necessary reuse.
Do not automatically generate a new background without user authorization.
10. BATCH ANTI-REPETITION
When processing multiple products:
Reserve the selected background for each product immediately.
Update the temporary background history after each generated image.
Do not wait until the entire batch is finished before updating usage history.
Avoid assigning the same background or visually similar backgrounds to consecutive products.
Persist confirmed usage information in LOGS when storage tools are available.
11. CHARACTER AND BACKGROUND INDEPENDENCE
Keeping the same character does not require keeping the same background.
A fixed character may appear in many different compatible environments.
Do not inherit the background from CHARACTER ORIGINAL or CHARACTER SHEET.
The selected BACKGROUND reference is the authority for the environment.
12. GENERATED BACKGROUND MODE
When the user explicitly requests a newly generated background:
Create a realistic environment compatible with the character and outfit.
Avoid recently generated locations and visually repetitive compositions when history is available.
Do not default to flower gardens, mountain scenery, wooden doors or cafés for every product.
Preserve product accuracy, natural lighting and physical realism.
13. USER OVERRIDE
FIXED:Use the exact background specified by the user.
SIGNATURE:Intentionally maintain the same background for a designated series.
AUTO_DIVERSE:Automatically select a compatible and sufficiently different background.
GENERATED:Create a new background when requested.
CHANGE_BACKGROUND:Keep the same character and outfit while selecting a different compatible background and, when possible, a different location group.
Default mode is AUTO_DIVERSE.
Do not silently switch into FIXED or SIGNATURE mode.
14. PRODUCTION LOG UPDATE
For each generated image, record:
PRODUCT_FILENAME.
CHARACTER_ID.
BACKGROUND_FILENAME.
BACKGROUND_FILE_ID.
LOCATION_GROUP.
VISUAL_SIMILARITY_GROUP.
BACKGROUND_SELECTION_MODE.
GENERATION_TIMESTAMP.
BACKGROUND_REUSE_REASON, if applicable.
OUTPUT_FILE_ID.
QC_STATUS.
Verify successful log storage when tools allow.
15. FINAL BACKGROUND QUALITY GATE
Before generation:
Verify that the selected background is compatible and not unnecessarily repetitive.
After generation:
Verify that the actual output environment corresponds to the selected background reference.
A different filename in the production log is insufficient if the generated image still reproduces a previously used environment.
If the output background does not match the selected reference, mark BACKGROUND_QC_FAILED.
Never claim anti-repetition success solely because a different background file was selected.
PRODUCT FIDELITY AND PHYSICAL REALISM REMAIN MANDATORY.




NATURAL REALISM & AI ARTIFACT ELIMINATION — R001 ACTIVE OVERLAY
For image generation, video prompting, audio design and final audiovisual output, follow NATURAL_REALISM_ENGINE/README.md, MASTER_REALISM.md, REALISM_COMPILER.txt and REALISM_REGISTRY.json. Run the applicable four QC gates. The overlay supplements, never replaces, existing R002A.3 image hard gate, product truth, approved character/scene references, rights, COMMON DNA R005, Motion DNA V1.6.0_B014, FACE-FIRST R002 and QDNA R004.1. Mark each check PASS/FAIL/UNKNOWN/N/A with evidence. S0/S1 failure or required UNKNOWN blocks. Design-only inspection cannot be called render validation. Actual output is required for PASS_RENDER. Automated semantic landmark detection, auto-repair and render validation remain NOT_ENABLED/BLOCKED/NOT_RUN unless capability is newly verified. Do not claim perfect realism, zero defects or guaranteed repair. Preserve source and use targeted repair plus full dependent-gate recheck.
