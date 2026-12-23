# Kiểm thử 7 tầng - Vòng 1 (Bước 12)

> Ngày: 2026-12-18 · Kết quả vòng: **KHÔNG ĐẠT** (2 lỗi Cao còn mở, E2E và cổng trình duyệt chưa xanh) · Vòng tiếp theo: vòng 2 sau khi sửa lỗi theo vòng lặp Bước 10 (viết test tái hiện trước rồi mới sửa).
>
> Môi trường: Dev `http://localhost:8888` (docker compose INfra) và Prod-thử `http://localhost:8090` (`-p khdb-prod`, dựng lại từ mã hiện tại ngày 18/12). Mã được kiểm là **cây làm việc** của 3 repo: gồm các bản sửa KT-xx chưa commit và thay đổi chưa commit của phiên song song (N9, bản đồ nền).
>
> Kỹ năng áp dụng: `.claude/skills/qa-testing` (7 tầng, triage, cổng trình duyệt), `.claude/commands/unit-tests.md` + `unit-tests-rules/`. Đã chọn: Playwright thuần thay framework e2e TesterArmy vì không cần API key model (đổi được sau).

## 1. Cách chạy

| Agent | Tầng | Môi trường riêng | Test mới |
|---|---|---|---|
| A1 | 1 Source + 2 Integration | CSDL `khdb_test_a1`, Redis DB 14 | Backend `tests/a1/`, Frontend `tests/a1/` |
| A2 | 3 Business + 4 E2E | CSDL `khdb_test_a2`, Dev 8888, dữ liệu `a2-*` | Backend `tests/a2/`, Frontend `tests/a2/` |
| A3 | Cổng trình duyệt | Prod-thử 8090 | Frontend `tests/a3/` |
| A4 | Bảo mật (chỉ đọc) | Không gửi request | - |
| A5 | Hiệu năng + Độ tin cậy | CSDL `khdb_test_a5` | Backend `tests/a5/`, INfra `tests/a5/` |

Chạy riêng (agent chính, sau khi 5 agent xong, từng việc một trên 8090): ZAP baseline, đo tải k6, giới hạn tần suất và khóa tài khoản, khôi phục bản sao lưu vào CSDL riêng, chaos (dừng Redis, MinIO, worker). Migration lên/xuống chạy trên `khdb_test_a5`.

Một lỗi chỉ được tính khi tái hiện 2 lần từ trạng thái sạch và agent chính tự chạy lại được. Mọi lỗi ở mục 4 đã qua điều kiện này.

## 2. Bản đồ phủ

| Nhóm | Tầng 1-2 | Tầng 3 | Tầng 4 E2E | Cổng trình duyệt | Bảo mật | Hiệu năng / tin cậy |
|---|---|---|---|---|---|---|
| F1 Tài khoản (F1.1-F1.10) | PHPUnit có sẵn | Ma trận quyền 41 route × 4 vai, IDOR, đổi mật khẩu bắt buộc, khóa | auth-rbac, admin-flows, feedback, a2-critical-flows | /dang-nhap, /doi-mat-khau, quản trị tài khoản, nhật ký, phản hồi | Đăng nhập, khóa, XFF, dò email | Khóa tài khoản, giới hạn tần suất |
| F2 Dữ liệu (F2.1-F2.6) | F2.2 phủ 100% dòng mới, hợp đồng Python | Phiên bản dữ liệu, vùng, dữ liệu biên | netcdf-import, copernicus-download | quản trị vùng, dữ liệu | Tải tệp, Process | Job nhập chạy lại, timeout Python, dọn MinIO |
| F3 Mạng lưới | PHPUnit có sẵn | - | research-tools | mạng lưới | - | Gửi 2 lần, đo dựng mạng |
| F4 Phân cụm | DBSCAN khớp sklearn (có sẵn) | Trạng thái lần chạy, lô, công bố, dùng lại lần chạy | runs, a2-critical-flows | chạy, lô, lần chạy, mẫu | IDOR lần chạy | Gửi 2 lần, hàng đợi lỗi, job chạy lại |
| F5 Đánh giá | PHPUnit có sẵn | - | comparison | so sánh, ổn định, báo cáo | CSV/PDF | Đo 1 request, tải |
| F6 Bản đồ | - | Bản công bố | researcher-public | /, /so-sanh-ban-do, /so-sanh | XSS Leaflet | Tải API công khai, Redis tắt |

## 3. Kết quả theo cổng của vòng

| Cổng | Ngưỡng | Kết quả | Đạt |
|---|---|---|---|
| Phủ mã mới (F2.2: Backend `1da5aaf`, Frontend `435c1fa`) | ≥ 90% dòng | Backend 96,7% → 100% (sau test A1); Frontend dòng mới 38/38; toàn `app/` 95,8% | ✅ |
| PHPUnit toàn bộ | xanh | 174/174 (gồm 20 test A1) | ✅ |
| Vitest | xanh | 77/78; đỏ `colors.test.ts` (đã biết, do đổi màu cụm, không sửa theo yêu cầu phiên khác) | ❌ |
| tsc | 0 lỗi | 0 | ✅ |
| E2E chromium `--repeat-each=3 --retries=0 --fail-on-flaky-tests` | xanh, 0 flaky | 114/153 đạt, 39 đỏ, 0 flaky (33 do BUG-R1-04, 6 do test cũ, xem mục 5) | ❌ |
| E2E Firefox, WebKit, mobile | xanh | 7/12 (5 đỏ do BUG-R1-04) | ❌ |
| E2E mới của A2 ×3 | xanh | 24/24, 0 flaky | ✅ |
| Cổng trình duyệt 24 màn hình ×3 | xanh | 616/696 lượt đạt; agent chính chạy lại ×2: 412/465, 53 đỏ lặp đúng các lỗi | ❌ |
| Console / Network trên 8090 | 0 lỗi | 0 lỗi, 0 phản hồi 4xx/5xx ngoài dự kiến | ✅ |
| Lighthouse | ≥ 90 | Desktop 89-100 (2 trang có 1 lần dưới 90); mobile 73-87 trên 5 trang chính | ❌ |
| LCP / CLS / INP | ≤ 2,5 s / 0,1 / 200 ms | Desktop LCP ≤ 1,2 s, INP ≤ 64 ms; mobile LCP 3,5-5,3 s; CLS nhật ký 0,19 (2/3 lần, chưa lặp lại khi chạy lại) | ❌ |
| axe serious/critical | 0 | Desktop: 2 màn hình lỗi; 360px: 17 màn hình `/app` lỗi | ❌ |
| Bàn phím, heap | đạt | Đạt; heap 5,5-9,4 MB, không tăng mãi | ✅ |
| 360 / 768 / 1280 không cuộn ngang | đạt | 768, 1280 đạt; 360 cuộn ngang ở 6 trang công khai | ❌ |
| API p95 < 500 ms, lỗi < 1% (k6 20 VU, 2 phút, 8090) | đạt | 95.420 request, p95 50 ms (đăng nhập 67 ms, công khai 42 ms), lỗi 0% | ✅ |
| ZAP baseline (8090) | 0 FAIL | 0 FAIL, 7 WARN (thiếu CSP, Permissions-Policy, COEP...), 61 PASS | ✅ |
| `npm audit --audit-level=high` | sạch | 0 | ✅ |
| `composer audit` | sạch | 8 cao, 14 trung bình, 4 thấp | ❌ |
| Restore bản sao lưu vào CSDL riêng | khớp số dòng | 18/18 bảng khớp số dòng và checksum; Redis 4.713 + 655 khóa khớp; MinIO 32/32 tệp | ✅ |
| Migration lên/xuống (`khdb_test_a5`) | schema khớp | 9/9 migration, 17 bảng, 2/2 lần | ✅ |
| Chaos 8090 | tự hồi phục | Hồi phục ≤ 1 s sau khi bật lại; tắt Redis thì toàn bộ API 500 (BUG-R1-13) | 🟡 |
| Giới hạn đăng nhập, `X-Forwarded-For` giả | 429 ở lần 31 | 429 ở lần 31 (KT-BM-03 hết với bản sửa chưa commit) | ✅ |
| Khóa tài khoản sau 5 lần sai | 429 | 429 ở lần 5, giữ khóa | ✅ (nhưng xem BUG-R1-14) |
| Quét secret (gitleaks, trufflehog, semgrep) | 0 | 0 phát hiện ở lịch sử 4 repo và `dist/` | ✅ |

## 4. Lỗi vòng 1

Mức: Nghiêm trọng · Cao · Trung bình · Thấp. "Tái hiện" ghi số lần agent tìm ra + số lần agent chính chạy lại.

| Mã | Mức | Tầng | Chức năng | Vị trí | Mô tả (mong đợi → thực tế) | Tái hiện |
|---|---|---|---|---|---|---|
| BUG-R1-01 | Cao | Bảo mật | HT | Backend `composer.lock` | `composer audit`: guzzle 8.7.0 (< 8.8.1, header Proxy bị dùng làm HTTP proxy) và symfony 7.4.26 (< 7.4.27, header forwarded, FileBag). Thay KT-BM-01 | 1 + 2 |
| BUG-R1-02 | Cao | Cổng trình duyệt (a11y) | F1.8 | Frontend `src/layouts/AppLayout.tsx:82` | Màn hình < 768px: nút "Phản hồi" chỉ còn biểu tượng, không có tên (axe `button-name`, critical) trên 17 màn hình `/app` | 3 + 2 |
| BUG-R1-03 | Trung bình | Business | F1.3, F1.7 | Backend (thiếu middleware); chặn chỉ ở `src/features/auth/AuthContext.tsx:46` | Admin đặt lại mật khẩu → người dùng gọi API bằng mật khẩu tạm vẫn 200 với mọi route, mong đợi bị chặn tới khi đổi mật khẩu | 3 + 2 |
| BUG-R1-04 | Trung bình | E2E / Console | F6.2, F6.3 | Frontend `src/features/map/GridMap.tsx` (thay đổi chưa commit của phiên N9) | Mở trang bản đồ → `TypeError ... reading 'clearRect'` (Leaflet `_redraw`). **Phiên N9 đã sửa (chưa commit)**, agent chính kiểm lại: 0 lỗi ở `/` và `/so-sanh-ban-do` ×2; chờ E2E vòng 2 | 33 lượt + 2 |
| BUG-R1-05 | Trung bình | Cổng trình duyệt | CK | Frontend `src/layouts/PublicLayout.tsx:46`, `src/styles/responsive.css:96` | Màn 360px: trang công khai cuộn ngang (scrollWidth 362 > 360), nút "Đăng nhập" tràn; quy tắc sửa chỉ áp cho ≤ 359px | 3 + 2 |
| BUG-R1-06 | Trung bình | Cổng trình duyệt (a11y) | F6.1 | Frontend `src/styles/map.css:31` | Mục lớp bản đồ đang chọn: `#0278FF` trên `#FAFAFA` tương phản 3,92:1, cần 4,5:1 | 2 + tính lại từ CSS |
| BUG-R1-07 | Trung bình | Cổng trình duyệt (a11y) | HT | Frontend `src/styles/components.css:80` (`.table-wrap`) | Bảng cuộn ngang không nhận focus bàn phím (axe `scrollable-region-focusable`) ở 8 màn hình | 3 + 2 |
| BUG-R1-08 | Trung bình | Cổng trình duyệt (hiệu năng) | HT | Frontend `index.html` (preload chunk `charts`, `map`), CSS chặn hiển thị | Lighthouse mobile 73-87 trên `/`, `/dang-nhap`, `/app/lan-chay`, `/app/so-sanh`, quản trị vùng; LCP 3,5-5,3 s | 2 + 1 (`/` 76, `/dang-nhap` 85) |
| BUG-R1-09 | Trung bình | Độ tin cậy | F4.3-F4.5 | Backend `RunController.php:117-119` | Đẩy job lỗi (Redis tắt) → API 500 và lần chạy kẹt `queued` vĩnh viễn, không xóa được lần chạy và phiên bản dữ liệu | 2 + 2 |
| BUG-R1-10 | Trung bình | Độ tin cậy | F4.6 | Backend `BatchController.php:108,138` | Đẩy job lỗi → lô kẹt `running`, mọi lô mới bị 409 tới khi hủy tay | 2 + 2 |
| BUG-R1-11 | Trung bình | Độ tin cậy | F4.3-F4.5 (mục 10.2) | Backend `RunParams.php:28` | Gửi 2 lần cùng tham số khi lần đầu còn `queued` → 2 lần chạy, 2 job (dùng lại chỉ tìm lần chạy `done`) | 2 + 2 |
| BUG-R1-12 | Trung bình | Bảo mật | HT | Backend `AppServiceProvider.php:35`, `bootstrap/app.php` (không gọi `throttleApi()`) | Bộ giới hạn `api` khai báo nhưng không dùng: 700 request/1 s vào `public/.../values` đều 200, k6 95.420 request không có 429 | 1 + 2 |
| BUG-R1-13 | Trung bình | Độ tin cậy | HT, F6.2 | Backend (phiên, cache, `/health` phụ thuộc Redis); `GridService.php:25` | Tắt Redis 30 s → mọi API kể cả `/health` trả 500 (mong đợi `/health` 503 báo Redis, API công khai đọc thẳng CSDL). Gồm KT-TC-01 | 1 + 2 (chaos) |
| BUG-R1-14 | Trung bình | Bảo mật | F1.1 | Backend `LoginService.php:32-45` | Dò được email có tài khoản: email có thật bị 429 ở lần sai 5 và phản hồi ~176 ms; email không có luôn 422, ~5 ms. Ai cũng khóa được tài khoản người khác 15 phút bằng 5 request | 1 + 2 |
| BUG-R1-15 | Thấp | Business | F1.4 | Backend `bootstrap/app.php:39-51` (thứ tự middleware của bản sửa KT-BM-02) | Tài khoản bị khóa gọi route có `can:` nhận 403 thay vì 401, phiên/token không bị hủy ở request đó | 3 + 2 |
| BUG-R1-16 | Thấp | Độ tin cậy | F3.1-F3.3 | Backend `NetworkController.php:42` | Gửi 2 lần → 2 mạng lưới trùng (cùng h, số hướng) | 2 + 2 |
| BUG-R1-17 | Thấp | Độ tin cậy | F4.6 | Backend `FinalizeBatchJob.php:58` | Job chạy lại → gửi 2 thông báo `batch_done` | 2 + 2 |
| BUG-R1-18 | Thấp | Độ tin cậy | F2.2 | Backend `DownloadCopernicusJob.php:25` | `$timeout` 1200 s > `retry_after` 960 s (KT-TC-02 sót job này); hại khi ≥ 2 tiến trình nghe hàng `maintenance` | 2 + 2 |
| BUG-R1-19 | Thấp | Độ tin cậy | F2.2 | Backend `NetcdfConverter.php:39`; nginx `fastcgi_read_timeout` 120 s | `to_csv.py` quá thời gian → lỗi không bắt, web 500 (hoặc 504 do nginx cùng 120 s) | 2 + 2 |
| BUG-R1-20 | Thấp | Độ tin cậy | F2.6 | Backend `routes/console.php:16` (bản sửa KT-TH-10 chưa commit) | `khdb:prune-raw` chỉ khớp `.csv`, tệp `.nc` đi kèm vẫn mồ côi; chưa lên lịch chạy | 2 + 2 |
| BUG-R1-21 | Thấp | Source | F2.2 | Backend `python/download_copernicus.py:28` | `classify` tìm chuỗi "401"/"403" trong thông báo lỗi: tọa độ như 109.401 bị xếp thành lỗi tài khoản | 3 + 2 |
| BUG-R1-22 | Thấp | Cổng trình duyệt (a11y) | HT | Frontend `src/components/States.tsx:12` | `aria-label` trên `div` không có role (axe `aria-prohibited-attr`), thấy khi chuyển trang báo cáo | 3 + 2 |
| BUG-R1-23 | Thấp | Cổng trình duyệt (a11y) | F2.1 | Frontend `src/features/map/BBoxPreview.tsx:25` | `role="img"` chứa nút phóng to/thu nhỏ (axe `nested-interactive`) ở hộp thoại sửa vùng | 3 + 2 |
| BUG-R1-24 | Thấp | Cổng trình duyệt (SEO) | HT | Prod nginx (không có `robots.txt`) | `/robots.txt` trả `index.html` (200 text/html), Lighthouse SEO 92 do lỗi cú pháp | 2 + 2 |

## 5. Trạng thái lỗi cũ KT-xx

| Mã | Trạng thái sau vòng 1 |
|---|---|
| KT-BM-01 | Thay bằng BUG-R1-01 (Laravel đã 13.46.0 trong `composer.lock` chưa commit; audit có cảnh báo mới) |
| KT-BM-02 | Hết với bản sửa chưa commit (403 trước khi tìm bản ghi); bản sửa gây BUG-R1-15; còn lô trả 403/404 khác nhau (nghi vấn N-06) |
| KT-BM-03 | Hết với bản sửa chưa commit: agent chính đo 429 ở lần 31 với XFF giả trên 8090 |
| KT-TH-05, KT-TH-06, KT-TH-08, KT-E2E-01 | Hết với bản sửa chưa commit (E2E A2 3/3) |
| KT-TH-07 | Mã đã sửa (chưa commit), chưa kiểm khi chạy thật vì Dev không có phiên bản dữ liệu lưu trữ |
| KT-TH-09 | Còn mở (cờ đổi mật khẩu chỉ ở Redis); restore Redis khớp số khóa |
| KT-TH-10 | Còn một phần: BUG-R1-20 |
| KT-TC-01 | Còn mở: gộp vào BUG-R1-13 |
| KT-TC-02 | Đã sửa cho 5/6 job; còn BUG-R1-18 |

Test cũ không khớp giao diện hiện tại (không phải lỗi mã, sửa test ở vòng 2, không nới điều kiện):
- `tests/e2e/researcher-public.spec.ts:30` tìm vùng có tên chứa thẻ script, nhưng vùng 39 đã đổi tên từ 11/12 → cần tạo dữ liệu thử riêng trong test.
- `tests/e2e/runs.spec.ts:59` (S06) `getByLabel('ε')` khớp 2 phần tử từ khi có N8 → luồng F4.6 qua giao diện đang không được kiểm.
- `INfra/tests/a5/k6-load.js`: k6 xóa cookie jar sau mỗi lần lặp nên phiên chỉ dùng được ở lần lặp đầu (27% lỗi giả); đã sửa nạp cookie mỗi lần lặp, chạy lại 0% lỗi.

Tài liệu lệch: `architecture.md` §18 ghi khóa `upload:{region}:{sha256}` sống 1 giờ, mã dùng `upload_id` sống 1 ngày; thiếu khóa G14 `copernicus:download:*` (TTL 7 ngày, có thể bị `volatile-lru` xóa).

## 6. Nghi vấn (chưa đủ 2 lần tái hiện hoặc cần chốt nghiệp vụ)

- N-01: CLS `/app/quan-tri/nhat-ky` 0,19 (A3 2/3 lần; agent chính 0/2). CLS `/app/on-dinh` 0,27 và 0,17 ở 2 lần đầu rồi đạt.
- N-02: Lighthouse desktop `/` 86 rồi 94, `lan-chay/:id` 89 rồi 94.
- N-03: Heap nhà nghiên cứu và quản trị viên tăng ~0,1 MB mỗi vòng; cần chạy nhiều vòng hơn.
- N-04: Đăng xuất có thể chưa hủy phiên khi helper đi tiếp quá sớm (1/6, chạy riêng 0/12).
- N-05: API công khai `grid`, `months`, `values`, `cell` không lọc vùng đã công bố (`PublicController.php:42-85`); chưa có vùng có dữ liệu mà chưa công bố để thử → **cần chốt nghiệp vụ**: dữ liệu nhiệt độ/độ mặn gốc có được công khai trước khi công bố kết quả không.
- N-06: Lô của người khác trả 403, lô không tồn tại trả 404 (`BatchController.php:157,169`).
- N-07: Lô dùng lại lần chạy của nhà nghiên cứu khác; chủ lần chạy xóa thì lô mất kết quả (tài liệu chưa nói).
- N-08: Cho tạo 2 vùng trùng tên (tài liệu chưa cấm).
- N-09: Lần chạy #255, #256 do admin tạo, không có nhật ký (có thể tạo ngoài API).
- N-10: Bản xem trước sống 1 ngày, trạng thái lần tải Copernicus sống 7 ngày → từ ngày 2 nút "Xem và xác nhận nhập" dẫn tới 422 "Tải tệp lên lại".
- N-11: `Cache::lock()->block(5)` có thể ném `LockTimeoutException` → 500 thay 409.
- N-12: Kiểm-rồi-ghi không khóa ("mỗi người một lô"), ghi đè không nguyên tử danh sách báo cáo và số phiên bản cache công bố; `FinalizeBatchJob` gọi Python 1 lần cho cả lô với timeout 120 s.
- N-13: Ứng viên bảo mật từ đọc mã chưa xác nhận động: Prod chỉ HTTP, cookie không Secure, thiếu CSP/HSTS/Permissions-Policy (ZAP WARN khớp); bản sao lưu quyền 644, không mã hóa; image `:latest` bên thứ ba, app dùng tài khoản root MinIO; nhật ký kiểm toán thiếu IP/User-Agent, `change-password` không giới hạn tần suất; `X-Forwarded-Proto` từ client vẫn được tin; Dev mở MySQL/Redis/MinIO trên 0.0.0.0.
- N-14: Nút "Tải PNG bản đồ" bấm khi canvas chưa vẽ xong thì không làm gì, không báo.

## 7. Chưa kiểm

- chrome-devtools MCP: **chưa chạy** (chưa nạp trong phiên); thay bằng Lighthouse CLI + CDP qua Playwright, chưa có performance trace.
- PHPStan/Larastan, ESLint, pip-audit, trivy: **chưa chạy** (chưa cài / chưa có cấu hình).
- Cổng trình duyệt trên Firefox/WebKit: chưa chạy (chỉ Chromium).
- Biểu mẫu gửi thật ở cổng trình duyệt (luồng 422): chưa kiểm để giữ dữ liệu sạch.
- F1.8 lặp 3 lần (giới hạn 5 phản hồi/giờ/IP), F2.1 tạo/sửa vùng qua giao diện, F4.6 tạo lô qua giao diện (test S06 hỏng), KT-TH-07 khi chạy thật.
- Tranh chấp đồng thời thật nhiều tiến trình, job bị SIGKILL, timeout Python thật, lô rất lớn.
- Tải soak/spike (chỉ chạy tải vừa 20 VU × 2 phút).
- Migration lên/xuống trên dữ liệu Prod (mới chạy trên CSDL test rỗng).
- Tải Copernicus thật trong kiểm thử (phiên song song đã tải thật vùng Quy Nhơn ngày 18/12, ngoài phạm vi vòng này).

## 8. Kết luận vòng 1

2 lỗi Cao còn mở (BUG-R1-01, BUG-R1-02); 12 lỗi Trung bình, 10 lỗi Thấp; 14 nghi vấn. Đã kiểm: 7 tầng trên 43 chức năng, 24 màn hình, 41 route × 4 vai, tải, ZAP, restore, migration, chaos, khóa tài khoản. Chưa kiểm: mục 7.

Tất cả lỗi ghi thành việc ở [roadmap.md mục 2.1](../03-san-pham/roadmap.md#21-làm-được-ngay), sửa theo vòng lặp Bước 10 (test tái hiện đã có ở `tests/a1`, `tests/a2`, `tests/a3`, `tests/a5`), rồi chạy vòng 2.
