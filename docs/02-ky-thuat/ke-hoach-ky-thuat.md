# Kế hoạch kỹ thuật

> Cập nhật: 2026-12-03 · Bước 07 (`/build`) · Trạng thái: **chờ duyệt** · Đầu vào cho `architecture.md` (Bước 08)
>
> Đi kèm: [PRD](../03-san-pham/prd.md) · [Công nghệ đã chốt](cong-nghe-da-chot.md) · [Kế hoạch build](ke-hoach-build.md)
> Mô hình dữ liệu theo **mục 11 ERD** của tài liệu phân tích bản trên Google Drive (14 bảng). Phần nào mình thêm ngoài ERD đều ghi **(bổ sung)**.

## 1. Kiến trúc tổng quan

```
Trình duyệt (React SPA: trang công khai + khu nghiên cứu/quản trị)
   │  HTTPS, cookie phiên Sanctum (cùng tên miền)
   ▼
Nginx ── /            → tệp tĩnh React đã build
      ── /api, /sanctum → PHP-FPM (Laravel 13 API)
                              │ đọc/ghi          │ đẩy job           │ tệp
                              ▼                  ▼                   ▼
                          MySQL 8          Redis (queue,        MinIO (S3)
                              ▲             cache, session)          ▲
                              │                  │ lấy job           │
                          Worker Laravel (container riêng): DbscanService,
                          nhập CSV, dựng mạng lưới, báo cáo
                              │ gọi tiến trình con (1 lần / lô)
                              ▼
                          Python 3.12 (cùng image worker): Silhouette, Davies-Bouldin;
                          NetCDF → CSV
                                          Copernicus Marine (F2.2, tùy chọn)
```

Luồng chạy một lần (F4.3-F4.5): giao diện gửi tham số → `RunController` kiểm tra quyền, đầu vào và việc vùng đã có mạng lưới (với F4.5) → tạo `clustering_runs` trạng thái `queued` → đẩy `RunDbscanJob` vào hàng `default` → trả mã lần chạy ngay (HTTP 202) → giao diện hỏi trạng thái mỗi 2-3 giây → worker nạp dữ liệu tháng và chuẩn hóa → chạy DbscanService → ghi nhãn gộp → gọi Python tính số cụm, tỷ lệ nhiễu, Silhouette, Davies-Bouldin, số mảnh không gian (F5.1) → lưu chỉ số, trạng thái `done` hoặc `failed`. ARI giữa hai tháng tính bằng PHP trong job riêng.

### 1.1 DbscanService

- Một lớp mở rộng cụm dùng chung (hàng đợi BFS, nhãn `-1` cho nhiễu, MinPts **tính cả điểm đang xét**, giống `sklearn`). Ba chiến lược tìm láng giềng (`regionQuery`) cài riêng:
  - `BaselineNeighbors` (F4.3): Euclidean trên (nhiệt độ, độ mặn) đã chuẩn hóa.
  - `SpatialNeighbors` (F4.4): Euclidean có trọng số trên (nhiệt độ, độ mặn, vĩ độ, kinh độ) đã chuẩn hóa.
  - `NetworkNeighbors` (F4.5): ứng viên là các ô đi được trong h bước trên mạng lưới; khoảng cách kết hợp D(p, q); tùy chọn ε thích nghi.
- Không dùng thư viện phân cụm. Có hằng `ALGO_VERSION` lưu vào mỗi lần chạy (10.4).
- Danh sách ứng viên h bước của mạng lưới tính một lần cho mỗi (mạng lưới, h) và giữ trong bộ nhớ worker suốt lô (10.2 #5). Trọng số từ Δ nhiệt độ, Δ độ mặn phụ thuộc tháng nên tính trong lần chạy; `grid_edges.distance` chỉ lưu khoảng cách không gian.

### 1.2 Python

- `python/to_csv.py`: dựa trên `../de_tai_bien/to_csv.py`, thêm tham số `--input`, `--output`, `--depth-index` (bản cũ cố định `data_full/*.nc`).
- `python/metrics.py`: đọc 1 tệp JSON gồm danh sách cạnh của mạng lưới và nhiều lần chạy `{edges, runs: [{run_id, features, labels}]}`, trả JSON `{run_id, n_clusters, noise_ratio, silhouette, davies_bouldin, spatial_fragments}`; Silhouette, Davies-Bouldin bỏ điểm nhiễu, dưới 2 cụm thì `null` (theo F5.1, quyết định 03/12).
- Gọi bằng `Symfony\Process` từ job, với thời gian chờ tối đa; tệp trao đổi để trong thư mục tạm của worker. Khi chạy lô, gom nhiều lần chạy vào một lần gọi (10.2 #7).
- Script sinh dữ liệu đối chiếu `python/make_sklearn_fixtures.py`: chạy `sklearn.cluster.DBSCAN` trên vài tháng mẫu, ghi JSON làm fixture cho test PHPUnit (10.4).

## 2. Cấu trúc thư mục (chỉ phần mới)

Laravel chưa có trong bảng của [folder-structure](../../.claude/rules/folder-structure.md) → theo quy ước mặc định của Laravel 13. React theo layout `react-enterprise-boilerplate` trong rule đó.

```
KhanhHoa-Marine-DBSCAN-Backend/
├── app/
│   ├── Http/Controllers/Api/V1/   # Auth, Public, Region, DatasetVersion, Network, Run, Batch,
│   │                              # Comparison, Publication, Template, Report, User, AuditLog,
│   │                              # Feedback, Notification
│   ├── Http/Requests/             # FormRequest kiểm tra đầu vào
│   ├── Http/Resources/            # định dạng JSON trả về
│   ├── Policies/                  # quyền theo ma trận mục 7
│   ├── Jobs/                      # RunDbscanJob, ImportDatasetJob, BuildNetworkJob,
│   │                              # ComputeMetricsJob, ComputeAriJob, GenerateReportJob, DownloadCopernicusJob
│   ├── Services/Dbscan/           # DbscanService + 3 chiến lược láng giềng + Normalizer
│   ├── Services/Grid/             # NetworkBuilder, NeighborCache
│   ├── Services/Import/           # CsvImporter (chép từ ../web, sửa theo ERD)
│   ├── Services/Metrics/          # ClusterStats (PHP), PythonMetricsClient, AriCalculator
│   ├── Services/Publication/      # PublishService (transaction + xóa cache)
│   └── Models/
├── database/migrations/           # 14 bảng ERD + phần bổ sung
├── python/                        # to_csv.py, metrics.py, make_sklearn_fixtures.py, requirements.txt
├── tests/Unit/Dbscan/             # test đối chiếu sklearn
└── Dockerfile                     # stage php-fpm và stage worker (có Python)

KhanhHoa-Marine-DBSCAN-Frontend/src/
├── components/   # nút, ô nhập, thẻ, bảng, modal theo DESIGN.md
├── features/     # map, runs, batches, comparison, admin, auth, notifications
├── pages/        # S01-S17 (PRD mục 4)
├── hooks/        # useAuth, usePermission (chỉ ẩn/hiện, quyền thật ở API)
├── services/     # API client (axios, withCredentials, XSRF), TanStack Query
├── store/        # trạng thái giao diện nhỏ (vùng, tháng đang chọn)
├── styles/       # tokens.css = DESIGN.md mục 9
└── utils/

KhanhHoa-Marine-DBSCAN-INfra/
├── docker-compose.yml · docker-compose.dev.yml · docker-compose.prod.yml
├── nginx/default.conf
├── minio/init.sh                  # tạo bucket, đặt chế độ riêng tư
├── scripts/backup-mysql.sh
├── Makefile · .env.example
```

## 3. Dịch vụ Docker

| Service | Image | Vai trò | Cổng ngoài (dev) |
|---|---|---|---|
| `nginx` | nginx:1.27-alpine + frontend đã build | Cửa vào duy nhất | 8088 |
| `app` | Backend stage php-fpm (PHP 8.4) | API | - |
| `worker-default` | Backend stage worker | `queue:work redis --queue=default,maintenance` | - |
| `worker-batch` | Backend stage worker | `queue:work redis --queue=batch`, 1-2 bản, giới hạn CPU | - |
| `scheduler` | Backend stage worker | `schedule:work` (dọn tệp tạm, sao lưu) | - |
| `mysql` | mysql:8.4 | CSDL | 3307 |
| `redis` | redis:7-alpine | Queue, cache, session | 6380 |
| `minio` + `minio-init` | minio/minio, minio/mc | Lưu trữ tệp | 9010 (API), 9011 (console) |
| `vite` (chỉ dev) | node:22-alpine | Dev server React | 5173 |

Cổng ngoài lệch khỏi mặc định (3306, 6379, 9000) để không trùng MySQL, Redis, MinIO cài bằng Homebrew trên máy. Ở bản prod, chỉ `nginx` mở cổng 80/443; MySQL, Redis, MinIO chỉ dùng mạng nội bộ (multi-app-infra.md). Dữ liệu prod gắn vào thư mục trên máy chủ, không dùng named volume (docker.md mục 13).

## 4. Mô hình dữ liệu

### 4.1 Bảng theo ERD mục 11

Kiểu theo ERD: tọa độ `DECIMAL(9,6)`, tháng `CHAR(7)`, chỉ số `DOUBLE`, `id` BIGINT UNSIGNED tự tăng.

| Kho | Bảng | Cột chính (ERD) | Quan hệ, ràng buộc (ERD) |
|---|---|---|---|
| D1 | `regions` | name, lat_min, lat_max, lon_min, lon_max | - |
| D1 | `dataset_versions` | region_id, code, period_from, period_to, file_path, is_active | FK regions |
| D1 | `cells` | region_id, row, col, latitude, longitude | UNIQUE (region_id, row, col) |
| D1 | `observations` | cell_id, dataset_version_id, time, thetao, so, uo, vo (FLOAT) | UNIQUE (dataset_version_id, cell_id, time); CASCADE |
| D2 | `grid_networks` | region_id, h, connectivity, node_count, edge_count | FK regions |
| D2 | `grid_edges` | network_id, from_cell_id, to_cell_id, distance | UNIQUE (network_id, from_cell_id, to_cell_id); CASCADE |
| D3 | `run_batches` | user_id, total_runs, done_runs, status | FK users |
| D3 | `clustering_runs` | user_id, batch_id, dataset_version_id, network_id, method, month, eps, min_pts, w_t, w_s, w_x, status, n_clusters, noise_ratio, silhouette, davies_bouldin, spatial_fragments, ari_prev_month, runtime_ms, is_published | INDEX (month, method, is_published); INDEX (dataset_version_id, method, month); batch_id, network_id SET NULL |
| D3 | `cluster_labels` | run_id, cell_id, label (`-1` = nhiễu) | PK (run_id, cell_id); CASCADE |
| D4 | `users` | name, email, password, role, is_active, locked_until | UNIQUE (email) |
| D4 | `audit_logs` | user_id, action, target_type, target_id, created_at | FK users |
| D5 | `feedbacks` | user_id (NULL), handled_by (NULL), type, content, image_path, status | SET NULL |
| D5 | `notifications` | user_id, type, title, link, read_at | INDEX (user_id, read_at) |
| D6 | `config_templates` | user_id, name, method, params (JSON) | FK users |

Bảng hệ thống của Laravel: `failed_jobs`, `job_batches` (MySQL); session, cache, queue dùng Redis nên không cần bảng `sessions`, `cache`, `jobs`.

### 4.2 Bổ sung so với ERD - **không áp dụng**

> 03/12/2026: bạn chọn **giữ đúng ERD**, không thêm cột. Bảng dưới chỉ giữ để tham khảo; hệ quả với từng chức năng ghi ở [architecture.md](architecture.md) §9 và §25.

| Bảng | Bổ sung | Lý do |
|---|---|---|
| `clustering_runs` | `region_id` (lặp lại từ dataset_version) + cột sinh `publish_key = IF(is_published, CONCAT(region_id,'|',method,'|',month), NULL)` **UNIQUE** | Bảo đảm ở mức CSDL mỗi bộ (vùng, thuật toán, tháng) một bản công bố (F4.8); ERD chỉ ghi "kiểm tra trong transaction" |
| `clustering_runs` | `algo_version` VARCHAR(20), `params_hash` CHAR(64) + INDEX | Tái lập (10.4); tìm lần chạy trùng để dùng lại (10.2 #4) |
| `clustering_runs` | `extra_params` JSON NULL | Tham số không có cột riêng: cách chuẩn hóa, ε thích nghi |
| `clustering_runs` | `peak_memory_kb` INT, `error_message` TEXT NULL, `started_at`, `finished_at` | F4.3 lưu bộ nhớ đỉnh; F4.3 trạng thái "Lỗi" kèm thông báo |
| `clustering_runs` | `note` VARCHAR(255) NULL, `tag` VARCHAR(50) NULL, `published_at`, `published_by` | F4.7 ghi chú, gắn nhãn; nhật ký công bố |
| `run_batches` | `failed_runs` INT, `config` JSON, `cancelled_at` | F4.6 báo số thành công/lỗi, hủy lô |
| `dataset_versions` | `source` VARCHAR(100), `downloaded_at`, `row_count` INT, `status` ENUM(importing, ready, failed) | F2.6 ghi nguồn, ngày tải; theo dõi job nhập |
| `observations` | INDEX (dataset_version_id, time) | Nạp nhanh một tháng (khóa UNIQUE bắt đầu bằng cell_id không dùng được cho truy vấn theo tháng) |
| `regions` | `description` TEXT NULL, `grid_step` DECIMAL(8,6) (mặc định 1/12) | F2.1 có mô tả; dựng GeoJSON từ tâm ô và bước lưới |
| `users` | `must_change_password` BOOLEAN | F1.7 bắt đổi mật khẩu ở lần đăng nhập kế tiếp |
| `config_templates` | UNIQUE (user_id, name) | F4.9 từ chối tên trùng |

Không lưu nhãn dạng JSON trong lần chạy như `../web` cũ; dùng bảng `cluster_labels` theo ERD. Migration `cells`, `observations`, `clustering_runs` của `../web` được viết lại theo bảng trên.

### 4.3 Khóa Redis

Theo [naming-conventions](../../.claude/rules/naming-conventions.md), tiền tố `khdb:v1`.

| Khóa | Nội dung | TTL |
|---|---|---|
| `khdb:v1:grid:region:{id}` | GeoJSON hình học lưới của vùng | 24 giờ, xóa khi nhập lại dữ liệu vùng |
| `khdb:v1:map:region:{id}:method:{m}:month:{yyyy-mm}` | Mảng nhãn và tóm tắt cụm của bản công bố | Không hết hạn; xóa khi công bố/hủy công bố |
| `khdb:v1:values:version:{id}:month:{yyyy-mm}` | Mảng nhiệt độ, độ mặn, dòng chảy theo thứ tự ô | 24 giờ |
| `khdb:v1:batch:{id}:progress` | Hash total, done, failed | Hết hạn 1 ngày sau khi lô xong |
| `khdb:v1:rate_limit:login:{email}` | Đếm lần đăng nhập sai | 15 phút |

## 5. Lưu trữ tệp (MinIO qua S3)

Một bucket riêng tư `khdb`, chia tiền tố: `raw/` (NetCDF, CSV - F2.2, F2.3), `feedback/` (ảnh - F1.8), `reports/` (báo cáo - F5.5). **Tải xuống đi qua API** (`Storage::download` sau khi kiểm tra quyền), không phát link có chữ ký, để tránh lỗi tên máy nội bộ `minio:9000` và giữ kiểm tra quyền ở backend.

`.env.example` (Backend) sẽ có:

```dotenv
FILESYSTEM_DISK=s3
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_DEFAULT_REGION=us-east-1
AWS_BUCKET=khdb
AWS_ENDPOINT=http://minio:9000
AWS_USE_PATH_STYLE_ENDPOINT=true
```

`config/filesystems.php`: disk `s3` đọc thêm `endpoint` từ `AWS_ENDPOINT` và `use_path_style_endpoint` từ `AWS_USE_PATH_STYLE_ENDPOINT` (MinIO cần path-style). Cần package `league/flysystem-aws-s3-v3`.

Các thao tác phải kiểm tra ở Phase 1 (test tích hợp với MinIO thật trong docker compose):

| Thao tác | Chức năng | Kiểm tra |
|---|---|---|
| Ghi luồng tệp lớn (CSV ≤ 50 MB) | F2.3 | `putFileAs` từ upload, không nạp cả tệp vào RAM |
| Ghi tệp NetCDF từ worker | F2.2 | `writeStream` |
| Đọc lại để nhập | F2.3 | `readStream` trong `ImportDatasetJob` |
| Ghi ảnh ≤ 5 MB, đúng loại | F1.8 | kiểm MIME jpg/png/webp, tên tệp ngẫu nhiên |
| Ghi báo cáo, tải về qua API | F5.5 | `put` + `download` có kiểm quyền |
| Xóa khi thay phiên bản dữ liệu | F2.6 | `delete`, `exists` |

## 6. API dự kiến

Tiền tố `/api/v1`, JSON, phân trang `?page=&per_page=`. Auth: **Không** = công khai · **R** = researcher · **A** = admin. Sanctum SPA: gọi `GET /sanctum/csrf-cookie` trước khi đăng nhập.

| Method | Path | Auth | Mô tả | F |
|---|---|---|---|---|
| POST | `/auth/login` | Không | Đăng nhập email, mật khẩu; khóa 15 phút sau 5 lần sai | F1.1 |
| POST | `/auth/logout` | R/A | Đăng xuất | F1.2 |
| GET | `/auth/me` | R/A | Người dùng hiện tại, vai trò, cờ phải đổi mật khẩu | F1.1 |
| POST | `/auth/change-password` | R/A | Đổi mật khẩu, kiểm mật khẩu cũ | F1.3, F1.7 |
| GET | `/public/regions` | Không | Vùng đã có bản công bố | F6.1 |
| GET | `/public/regions/{id}/grid` | Không | GeoJSON hình học lưới (cache, ETag) | F6.1 |
| GET | `/public/regions/{id}/months` | Không | Tháng có dữ liệu, tháng có bản công bố theo thuật toán | F6.6 |
| GET | `/public/regions/{id}/values?month=` | Không | Mảng nhiệt độ, độ mặn, uo, vo theo thứ tự ô | F6.2, F6.8 |
| GET | `/public/regions/{id}/clusters?month=&method=` | Không | Mảng nhãn + tóm tắt từng cụm của bản công bố | F6.3, F6.5, F6.9 |
| GET | `/public/regions/{id}/cells/{cellId}?month=` | Không | Chi tiết một ô | F6.4 |
| GET | `/public/regions/{id}/comparison?from=&to=` | Không | Chỉ số 3 phương pháp của bản công bố | F5.2, F5.3 |
| POST | `/feedbacks` | Không (giới hạn tần suất) | Gửi phản hồi kèm ảnh | F1.8 |
| GET/POST/PATCH | `/regions`, `/regions/{id}` | A (đọc: R) | Vùng nghiên cứu | F2.1 |
| POST | `/regions/{id}/dataset-versions` | A | Tải CSV lên → `ImportDatasetJob` (kiểm cột, tiền xử lý F2.4) | F2.3, F2.4 |
| POST | `/regions/{id}/downloads` | A | Tải NetCDF từ Copernicus → CSV (job) | F2.2 |
| GET/PATCH/DELETE | `/dataset-versions/{id}` | A | Xem, kích hoạt, xóa/thay đợt dữ liệu | F2.6 |
| GET | `/dataset-versions/{id}/stats?month=` | R/A | Thống kê min, max, TB, độ lệch chuẩn; bảng lọc theo tháng | F2.5 |
| POST | `/regions/{id}/networks` | A | Dựng mạng lưới (h, connectivity) → `BuildNetworkJob` | F3.1-F3.3 |
| GET | `/networks/{id}` · `/networks/{id}/edges` | R/A | Thống kê và cạnh để vẽ | F3.4 |
| GET | `/dataset-versions/{id}/k-distance?month=&k=&method=` | R | Đồ thị k-distance, ε gợi ý (có cache) | F4.2 |
| POST | `/runs` | R | Tạo lần chạy → 202 + id | F4.1, F4.3-F4.5 |
| GET | `/runs` · `/runs/{id}` · `/runs/{id}/labels` | R (A: đọc) | Lịch sử, chi tiết, nhãn | F4.7, F5.1 |
| PATCH/DELETE | `/runs/{id}` | R (của mình) | Ghi chú, gắn nhãn; xóa (không xóa bản đã công bố) | F4.7 |
| POST | `/batches` · GET `/batches/{id}` · POST `/batches/{id}/cancel` | R | Chạy hàng loạt, tiến độ (Redis), hủy | F4.6 |
| GET | `/comparison?dataset_version=&from=&to=` | R | Bảng, chuỗi chỉ số 3 phương pháp (chỉ đọc) | F5.2, F5.3 |
| GET | `/stability?dataset_version=&method=&from=&to=` | R | ARI theo tháng (đã tính sẵn) | F5.4 |
| POST | `/runs/{id}/metrics` | R | Yêu cầu tính lại chỉ số (job) | F5.1 |
| POST | `/runs/{id}/publish` · DELETE `/runs/{id}/publish` | A | Công bố, hủy công bố | F4.8 |
| CRUD | `/config-templates` | R (của mình) | Mẫu cấu hình | F4.9 |
| POST | `/reports` · GET `/reports/{id}/download` | R | Xuất CSV, Excel, PDF (job); PNG bản đồ chụp ở trình duyệt | F5.5 |
| CRUD | `/users` · POST `/users/{id}/reset-password` | A | Tài khoản, vai trò, khóa/mở, mật khẩu tạm | F1.4, F1.5, F1.7 |
| GET | `/audit-logs` | A | Nhật ký hệ thống | F1.6 |
| GET/PATCH | `/feedbacks`, `/feedbacks/{id}` | A | Quản lý phản hồi | F1.9 |
| GET/POST | `/notifications`, `/notifications/unread-count`, `/notifications/{id}/read` | R/A | Thông báo trong ứng dụng | F1.10 |
| GET | `/health` | Không | Kiểm tra sức khỏe cho `make health` | - |

Tài liệu OpenAPI sinh bằng l5-swagger tại `/api/documentation` (chỉ bật ở dev).

## 7. Quyết định chính và đánh đổi

| Quyết định | Vì sao | Không chọn |
|---|---|---|
| Sanctum chế độ SPA cookie | Cùng tên miền, cookie HttpOnly, CSRF có sẵn | Token trong localStorage (lộ khi XSS), JWT tự làm |
| `users.role` + Policy | 2 vai trò, ma trận cố định | Bảng roles/permissions đầy đủ (thừa cho đồ án) |
| Python chạy trong image worker, gọi bằng tiến trình con | Không thêm dịch vụ web Python; dễ gom cả lô | Dịch vụ HTTP Python riêng (thêm framework, mạng nội bộ) |
| Python tính số cụm, tỷ lệ nhiễu, Silhouette, Davies-Bouldin, số mảnh không gian; ARI tính bằng PHP | Bạn chọn theo F5.1 (03/12) | ~~Tính các chỉ số đơn giản bằng PHP~~ (bỏ, 2026-12-03) |
| Hình học lưới tải một lần, mỗi tháng chỉ tải mảng giá trị | Đạt mục tiêu chuyển tháng ≤ 1 s | Trả GeoJSON đầy đủ mỗi tháng |
| Tải tệp đi qua API | Kiểm quyền ở backend, không lộ MinIO | Link có chữ ký (lỗi tên máy, khó thu hồi) |
| Công bố kiểm tra trong transaction có khóa dòng (`SELECT ... FOR UPDATE`) | Giữ đúng ERD (03/12) | ~~UNIQUE trên cột sinh `publish_key`~~ (bỏ, 2026-12-03) |
