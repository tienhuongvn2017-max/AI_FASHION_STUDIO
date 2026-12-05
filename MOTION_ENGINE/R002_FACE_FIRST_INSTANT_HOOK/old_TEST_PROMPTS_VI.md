# Bộ thử A/B T01–T20 — PROMPT_DESIGNED

Không chạy đồng thời 20 test. Chọn T02/T01/T17 trước. Dùng ảnh được phép; xác minh model/thời lượng; giữ biến khác giống nhau. Các prompt tiếng Anh là bản mẫu, không cú pháp API.

## T01 — Khóa nhân vật
Dữ liệu: Ảnh nhân vật có quyền, chính diện và góc nghiêng nếu có

A: Stand in place and slowly turn the head slightly, then return to neutral.

B: Stand in place and slowly turn the head slightly, then return to neutral. Keep the same facial structure, hair silhouette and proportions visible in the reference throughout; do not introduce a new person.

QA: Đối chiếu từng 0,5s và tại điểm xoay; không drift mặt, tóc, tỷ lệ; vùng khuất UNKNOWN.

## T02 — Khóa trang phục
Dữ liệu: Ảnh SKU thật nhiều góc, danh sách cúc/cổ/tay/đường may

A: The model turns slightly to show the garment and returns to front.

B: The model turns slightly to show the garment and returns to front. Preserve the verified neckline, button count, seams, hem, print and color; show only verified views.

QA: Không sai một chi tiết SKU trọng yếu; kiểm từng góc và frame chuyển động.

## T03 — Chuyển động toàn thân
Dữ liệu: Ảnh toàn thân và giày có quyền

A: The model makes a gentle side step, then returns to a relaxed pose.

B: The model makes a gentle side step, then returns to a relaxed pose. Start from a stable stance; shift weight before moving the free leg; decelerate naturally and settle.

QA: Không thêm chi, trượt chân, biến dạng khớp; vùng bị che UNKNOWN.

## T04 — Chân trụ và tiếp xúc
Dữ liệu: Ảnh toàn thân, mặt sàn và giày nhìn thấy

A: Take one small step forward and stop.

B: Take one small step forward and stop. Plant the stepping foot on the visible floor before transferring weight; keep the planted foot stationary until release.

QA: Kiểm PTS tiếp đất/nhấc chân, vị trí tương đối sàn, không foot slide; không suy lực.

## T05 — Vũ đạo theo nhạc
Dữ liệu: Ảnh toàn thân và master audio có quyền, beat map đo/xác nhận

A: Perform a simple two-step dance with gentle arm gestures.

B: Perform a simple two-step dance with gentle arm gestures. Anchor only the specified foot plants and hand accents to the verified master beat cues; transitions remain fluid.

QA: Đo cue trên render cuối, mục tiêu ±2 frame tại 30fps; báo coverage, median/max, missed cues.

## T06 — Catwalk
Dữ liệu: Ảnh outfit và giày, sàn thấy rõ

A: Walk toward the camera and stop in a relaxed pose.

B: Walk toward the camera and stop in a relaxed pose. Take alternating short steps suited to the garment, maintain floor contact, keep the torso balanced and let the hem settle.

QA: Không trượt chân, vải xuyên chân; QA từng bước và dừng.

## T07 — Tóc và nhiều lớp vải
Dữ liệu: Ảnh tóc, các lớp vải và điểm gắn xác minh

A: Raise one arm and lower it while turning slightly.

B: Raise one arm and lower it while turning slightly. The arm leads; sleeve, loose hem and hair respond independently and settle after the body stops, respecting attachment and contact.

QA: Kiểm thời điểm onset/settle theo lớp nếu nhìn được; không morph, xuyên, đồng cứng.

## T08 — Bối cảnh chân thực
Dữ liệu: Ảnh bối cảnh có quyền, sơ đồ vật thể

A: Pose naturally in the reference room with a fixed camera.

B: Pose naturally in the reference room with a fixed camera. Keep stable landmarks, room geometry, props and depth ordering fixed across the shot.

QA: Không teleport, drift hình học, vật thể đổi; kiểm cả rìa.

## T09 — Ánh sáng bóng đổ
Dữ liệu: Ảnh SKU và môi trường, hướng sáng xác minh

A: Turn slightly under soft light.

B: Turn slightly under soft light. Keep the light source fixed; contact shadows and highlights respond consistently to the turn.

QA: Hướng bóng, màu SKU, reflection/highlight không nhấp nháy bất thường.

## T10 — Gương và phản chiếu
Dữ liệu: Ảnh gương/sàn và góc camera có quyền

A: The model shifts pose beside a mirror.

B: The model shifts pose beside a mirror. Keep the mirror plane and camera fixed; the reflection matches the same outfit, pose and occlusion with correct mirrored geometry.

QA: Không thừa người, sai pose/SKU/geometry; không kết luận 3D thiếu hiệu chuẩn.

## T11 — Hậu cảnh tò mò
Dữ liệu: Ảnh SKU, môi trường, đạo cụ và actor được phép

A: The model displays the outfit in a quiet room.

B: The model displays the outfit in a quiet room. One background actor quietly places a decorative object and exits behind the model; keep the outfit visible and preserve object state.

QA: So sánh A/B; không che SKU, có nguyên nhân/kết quả; retention cần analytics thật.

## T12 — Hai nhân vật
Dữ liệu: Hai reference có quyền, blocking và contact

A: Two people walk side by side and smile.

B: Two people walk side by side and smile. Use independent gait and arm timelines; preserve relative spacing, identities and natural interaction without forced identical motion.

QA: Kiểm ID, khoảng cách, contact, occlusion; không đổi vai hoặc nhập người.

## T13 — Foley/ASMR
Dữ liệu: Sản phẩm thật, file âm có quyền hoặc tự thu

A: A hand gently lifts and releases a hanging garment.

B: A hand gently lifts and releases a hanging garment. Align subtle fabric rustle with actual contact and release; keep room tone consistent and avoid unrelated effects.

QA: Đối chiếu âm–hình theo timestamp; không clip, sai vật liệu hoặc nhạc rò.

## T14 — Đồng bộ âm hình
Dữ liệu: Master audio hợp lệ và cue sheet

A: Open a package with one clear hand action.

B: Open a package with one clear hand action. Place the audible rustle at the visible contact; keep other layers unchanged.

QA: Đo onset/contact delta; mục tiêu ±2 frame tại 30fps nếu đủ coverage.

## T15 — Nối nhiều clip
Dữ liệu: 3 clip 8s hoặc cấu hình được xác minh, reference/handoff thật

A: Continue the same action in the next clip.

B: Continue the same action in the next clip. Start from the verified previous end state, including pose, direction, velocity, garment folds, framing and light; do not reset.

QA: QA ±1s từng seam; đúng EDL và trạng thái; synthetic EDL chỉ kiểm pipeline.

## T16 — Master nhạc 24–30s
Dữ liệu: Master track thật có quyền và beat map, 3/4 clip theo EDL

A: Create the visual sequence with the planned actions.

B: Create the visual sequence with the planned actions. Use a single unchanged master audio on the final edit, preserving global beat phase; mute unrelated native music.

QA: Đo MP4 cuối, 720/900 frame nếu CFR30, một master liên tục, cue và seam đạt ngưỡng.

## T17 — Product-only Fashion
Dữ liệu: Ảnh SKU và móc, góc trước/sau xác minh

A: A hand presents a cardigan on a hanger.

B: A hand presents a cardigan on a hanger. Support the garment from below, lift gently, release naturally, keep hanger and button count stable, then show a verified detail.

QA: Không đổi form/cúc, tay lỗi, xuyên vải; kiểm contact và giữ product rõ.

## T18 — Biến thể sản phẩm
Dữ liệu: Ảnh riêng từng SKU/VARIANT_ID có quyền

A: Show the available colors in successive shots.

B: Show the available colors in successive shots. Use each verified variant reference in its own shot; transition by an intentional cut, never morph one product into another.

QA: Mỗi variant đúng màu/cấu trúc riêng, không chuyển chi tiết sang SKU khác.

## T19 — Giảm lỗi tạo sinh
Dữ liệu: Ảnh người mẫu, SKU và bối cảnh có quyền

A: Show the garment with a slight turn and one hand gesture.

B: Show the garment with a slight turn and one hand gesture. Simplify to one primary action at a time with a stable camera; preserve hands, feet, garment and background continuity.

QA: So sánh lỗi A/B theo timestamp, không che critical bằng điểm tổng.

## T20 — Fashion Affiliate hoàn chỉnh
Dữ liệu: SKU, claim ledger, nhạc có quyền, mục tiêu, giá/CTA xác minh

A: Present the verified outfit and finish with a clear product view.

B: Present the verified outfit and finish with a clear product view. Sequence hook, readable product view, verified details and a factual CTA; preserve SKU and avoid unverified experience or claims.

QA: Hard gate product truth, continuity, rights, disclosure, audio; hiệu suất riêng theo CTR/orders.

## T21 — Choreography reuse across garments (tool-neutral, chưa render)
A: Perform the specified hand gestures while preserving the reference outfit.

B: Perform the specified hand gestures while preserving the reference outfit. Use the provided timestamped cue sheet.

Cue: Cue demo 0s tay gần miệng; 1s tay gần mặt; 1.5s mở tay; 2.5s ngón trỏ lên; 3.5s lòng bàn tay trên/dưới; 4–4.5s chỉ mặt; 5.5s tay dựng. Mẫu tham khảo không phải beat map.

QA: Giữ chi tiết SKU; tất cả cue xuất hiện đúng thứ tự; sai số cue mục tiêu <=0.15s khi đo được; không lỗi tay/che khuất nghiêm trọng. Ngưỡng thử nghiệm do thiết kế, chưa xác minh.
