# Architecture - Hệ thống phân cụm vùng biển bằng DBSCAN cải tiến

> Cập nhật: 2026-12-04 · Đồng bộ tới commit: chưa có (3 repo chưa có commit) · Trạng thái: ✅ Đã chốt (2026-12-04)
>
> Kiến trúc **mục tiêu** dựng theo Trigger 0 của [architecture-sync](../../.claude/rules/architecture-sync.md) (dự án chưa có code), cùng khung mục với `/achitecture-plan`.
> Ký hiệu: ✅ có trong code · 🔲 đã chốt, chưa code · ⚠️ lệch / cần xem lại · ~~gạch~~ đã bỏ.
> Nguồn: [tài liệu nghiệp vụ](../03-san-pham/nghiep-vu-phan-cum-bien-khanh-hoa.md) (mục 11 ERD) · [PRD](../03-san-pham/prd.md) · [công nghệ đã chốt](cong-nghe-da-chot.md) · [kế hoạch kỹ thuật](ke-hoach-ky-thuat.md) · [DESIGN.md](../06-design/DESIGN.md). Lộ trình: [roadmap.md](../03-san-pham/roadmap.md).

## 1. Tổng quan

Ứng dụng web thử nghiệm phân cụm ô lưới biển theo nhiệt độ và độ mặn bề mặt (Copernicus GLORYS12V1, lưới 1/12°) bằng 3 biến thể DBSCAN tự cài bằng PHP, đánh giá bằng chỉ số định lượng, so sánh và công bố bản đồ cho người xem. Dùng cho nhiều vùng; vùng thử nghiệm Khánh Hòa: 1.076 ô × 60 tháng = 64.560 số đo.

| Thành phần | Vai trò | Trạng thái |
|---|---|---|
| SPA React | Trang công khai (bản đồ, so sánh) + khu nghiên cứu/quản trị | 🔲 |
| API Laravel (PHP-FPM) | Xác thực, phân quyền, dữ liệu, tạo job, đọc kết quả | 🔲 |
| Worker Laravel (2 loại) | Chạy DBSCAN, nhập dữ liệu, dựng mạng lưới, ARI, báo cáo; gọi Python | 🔲 |
| Python 3.12 (trong image worker) | NetCDF → CSV; chỉ số F5.1 | 🔲 |
| MySQL 8.4 | 14 bảng theo ERD | 🔲 |
| Redis 7 | Hàng đợi, cache, session, tiến độ lô, đếm đăng nhập sai | 🔲 |
| MinIO | Tệp NetCDF/CSV, ảnh phản hồi, báo cáo | 🔲 |
| Nginx | Cửa vào duy nhất | 🔲 |

Ba repo: `KhanhHoa-Marine-DBSCAN-Backend`, `-Frontend`, `-INfra` (đều rỗng, nhánh `main`).

## 2. Tech stack

| Lớp | Công nghệ | Phiên bản | Trạng thái |
|---|---|---|---|
| Ngôn ngữ backend | PHP | 8.4 (thỏa `^8.3`) | 🔲 |
| Framework | Laravel | `^13.17` (tạo mới, chép 3 migration + `CsvImporter` từ `../web` rồi sửa theo ERD) | 🔲 |
| Auth | Laravel Sanctum, chế độ SPA cookie | 4.x | 🔲 |
| Hàng đợi | Laravel Queue, driver Redis | - | 🔲 |
| Tài liệu API | l5-swagger (OpenAPI 3) | ⚠️ chưa kiểm tra hỗ trợ Laravel 13 | 🔲 |
| Lưu trữ tệp | Laravel Storage + `league/flysystem-aws-s3-v3` → MinIO | - | 🔲 |
| Báo cáo | barryvdh/laravel-dompdf (PDF), openspout (Excel/CSV) | - | 🔲 |
| CSDL | MySQL (InnoDB, utf8mb4) | 8.4 | 🔲 |
| Cache/queue | Redis | 7 | 🔲 |
| Python | xarray, netCDF4, pandas, numpy, scikit-learn, copernicusmarine | Python 3.12 | 🔲 |
| Frontend | React + Vite + TypeScript, React Router, TanStack Query, axios | React 19, Vite 7 | 🔲 |
| Bản đồ, biểu đồ | Leaflet (`L.canvas`) + react-leaflet; Chart.js + react-chartjs-2 | Leaflet 1.9, Chart.js 4 | 🔲 |
| Hạ tầng | Docker compose (base/dev/prod), Nginx 1.27, Makefile | Docker 28.4 | 🔲 |
| Kiểm thử | PHPUnit 12, Vitest, Playwright | - | 🔲 |

## 3. Cấu trúc thư mục

Laravel theo quy ước mặc định (chưa có trong [folder-structure](../../.claude/rules/folder-structure.md)); React theo layout `react-enterprise-boilerplate`. Chi tiết: [kế hoạch kỹ thuật §2](ke-hoach-ky-thuat.md#2-cấu-trúc-thư-mục-chỉ-phần-mới).

```
KhanhHoa-Marine-DBSCAN-Backend/          🔲
├── app/Http/Controllers/Api/V1/          # controller mỏng theo nhóm API (§10)
├── app/Http/Requests/ · Resources/ · Middleware/
├── app/Policies/                         # ma trận quyền mục 7
├── app/Jobs/                             # RunDbscanJob, ImportDatasetJob, BuildNetworkJob, ComputeAriJob,
│                                         # GenerateReportJob, DownloadCopernicusJob
├── app/Services/Dbscan/                  # DbscanService + BaselineNeighbors, SpatialNeighbors, NetworkNeighbors, Normalizer
├── app/Services/Grid/                    # NetworkBuilder, NeighborCache
├── app/Services/Import/                  # CsvImporter
├── app/Services/Metrics/                 # PythonMetricsClient, AriCalculator
├── app/Services/Publication/             # PublishService
├── app/Models/                           # 14 model theo ERD
├── database/migrations/                  # 14 bảng ERD
├── python/                               # to_csv.py, metrics.py, make_sklearn_fixtures.py, requirements.txt
├── tests/                                # Unit (Dbscan, đối chiếu sklearn), Feature (API, quyền)
└── Dockerfile                            # stage php-fpm + stage worker (có Python)

KhanhHoa-Marine-DBSCAN-Frontend/src/     🔲
├── components/ features/ pages/ hooks/ services/ store/ styles/ utils/

KhanhHoa-Marine-DBSCAN-INfra/            🔲
├── docker-compose.yml · docker-compose.dev.yml · docker-compose.prod.yml · Makefile · .env.example
├── nginx/default.conf · minio/init.sh · scripts/backup-mysql.sh
```

## 4. Sơ đồ kiến trúc hệ thống

```mermaid
flowchart LR
  subgraph Client["Trình duyệt"]
    SPA["🔲 React SPA<br/>công khai + nghiên cứu/quản trị"]
  end
  subgraph Host["Docker compose"]
    NGX["🔲 Nginx :8088 dev / :443 prod"]
    API["🔲 app: Laravel 13 PHP-FPM"]
    WD["🔲 worker-default<br/>queue default, maintenance"]
    WB["🔲 worker-batch<br/>queue batch, 1-2 bản"]
    SCH["🔲 scheduler"]
    PY["🔲 Python 3.12<br/>to_csv.py, metrics.py"]
    DB[("🔲 MySQL 8.4")]
    RD[("🔲 Redis 7")]
    S3[("🔲 MinIO bucket khdb")]
  end
  CMEMS["Copernicus Marine<br/>GLORYS12V1"]

  SPA -- "HTTPS, cookie Sanctum" --> NGX
  NGX -- "/ tệp tĩnh" --> SPA
  NGX -- "/api, /sanctum" --> API
  API --> DB
  API -- "session, cache, đẩy job" --> RD
  API -- "upload, download qua API" --> S3
  WD -- "lấy job" --> RD
  WB -- "lấy job" --> RD
  WD --> DB
  WB --> DB
  WD --> S3
  WD -- "tiến trình con" --> PY
  WB -- "tiến trình con" --> PY
  PY -- "F2.2 (tùy chọn)" --> CMEMS
  SCH --> RD
```

## 5. Module

| Module | Trách nhiệm | Chức năng | Vị trí | Trạng thái |
|---|---|---|---|---|
| Auth & Users | Đăng nhập/đăng xuất, đổi mật khẩu, khóa tạm, tài khoản, vai trò, nhật ký | F1.1-F1.7 | `Api/V1/AuthController`, `UserController`, `AuditLogController`, `Policies/` | 🔲 |
| Feedback & Notifications | Gửi/quản lý phản hồi, thông báo trong ứng dụng | F1.8-F1.10 | `FeedbackController`, `NotificationController` | 🔲 |
| Regions & Datasets | Vùng, nhập CSV, tiền xử lý, phiên bản dữ liệu, thống kê, tải Copernicus | F2.1-F2.6 | `RegionController`, `DatasetVersionController`, `ImportDatasetJob`, `DownloadCopernicusJob`, `Services/Import` | 🔲 |
| Grid Network | Sinh nút, cạnh, khoảng cách; danh sách láng giềng h bước | F3.1-F3.4 | `NetworkController`, `BuildNetworkJob`, `Services/Grid` | 🔲 |
| Clustering | Cấu hình, gợi ý tham số, 3 thuật toán, lô, lịch sử, mẫu cấu hình | F4.1-F4.7, F4.9 | `RunController`, `BatchController`, `TemplateController`, `RunDbscanJob`, `Services/Dbscan` | 🔲 |
| Publication | Công bố/hủy công bố, cache bản công bố | F4.8 | `PublicationController`, `Services/Publication` | 🔲 |
| Evaluation | Chỉ số F5.1 (Python), so sánh, ARI, báo cáo | F5.1-F5.5 | `ComparisonController`, `ReportController`, `Services/Metrics`, `ComputeAriJob`, `GenerateReportJob` | 🔲 |
| Public & Map | API công khai cho bản đồ, so sánh; lọc mùa gió | F6.1-F6.9, F5.2-F5.3, N1 | `PublicController` + `features/map`, `features/comparison` | 🔲 |

## 6. Luồng request

`Trình duyệt → Nginx → PHP-FPM → middleware (CORS cùng origin, session, Sanctum stateful, throttle) → FormRequest (kiểm đầu vào) → Policy (quyền) → Controller → Service → Eloquent/Redis/Storage → Resource (JSON)`. 🔲

- Việc nặng (thuật toán, nhập dữ liệu, dựng mạng, báo cáo) chỉ tạo bản ghi + đẩy job, trả **202** kèm id; giao diện hỏi trạng thái 2-3 giây/lần.
- API công khai `/api/v1/public/*` không cần đăng nhập, chỉ đọc bản công bố, có cache Redis.

## 7. Authentication

🔲 Sanctum chế độ SPA cookie: `GET /sanctum/csrf-cookie` → `POST /api/v1/auth/login` → cookie phiên HttpOnly; mọi request thay đổi dữ liệu gửi `X-XSRF-TOKEN`. Session lưu Redis. Mật khẩu bcrypt (cost ≥ 12).

- Khóa tạm: đếm lần sai trong Redis `khdb:v1:rate_limit:login:{email}`; lần thứ 5 → ghi `users.locked_until = now + 15 phút` (F1.1).
- `users.is_active = false` → từ chối đăng nhập (F1.4).
- F1.7 "bắt buộc đổi mật khẩu lần đăng nhập kế tiếp": ERD không có cột cờ → khóa Redis `khdb:v1:user:{id}:must_change_password` (§25 G2); `GET /auth/me` trả cờ này để giao diện chuyển sang đổi mật khẩu. 🔲

## 8. Authorization

🔲 Hai vai trò trong `users.role` (`researcher`, `admin`); Người xem không có tài khoản. Gate/Policy theo ma trận mục 7 tài liệu nghiệp vụ, khóa quyền dạng `resource.action` (RBAC.md, mức "single role enum"). Frontend chỉ ẩn/hiện menu (`usePermission`), quyền thật kiểm ở API.

| Nhóm quyền | researcher | admin |
|---|---|---|
| `runs.*`, `batches.*`, `templates.*`, `reports.*`, `comparison.read`, `stability.read` | ✓ | đọc |
| `regions.*`, `datasets.*`, `networks.write`, `runs.publish`, `users.*`, `audit_logs.read`, `feedbacks.manage` | - | ✓ |
| `datasets.stats`, `networks.read`, `notifications.*` | ✓ | ✓ |

Ràng buộc theo chủ sở hữu (service layer): researcher chỉ sửa/xóa lần chạy, mẫu cấu hình của mình; không xóa lần chạy đã công bố.

## 9. Database

🔲 MySQL 8.4, **đúng 14 bảng ERD mục 11** (chốt 2026-12-04, không thêm cột). Kiểu: tọa độ `DECIMAL(9,6)`, tháng `CHAR(7)`, chỉ số `DOUBLE`, số đo `FLOAT`. Cột chi tiết: [nghiệp vụ §11.3](../03-san-pham/nghiep-vu-phan-cum-bien-khanh-hoa.md#113-mức-vật-lý).

```mermaid
erDiagram
  regions ||--o{ dataset_versions : ""
  regions ||--o{ cells : ""
  regions ||--o{ grid_networks : ""
  cells ||--o{ observations : ""
  dataset_versions ||--o{ observations : ""
  grid_networks ||--o{ grid_edges : ""
  cells ||--o{ grid_edges : "from/to"
  users ||--o{ run_batches : ""
  users ||--o{ clustering_runs : ""
  run_batches |o--o{ clustering_runs : ""
  dataset_versions ||--o{ clustering_runs : ""
  grid_networks |o--o{ clustering_runs : ""
  clustering_runs ||--o{ cluster_labels : ""
  cells ||--o{ cluster_labels : ""
  users ||--o{ config_templates : ""
  users ||--o{ notifications : ""
  users |o--o{ feedbacks : "gửi / xử lý"
  users ||--o{ audit_logs : ""
  clustering_runs {
    bigint id PK
    bigint dataset_version_id FK
    bigint network_id FK "NULL"
    bigint batch_id FK "NULL"
    enum method
    char7 month
    double eps
    int min_pts
    enum status
    double silhouette "NULL"
    double ari_prev_month "NULL"
    bool is_published
  }
  cluster_labels {
    bigint run_id PK
    bigint cell_id PK
    int label "-1 = nhiễu"
  }
```

Ràng buộc, chỉ mục theo ERD: `uniq_users_email`, `uniq_cells_region_id_row_col`, `uniq_observations_dataset_version_id_cell_id_time`, `uniq_grid_edges_network_id_from_cell_id_to_cell_id`, `idx_clustering_runs_month_method_is_published`, `idx_clustering_runs_dataset_version_id_method_month`, PK `(run_id, cell_id)`, `idx_notifications_user_id_read_at`. CASCADE cho `observations`, `grid_edges`, `cluster_labels`; SET NULL cho `batch_id`, `network_id`, `feedbacks.user_id`, `handled_by`.

Cách dùng ERD không thêm cột:

| Yêu cầu | Cách làm | Trạng thái |
|---|---|---|
| Một bản công bố mỗi (vùng, method, month) | Transaction + `SELECT ... FOR UPDATE` các lần chạy cùng vùng (join `dataset_versions`), method, month; bỏ cờ cũ, đặt cờ mới | 🔲 |
| Dùng lại lần chạy trùng (10.2 #4) | So khớp `dataset_version_id, network_id, method, month, eps, min_pts, w_t, w_s, w_x`, `status = done` (chỉ mục `(dataset_version_id, method, month)`); đổi `ALGO_VERSION` thì không dùng lại lần chạy cũ (G1) | 🔲 |
| ENUM `method` | `baseline`, `spatial`, `network`, `network_adaptive` (G4) | 🔲 |
| Số lần lỗi của lô | Đếm `clustering_runs` theo `batch_id`, `status = failed` | 🔲 |
| Tham số h của F4.5 | Thuộc `grid_networks.h`; chọn h = chọn mạng lưới | 🔲 |
| Trọng số cạnh theo T, S, dòng chảy (F3.3) | `grid_edges.distance` lưu khoảng cách không gian; phần theo T, S, dòng chảy tính lúc chạy | 🔲 |
| Nạp số đo một tháng | Dùng tiền tố `dataset_version_id` của khóa UNIQUE rồi lọc `time` (64.560 dòng/phiên bản, đủ nhanh) | 🔲 |

## 10. API

🔲 REST JSON, tiền tố `/api/v1`, danh từ số nhiều. Lỗi dạng `{message, errors?}` của Laravel (422 kiểm đầu vào, 401, 403, 404, 409 xung đột công bố/lô đang chạy, 429 khóa tạm/giới hạn tần suất). Danh sách đủ theo chức năng: [đối chiếu chức năng](../03-san-pham/doi-chieu-chuc-nang.md).

| Nhóm | Endpoint chính | Auth |
|---|---|---|
| Auth | `POST /auth/login`, `POST /auth/logout`, `GET /auth/me`, `POST /auth/change-password` | Không / R,A |
| Công khai | `GET /public/regions`, `/public/regions/{id}/grid`, `/months`, `/values?month=`, `/clusters?month=&method=`, `/cells/{cellId}?month=`, `/comparison?from=&to=`; `POST /feedbacks` | Không |
| Vùng, dữ liệu | `GET/POST/PATCH /regions`; `POST /regions/{id}/dataset-versions` (upload CSV); `POST /regions/{id}/downloads`; `GET/PATCH/DELETE /dataset-versions/{id}`; `GET /dataset-versions/{id}/stats` | A (stats: R,A) |
| Mạng lưới | `POST /regions/{id}/networks`; `GET /networks/{id}`, `/networks/{id}/edges` | A / R,A |
| Phân cụm | `POST /runs` (202); `GET /runs`, `/runs/{id}`, `/runs/{id}/labels`; `DELETE /runs/{id}`; `GET /dataset-versions/{id}/k-distance`; `POST /batches`, `GET /batches/{id}`, `POST /batches/{id}/cancel`; CRUD `/config-templates` | R |
| Công bố | `POST /runs/{id}/publish`, `DELETE /runs/{id}/publish` | A |
| Đánh giá | `GET /comparison`, `GET /stability`, `POST /runs/{id}/metrics`, `POST /reports`, `GET /reports/{id}/download` | R |
| Quản trị | CRUD `/users`, `POST /users/{id}/reset-password`; `GET /audit-logs`; `GET/PATCH /feedbacks` | A |
| Thông báo | `GET /notifications`, `/notifications/unread-count`, `POST /notifications/{id}/read` | R,A |
| Hệ thống | `GET /health`; `/api/documentation` (chỉ dev) | Không |

## 11. Luồng nghiệp vụ chính

### 11.1 Chạy một lần (F4.3-F4.5, F5.1)

```mermaid
sequenceDiagram
  participant UI as React (S05)
  participant API as RunController
  participant Q as Redis queue default
  participant W as RunDbscanJob / DbscanService
  participant DB as MySQL
  participant PY as metrics.py
  UI->>API: POST /api/v1/runs {dataset_version, method, month, eps, min_pts, w_*, network?}
  alt F4.5 mà vùng chưa có mạng lưới
    API-->>UI: 422 cần dựng mạng lưới (F3)
  else hợp lệ
    API->>DB: tìm lần chạy trùng (done) 
    API->>DB: INSERT clustering_runs (queued)
    API->>Q: đẩy RunDbscanJob
    API-->>UI: 202 {id}
  end
  loop mỗi 2-3 giây
    UI->>API: GET /runs/{id}
  end
  Q->>W: lấy job
  W->>DB: nạp số đo tháng + cạnh mạng lưới
  W->>W: chuẩn hóa, regionQuery, mở rộng cụm (nhiễu -1)
  W->>DB: INSERT cluster_labels gộp 500-1.000 dòng/câu
  W->>PY: JSON {edges, runs:[features, labels]}
  PY-->>W: n_clusters, noise_ratio, silhouette, davies_bouldin, spatial_fragments
  W->>DB: UPDATE chỉ số, runtime_ms, status done | failed
```

### 11.2 Chạy hàng loạt (F4.6) 🔲

`POST /batches` → kiểm tra người dùng chưa có lô `running` (409 nếu có) → tạo `run_batches` → với mỗi (tháng, thuật toán): dùng lại lần chạy trùng hoặc tạo `clustering_runs` + job vào hàng `batch` → bộ đếm Redis `khdb:v1:batch:{id}:progress` → `NeighborCache` giữ danh sách láng giềng trong worker → chỉ số gom theo nhóm lần chạy, gọi Python một lần mỗi nhóm → xong lô: cập nhật `run_batches.done_runs/status`, đẩy `ComputeAriJob`, tạo `notifications` (F1.10). Hủy lô: `status = cancelled`, job còn lại tự bỏ qua.

### 11.3 Công bố (F4.8) 🔲

`POST /runs/{id}/publish` (admin, lần chạy `done`) → transaction: khóa các lần chạy cùng (vùng, method, month) → nếu đã có bản công bố và chưa xác nhận thay → 409 kèm bản cũ → có `confirm=true` thì bỏ cờ bản cũ, đặt cờ bản mới → ghi `audit_logs` → xóa `khdb:v1:map:region:{id}:method:{m}:month:{yyyy-mm}`.

### 11.4 Nhập dữ liệu (F2.3, F2.4, F2.6) 🔲

Upload CSV (≤ 50 MB) → lưu MinIO `raw/` → `dataset_versions` + `ImportDatasetJob` (hàng `maintenance`) → kiểm cột `time,row,col,latitude,longitude,thetao,so,uo,vo` → loại NaN/ô đất liền → upsert `cells` → insert gộp `observations` trong transaction → xóa cache lưới/giá trị của vùng.

## 12. Dependency graph

```mermaid
flowchart TD
  Controllers --> Policies
  Controllers --> Services
  Controllers --> Jobs
  Jobs --> Services
  Services --> Models
  DbscanService --> Normalizer
  DbscanService --> NeighborStrategies["Baseline / Spatial / Network Neighbors"]
  NeighborStrategies --> NeighborCache
  NeighborCache --> NetworkBuilder
  RunDbscanJob --> DbscanService
  RunDbscanJob --> PythonMetricsClient
  ComputeAriJob --> AriCalculator
  PublishService --> Cache["Redis cache"]
  Models --> MySQL
```

Frontend: `pages → features → services (API client, TanStack Query) → hooks/components`; `features/map` dùng chung lớp lưới cho S01, S02. 🔲

## 13. External services

| Dịch vụ | Dùng cho | Cách gọi | Trạng thái |
|---|---|---|---|
| Copernicus Marine (GLORYS12V1) | F2.2 tải NetCDF (Could; dữ liệu Khánh Hòa đã có sẵn) | `copernicusmarine` trong `DownloadCopernicusJob` → `to_csv.py` | 🔲 🔑 cần tài khoản |
| MinIO (S3) | Tệp gốc, ảnh, báo cáo | Laravel Storage driver S3, path-style | 🔲 |
| OpenStreetMap tiles | Nền bản đồ F6.1 | Leaflet tile layer từ trình duyệt | 🔲 |

## 14. Configuration

Chỉ ghi tên biến và mục đích, không ghi giá trị. 🔲

| Repo | Biến | Mục đích |
|---|---|---|
| Backend | `APP_ENV`, `APP_KEY`, `APP_URL` | Laravel |
| Backend | `DB_CONNECTION`, `DB_HOST`, `DB_PORT`, `DB_DATABASE`, `DB_USERNAME`, `DB_PASSWORD` | MySQL |
| Backend | `REDIS_HOST`, `REDIS_PORT`, `REDIS_PASSWORD`, `QUEUE_CONNECTION`, `CACHE_STORE`, `SESSION_DRIVER` | Redis cho queue, cache, session |
| Backend | `SANCTUM_STATEFUL_DOMAINS`, `SESSION_DOMAIN`, `SESSION_SECURE_COOKIE` | Cookie SPA |
| Backend | `FILESYSTEM_DISK`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION`, `AWS_BUCKET`, `AWS_ENDPOINT`, `AWS_USE_PATH_STYLE_ENDPOINT` | MinIO |
| Backend | `COPERNICUSMARINE_SERVICE_USERNAME`, `COPERNICUSMARINE_SERVICE_PASSWORD` | F2.2 |
| Backend | `PYTHON_BIN`, `DBSCAN_PYTHON_TIMEOUT` | Gọi script Python |
| INfra | `MYSQL_ROOT_PASSWORD`, `MYSQL_DATABASE`, `MYSQL_USER`, `MYSQL_PASSWORD`, `MINIO_ROOT_USER`, `MINIO_ROOT_PASSWORD`, `BATCH_WORKERS` | Dịch vụ compose |
| Frontend | `VITE_API_BASE_URL` | Mặc định `/api/v1` (cùng origin) |

## 15. Logging

🔲 Laravel log kênh `stack` (stdout trong container, JSON khi prod). Job ghi bắt đầu/kết thúc, thời gian, bộ nhớ đỉnh, lỗi kèm `run_id` (thay cho cột lỗi không có trong ERD). `failed_jobs` giữ job lỗi. Nghiệp vụ quan trọng ghi `audit_logs` (F1.6): đăng nhập, nhập/xóa dữ liệu, chạy, công bố.

## 16. Error handling

🔲 Exception handler chung trả JSON; lỗi job → `clustering_runs.status = failed` + log + thông báo F1.10 với lô. Gọi Python có thời gian chờ; quá hạn → `failed`. Job có `tries`/`backoff` cho lỗi tạm (mất kết nối DB/Redis), không thử lại lỗi dữ liệu.

## 17. Security

🔲 Theo 10.3: bcrypt, khóa tạm 15 phút sau 5 lần sai; Policy cho mọi endpoint; CSRF Sanctum; upload kiểm MIME, dung lượng (CSV ≤ 50 MB, ảnh ≤ 5 MB), tên ngẫu nhiên, lưu MinIO không thực thi; tải tệp qua API sau khi kiểm quyền (không phát link có chữ ký); secret chỉ trong `.env` (gitignore); header HSTS, `X-Content-Type-Options`, `Referrer-Policy`, CSP ở Nginx; giới hạn tần suất `POST /feedbacks`, `/auth/login`. Prod chỉ mở 80/443; MySQL, Redis, MinIO chỉ trong mạng nội bộ.

## 18. Performance

🔲 Bám mục 10.2; đối chiếu ước tính ở [công nghệ đã chốt §4](cong-nghe-da-chot.md#4-đối-chiếu-với-mục-tiêu-hiệu-năng-mục-102).

| Khóa Redis | Nội dung | TTL |
|---|---|---|
| `khdb:v1:grid:region:{id}` | GeoJSON hình học lưới | 24 giờ, xóa khi nhập lại |
| `khdb:v1:map:region:{id}:method:{m}:month:{yyyy-mm}` | Nhãn + tóm tắt cụm bản công bố | Đến khi công bố/hủy |
| `khdb:v1:values:version:{id}:month:{yyyy-mm}` | Mảng T, S, uo, vo theo thứ tự ô | 24 giờ |
| `khdb:v1:batch:{id}:progress` | total, done, failed | 1 ngày sau khi xong |
| `khdb:v1:rate_limit:login:{email}` | Đếm đăng nhập sai | 15 phút |

Frontend: tách gói theo route; trang công khai không nạp khu quản trị; Chart.js nạp khi cần; Leaflet canvas, tô màu lại theo mảng giá trị.

## 19. Scalability

Phạm vi thử nghiệm, nhóm người dùng nhỏ (PRD). Điểm mở rộng: tăng `worker-batch` theo `BATCH_WORKERS`; thêm vùng không cần sửa mã; dữ liệu một vùng ~65 nghìn số đo và ~194 nghìn nhãn mỗi lô vẫn nhỏ với MySQL. Không thiết kế nhiều máy chủ.

## 20. Deployment

```mermaid
flowchart TB
  subgraph Dev["Máy local (Docker Desktop 28.4)"]
    d1["nginx :8088 · vite :5173 · mysql :3307 · redis :6380 · minio :9010/:9011"]
  end
  subgraph Prod["VPS thử nghiệm (chưa có) 🔑"]
    p1["nginx :80/:443 TLS"] --> p2["app · worker-default · worker-batch · scheduler"]
    p2 --> p3[("mysql · redis · minio<br/>chỉ mạng nội bộ, dữ liệu trên thư mục máy chủ")]
  end
```

🔲 Compose base + override dev/prod; `Makefile` luôn kèm `-f docker-compose.prod.yml` cho prod (docker.md). Gắn tag `vX.Y.Z-rc.N` rồi `vX.Y.Z` đồng thời cho Backend và Frontend (deploy-workflow.md). Migration chạy `php artisan migrate --force` khi deploy. Sao lưu MySQL hằng ngày (Bước 17).

## 21. Testing

🔲 PHPUnit: Unit cho `DbscanService` và 3 chiến lược; **test đối chiếu sklearn** dùng fixture do `make_sklearn_fixtures.py` sinh (10.4); Feature test cho API và ma trận vai trò × endpoint; test tích hợp MinIO. Vitest cho hàm tiện ích frontend; Playwright cho trang công khai. Bước 14: kịch bản lô 180 lần + tải song song trang công khai và trang so sánh.

## 22. Coding convention

Theo [naming-conventions](../../.claude/rules/naming-conventions.md): bảng snake_case số nhiều, chỉ mục `idx_`/`uniq_`, biến môi trường UPPER_SNAKE_CASE, route kebab-case số nhiều; PHP theo PSR-12 + Laravel Pint; TypeScript strict, component PascalCase, tệp kebab-case. Commit nhắc mã chức năng `Fx.y`.

## 23. Design pattern

Strategy cho `regionQuery` (3 chiến lược láng giềng, một lớp mở rộng cụm dùng chung); Job/Queue cho việc nặng; Service layer giữa controller và model; Policy cho phân quyền; cache-aside cho bản công bố.

## 24. Điểm mạnh

Thuật toán tách khỏi request web; dùng lại kết quả, không tính lại khi xem; một cửa vào Nginx, cookie cùng origin; ba thuật toán chung khung nên so sánh công bằng; đối chiếu sklearn chứng minh cài đặt đúng.

## 25. Nợ kỹ thuật và khoảng trống

Do **giữ đúng ERD** (chốt 2026-12-04), một số yêu cầu nghiệp vụ không có chỗ lưu. Cách xử lý **đã chốt 2026-12-04**:

| # | Yêu cầu | Khoảng trống | Cách xử lý đã chốt | Trạng thái |
|---|---|---|---|---|
| G1 | 10.4 lưu phiên bản mã thuật toán mỗi lần chạy | Không có cột | Hằng `ALGO_VERSION` + tag Git; ghi lịch sử đổi thuật toán vào changelog; khi đổi thuật toán thì đánh dấu lần chạy cũ không dùng lại | 🔲 |
| G2 | F1.7 bắt đổi mật khẩu lần sau | Không có cột cờ | Khóa Redis `khdb:v1:user:{id}:must_change_password` (không TTL, Redis bật AOF) | 🔲 |
| G3 | F4.7 ghi chú, gắn nhãn lần chạy | Không có cột | Bỏ phần ghi chú/gắn nhãn khỏi v1 | 🔲 |
| G4 | F4.5 tùy chọn ε thích nghi | Không có cột tham số | Thêm giá trị `network_adaptive` vào ENUM `method` (không thêm cột) | 🔲 |
| G5 | F4.3 lưu bộ nhớ đỉnh, thông báo lỗi | Không có cột | Ghi log kèm `run_id`; giao diện chỉ hiện "Lỗi" | 🔲 |
| G6 | F2.1 mô tả vùng; F2.6 nguồn, ngày tải | Không có cột | Ngày nhập = `created_at`; nguồn ghi trong `code`; bỏ mô tả vùng | 🔲 |
| G7 | F2.4 chọn z-score hoặc min-max | Không có cột | Cố định z-score; lưu lựa chọn trong `config_templates.params` nếu cần | 🔲 |
| G8 | F4.8 một bản công bố | Không có ràng buộc CSDL | Chỉ kiểm ở tầng ứng dụng (transaction + khóa dòng) | 🔲 |
| R1 | l5-swagger với Laravel 13 | Chưa kiểm tra | Kiểm ở Đ0 | ⚠️ |

## 26. Đề xuất cải tiến

Sau v1: thêm cột cho G1-G3 nếu giảng viên yêu cầu tái lập chặt; chuyển trang công khai sang bản tĩnh dựng sẵn nếu LCP chưa đạt; thêm Laravel Horizon để theo dõi hàng đợi.

## 27. Phụ lục

| Service compose | Image | Cổng ngoài dev |
|---|---|---|
| nginx | nginx:1.27-alpine + frontend build | 8088 |
| app | Backend stage php-fpm | - |
| worker-default, worker-batch, scheduler | Backend stage worker | - |
| mysql | mysql:8.4 | 3307 |
| redis | redis:7-alpine | 6380 |
| minio, minio-init | minio/minio, minio/mc | 9010, 9011 |
| vite (dev) | node:22-alpine | 5173 |

Cổng lệch mặc định để không trùng MySQL, Redis, MinIO cài bằng Homebrew trên máy.

## Lịch sử thay đổi kiến trúc

- 2026-12-03 · - · quyết định: Backend tạo mới Laravel `^13.17`; React + Vite + TS + Leaflet + Chart.js; MySQL 8.4, Redis 7, MinIO, Nginx, docker compose · lý do: Bước 07 `/build` · 🔲
- 2026-12-04 · - · quyết định: giữ đúng 14 bảng ERD mục 11, không thêm cột · lý do: bạn chọn · mục: §9, §25 · 🔲
- 2026-12-04 · - · quyết định: Python tính số cụm, tỷ lệ nhiễu, Silhouette, Davies-Bouldin, số mảnh không gian (F5.1); ARI bằng PHP · lý do: bạn chọn · mục: §11, §13 · 🔲
- 2026-12-04 · - · quyết định: TypeScript + React Router + TanStack Query; Sanctum SPA cookie; tải tệp qua API · lý do: bạn duyệt đề xuất Bước 07 · mục: §2, §7, §17 · 🔲
- 2026-12-04 · - · quyết định: thêm N1 lọc nhanh mùa gió trên thanh thời gian, không đổi ERD · lý do: bạn chọn · mục: §5 · 🔲
- 2026-12-04 · - · tạo tài liệu kiến trúc mục tiêu · mục: §1-§27
- 2026-12-04 · - · quyết định: xử lý G1-G7 bằng cách lách (ALGO_VERSION + tag, khóa Redis cho F1.7, bỏ ghi chú/nhãn F4.7, ENUM `network_adaptive`, log, `created_at`/`code`, z-score cố định) · lý do: bạn chọn, giữ đúng ERD · mục: §7, §9, §25 · 🔲
- 2026-12-04 · - · **chốt kiến trúc**, roadmap và đợt Đ0 · ✅ Đã chốt
