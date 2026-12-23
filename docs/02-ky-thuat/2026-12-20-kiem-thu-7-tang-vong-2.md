# Kiểm thử 7 tầng - Vòng 2 (Bước 12)

> Ngày: 2026-12-20 · Kết quả vòng: **KHÔNG ĐẠT** (1 lỗi Cao còn mở; E2E, cổng trình duyệt, Lighthouse mobile, Vitest chưa xanh) · Vòng trước: [vòng 1](2026-12-18-kiem-thu-7-tang-vong-1.md) · Vòng tiếp theo: vòng 3 sau khi sửa lỗi BUG-R2-xx theo vòng lặp Bước 10.
>
> Môi trường:
> - Dev: `http://localhost:8888`.
> - Prod-thử: `http://localhost:8090` (`-p khdb-prod`), dựng lại ngày 20/12 từ cây làm việc bằng `make prod-up`. Lần dựng này chạy thêm migration N10 `users.deleted_at`.
>
> Mã được kiểm gồm:
> - Backend `06e3796`, Frontend `ca78fa7`, INfra `97e9cc4`.
> - Các bản sửa BUG-R1-01..24 chưa commit (phần kiểm thử giữ local).
>
> Kỹ năng áp dụng: `qa-testing`, `unit-tests` + `unit-tests-rules`. Lần đầu có trace hiệu năng bằng chrome-devtools MCP.

## 1. Cách chạy

| Agent | Tầng | Môi trường riêng | Test mới vòng 2 |
|---|---|---|---|
| A1 | 1 Source + 2 Integration | CSDL `khdb_test_a1` | Backend `tests/a1/A1R2*.php`, 2 test Python; Frontend `tests/a1/a1-scrollable-regions.test.tsx`, `a1-bug-r2-scrollable-author-attrs.test.tsx` |
| A2 | 3 Business + 4 E2E | CSDL `khdb_test_a2`, Dev 8888, dữ liệu `a2-*` | Backend `tests/a2/RoundTwoRulesTest.php` (8 test); Frontend `tests/a2/a2-n10-soft-delete.spec.ts` (4 test) |
| A3 | Cổng trình duyệt | Prod-thử 8090 | Frontend `tests/a3/r1-fixes.gate.ts`, `heap-long.gate.ts` |
| A4 | Bảo mật (chỉ đọc) | Không gửi request tấn công | - |
| A5 | Hiệu năng + độ tin cậy | CSDL `khdb_test_a5` | Backend `tests/a5/LockTimeoutTest.php`, `RaceWindowTest.php`, `JobRetryTest.php`, `PythonTimeoutTest.php`, `ThrottleFailOpenTest.php` |

**Agent chính chạy riêng** (sau khi 5 agent xong, từng việc một trên 8090):
- ZAP baseline
- k6
- giới hạn 600 lần/phút
- khóa tài khoản và dò email
- chaos ×2
- khôi phục bản sao lưu
- tái hiện mọi lỗi của agent

Đã chọn: đo tải với giới hạn chung nâng tạm (`INfra/tests/a5/docker-compose.loadtest.yml`, chỉ container `app`), vì k6 gửi từ 1 IP nên sẽ gặp 429 ngay. Đo xong đã dựng lại app về mặc định 600 lần/phút, rồi kiểm 429 riêng (đổi được sau).

Một lỗi chỉ được tính khi tái hiện 2 lần từ trạng thái sạch **và agent chính tự chạy lại được**. Mọi lỗi ở mục 4 đã qua điều kiện này. Riêng các lỗi cấu hình của A4 được kiểm bằng header, quyền tệp và tệp compose thật.

## 2. Bản đồ phủ (thêm so với vòng 1)

| Nhóm | Thêm ở vòng 2 |
|---|---|
| F1 | N10 xóa mềm và khôi phục: API, giao diện, phiên đăng nhập. Khóa/mở khóa với phiên đang mở. Chặn API khi phải đổi mật khẩu (R1-03). Thời gian phản hồi khi đăng nhập sai |
| F2 | Dọn `.nc` (R1-20), timeout NetCDF (R1-19), phân loại lỗi 401/403 của Copernicus (R1-21), khóa tải Copernicus khi bấm 2 lần (N-11) |
| F3, F4 | Gửi 2 lần khi còn `queued`/`building` (R1-11, R1-16). Khoảng hở kiểm-rồi-tạo (N-12). Job chạy lại 2 lần. Hàng đợi lỗi (R1-09, R1-10) |
| F6 | Redis tắt vẫn mở được bản đồ công khai (R1-13), Lighthouse mobile kèm trace, tương phản, 320/360 px |
| Toàn hệ thống | Giới hạn chung 600 lần/phút (R1-12), 401 trước 403 (R1-15), robots.txt, header bảo mật, quyền bản sao lưu |

## 3. Kết quả theo cổng của vòng

| Cổng | Ngưỡng | Kết quả vòng 2 | Đạt |
|---|---|---|---|
| Phủ mã mới (bản sửa R1) | ≥ 90% dòng | 73,8% → **100%** (80/80) sau test A1; `useScrollableRegions.ts` 100% | ✅ |
| PHPUnit (`-c tests/a1/phpunit.xml`) | xanh | 183/183 trước test vòng 2; sau đó 214/216 (2 đỏ là test tái hiện BUG-R2) | ✅ |
| PHPUnit A2 / A5 | xanh | A2 109/109; A5 45/45 test vòng 1 (vòng 1: 36/45); 8 test tái hiện BUG-R2 đỏ đúng chủ đích | ✅ |
| Vitest | xanh | 78/79: `colors.test.ts` (của phiên khác, đã nhắn) | ❌ |
| tsc | 0 lỗi | 0 | ✅ |
| Pint (tệp đã sửa) | sạch | 4 tệp lỗi; 3 tệp là thứ tự `use App\Support\SafeCache` mới thêm | ❌ |
| E2E Chromium `--repeat-each=3 --retries=0 --fail-on-flaky-tests` | xanh, 0 flaky | 150/159, 0 flaky (vòng 1: 114/153). 2 test cũ (mục 5), 7 đỏ do giới hạn đăng nhập 30 lần/phút/IP khi lặp | ❌ |
| E2E Firefox, WebKit, mobile ×3 | xanh | **36/36** (vòng 1: 7/12) | ✅ |
| E2E A2 ×3 | xanh | 23/36 (BUG-R2-03, R2-12, R2-13 và giới hạn đăng nhập) | ❌ |
| Cổng trình duyệt 24 màn hình ×3 | xanh | 892/912, 21/24 màn hình đạt đủ 9 điều kiện; agent chính chạy lại ×2: 188/197, cùng lỗi | ❌ |
| Console / Network | 0 lỗi | 8090: 0 lỗi; Dev: 403 `unread-count` ở `/doi-mat-khau` (BUG-R2-13) | ❌ |
| Lighthouse mobile (trung vị) | ≥ 90 | `/dang-nhap`, `/so-sanh`, `/app` 93; `/` 78-79, `/so-sanh-ban-do` 77-78 (agent chính đo ×2) | ❌ |
| Lighthouse desktop | ≥ 90 | 92-94 (N-02 hết) | ✅ |
| LCP / CLS / INP | ≤ 2,5 s / 0,1 / 200 ms | LCP mobile 2,9-5,2 s; CLS nhật ký 0,19 ở 4/8 lần tải A3, 1/2 lần agent chính | ❌ |
| axe serious/critical | 0 | 0, trừ `/app/thong-bao` ở 360 px (`listitem` ×9, BUG-R2-04) | ❌ |
| 320 / 360 / 768 / 1280 không cuộn ngang | đạt | Đạt (R1-05 hết) | ✅ |
| Heap | không tăng mãi | DOM và listener phẳng qua 30 vòng; heap vượt ngưỡng 110% vì mã V8 biên dịch (+355 KB), đối tượng ứng dụng +1 KB. **Cần người dùng chốt cách đo** (mục 6) | ⚠️ |
| API p95 < 500 ms, lỗi < 1% (k6 20 VU, 2 phút, 8090) | đạt | 89.509 request; p95 đăng nhập 57,8 ms, công khai 38,6 ms; lỗi 0% | ✅ |
| Giới hạn chung 600/phút | 429 khi vượt | 620 request: 600 × 200 + 20 × 429, 2/2 lần; `/health` không bị giới hạn | ✅ |
| ZAP baseline (8090) | 0 FAIL | 0 FAIL, 6 WARN (CSP, Permissions-Policy, COEP, Storable, Suspicious Comments, Modern Web App), 62 PASS | ✅ |
| `npm audit --audit-level=high` | sạch | 0 | ✅ |
| `composer audit` | sạch | **0** (vòng 1: 8 cao) | ✅ |
| Quét secret (gitleaks, trufflehog, semgrep) | 0 | 0 trong lịch sử 4 repo và `dist/`; semgrep 8 báo nhầm | ✅ |
| Restore vào CSDL riêng | khớp số dòng | 18/18 bảng khớp số dòng và checksum; Redis 655 khóa khớp; MinIO 32/32 | ✅ |
| Migration lên/xuống (`khdb_test_a5`) | schema khớp | 10/10 migration (gồm `deleted_at`), 17 bảng, 2/2 lần | ✅ |
| Chaos 8090 ×2 | tự hồi phục | Hồi phục ≤ 1 s. Redis tắt: công khai **200** (R1-13 hết), `/health` 503, API cần đăng nhập **500** (BUG-R2-19). MinIO tắt: chỉ `/health` 503. Worker tắt: lần chạy xong sau khi bật lại | 🟡 |
| Khóa tài khoản, dò email | không phân biệt được | Mã và thông báo giống hệt (422 ×4, 429 ở lần 5); **thời gian khác**: ~175 ms và ~345 ms, 2/2 lần (BUG-R2-02) | ❌ |

## 4. Lỗi vòng 2

Mức: Cao · Trung bình · Thấp. Cột "Tái hiện": agent / agent chính.

| Mã | Mức | Lỗi | Vị trí | Tái hiện |
|---|---|---|---|---|
| BUG-R2-01 | **Cao** (khi Prod ra internet) | Prod chỉ HTTP; cookie phiên và `XSRF-TOKEN` không có `Secure`; không có HSTS. `architecture.md` §17 ghi "HSTS, CSP ở Nginx" nhưng cấu hình không có | INfra `nginx/prod/nginx.conf`, `docker-compose.prod.yml` | Đọc mã / header thật 2/2 |
| BUG-R2-02 | Trung bình | Vẫn dò được email qua thời gian: sai mật khẩu với email có tài khoản ~175 ms, không có tài khoản ~345 ms. `dummyHash()` dùng `static`, mà PHP-FPM không giữ biến qua request, nên mỗi lần gọi phải chạy `Hash::make` (bcrypt 2 lần). Bản sửa R1-14 chưa đủ | Backend `LoginService.php:79-84` | agent chính 2/2 (A4-06 đọc mã) |
| BUG-R2-03 | Trung bình | Xóa rồi khôi phục tài khoản thì phiên cookie cũ dùng lại được (`/auth/me` 200). Nghiệp vụ F1.4: "hủy mọi phiên" | Backend `UserController.php:166-167` | 2/2 · 2/2 |
| BUG-R2-04 | Trung bình | Bản sửa R1-07 gắn `role=region` lên `<ul class="table-wrap">`, nên axe báo `listitem` (serious) ×9 ở 360 px | Frontend `useScrollableRegions.ts:13-14`, `NotificationsPage.tsx:26` | 11/11 · 2/2 |
| BUG-R2-05 | Trung bình | Trang Công bố: nút tự khóa trong lúc gọi API nên mất focus; đóng hộp thoại 409 bằng Esc thì focus về `body` | Frontend `PublishPage.tsx:61`, `Button.tsx:13`, `Modal.tsx:16,31` | 7/8 · 2/2 |
| BUG-R2-06 | Trung bình | Phần còn lại của R1-08: Lighthouse mobile `/` 78, `/so-sanh-ban-do` 77; LCP là ô nền OSM, tải sau `index.js` → chunk trang → 4 API (trễ 2,9-3,1 s), không có `preconnect`, `index.css` chặn hiển thị | Frontend `index.html`, `GridMap.tsx` | ×3 · 2/2 |
| BUG-R2-07 | Trung bình | Không có header CSP, Permissions-Policy (ZAP WARN khớp) | INfra `nginx/prod/nginx.conf` | header thật 2/2 |
| BUG-R2-08 | Trung bình | Bản sao lưu quyền 644 (thư mục 755), không mã hóa | INfra `scripts/backup.sh` | `ls -l` bản 20/12 |
| BUG-R2-09 | Trung bình | Image bên thứ ba `pgsty/minio:latest`, `pgsty/mc:latest` không ghim phiên bản | INfra `docker-compose.prod.yml:94,110` | đọc tệp |
| BUG-R2-10 | Trung bình | App dùng tài khoản root MinIO (`AWS_ACCESS_KEY_ID: ${MINIO_ROOT_USER}`) | INfra `docker-compose.prod.yml:49` | đọc tệp |
| BUG-R2-11 | Trung bình | `/health` công khai, không giới hạn (bản sửa R1-12/13), mỗi lần gọi PUT + DELETE một object MinIO | Backend `routes/api.php:30`, `HealthController.php:25-26` | đọc mã · 600+ lần không 429 |
| BUG-R2-12 | Thấp | Khóa rồi mở khóa tài khoản: phiên chưa gửi request nào trong lúc bị khóa vẫn dùng được sau khi mở khóa | Backend `UserController.php:126-128` | 2/2 · 2/2 |
| BUG-R2-13 | Thấp | Đang bị bắt đổi mật khẩu: chuông thông báo gọi `notifications/unread-count` mỗi 5 s, nhận 403 (Backend chặn từ R1-03), gây lỗi Console | Frontend `PublicLayout.tsx:42-43`, `NotificationBell.tsx:17` | 3/3 · 2/2 |
| BUG-R2-14 | Thấp | Bấm tải Copernicus khi khóa vùng đang bị giữ: chờ ~4,8 s rồi **500** thay vì 409 (N-11) | Backend `CopernicusDownloadController.php:63` | 2/2 · 2/2 |
| BUG-R2-15 | Thấp | Kiểm-rồi-tạo không khóa: "mỗi người một lô", dùng lại lần chạy `queued` (R1-11), dùng lại mạng lưới `building` (R1-16); request chen vào giữa tạo bản trùng (N-12) | Backend `BatchController.php:74→108`, `RunController.php:113→118`, `NetworkController.php:43→48` | mô phỏng 2/2 · 2/2 |
| BUG-R2-16 | Thấp | Phản hồi 429 mất `Retry-After` và `X-RateLimit-*` (mọi route có giới hạn, kể cả đăng nhập) | Backend `bootstrap/app.php:76` | 2/2 · curl 2/2 |
| BUG-R2-17 | Thấp | `ImportDatasetJob` chạy lại thì `auto_network_id` trong trạng thái nhập thành null | Backend `ImportDatasetJob.php:49,54` | 2/2 · 2/2 |
| BUG-R2-18 | Thấp | Job lần chạy của lô bị giao 2 lần thì tiến độ lô đếm 2/2 khi mới xong 1/2 | Backend `RunDbscanJob.php:81` | 2/2 · 2/2 |
| BUG-R2-19 | Thấp | Redis tắt: API cần đăng nhập trả 500 (cờ đổi mật khẩu và phiên nằm ở Redis), nên trả 503 (liên quan KT-TH-09) | Backend `EnsureUserIsActive.php:35` → `User.php:64` | 2/2 · chaos 2/2 |
| BUG-R2-20 | Thấp | `useScrollableRegions` gỡ cả `role`/`aria-label` mà nó không gắn khi bảng hết tràn (`SkeletonRows` mất `role=status`) | Frontend `useScrollableRegions.ts:19-23` | 2/2 · 2/2 |
| BUG-R2-21 | Thấp | `SafeCache` coi lỗi MySQL ("Connection: mysql") là lỗi Redis: chạy truy vấn 2 lần, báo lỗi 2 lần | Backend `SafeCache.php:27-32,47-53` | 2/2 · 2/2 |
| BUG-R2-22 | Thấp | `download_copernicus.py` xếp "status 403." (403 ở cuối câu) vào `unknown` thay vì `credentials` | Backend `python/download_copernicus.py:30` | 2/2 · 2/2 |
| BUG-R2-23 | Thấp | Nút "Tải PNG bản đồ" bấm khi canvas chưa vẽ xong thì không làm gì, không báo (N-14) | Frontend `PngButton.tsx:13` | 5/5 · 2/2 |
| BUG-R2-24 | Thấp | Pint báo thứ tự import ở 3 tệp vừa thêm `SafeCache` | Backend `ComparisonController.php`, `GridService.php`, `PublishService.php` | 2/2 |

## 5. Trạng thái lỗi vòng 1 sau vòng 2

| Mã | Kết quả | Bằng chứng |
|---|---|---|
| R1-01 | ✅ hết | `composer audit` 0 |
| R1-02, R1-05, R1-06, R1-22, R1-23, R1-24 | ✅ hết | A3 ×3 + agent chính ×2; tương phản 5,52:1; 320 px không cuộn ngang |
| R1-03 | ✅ hết | Test A1, A2; A4 xác nhận không lách được qua đường dẫn. Sinh ra BUG-R2-13 ở Frontend |
| R1-04 | ✅ hết | 0 lỗi clearRect trong mọi lượt E2E (5 trình duyệt) và cổng A3 |
| R1-07 | 🟡 | Đạt ở 16 màn hình; sinh BUG-R2-04, BUG-R2-20 |
| R1-08 | 🟡 | 3/5 trang ≥ 90; còn BUG-R2-06 |
| R1-09, R1-10, R1-17, R1-18, R1-19, R1-20 | ✅ hết | A5 45/45, test A1 |
| R1-11, R1-16 | ✅ hết khi gửi tuần tự | Còn khoảng hở khi gửi đồng thời: BUG-R2-15 |
| R1-12 | ✅ hết | 429 sau 600 lần, 2/2; còn BUG-R2-16 (header), BUG-R2-11 (`/health`) |
| R1-13 | ✅ hết | Chaos ×2: công khai 200 khi Redis tắt; còn BUG-R2-19 (API cần đăng nhập) |
| R1-14 | 🟡 | Mã và thông báo giống nhau; còn BUG-R2-02 (thời gian) |
| R1-15 | ✅ hết | 401 khi chưa đăng nhập (curl 8090, test A1) |
| R1-21 | 🟡 | Đúng với 401/403 giữa câu; còn BUG-R2-22 |

Test cũ, không phải lỗi mã. Sửa ở vòng 3, không nới điều kiện:
- `tests/e2e/admin-reports.spec.ts:17,24`: hộp thoại mật khẩu tạm có thêm email cũng dùng class `.mono`. Đổi locator thành `.section-band.mono`.
- Bộ E2E đăng nhập lại ở mỗi test, nên khi chạy `--repeat-each=3` vượt giới hạn đăng nhập 30 lần/phút/IP (đúng thiết kế). Sửa: đăng nhập 1 lần mỗi vai trò rồi dùng lại `storageState`.
- Test bàn phím `qt-cong-bo` ở cổng A3 bấm nút "Công bố" thật. Vòng này luôn gặp 409 nên không công bố gì, nhưng nếu dòng đầu chưa có bản công bố thì test sẽ công bố thật. Cần đổi sang dòng thử riêng.

## 6. Nghi vấn và việc cần chốt

- **Cần người dùng chốt - heap:** cổng heap vượt 110%. Ảnh chụp heap cho thấy phần tăng là mã V8 biên dịch (+355 KB, chậm dần); đối tượng ứng dụng +1 KB; số nút DOM và listener phẳng qua 30 vòng. Hai lựa chọn: (a) chấp nhận phân tích và ghi "không rò rỉ"; (b) đổi cách đo, chỉ tính heap đối tượng sau thu gom rác. Chưa nới ngưỡng.
- **Cần người dùng chốt - N-05 (từ vòng 1):** dữ liệu nhiệt độ, độ mặn gốc của vùng chưa công bố có được mở công khai không.
- N-01: CLS `/app/quan-tri/nhat-ky` 0,19: A3 4/8 lần, agent chính 1/2 lần (`AuditLogPage.tsx:38-43`). Chưa đủ 2/2 nên chưa tính lỗi.
- N-R2-01: hủy công bố khi Redis tắt có thể để kết quả đã rút trên bản đồ tới 24 giờ (`PublishService.php:53-54,83-86`, A4-07, mới đọc mã).
- N-R2-02: kiểm "còn ít nhất một admin" khi xóa/hạ quyền không khóa dòng (`UserController.php:105-106,162-165`, A4-09).
- N-R2-03: `change-password` chỉ chịu giới hạn chung, sai mật khẩu hiện tại không đếm và không ghi nhật ký (`AuthController.php:125-127`, A4-12).
- N-R2-04: bộ đếm đăng nhập sai không nguyên tử (`LoginService.php:39-40`, A4-13).
- N-R2-05: nhật ký kiểm toán không có IP/User-Agent (A4-14).
- N-R2-06: tin `X-Forwarded-Proto` từ client (`bootstrap/app.php:44`, `nginx/prod/nginx.conf:49-54`, A4-15).
- N-R2-07: Dev mở MySQL/Redis/MinIO trên 0.0.0.0 (`INfra/docker-compose.yml`, A4-16).
- N-R2-08: Frontend bật chế độ dữ liệu mẫu khi thiếu `VITE_USE_MOCK` (`client.ts:11`, A4-18). Prod đặt `false` nên hiện chưa bị ảnh hưởng.
- N-R2-09: dựng lại mạng lưới đã `ready` cùng tham số vẫn tạo mạng mới; mạng kẹt `building` không dựng lại được. Cần chốt nghiệp vụ.
- N-R2-10: lô không dùng lại lần chạy đang `queued`/`running` (R1-11 chỉ áp cho lần chạy lẻ).
- Còn từ vòng 1: N-03 (đã giải thích ở mục heap), N-04, N-06..N-10.

## 7. Chưa kiểm

- Hai request gửi đồng thời thật (R1-11, R1-16, BUG-R2-15): mới mô phỏng khoảng hở trong test.
- Job bị SIGKILL giữa chừng, timeout Python thật (100/120 s), lô rất lớn, tải soak/spike (chỉ chạy tải vừa 20 VU × 2 phút).
- Cổng trình duyệt trên Firefox/WebKit; bàn phím ở 360/768 px; trace hiệu năng các trang cần đăng nhập.
- pip-audit, trivy, PHPStan/Larastan, ESLint: **chưa chạy** (chưa cài / chưa có cấu hình).
- Phân trang của bộ lọc "Đã xóa" (N10); test PHPUnit cho phiên cookie.
- Đọc `minio/init.sh`, `restore.sh`, các script trong `python/` ở góc độ bảo mật.
- Migration lên/xuống trên dữ liệu Prod; tải Copernicus thật trong kiểm thử.
- KT-TH-07 khi chạy thật.

## 8. Kết luận vòng 2

**1 lỗi Cao còn mở** (BUG-R2-01, chỉ thành rủi ro thật khi Prod ra internet; xử lý cùng triển khai TLS); 10 lỗi Trung bình, 13 lỗi Thấp; 20/24 lỗi vòng 1 đã hết, 4 còn một phần (R1-07, R1-08, R1-14, R1-21). Đã kiểm: 7 tầng, 24 màn hình, 5 trình duyệt E2E, tải, ZAP, restore, migration, chaos, khóa tài khoản, thời gian đăng nhập. Chưa kiểm: mục 7.

Tất cả lỗi ghi thành việc ở [roadmap.md mục 2.1](../03-san-pham/roadmap.md#21-làm-được-ngay). Test tái hiện có sẵn trong `tests/a1`, `tests/a2`, `tests/a3`, `tests/a5`; sửa theo vòng lặp Bước 10 (test đỏ trước, sửa cho xanh), rồi chạy vòng 3.
