# Kiểm tra kết nối và mức độ tích hợp - Đợt 1

> Ngày: 2026-12-07 · Môi trường: Dev trên máy Mac (docker compose `khdb`, 7 container) · Commit: Backend `47c864f`, Frontend `3c49de8`, INfra `d694e78`
> Phạm vi: các chức năng đã có API thật ở Đợt 1 (F1.1-F1.5, F2.1, F2.3-F2.6, F3.1-F3.4, F6.1, F6.2, F6.6). Không triển khai Prod.
> Mật khẩu, token, khóa truy cập trong tài liệu này đều được che (`***`). Giá trị thật nằm trong `.env` của repo INfra và Backend, không commit.

Tiêu chí: một luồng chỉ **Đạt** khi đã thao tác trên giao diện, thấy đúng request và response, đối chiếu được dữ liệu trong MySQL (và Redis, MinIO nếu luồng có dùng), rồi tải lại trang hoặc gọi lại API vẫn ra cùng kết quả. Kết nối được CSDL hoặc thấy giao diện có dữ liệu thì chưa đủ.

## 1. Bước 0 - chuẩn bị công cụ

| Công cụ | Trạng thái | Phiên bản | Ghi chú |
|---|---|---|---|
| DBeaver Community | Cài mới (`brew install --cask dbeaver-community`) | 26.3.0 | Dùng để xem MySQL |
| Redis Insight | Cài mới (`brew install --cask redis-insight`) | 3.10.2 | Dự án có dùng Redis (session, hàng đợi, cache) |
| Playwright MCP | Mới nhất (`@playwright/mcp@latest`) | 0.0.86 | Đã dùng để chạy mọi luồng giao diện, đọc Network và Console |
| Swagger (l5-swagger) | Có sẵn trong Backend | 12.0.1 | Đường dẫn lấy từ `config/l5-swagger.php`: giao diện `http://localhost:8080/api/documentation`, tệp JSON `http://localhost:8080/docs` |
| MySQL client (trong container) | Có sẵn | MySQL 8.4 | Dùng qua `docker compose exec mysql mysql ...` để lấy bằng chứng |
| redis-cli (trong container) | Có sẵn | Redis 7 | Dùng để đọc khóa, TTL |
| trufflehog, gitleaks, semgrep, k6 | **Chưa cài, chưa chạy** | - | Cần cho vòng kiểm thử bảo mật và tải ở mục 8. Cài: `brew install trufflehog gitleaks semgrep k6` |
| ab (ApacheBench) | Có sẵn, chưa dùng ở lần này | - | Đã có số đo p95 ở [kiểm thử Đợt 1](kiem-thu-dot-1.md) |
| Vitest, ESLint (Frontend) | **Chưa có trong dự án** | - | Chưa có test thành phần cho giao diện; đề xuất ở mục 8 |

Không bước nào cần mật khẩu máy hay bấm trong trình cài đặt. Không tắt tính năng bảo mật nào của máy.

## 2. Thông tin kết nối và cách dùng công cụ

Dự án dùng **MySQL 8.4**, không phải PostgreSQL (bạn đã xác nhận).

| Dịch vụ | Địa chỉ trên máy | Tài khoản | Ghi chú |
|---|---|---|---|
| Giao diện (Vite) | http://localhost:8888 | Tài khoản thử: `admin@khdb.test`, `researcher@khdb.test`, `viewer@khdb.test` | Mật khẩu = biến `SEED_ADMIN_PASSWORD`, `SEED_RESEARCHER_PASSWORD`, `SEED_VIEWER_PASSWORD` trong `.env` của Backend |
| API (Nginx) | http://localhost:8080/api/v1 | Cookie Sanctum hoặc Bearer | Bearer chỉ bật ở Dev (`KHDB_DEV_TOKENS`), hết hạn sau 8 giờ |
| MySQL | `localhost:3307`, CSDL `khdb` | `khdb` / `***` | Mật khẩu: `DB_PASSWORD` trong `.env` của INfra |
| Redis | `localhost:6380` | `***` | Mật khẩu: `REDIS_PASSWORD` trong `.env` của INfra. db0: session + hàng đợi; db1: cache, tiền tố `khdb:v1:` |
| MinIO | API `localhost:9010`, console http://localhost:9001 | `***` | Bucket `khdb`, tệp gốc ở `raw/{region_id}/{sha256}.csv` |

### 2.1 DBeaver → MySQL

1. Mở DBeaver → **Database → New Database Connection → MySQL** → Next.
2. Điền: Server Host `localhost`, Port `3307`, Database `khdb`, Username `khdb`, Password lấy từ `DB_PASSWORD` (INfra `.env`). Tích "Save password" nếu muốn.
3. Tab **Driver properties**: đặt `allowPublicKeyRetrieval = true`, `useSSL = false` (MySQL 8 dùng `caching_sha2_password`, thiếu dòng này sẽ báo "Public Key Retrieval is not allowed").
4. **Test Connection** → DBeaver hỏi tải driver thì đồng ý → Finish.
5. Mở `khdb → Tables`. Các bảng hay xem: `users`, `audit_logs`, `regions`, `dataset_versions`, `grid_cells`, `ocean_observations`, `grid_networks`, `grid_edges`.
6. Câu truy vấn mẫu (SQL Editor, Ctrl+Enter):
   ```sql
   SELECT id, action, user_id, created_at FROM audit_logs ORDER BY id DESC LIMIT 20;
   SELECT id, region_id, is_active, row_count FROM dataset_versions ORDER BY id DESC;
   ```

### 2.2 Redis Insight → Redis

1. Mở Redis Insight → **Add Redis database** → **Connection settings**.
2. Host `localhost`, Port `6380`, Username để trống, Password lấy từ `REDIS_PASSWORD` (INfra `.env`), Database Index `1` (cache). Tạo thêm một kết nối Index `0` nếu muốn xem session, hàng đợi.
3. **Add database** → mở → ô lọc gõ `khdb:v1:*`. Bấm một khóa để xem giá trị và **TTL** ở góc phải.
4. Khóa nên xem: `khdb:v1:grid:region:{id}`, `khdb:v1:values:version:{id}:month:{yyyy-mm}` (và `:exact`), `khdb:v1:import:version:{id}`, `khdb:v1:network:{id}:build`, `khdb:v1:rate_limit:login:*`. Danh sách đầy đủ ở [architecture §18](architecture.md#18-performance).

### 2.3 Swagger

1. Mở http://localhost:8080/api/documentation.
2. Mở `POST /api/v1/auth/token` → **Try it out** → nhập email, mật khẩu tài khoản thử → **Execute** → chép `token` trong response.
3. Bấm **Authorize** (góc trên phải) → ô `bearerAuth` dán token → Authorize → Close.
4. Gọi thử `GET /api/v1/auth/me`, `GET /api/v1/regions`. Viewer gọi API nội bộ phải nhận 403.
5. Xong thì gọi `POST /api/v1/auth/logout` bằng chính token đó để thu hồi (hoặc để token tự hết hạn sau 8 giờ). `POST /auth/token` chỉ có khi bật `KHDB_DEV_TOKENS`. Không dán token vào tài liệu, issue hay chat.

### 2.4 Playwright MCP: Network và Console

Trong phiên Claude Code có Playwright MCP:

- `browser_navigate` tới trang → thao tác bằng `browser_click`, `browser_type`, `browser_fill_form`.
- `browser_network_requests` liệt kê request (lọc `/api/v1/`), kiểm mã trạng thái và thân response.
- `browser_console_messages` (mức `error`) phải rỗng sau mỗi luồng.
- Không có MCP thì dùng DevTools của trình duyệt: tab **Network** (lọc `Fetch/XHR`, bật "Preserve log") và tab **Console**.

## 3. Kết quả từng luồng

Cách đối chiếu chung: thao tác giao diện → đọc request/response ở Network → truy vấn MySQL (và Redis, MinIO) → tải lại trang hoặc gọi lại API.

| Luồng | Kỳ vọng | Thực tế | Bằng chứng (đã che) | Kết quả |
|---|---|---|---|---|
| F1.1 Đăng nhập | 200, cookie phiên; `audit_logs` có `auth.login`; session trong Redis db0; sai mật khẩu ghi `auth.login_failed` và tăng bộ đếm | Đúng cả 3 vai trò; vào đúng trang theo vai trò (admin → `/app/quan-tri/vung`, researcher → `/app/du-lieu`, viewer → `/`) | Redis db0 `khdb:v1:<session>` TTL 7200 s; db1 `rate_limit:login:{sha1}` TTL 900 s, bị xóa khi đăng nhập đúng | Đạt |
| F1.4 Thêm, sửa tài khoản | Tạo user mới, sửa tên; tải lại vẫn còn; audit `user.create`, `user.update` | Đúng; user thử id 118 | `users` id 118 + 2 dòng audit; reload danh sách giữ giá trị mới | Đạt |
| F1.4 Khóa, mở khóa | Khóa → đăng nhập 403; mở khóa → 200 | Đúng | Audit `user.lock`, `user.unlock`; response 403 có thông báo tiếng Việt | Đạt |
| F1.5 Gán vai trò | Đổi role, API áp quyền mới ngay | Đúng; viewer → researcher mở được `/app/du-lieu` | Audit `user.role`; cột `role` đổi | Đạt |
| F1.3 Đổi mật khẩu (mật khẩu tạm) | Đăng nhập bằng mật khẩu tạm bị bắt đổi; đổi xong cờ bị xóa; mật khẩu cũ 422, mới 200 | Đúng | Dấu vân tay băm mật khẩu đổi; khóa Redis `user:118:must_change_password` bị xóa; audit `auth.change_password` | Đạt |
| F2.1 Vùng | Tạo, sửa vùng; tải lại vẫn còn; audit | Đúng; vùng thử id 37 | `regions` id 37, audit `region.create`, `region.update` | Đạt |
| F2.3, F2.4 Nhập CSV | Xem trước báo dòng lỗi theo lý do; xác nhận → job trên hàng đợi → bảng `ocean_observations` đủ dòng, không trùng; tệp gốc lên MinIO | Tệp thử 102 dòng: 4 dòng lỗi đúng lý do (format, nan, outside, duplicate), nhập 98 dòng / 49 ô; nhập lại cùng tệp không sinh dòng mới | MySQL đếm 98 dòng, 0 nhóm trùng `(cell, month)`; SHA-256 tệp trên MinIO khớp tệp gốc; log worker `ImportDatasetJob` DONE; Redis `import:version:35` | Đạt |
| F2.5 Thống kê | Min, max, TB, độ lệch chuẩn khớp SQL | Khớp | So với `MIN/MAX/AVG/STDDEV_POP` trên `ocean_observations` | Đạt |
| F2.6 Phiên bản dữ liệu | Kích hoạt bản mới → cache dẫn xuất bị xóa, bản đồ hiện giá trị mới; xóa bản không dùng → xóa dòng số đo, khóa Redis, tệp MinIO | Đúng; ô (row 6, col 14) tháng 2024-11 hiện 31,2345 của bản 2 sau khi kích hoạt | Khóa `values:version:*` cũ không còn; `dataset_versions` đổi `is_active`; MinIO không còn tệp của bản đã xóa | Đạt |
| F3.1-F3.2 Dựng mạng lưới | Job dựng đủ nút cho mọi ô biển; số cạnh 8 hướng khớp đếm SQL, không cạnh vắt qua đất liền; khoảng cách đúng | Vùng thử 37, 8 hướng, h = 1: 49 nút, 156 cạnh | `grid_networks` id 25, `grid_edges`; Redis `network:25:build` status `ready` | Đạt |
| F3.3 Trọng số cạnh | Trọng số = exp(-αΔT² - βΔS²)(1+γ\|cosθ\|) trên giá trị z-score, khớp tính độc lập | **Lần đầu lệch tối đa 0,052** do tính trên giá trị đã làm tròn 3 số lẻ. Đã sửa, chạy lại khớp (lệch ≤ 5e-5) | Python tính lại từ `ocean_observations`; test hồi quy `test_weights_use_unrounded_values` | Đạt sau khi sửa (KT-TH-02) |
| F3.4 Xem mạng lưới | Cạnh vẽ trên bản đồ; bậc TB, số nút cô lập khớp CSDL | Khớp | Response `/networks/25/edges` so với đếm SQL | Đạt |
| F6.1, F6.2 Bản đồ công khai | Lưới và giá trị lấy từ phiên bản đang kích hoạt; cache 24 giờ; đổi tháng gọi lại API | Đúng | Redis `values:version:{id}:month:{m}` TTL 86400; `grid:region:{id}` | Đạt |
| F6.6 Thanh thời gian | Kéo, phát tự động đổi tháng và tô lại màu | Đúng | Network: mỗi tháng một request `values?month=` | Đạt |
| Bearer token (Swagger) | Ma trận quyền như cookie; `auth/logout` thu hồi → 401; hết hạn 8 giờ | Đúng | `personal_access_tokens.expires_at`; viewer gọi API nội bộ 403 | Đạt |
| Redis khởi động lại | Session và trạng thái job còn (AOF bật) | Còn | `docker compose restart redis` rồi đọc lại khóa | Đạt |
| Lưu tiếng Việt | Tên vùng, người dùng có dấu lưu và đọc đúng | Đúng | `HEX(name)` là UTF-8 hợp lệ; utf8mb4_unicode_ci | Đạt |
| Console, Network toàn bộ trang | 0 lỗi Console, không request đỏ ngoài lỗi chủ động (401, 403, 422, 501 đúng chỗ) | 0 lỗi sau khi sửa KT-TH-01 | `browser_console_messages` mức error rỗng | Đạt sau khi sửa (KT-TH-01) |

## 4. Lỗi tìm thấy và đã sửa

| Mã | Lỗi | Nguyên nhân | Sửa | Kiểm lại |
|---|---|---|---|---|
| KT-TH-01 | `TypeError: _leaflet_pos` khi đóng hộp thoại vùng (2/3 lần) | Bản đồ xem khung bị gỡ khi `fitBounds` đang chạy hiệu ứng | Tắt hiệu ứng zoom, `stop()` trước `remove()` (Frontend `7000561`) | 5 lần mở/đóng + 3 lần rời trang nhanh: 0 lỗi |
| KT-TH-02 | Trọng số cạnh F3.3 lệch tới 0,052 | Dùng giá trị hiển thị đã làm tròn | Khóa cache mới `values:...:exact`, trọng số dùng giá trị gốc (Backend `47c864f`) | Lệch ≤ 5e-5; test hồi quy đỏ khi bỏ bản sửa; PHPUnit 55/55 |
| KT-TH-03 | "Tài khoản thử đăng nhập đều sai" | README Frontend ghi mật khẩu của chế độ dữ liệu mẫu, không phải tài khoản thật | README chỉ tới `SEED_*_PASSWORD`; trang đăng nhập (chỉ ở Dev) có nút điền email (Frontend `5f52039`) | `Hash::check` đúng cho cả 3 tài khoản; đăng nhập được cả 3 vai trò |
| KT-TH-04 | Giao diện điện thoại tràn ngang 600-700 px, nút nhỏ, thanh thời gian khuất | `.sr-only` trong bảng thoát vùng cuộn; lưới 2 cột đặt nội tuyến; `100vh` trên điện thoại | `src/styles/responsive.css` + sửa bố cục (Frontend `3c49de8`, roadmap N2) | 10 cỡ màn hình (320-1920 px) × 11 trang × 4 vai trò: không tràn, vùng chạm ≥ 36 px, thanh thời gian không bị che, 0 lỗi trang |

## 5. Lỗi và điểm còn mở

| Mã | Mức | Mô tả | Đề xuất |
|---|---|---|---|
| KT-TH-05 | Trung bình | Form sửa tài khoản gửi kèm `is_active`: hai quản trị viên sửa cùng lúc có thể ghi đè trạng thái khóa của nhau | Chỉ gửi trường đã đổi, hoặc kiểm `updated_at` |
| KT-TH-06 | Thấp | Trang Vùng mất vùng đang chọn khi tải lại (trang Mạng lưới thì giữ) | Lưu vùng chọn vào URL như trang Mạng lưới |
| KT-TH-07 | Thấp | Trang Dữ liệu lấy danh sách tháng từ phiên bản đang kích hoạt dù đang chọn phiên bản khác | Gọi tháng theo `dataset_version_id` |
| KT-TH-08 | Thấp | Menu tài khoản có "Thông báo" trỏ `/app/thong-bao` (Đ6); viewer bấm vào bị chặn | Ẩn mục với viewer đến khi có F1.10 |
| KT-TH-09 | Trung bình (G2) | Cờ bắt đổi mật khẩu, trạng thái nhập và dựng mạng chỉ nằm trong Redis: `FLUSHALL` làm mất | Đã biết từ khi chốt ERD; ghi vào runbook sao lưu Redis (AOF) |
| KT-TH-10 | Thấp | MinIO còn một tệp mồ côi `raw/1/5212…csv` từ lần thử trước | Thêm lệnh dọn tệp không có phiên bản |
| KT-TH-11 | Thấp | Đổi vùng trên bản đồ gọi `values?month=` hai lần | Gộp truy vấn khi vùng và tháng đổi cùng lúc |

Dữ liệu thử còn trên Dev (để đối chiếu lại; xóa được qua giao diện): vùng id 37, phiên bản id 35, mạng lưới id 25, tài khoản id 118, một token Dev sẽ tự hết hạn.

## 6. Phần dữ liệu mẫu và phần chưa nối API

- Ở chế độ API thật (`VITE_USE_MOCK=false`, mặc định trong compose), giao diện chỉ gọi API có trong danh sách `STAGE_APIS` (`src/services/client.ts`). Mọi chức năng đợt sau (chạy DBSCAN, hàng loạt, so sánh, công bố, nhật ký, phản hồi, thông báo, báo cáo, mẫu cấu hình, T-S, vector dòng chảy) trả 501 với thông báo "Chức năng này thuộc đợt phát triển sau, chưa có API thật ở Đợt 1". Đây là cố ý, không phải dữ liệu giả hiển thị như thật.
- Bộ dữ liệu mẫu (`src/services/mock/`) và danh sách tài khoản mẫu ở trang đăng nhập chỉ chạy khi `VITE_USE_MOCK=true`.
- F2.2 tải từ Copernicus chưa làm (cần tài khoản Copernicus Marine).

## 7. Ma trận luồng đã kiểm chứng

| Luồng | UI | API | Backend/job | MySQL | Redis | MinIO | Tải lại | Kết quả |
|---|---|---|---|---|---|---|---|---|
| F1.1 Đăng nhập | ✅ | ✅ | ✅ | ✅ audit | ✅ session, rate limit | N/A | ✅ | Đạt |
| F1.3 Đổi mật khẩu | ✅ | ✅ | ✅ | ✅ | ✅ cờ | N/A | ✅ | Đạt |
| F1.4 Tài khoản | ✅ | ✅ | ✅ | ✅ | N/A | N/A | ✅ | Đạt (mở KT-TH-05) |
| F1.5 Vai trò | ✅ | ✅ | ✅ | ✅ | N/A | N/A | ✅ | Đạt |
| F2.1 Vùng | ✅ | ✅ | ✅ | ✅ | ✅ `grid:region` | N/A | ✅ | Đạt (mở KT-TH-06) |
| F2.3, F2.4 Nhập CSV | ✅ | ✅ | ✅ hàng đợi | ✅ | ✅ `import:version`, `upload:` | ✅ SHA-256 | ✅ | Đạt |
| F2.5 Thống kê | ✅ | ✅ | ✅ | ✅ | ✅ | N/A | ✅ | Đạt (mở KT-TH-07) |
| F2.6 Phiên bản | ✅ | ✅ | ✅ | ✅ | ✅ xóa cache | ✅ xóa tệp | ✅ | Đạt |
| F3.1-F3.2 Mạng lưới | ✅ | ✅ | ✅ hàng đợi | ✅ | ✅ `network:build` | N/A | ✅ | Đạt |
| F3.3 Trọng số | ✅ | ✅ | ✅ | ✅ | ✅ `:exact` | N/A | ✅ | Đạt sau sửa |
| F3.4 Xem mạng lưới | ✅ | ✅ | ✅ | ✅ | N/A | N/A | ✅ | Đạt |
| F6.1, F6.2, F6.6 Bản đồ | ✅ | ✅ | ✅ | ✅ | ✅ TTL 86400 | N/A | ✅ | Đạt (mở KT-TH-11) |
| Bearer, Swagger | N/A | ✅ | ✅ | ✅ | N/A | N/A | ✅ | Đạt |
| Giao diện điện thoại (N2) | ✅ | N/A | N/A | N/A | N/A | N/A | ✅ | Đạt |
| F4.x, F5.x, F6.3-F6.5, F6.7-F6.9, F1.6-F1.10 | 501 | chưa có | chưa có | - | - | - | - | N/A (đợt sau) |

## 8. Kế hoạch kiểm thử tiếp theo

Mỗi vòng: chạy → ghi lỗi (mã KT-xx, mức, cách tái hiện) → sửa → chạy lại đúng ca lỗi và cả bộ hồi quy → ghi báo cáo vòng vào `docs/02-ky-thuat/`. Tối thiểu 3 vòng; chỉ dừng khi vòng cuối không còn lỗi mức cao, trung bình.

| Tầng | Công cụ | Việc cần làm | Chuẩn bị |
|---|---|---|---|
| Thành phần (Frontend) | Vitest + Testing Library | Hàm định dạng, bảng màu chú giải, `client.ts` (STAGE_APIS, 501), form đăng nhập, form nhập CSV | Thêm Vitest vào Frontend (chưa có) |
| Thành phần (Backend) | PHPUnit | Giữ 55 test; thêm test cho KT-TH-05..07 khi sửa; F4.3/F4.4 khớp `sklearn.cluster.DBSCAN` khi có Đ5 | Có sẵn |
| Tích hợp | PHPUnit + MySQL, Redis, MinIO thật trong compose | Lặp lại mục 3 bằng script: import → kích hoạt → xóa; đối chiếu SQL, khóa Redis, tệp MinIO | Có sẵn |
| Nghiệp vụ E2E | Playwright | Kịch bản theo vai trò: admin tạo vùng → nhập → dựng mạng; researcher xem; viewer chỉ xem công khai; thêm luồng chạy DBSCAN khi có Đ5 | Có Playwright MCP; nên chuyển thành bộ test Playwright trong repo để chạy lại được |
| Hiệu năng | k6 hoặc ab | `values`, `grid`, `edges` khi có và không có cache; 20 người dùng đồng thời; mục tiêu ở mục 10.2 tài liệu nghiệp vụ | `brew install k6` |
| Bảo mật | gitleaks/trufflehog, semgrep, `composer audit`, `npm audit` | Quét secret trong lịch sử 4 repo; quét mã; IDOR (đổi id vùng, user), CSRF cookie Sanctum, rate limit, tải tệp CSV độc | `brew install gitleaks trufflehog semgrep` |
| Trình duyệt thật | Playwright Chromium, Firefox, WebKit; điện thoại thật | Bản đồ, thanh thời gian, bảng cuộn ngang; Safari iOS (dvh, safe-area), Chrome Android | `npx playwright install firefox webkit`; cần điện thoại thật cho iOS/Android |
| Dữ liệu | SQL + Python | Nhập dữ liệu Khánh Hòa thật 2020-2024 (60 tháng × 1.076 ô); kiểm số dòng, NaN, ngoài khung; so thống kê với NetCDF gốc | Tệp CSV từ `../de_tai_bien/` |
| Phục hồi | docker compose | Dừng worker giữa lúc nhập; khởi động lại MySQL, Redis, MinIO; sao lưu và khôi phục MySQL; mất Redis (KT-TH-09) | Có sẵn |

Thứ tự đề xuất: vòng 1 sửa KT-TH-05..08 + thêm Vitest + quét secret; vòng 2 dữ liệu thật + hiệu năng + trình duyệt thật; vòng 3 phục hồi + hồi quy toàn bộ trước khi sang Đ5.
