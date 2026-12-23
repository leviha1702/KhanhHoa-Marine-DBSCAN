# Kiểm thử 7 tầng - Vòng 3 (Bước 12)

> Ngày: 2026-12-21 đến 2026-12-23 · Kết quả vòng: **ĐẠT CÓ ĐIỀU KIỆN** (cập nhật 2026-12-23): mọi cổng tự động đạt; Lighthouse mobile 2 trang (R2-06) người dùng chọn không sửa; heap-10 đạt 3/3 theo điều kiện so đỉnh người dùng chốt; còn 1 lỗi Cao (R2-01) chờ TLS 🔑 · Vòng trước: [vòng 2](2026-12-20-kiem-thu-7-tang-vong-2.md).
>
> Môi trường:
> - Dev: `http://localhost:8888`.
> - Prod-thử: `http://localhost:8090` (`-p khdb-prod`). Dựng lại ngày 22/12 bằng `make prod-up` từ cây làm việc, sau đó dựng lại riêng `nginx` khi sửa BUG-R3-17.
>
> Mã được kiểm gồm:
> - Backend `41e7f6e`, Frontend `82eb8ea`, INfra `97e9cc4`.
> - Các bản sửa BUG-R2 và BUG-R3 chưa commit (phần kiểm thử giữ local).
>
> Kỹ năng áp dụng: `qa-testing`, `unit-tests` + `unit-tests-rules`.

## 1. Cách chạy

| Agent | Tầng | Môi trường riêng | Test mới vòng 3 |
|---|---|---|---|
| A1 | 1 Source + 2 Integration | CSDL `khdb_test_a1`, đĩa s3 giả riêng | Backend `tests/a1/A1R3FixesAndDeleteTest.php` (11 test); Frontend `tests/a1/a1-r3-*.test.tsx` |
| A2 | 3 Business + 4 E2E | CSDL `khdb_test_a2`, Dev 8888, dữ liệu `a2-*` | Backend `tests/a2/RoundThreeRulesTest.php`; Frontend `tests/a2/a2-r3-*.spec.ts` (vòng đời vùng, phiên, 5 request song song) |
| A3 | Cổng trình duyệt | Prod-thử 8090 | Frontend `tests/a3/r3-new.gate.ts` (N11, N12, N13, R2-05, R2-07, R2-13, R2-20) |
| A4 | Bảo mật (chỉ đọc) | Chỉ GET/HEAD, không gửi request tấn công | - |
| A5 | Hiệu năng + độ tin cậy | CSDL `khdb_test_a5` | Backend `tests/a5/Round3ReliabilityTest.php`, `Round3DeletePerfTest.php` |

**Agent chính chạy riêng** (sau khi 5 agent xong, từng việc một trên 8090):
- tái hiện mọi lỗi của agent, sửa theo vòng lặp Bước 10 (test đỏ trước), chạy lại toàn bộ test
- ZAP baseline
- cổng trình duyệt ×3 sau khi sửa
- Lighthouse ×3
- k6, giới hạn 600 lần/phút, khóa tài khoản và thời gian đăng nhập
- chaos ×2, khôi phục bản sao lưu

Một lỗi chỉ được tính khi tái hiện 2 lần từ trạng thái sạch **và agent chính tự chạy lại được**. Mọi lỗi ở mục 4 đã qua điều kiện này (lỗi cấu hình của A4: đọc tệp thật và header thật; A4-R3-01, A4-R3-05: curl 2/2).

Các lựa chọn của vòng (đổi được sau):
- Đã chọn: xóa lô đã hủy khi còn lần chạy đang chạy trả **409** (A1 mong 409, A5 mong 200), vì khớp luật có sẵn của `RunController::destroy`. 4 test A5 viết lại theo luật 409, giữ đúng điều chúng kiểm (không còn khóa Redis mồ côi, job không lỗi, không gửi thông báo về lô đã xóa).
- Đã chọn: chống tạo trùng khi gửi song song bằng khóa Redis (`run:create:{md5(tham số)}`, `batch:create:user:{id}`, `network:create:{vùng}:{tham số}`; chờ tối đa 5 s, quá thì 409), vì "ghi rồi kiểm lại" của vòng 2 vẫn hở khi 2 request cùng commit (BUG-R3-01, R3-02).
- Đã chọn: chạy cổng trình duyệt với **1 worker**, giữ nguyên giới hạn 600 lần/phút, vì 3 worker dùng chung tài khoản researcher vượt giới hạn theo user (429 ở `/auth/session`). Đây là tải kiểm thử, không phải hành vi người dùng thật. Lúc chạy 3 worker, bản sửa BUG-R3-17 hiện đúng thông báo "máy chủ đang bận".

Test cũ đổi theo luật mới, không nới điều kiện:
- Luật N-05 / A4-R3-05 (người dùng chốt 21/12: dữ liệu vùng chưa công bố không công khai): `ComparisonTest`, `PublicationTest` (sau khi hủy công bố), `tests/a2/RoundThreeRulesTest.php:101` đổi từ "200 rỗng" sang **404**, giống id không tồn tại.
- `tests/unit/colors.test.ts` đổi theo bảng màu của commit `fa2c39d` (phiên khác).
- Cách đo heap (người dùng chốt (a): chỉ tính đối tượng ứng dụng và DOM). `tests/a3/heap-measure.ts` lấy mẫu sau khi gom rác, chờ số đo ổn định (3-10 lần, cách 300 ms) và tắt `HeapProfiler` sau khi chụp ảnh heap (ảnh chụp làm số nút DOM nhảy lên mức 3588). Ngưỡng 110% giữ nguyên.

Sự cố môi trường (không tính lỗi):
- Máy ngủ hoặc khởi động lại nhiều lần. Lần khởi động lại 21/12 xóa sạch scratchpad (báo cáo agent khôi phục từ bản ghi hội thoại; báo cáo ZAP và Lighthouse của A3 chỉ còn số tóm tắt). Một lượt cổng 1 worker hỏng vì máy ngủ khoảng 10 giờ, phiên trong `storageState` hết hạn; đã chạy lại.
- E2E A2 F4.7 cần lần chạy của người khác: tạo lần chạy 1022 (admin, baseline, vùng 36) trên Dev. Lượt chạy đỏ của test N13 tạo vùng thật 63 trên Dev; đã xóa mềm.

## 2. Bản đồ phủ (thêm so với vòng 2)

| Nhóm | Thêm ở vòng 3 |
|---|---|
| F1 | `/auth/session` sau khi phiên bị thu hồi; `/auth/session` trả 429/5xx; phiên cookie sau khóa→mở khóa, xóa→khôi phục (E2E thật) |
| F2, N11, N13 | Vùng xóa mềm: mọi API nhận việc mới qua id phiên bản dữ liệu; khai báo vùng có bản đồ, vẽ khung, mặt nạ đất liền (1280/360, bàn phím, chuột) |
| F3, F4, N12 | 5 request **song song thật** (`POST /runs`, `/regions/{id}/networks`, `/batches`); xóa lô / mạng lưới / phản hồi / báo cáo / thông báo / vùng; đan xen xóa với job đang chạy; xóa lô 240 lần chạy |
| F6 | So sánh công khai của vùng chưa công bố; CSP trên 24 màn hình |
| Toàn hệ thống | API thiếu `Accept`; `.gitignore` của artifacts Playwright; quyền tài khoản MinIO ứng dụng; digest image |

## 3. Kết quả theo cổng của vòng

Số liệu là của lượt cuối sau khi sửa lỗi (agent chính, 22-23/12), trừ dòng ghi rõ agent.

| Cổng | Ngưỡng | Kết quả vòng 3 | Đạt |
|---|---|---|---|
| Phủ mã mới (dòng `git diff` chưa commit) | ≥ 90% dòng | Backend **98,2%** (165/168; thiếu `RunController.php:149`, `BuildNetworkJob.php:32`, `RunDbscanJob.php:75`); Frontend **93,0%** (80/86) | ✅ |
| PHPUnit | xanh | Bộ chính 187/187, `tests/a1` 250/250, `tests/a2` 118/118, `tests/a5` 86/86 | ✅ |
| Vitest / tsc / Pint | xanh / 0 / sạch | Bộ chính 79/79, `tests/a1` 79/79; tsc 0; Pint sạch (vòng 2: Vitest 78/79, Pint 4 tệp lỗi) | ✅ |
| E2E Chromium `--repeat-each=3 --retries=0 --fail-on-flaky-tests` | xanh, 0 flaky | **165/165**, 0 flaky (vòng 2: 150/159) | ✅ |
| E2E Firefox, WebKit, mobile ×3 | xanh | 36/36 | ✅ |
| E2E A2 ×3 (gồm 5 request song song thật, phiên cookie) | xanh | 57/60 lượt đầu (F4.7 thiếu lần chạy của người khác); thêm dữ liệu rồi F4.7 ×3 đạt, tính chung **60/60** (vòng 2: 23/36) | ✅ |
| Cổng trình duyệt ×3 (`--workers=1`) | xanh | **1052/1053**; trượt 1: `heap-10` tuyến công khai (mục 6). Sau N14 (23/12): 352/353, trượt đúng heap-10 cách so cũ. Sau khi đổi sang so đỉnh: `heap-10` ×3 lượt, 3 tuyến, **9/9** | ✅ |
| Console / Network | 0 lỗi | 0 lỗi ở 24 màn hình ×3 và màn hình mới N11, N12, N13 | ✅ |
| Lighthouse mobile (3 lần) | ≥ 90 | `/` **78**, `/so-sanh-ban-do` **77** (BUG-R2-06); `/so-sanh` 91-92, `/dang-nhap` 92-93; `/app/lan-chay` ≥ 90 (A3). Khả năng tiếp cận 100, SEO 100, thực hành tốt 96-100 | ❌ |
| Lighthouse desktop (3 lần) | ≥ 90 | `/` 91-96, `/so-sanh-ban-do` 93-94, `/so-sanh` 99, `/dang-nhap` 100 | ✅ |
| LCP / CLS / INP thật (web-vitals, không giả lập mạng, A3) | ≤ 2,5 s / 0,1 / 200 ms | LCP lớn nhất 1,69 s, CLS lớn nhất 0,080, INP lớn nhất 64 ms | ✅ |
| LCP Lighthouse mobile (giả lập 4G chậm) | ≤ 2,5 s | `/` 4,8 s, `/so-sanh-ban-do` 4,8-5,4 s (ô nền máy chủ ngoài); `/so-sanh` 3,0 s, `/dang-nhap` 2,85 s | ❌ |
| axe serious/critical | 0 | 0 (BUG-R2-04 hết) | ✅ |
| Bàn phím | đạt | 24 màn hình ×3, N12 6 trang, N13 (4 ô tọa độ thay cho kéo góc) | ✅ |
| 320 / 360 / 768 / 1280 không cuộn ngang | đạt | Đạt sau khi sửa BUG-R3-03 | ✅ |
| Heap không tăng mãi (cách đo (a), so đỉnh (b)) | ≤ 110% | Số nút DOM có trần, không tăng qua 10 vòng. Người dùng chốt 23/12: đỉnh vòng 6-10 ≤ 110% đỉnh vòng 2-5 (thay cho so trung bình); `heap-10` 9/9 | ✅ |
| API p95 < 500 ms, lỗi < 1% (k6 20 VU × 2 phút, 8090) | đạt | 94.869 request, lỗi **0%**; p95 chung 40 ms, cần đăng nhập 50 ms, công khai 33 ms; tối đa 280 ms | ✅ |
| p95 từng route mới (A5, dữ liệu cỡ thật) | < 500 ms | Mọi route đạt; xóa lô lớn nhất (240 lần chạy, 258.240 nhãn) 302-435 ms | ✅ |
| Giới hạn chung 600/phút | 429 khi vượt | 620 request: 600 × 200 + 20 × 429, rồi 601 + 19 (lượt chạy qua ranh giới cửa sổ); 429 có `Retry-After`, `X-RateLimit-*` (R2-16); `/health` 60/phút/IP | ✅ |
| ZAP baseline (8090) | 0 FAIL | **0 FAIL**, 5 WARN (Suspicious Comments, Storable, CSP `style-src 'unsafe-inline'`, Modern Web App, COEP), 63 PASS (vòng 2: 6 WARN) | ✅ |
| `npm audit --audit-level=high` / `composer audit` | sạch | 0 / 0 (A4) | ✅ |
| Quét secret (gitleaks, trufflehog, semgrep) | 0 | 0 trong lịch sử 4 repo; semgrep 1 báo nhầm (A4) | ✅ |
| Restore vào CSDL riêng | khớp số dòng | 18/18 bảng khớp số dòng và checksum; Redis 987 khóa khớp; MinIO 32/32; bản sao lưu mới 700/600 | ✅ |
| Migration lên/xuống (`khdb_test_a5`) | schema khớp | Đạt 3 lần (A5) | ✅ |
| Chaos 8090 ×2 | tự hồi phục | Hồi phục ≤ 1 s cả 2 lần. Redis tắt: công khai 200, API cần đăng nhập **503** (R2-19 hết), `/health` 503. MinIO tắt: chỉ `/health` 503, lần chạy tạo trong lúc tắt xong. Worker tắt: lần chạy xong sau khi bật lại | ✅ |
| Khóa tài khoản, dò email | không phân biệt được | Mã, thông báo **và thời gian** giống nhau: sai mật khẩu ~172 ms với cả email có và không có tài khoản, 2/2 lượt (vòng 2: 175 và 345 ms); lần 5 cùng 429 "khóa tạm 15 phút" | ✅ |
| Thiếu `Accept` ở API cần đăng nhập | 401 | 401 ×2 (vòng 3 trước khi sửa: 500) | ✅ |

## 4. Lỗi vòng 3

Mức: Cao · Trung bình · Thấp. Mã agent ghi trong ngoặc. Mọi lỗi đã có test tái hiện (đỏ trước khi sửa, xanh sau khi sửa), trừ dòng ghi "để sau".

| Mã | Mức | Lỗi | Vị trí | Trạng thái |
|---|---|---|---|---|
| BUG-R3-01 (A2-1) | Trung bình | 5 `POST /runs` trùng tham số gửi song song: có lúc tạo 2 lần chạy hoặc trả id lần chạy đã tự xóa (404) | Backend `RunController.php`, `RunParams.php::inProgress` | ✅ khóa Redis + dùng lại bản cũ nhất; E2E 5 request song song ×3 |
| BUG-R3-02 (A2-2, A5-6) | Trung bình | 5 `POST /regions/{id}/networks` song song tạo 2 mạng lưới (trạng thái "đang dựng" ghi sau bước kiểm lại) | Backend `NetworkController.php::store` | ✅ khóa Redis theo vùng + tham số; E2E ×3 |
| BUG-R3-03 (A3-1) | Trung bình | `/app/thong-bao` ở 360 px: dòng thông báo không xuống dòng, nút xóa ra ngoài khung (WCAG 1.4.10) | Frontend `NotificationsPage.tsx` | ✅ E2E đỏ trước, xanh 3/3 |
| BUG-R3-04 (A1-1, A1-2, A2-3, A5-7, A4-R3-03) | Thấp | Vùng xóa mềm vẫn nhận `POST /runs`, `/batches`, công bố, `PATCH` phiên bản, k-distance qua id phiên bản dữ liệu | Backend `RunController`, `BatchController`, `PublicationController`, `DatasetVersionController`, `KDistanceController` | ✅ 404 "Vùng của phiên bản dữ liệu đã bị xóa" |
| BUG-R3-05 (A1-3, A5-1) | Thấp | Xóa được lô đã hủy khi còn lần chạy đang chạy; job ghi nhãn cho lần chạy đã xóa | Backend `BatchController::destroy`, `RunDbscanJob` | ✅ 409; job dừng êm nếu lần chạy đã mất |
| BUG-R3-06 (A5-2) | Thấp | Xóa lô để lại khóa Redis không hết hạn (`batch:{id}:done/failed/notified`) | Backend `BatchController::destroy` | ✅ |
| BUG-R3-07 (A5-3) | Thấp | `FinalizeBatchJob` gửi thông báo về lô vừa bị xóa | Backend `FinalizeBatchJob.php` | ✅ |
| BUG-R3-08 (A5-4) | Thấp | `POST /runs` trả 500 khi mạng lưới bị xóa giữa bước kiểm và lúc ghi | Backend `RunController::createOrReuse` | ✅ 422 |
| BUG-R3-09 (A5-5) | Thấp | `DELETE /networks/{id}` trả 200 khi lần chạy mới chen giữa bước đếm và lúc xóa | Backend `NetworkController::destroy` | ✅ xóa có điều kiện trong một câu, 409 |
| BUG-R3-10 (A5-8) | Thấp | Dựng mạng lưới của vùng vừa xóa mềm hiện nguyên lỗi PHP trên giao diện | Backend `BuildNetworkJob.php` | ✅ báo "Vùng của mạng lưới đã bị xóa" |
| BUG-R3-11 (A2-4, A4-R3-14) | Thấp | Bấm lưu khi mặt nạ đất liền chưa tải xong vẫn lưu được khung trên đất; API không kiểm khung | Frontend `RegionsPage.tsx`; Backend `RegionController::validated` | 🟡 phía client ✅ (E2E đỏ trước, xanh 3/3); phía API để sau |
| BUG-R3-12 (A2-5, A4-R3-12) | Thấp | `GET /auth/session` báo `authenticated: true` cho phiên đã bị thu hồi | Backend `AuthController::session` | ✅ E2E phiên ×3 |
| BUG-R3-13 (A4-R3-05) | Thấp | So sánh công khai: vùng chưa công bố trả 200 rỗng, id không tồn tại 404, nên dò được id | Backend `ComparisonController::publicComparison` | ✅ cùng 404 |
| BUG-R3-14 (A4-R3-01) | Thấp | API cần đăng nhập gọi thiếu `Accept: application/json` trả 500 (`Route [login] not defined`), mỗi lần ghi một dòng ERROR | Backend `bootstrap/app.php` | ✅ 401 JSON (curl 8090 ×2) |
| BUG-R3-15 (A4-R3-11) | Thấp | Mốc thu hồi phiên và cờ bắt đổi mật khẩu nằm trong cache Redis; mất cache thì R2-03, R2-12 quay lại | Backend `User.php` | ⬜ để sau (chuyển sang cột CSDL, cần migration) |
| BUG-R3-16 (A4-R3-06) | Thấp | `test-results/` của Frontend (cookie phiên Playwright) chưa trong `.gitignore` | Frontend `.gitignore` | ✅ (người dùng đồng ý 21/12) |
| BUG-R3-17 (N-R3-A3-01, agent chính tái hiện 6 lần) | Thấp | `/auth/session` trả 429 hoặc 5xx thì giao diện coi là chưa đăng nhập, đá về trang Đăng nhập | Frontend `AuthContext.tsx` | ✅ thử lại 2 lần, rồi báo "máy chủ đang bận" kèm nút Thử lại; Vitest đỏ trước, xanh 3/3 |
| BUG-R3-18 (A4-R3-09) | Thấp | Route l5-swagger (`api/documentation`, `docs`) còn đăng ký trong app Prod; Nginx hiện không chuyển tới | Backend `config/l5-swagger.php` | ✅ local 2026-12-23 (PHPUnit đỏ trước, xanh 3/3; Prod 0 route 2/2) |
| BUG-R3-19 (A4-R3-10) | Thấp | CORS `Access-Control-Allow-Origin: *`; không gửi kèm cookie nên không đọc chéo được dữ liệu cần phiên | Backend `config/cors.php` (mới) | ✅ local 2026-12-23 (PHPUnit đỏ trước, xanh 3/3; header thật Dev, Prod 2/2) |
| BUG-R3-20 (A4-R3-13) | Thấp | `.env` Dev của Backend và INfra quyền 644 (`.env.prod` 600) | Máy người dùng | ✅ 2026-12-23 `chmod 600` theo yêu cầu người dùng; Dev vẫn đọc được `.env` |

Phát hiện A4 không thành lỗi riêng:
- A4-R3-07: phần còn lại của BUG-R2-08 (3 bản sao lưu cũ bên trong vẫn 755; chưa mã hóa).
- A4-R3-08: phần Dev của BUG-R2-09 (container MinIO Dev chưa tạo lại theo digest).
- A4-R3-02, A4-R3-04: mới đọc mã, chuyển sang mục 6.
- A4-R3-15 (thông tin): CSP `style-src 'unsafe-inline'` cần cho React/Leaflet; `script-src 'self'` chặt.

## 5. Trạng thái lỗi vòng 2 sau vòng 3

| Mã | Kết quả | Bằng chứng |
|---|---|---|
| R2-01 | ⬜ còn (Cao khi Prod ra internet) | Cookie không `Secure`, không HSTS; chờ TLS 🔑 |
| R2-02 | ✅ hết | Thời gian đăng nhập sai ~172 ms với cả hai loại email, 2/2 lượt |
| R2-03, R2-12 | ✅ hết | E2E phiên ×3 (A2 + agent chính); còn BUG-R3-15 |
| R2-04, R2-05, R2-07, R2-13, R2-20, R2-23, R2-25 | ✅ hết | Cổng A3 ×3 |
| R2-06 | ~~🟡 còn~~ bỏ | Mobile `/` 78, `/so-sanh-ban-do` 77 (A3: 73, 75); LCP là ô nền từ máy chủ ngoài. Người dùng chọn 23/12 không thêm proxy cache ô nền, chấp nhận điểm hiện tại |
| R2-08 | 🟡 | Bản mới 700/600; bản cũ 755; chưa mã hóa |
| R2-09 | ✅ Prod / 🟡 Dev | Digest ghim; MinIO Dev chưa tạo lại |
| R2-10, R2-11, R2-14, R2-17, R2-18, R2-21, R2-22, R2-24, R2-26 | ✅ hết | Test A1/A2/A5; R2-11: 60/phút/IP, chỉ đọc; R2-26: 404 (còn kẽ hở đã sửa ở R3-13) |
| R2-15 | ✅ hết | Sửa lại ở R3-01, R3-02; E2E 5 request song song ×3 không còn bản trùng |
| R2-16 | ✅ hết | 429 có `Retry-After: 59`, `X-RateLimit-Limit/Remaining/Reset` (curl 8090) |
| R2-19 | ✅ hết | Chaos ×2: Redis tắt thì API cần đăng nhập 503 |

## 6. Nghi vấn và việc cần chốt

- **Đã chốt 2026-12-23: người dùng chọn so đỉnh.** (Trước đó: cần người dùng chốt - điều kiện cổng heap-10.) Số nút DOM ở tuyến công khai và researcher nhảy giữa vài mức cố định (công khai 500 / 789 / 1754; researcher 1430 / 2614 / 3588) tùy màn hình đang mở lúc lấy mẫu. Đỉnh đạt từ vòng 1 và không vượt qua trong 10 vòng, tức không tăng mãi. Điều kiện hiện tại "trung bình 4 vòng cuối ≤ 110% trung bình vòng 3-6" lúc đạt lúc trượt theo mức rơi vào mẫu. Hai lựa chọn: (a) giữ điều kiện, ghi 🟡; (b) đổi sang "đỉnh nửa sau ≤ 110% đỉnh nửa đầu". Chưa đổi điều kiện.
- N-R3-01 (A5): xóa lô lớn nhất (240 lần chạy, 258.240 nhãn) mất 302-435 ms trong một giao dịch, gap lock chặn job ghi nhãn của lần chạy mới hơn khoảng 0,4 s. Dưới ngưỡng 500 ms nhưng sát.
- N-R3-02 (A2): vùng chỉ công bố baseline, lớp mặc định là cụm DBSCAN cải tiến → `clusters?method=network` 404 và lỗi Console (giao diện vẫn báo "Chưa có kết quả được công bố"). Gặp 1/1.
- N-R3-03 (A2): lỗi job tải Copernicus hiện nguyên dòng lệnh, lộ đường dẫn máy chủ (`/opt/copernicus/bin/python`, `/var/www/html/python/...`). Gặp 1 lần.
- N-R3-04 (A3): nút xóa từng thông báo xóa ngay, không hỏi lại (các nút xóa N12 khác có hộp thoại). Có thể là chủ ý.
- N-R3-05 (A3): `heading-order` (moderate) ở bảng chi tiết bản đồ `/`; CLS `/app/on-dinh` 0,080 (1/3 lần).
- N-R3-06 (A2): trang Báo cáo hiện nút xóa khi báo cáo `running` nhưng API trả 409; thông báo `feedback_handled` có link null.
- N-R3-08 (A4-R3-02 = N-R2-06): Laravel tin `X-Forwarded-Proto`, Nginx chưa ghi đè `HTTP_X_FORWARDED_PROTO` (đọc mã, chưa gửi header giả theo luật).
- N-R3-09 (A4-R3-04, N-4 của A1): xóa lô có thể xóa lần chạy mà người khác nhận qua "dùng lại" ở `POST /runs` đơn; giữa bước đếm `is_published` và lúc xóa không khóa dòng (đọc mã).
- N-R3-07 (A1): bộ PHPUnit chính dùng chung thư mục đĩa s3 giả và chưa ghim `KHDB_FEEDBACK_PER_HOUR` trong `phpunit.xml` gốc, nên chạy song song với bộ khác thì đỏ. `tests/a1/phpunit.xml` đã ghim.
- Còn từ vòng 2: N-R2-01..05, N-R2-07..10 (A4 xác nhận còn, mục 5 báo cáo A4).

## 7. Chưa kiểm

- **Trình duyệt:** cổng trình duyệt trên Firefox/WebKit mới chỉ tải trang 1 lần (không thao tác, không bàn phím, không web-vitals). Lighthouse cho các trang `/app/*` ngoài `/app/lan-chay`. Lighthouse khi chặn ô nền (đo riêng phần ứng dụng).
- **Thao tác ghi thật trên Prod-thử:** bấm xác nhận xóa ở N12, lưu vùng mới ở N13, nút Khôi phục N11 với vùng đã xóa thật, "Công bố lần đầu" qua giao diện.
- **Độ tin cậy:** job bị SIGKILL giữa chừng; timeout Python thật 100/120 s với tệp lớn; tải soak/spike (chỉ chạy tải vừa 20 VU × 2 phút); lô rất lớn ở vùng lớn hơn Khánh Hòa; `DELETE /feedbacks`, `/reports` với MinIO thật; `DELETE /batches` khi worker thật đang chạy job; `POST /batches` khi mạng lưới bị xóa giữa bước kiểm và lúc ghi; phiên cookie khi Redis mất (session driver của test là array).
- **Bảo mật:** CSP trên trang cần đăng nhập; xác minh chính sách MinIO bằng `mc admin` (cần root); header `X-Forwarded-*` giả; session fixation và CSRF bằng request ghi.
- **Công cụ chưa chạy** (chưa cài hoặc chưa có cấu hình): pip-audit, trivy, PHPStan/Larastan, ESLint, coverage.py cho `python/`.
- **Khác:** migration lên/xuống trên dữ liệu Prod; tải Copernicus thật trong kiểm thử; KT-TH-07 khi chạy thật.

## 8. Kết luận vòng 3

**1 lỗi Cao còn mở** (BUG-R2-01: Prod chỉ có HTTP, cookie không `Secure`, không HSTS; chỉ thành rủi ro thật khi Prod ra internet, cần tên miền và VPS 🔑). **0 lỗi Trung bình mới còn mở**: 3 lỗi Trung bình của vòng 3 (R3-01, R3-02, R3-03) đã sửa và kiểm lại. **3 lỗi để sau**: R2-08 phần mã hóa, R3-11 phía API, R3-15. R2-06 người dùng chọn không sửa. 18/20 lỗi vòng 3 đã sửa (R3-18, R3-19 sửa ở local, R3-20 `chmod 600`, cùng ngày 23/12). 22/26 lỗi vòng 2 đã hết; còn R2-01, R2-06, phần mã hóa của R2-08 và phần Dev của R2-09.

Đã kiểm: 7 tầng; 24 màn hình và màn hình mới N11, N12, N13; 5 trình duyệt E2E; 5 request song song thật; tải; ZAP; audit; secret; restore; migration; chaos ×2; khóa tài khoản và thời gian đăng nhập; giới hạn tần suất. Chưa kiểm: mục 7.

Các cổng của vòng đạt: phủ mã mới ≥ 90%, `--repeat-each=3 --fail-on-flaky-tests` xanh, p95 < 500 ms và lỗi 0%, ZAP 0 FAIL, `npm audit` sạch, restore khớp số dòng, đủ 3 vòng. Cổng heap-10 đạt 9/9 sau khi người dùng chốt so đỉnh (23/12). **Không đạt và người dùng chấp nhận:** Lighthouse mobile ≥ 90 ở `/` và `/so-sanh-ban-do` (R2-06, 76-78).

Đề xuất việc tiếp theo (chưa triển khai):
1. ~~Chốt điều kiện heap-10~~ xong 23/12 (so đỉnh, 9/9).
2. ~~Sửa R2-06 bằng proxy cache ô nền~~ (bỏ, 2026-12-23: người dùng chọn không sửa).
3. ~~Sửa R3-18, R3-19, R3-20~~ xong 23/12.
4. Chuyển sang Bước 13 (bảo mật). Sau đó Commit theo luật hiện hành (phần kiểm thử giữ local), sau đó R2-01 cùng lúc triển khai TLS/VPS 🔑.
