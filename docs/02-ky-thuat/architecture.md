# Architecture - Hệ thống phân cụm vùng biển bằng DBSCAN cải tiến

> Cập nhật: 2026-12-28 · Đồng bộ tới commit: Backend `483440e` · Frontend `9c61ef0` · INfra `b9011c5` (đã gồm các sửa lỗi kiểm thử vòng 1-3) · Trạng thái: ✅ Đã chốt (2026-12-04), Đợt 1 đã code (2026-12-07), Đ5, Đ6 đã code (2026-12-11), Đ7-Đ9 đã code (2026-12-12), Đ10, Đ11 (F1.8, F1.9, F6.8) đã code (2026-12-14), N7 (G12) Δ đồng nhất cụm đã code (2026-12-14), F2.2 phần đọc tệp .nc đã code (2026-12-14), Đ13 phần code (compose Prod, N3-N6, sao lưu) đã code (2026-12-15), số mảnh F5.1 kề 8 hướng đã code (2026-12-16), F2.2 tải trực tiếp Copernicus đã code (2026-12-16, chờ tài khoản hợp lệ để tải thật)
>
> Kiến trúc **mục tiêu** dựng theo Trigger 0 của [architecture-sync](../../.claude/rules/architecture-sync.md) (dự án chưa có code), cùng khung mục với `/achitecture-plan`.
> Ký hiệu: ✅ có trong code · 🔲 đã chốt, chưa code · ⚠️ lệch / cần xem lại · ~~gạch~~ đã bỏ.
> Nguồn: [tài liệu nghiệp vụ](../03-san-pham/nghiep-vu-phan-cum-bien-khanh-hoa.md) (mục 11 ERD) · [PRD](../03-san-pham/prd.md) · [công nghệ đã chốt](cong-nghe-da-chot.md) · [kế hoạch kỹ thuật](ke-hoach-ky-thuat.md) · [DESIGN.md](../06-design/DESIGN.md). Lộ trình: [roadmap.md](../03-san-pham/roadmap.md).

## 1. Tổng quan

Ứng dụng web thử nghiệm phân cụm ô lưới biển theo nhiệt độ và độ mặn bề mặt (Copernicus GLORYS12V1, lưới 1/12°) bằng 3 biến thể DBSCAN tự cài bằng PHP, đánh giá bằng chỉ số định lượng, so sánh và công bố bản đồ cho người xem. Dùng cho nhiều vùng; vùng thử nghiệm Khánh Hòa: 1.076 ô × 60 tháng = 64.560 số đo.

| Thành phần | Vai trò | Trạng thái |
|---|---|---|
| SPA React | Trang công khai (bản đồ, so sánh) + khu nghiên cứu/quản trị | ✅ đủ 17 màn hình; Đợt 1 gọi API thật (`src/services/client.ts`), phần đợt sau báo "Chưa có ở Đợt 1"; vẫn chạy được với dữ liệu mẫu (`VITE_USE_MOCK=true`) |
| API Laravel (PHP-FPM) | Xác thực, phân quyền, dữ liệu, tạo job, đọc kết quả | ✅ Đợt 1: F1.1-F1.5, F2.1, F2.3-F2.6, F3.1-F3.4, F6.1-F6.2 (`app/Http/Controllers/Api/V1/`) · ✅ Đ5: F4.1, F4.3-F4.5, F4.7, F5.1 (`RunController`) · ✅ Đ6: F4.6 (`BatchController`), F1.10 (`NotificationController`) · ✅ Đ7: F5.2-F5.4 (`ComparisonController`) · ✅ Đ8: F4.8 (`PublicationController`), F6.3-F6.5 (`PublicController`) · ✅ Đ9: F4.2 (`KDistanceController`), F4.9 (`TemplateController`) · ✅ Đ10: F1.6 (`AuditLogController`), F1.7 (`UserController::resetPassword`), F5.5 (`ReportController`) · ✅ Đ11: F1.8, F1.9 (`FeedbackController`) · ✅ Đ13: N6 (`QueueController`) · ✅ F2.2 nhận tệp .nc (`DatasetVersionController::preview` + `NetcdfConverter`) · ✅ F2.2 tải trực tiếp (`CopernicusDownloadController` + `DownloadCopernicusJob`; tài khoản trong `.env` Dev bị Copernicus từ chối 2026-12-16, chưa tải thật) |
| Worker Laravel (2 loại) | Chạy DBSCAN, nhập dữ liệu, dựng mạng lưới, ARI, báo cáo; gọi Python | ✅ `worker` (hàng `default`: `RunDbscanJob`; `maintenance`: `ImportDatasetJob`, `BuildNetworkJob`) · ✅ `worker-batch` (hàng `batch`: `RunDbscanJob` chế độ lô, `FinalizeBatchJob`; số bản `BATCH_WORKERS`) · ✅ `scheduler` (chỉ Prod, `schedule:work`: dọn job lỗi quá 30 ngày, token hết hạn, ✅ `khdb:prune-raw` Chủ nhật 03:00 xóa tệp gốc mồ côi trên MinIO; `routes/console.php`) |
| Python 3.14 (trong image `khdb-backend`, dùng cho cả `app` và `worker`) | NetCDF → CSV; chỉ số F5.1 | ✅ chỉ số F5.1 (`python/metrics.py`) · ✅ NetCDF → CSV (`python/to_csv.py`, F2.2, gọi trong request preview, ~0,6 s cho 5 năm Khánh Hòa) · ✅ tải Copernicus (`python/download_copernicus.py`, venv `/opt/copernicus`, chạy trong `worker`) |
| MySQL 8.4 | 14 bảng theo ERD | ✅ 14/14 bảng (Đợt 1 + Đ5: `run_batches`, `clustering_runs`, `cluster_labels` + Đ6: `notifications` + Đ9: `config_templates` + Đ11: `feedbacks`) + bảng hệ thống framework (§9; `job_batches` dùng cho `Bus::batch` của F4.6) |
| Redis 7 | Hàng đợi, cache, session, tiến độ lô, đếm đăng nhập sai, dữ liệu G (không TTL) | ✅ · Prod: AOF + `maxmemory` + `volatile-lru` (N5) |
| MinIO | Tệp NetCDF/CSV, ảnh phản hồi, báo cáo | ✅ CSV gốc `raw/{region}/{sha256}.csv` (kèm `.nc` gốc cùng tên khi nhập từ NetCDF), báo cáo `reports/` (Đ10), ảnh phản hồi `feedback/{id}/` (Đ11) |
| Nginx | Cửa vào duy nhất | ✅ dev :8080 → PHP-FPM (`INfra/nginx/default.conf`); dev giao diện qua Vite :8888 proxy `/api`, `/sanctum` · ✅ Prod `HTTP_PORT` (`INfra/nginx/prod/`): giao diện đã dựng + `/api/v1`, `/sanctum` → PHP-FPM, brotli/gzip, cache `/assets/` 1 năm (N3) · 🔲 TLS :443 |

Ba repo: `KhanhHoa-Marine-DBSCAN-Backend`, `-Frontend`, `-INfra` (nhánh `main`, đã push).

## 2. Tech stack

| Lớp | Công nghệ | Phiên bản | Trạng thái |
|---|---|---|---|
| Ngôn ngữ backend | PHP | 8.4 (image `php:8.4-fpm-alpine`, composer platform 8.4.0) | ✅ |
| Framework | Laravel | `^13.17` (đang cài v13.45.0) | ✅ |
| Auth | Laravel Sanctum, chế độ SPA cookie + Bearer token chỉ ở dev (Swagger) | 4.x | ✅ |
| Hàng đợi | Laravel Queue, driver Redis | - | ✅ |
| Tài liệu API | l5-swagger (OpenAPI 3, thuộc tính PHP `OpenApi\Attributes`) | 12.0.1, chạy được với Laravel 13 (R1 đã đóng) | ✅ |
| Lưu trữ tệp | Laravel Storage + `league/flysystem-aws-s3-v3` → MinIO | - | ✅ |
| Báo cáo | dompdf/dompdf (PDF; biểu đồ, bản đồ vẽ bằng SVG ở máy chủ), openspout/openspout (Excel, CSV) | ^3.1, ^4.28 | ✅ (`app/Services/Reports/ReportBuilder.php`; dùng thẳng dompdf thay cho gói bọc barryvdh) |
| CSDL | MySQL (InnoDB, utf8mb4) | 8.4 | ✅ |
| Cache/queue | Redis | 7 | ✅ |
| Python | numpy, scikit-learn (gói Alpine `py3-scikit-learn` 1.5.2 trong image; máy dev sinh fixture bằng 1.7.2, `python/requirements.txt`) · h5py (gói Alpine `py3-h5py`, đọc NetCDF4/HDF5; NetCDF3 đọc bằng `scipy.io.netcdf_file`) · copernicusmarine 2.5.2 (venv `/opt/copernicus` `--system-site-packages`, dùng chung `py3-xarray`, `py3-pyarrow`, `py3-pydantic`, `py3-boto3` của Alpine; `numcodecs` biên dịch lúc build rồi gỡ `build-base`) | Python 3.14 (image), 3.13 (máy dev) | ✅ F5.1, fixture 10.4, F2.2 đọc .nc, F2.2 tải |
| Frontend | React + Vite + TypeScript, React Router, TanStack Query, axios; font Be Vietnam Pro qua `@fontsource` (không gọi Google Fonts) | React 19.3, Vite 8.4, TypeScript 7.0, React Router 7.18, TanStack Query 5.108 | ✅ |
| Bản đồ, biểu đồ | Leaflet (`L.canvas`) + react-leaflet; Chart.js + react-chartjs-2 | Leaflet 1.9, react-leaflet 5, Chart.js 4.6 | ✅ |
| Hạ tầng | Docker compose, Nginx 1.27, Makefile; MinIO bản fork `pgsty/minio`, `pgsty/mc` (MinIO ngừng phát hành image công khai từ 10/2025) | Docker 28.4 | ✅ dev · 🔲 prod |
| Kiểm thử | PHPUnit 12 (54 test, CSDL `khdb_test`), Playwright MCP (E2E thủ công có ghi chép), Vitest | - | ✅ PHPUnit, Playwright MCP · 🔲 Vitest, kịch bản Playwright tự động |

## 3. Cấu trúc thư mục

Laravel theo quy ước mặc định (chưa có trong [folder-structure](../../.claude/rules/folder-structure.md)); React theo layout `react-enterprise-boilerplate`. Chi tiết: [kế hoạch kỹ thuật §2](ke-hoach-ky-thuat.md#2-cấu-trúc-thư-mục-chỉ-phần-mới).

```
KhanhHoa-Marine-DBSCAN-Backend/          ✅ Đợt 1 (🔲 phần đánh dấu)
├── app/Http/Controllers/Api/V1/          # ✅ Auth, User, Region, DatasetVersion, DataStats, Network, Public, Health, OpenApi (Swagger)
├── app/Http/Resources/ · Middleware/     # ✅ UserResource, RegionResource, DatasetVersionResource · EnsureUserIsActive
├── config/permissions.php                # ✅ ma trận quyền mục 7 → Gate (thay cho app/Policies/)
├── app/Jobs/                             # ✅ ImportDatasetJob, BuildNetworkJob, RunDbscanJob (lẻ + chế độ lô), FinalizeBatchJob (chỉ số cả lô, ARI, thông báo), GenerateReportJob (F5.5, hàng maintenance), DownloadCopernicusJob (F2.2 tải trực tiếp, hàng maintenance)
├── app/Services/Auth/ · Audit/           # ✅ LoginService (khóa tạm), AuditLogger
├── app/Services/Queue/                   # ✅ QueueMonitor (N6: độ dài hàng, thời gian chờ ghi qua Queue::before, failed_jobs)
├── app/Console/Commands/                 # ✅ CreateAdmin (`khdb:create-admin`, quản trị viên đầu tiên khi triển khai), RecomputeMetrics (`khdb:recompute-metrics`, tính lại chỉ số F5.1 từ nhãn đã lưu)
├── app/Services/Import/                  # ✅ CsvRowValidator, CsvReport, CsvImporter, NetcdfConverter (F2.2: kiểm chữ ký HDF5/CDF, gọi to_csv.py, neo hàng/cột theo ô có sẵn, `preview()` dùng chung cho tải lên và tải trực tiếp), CopernicusDownloader (F2.2: gọi download_copernicus.py, trạng thái lần tải ở cache)
├── app/Services/Grid/                    # ✅ GridService (lưới + giá trị tháng, cache), NetworkBuilder · 🔲 NeighborCache
├── app/Services/Dbscan/                  # ✅ DbscanService (ALGO_VERSION), NeighborStrategy, EuclideanNeighbors (F4.3, F4.4), NetworkNeighbors (F4.5, ε thích nghi), RunInputLoader, RunParams, KDistance (F4.2)
├── app/Services/Metrics/                 # ✅ PythonMetricsClient (F5.1), AriCalculator (F5.4, khớp sklearn)
├── app/Services/Evaluation/              # ✅ ComparisonService (F5.2-F5.4: tập so sánh theo lô, bảng tổng hợp, chuỗi tháng, ARI đã lưu)
├── app/Services/Publication/             # ✅ PublishService (F4.8: một bản công bố, khóa dòng vùng, số phiên bản cache công khai)
├── app/Services/Evaluation/ClusterSummary.php  # ✅ thông tin cụm (F6.5), nhãn theo thứ tự ô lưới
├── app/Services/Reports/                 # ✅ ReportBuilder (F5.5: PDF/Excel/CSV từ kết quả đã lưu của một lô), ReportStore (G11, Redis)
├── app/Models/                           # ✅ User, AuditLog, Region, DatasetVersion, Cell, Observation, GridNetwork, GridEdge, ClusteringRun, ClusterLabel, Feedback (Đ11)
├── database/migrations/                  # ✅ 8 bảng ERD Đợt 1 + run_batches, clustering_runs, cluster_labels (Đ5) + personal_access_tokens, failed_jobs, job_batches
├── database/seeders/                     # ✅ DevAccountSeeder: 1 tài khoản/vai trò, chỉ APP_ENV local/testing
├── python/                               # ✅ metrics.py (F5.1), make_sklearn_fixtures.py (10.4), requirements.txt, to_csv.py (F2.2), download_copernicus.py (F2.2 tải trực tiếp), make_netcdf_fixtures.py
├── tests/Unit/ · tests/fixtures/sklearn/ # ✅ DbscanSklearnTest (5 fixture sklearn trên dữ liệu thật), DbscanNetworkTest
├── tests/Feature/                        # ✅ Auth, RoleMatrix, UserManagement, RegionDataset, NetworkAndPublic, RealDataIntegrity, MinioStorage, Run, PythonMetrics
├── docker/ (php.ini, entrypoint.sh)      # ✅
└── Dockerfile                            # ✅ stage dev, prod (php-fpm); stage base cài python3, py3-numpy, py3-scikit-learn

KhanhHoa-Marine-DBSCAN-Frontend/         ✅
├── src/components/        # Button, Field, Modal, Toast, Tabs, States (tải/rỗng/lỗi), Page, Badge, Icon
├── src/features/          # auth (AuthContext, RequireAuth), map (GridMap canvas, TimeBar N1, DetailPanel, Legend, BBoxPreview: N13 vẽ khung, `land.ts` + `data/land-bien-dong.json` mặt nạ đất liền tải riêng; N14: `useDayNight.ts` chế độ sáng/tối, `borders.ts` + `data/borders-bien-dong.json` biên giới tải riêng, `zones.ts` viền cụm, `map-theme.css`),
│                          # charts (So sánh, ARI, k-distance, T-S), notifications (chuông), feedback (hộp thoại F1.8)
├── src/layouts/           # PublicLayout, AppLayout (thanh bên theo vai trò, ô "Vùng làm việc"), UserMenu
├── src/store/             # RegionContext: vùng làm việc đang chọn (nhớ trong localStorage), phiên bản dữ liệu đang dùng
├── src/features/region/   # RegionGate: trang nghiên cứu/quản trị chỉ hiện khi vùng có dữ liệu, ngược lại báo rỗng có hướng dẫn
├── src/pages/             # public/ (S01-S03), auth/ (S04), app/ (S05-S11, thông báo), admin/ (S12-S17)
├── src/routes/            # route, tải trang theo nhu cầu, chặn theo vai trò
├── src/services/          # client.ts (mock/API thật + danh sách API đã có ở Đợt 1, còn lại 501), api.ts (endpoint §10), types.ts (ERD), mock/
├── src/styles/            # tokens.css = DESIGN.md §9, base, components, layout, map
├── public/mock/           # dữ liệu mẫu sinh từ CSV GLORYS12V1 thật (scripts/generate-mock-data.py)
└── vite.config.ts         # cổng 8888, proxy /api, /sanctum → VITE_PROXY_TARGET (mặc định http://localhost:8080)

KhanhHoa-Marine-DBSCAN-INfra/            ✅ dev, ✅ Prod chạy thử trên máy
├── docker-compose.yml · Makefile · .env.example · README.md        # ✅
├── docker-compose.prod.yml · .env.prod.example                     # ✅ Prod (dự án khdb-prod, dữ liệu ở KHDB_DATA_DIR)
├── nginx/default.conf · minio/init.sh · mysql/init/01-test-database.sh   # ✅
├── nginx/prod/ (Dockerfile, nginx.conf, security-headers.conf)    # ✅ N3: dựng giao diện + Nginx Alpine có brotli
└── scripts/backup.sh · restore.sh                                  # ✅ MySQL + Redis (RDB) + MinIO, giữ BACKUP_KEEP_DAYS ngày
```

## 4. Sơ đồ kiến trúc hệ thống

```mermaid
flowchart LR
  subgraph Client["Trình duyệt"]
    SPA["✅ React SPA<br/>công khai + nghiên cứu/quản trị"]
    VITE["✅ Vite dev :8888<br/>proxy /api, /sanctum"]
  end
  subgraph Host["Docker compose"]
    NGX["✅ Nginx :8080 dev / ✅ :HTTP_PORT prod (N3) / 🔲 :443 TLS"]
    API["✅ app: Laravel 13 PHP-FPM"]
    WD["✅ worker<br/>queue default, maintenance<br/>(nhập, mạng lưới, lần chạy lẻ, báo cáo)"]
    WB["✅ worker-batch<br/>queue batch, BATCH_WORKERS bản"]
    SCH["✅ scheduler (Prod)"]
    PY["✅ Python 3.14<br/>metrics.py · to_csv.py<br/>download_copernicus.py"]
    DB[("✅ MySQL 8.4")]
    RD[("✅ Redis 7")]
    S3[("✅ MinIO bucket khdb<br/>console :9001")]
  end
  CMEMS["Copernicus Marine<br/>GLORYS12V1"]
  OSM["Esri World Imagery tiles"]

  SPA -- "dev: cùng origin :8888" --> VITE
  VITE -- "/api, /sanctum" --> NGX
  SPA -- "prod: HTTPS, cookie Sanctum" --> NGX
  SPA -- "nền bản đồ" --> OSM
  NGX -- "/ tệp tĩnh" --> SPA
  NGX -- "/api, /sanctum" --> API
  API --> DB
  API -- "session, cache, đẩy job" --> RD
  API -- "upload, download qua API" --> S3
  API -- "F2.2 preview .nc: tiến trình con to_csv.py" --> PY
  WD -- "lấy job" --> RD
  WB -- "lấy job" --> RD
  WD --> DB
  WB --> DB
  WD -- "CSV gốc, báo cáo reports/" --> S3
  WD -- "tiến trình con" --> PY
  WB -- "tiến trình con" --> PY
  PY -- "F2.2 tải trực tiếp: HTTPS, tài khoản qua env" --> CMEMS
  SCH --> RD
  SCH -- "dọn failed_jobs, token" --> DB
```

## 5. Module

| Module | Trách nhiệm | Chức năng | Vị trí | Trạng thái |
|---|---|---|---|---|
| Auth & Users | Đăng nhập/đăng xuất, đổi mật khẩu, khóa tạm, tài khoản, vai trò, nhật ký | F1.1-F1.7 | `Api/V1/AuthController`, `UserController`, `AuditLogController`, `Services/Auth/LoginService`, `config/permissions.php` | ✅ F1.1-F1.5 · ✅ F1.6 xem nhật ký (lọc nhóm thao tác, người, khoảng ngày) · ✅ F1.7 cấp mật khẩu tạm + cờ bắt đổi (G2) |
| Feedback & Notifications | Gửi/quản lý phản hồi, thông báo trong ứng dụng | F1.8-F1.10 | `FeedbackController`, `NotificationController` | ✅ F1.10 (`NotificationController`, `Models/Notification`) · ✅ F1.8 gửi phản hồi không cần đăng nhập, tối đa 3 ảnh · ✅ F1.9 lọc, xem ảnh, đổi trạng thái, ghi chú, cờ roadmap (`FeedbackController`, `Models/Feedback`, S17) |
| Regions & Datasets | Vùng, nhập CSV, tiền xử lý, phiên bản dữ liệu, thống kê, tải Copernicus | F2.1-F2.6 | `RegionController`, `DatasetVersionController`, `DataStatsController`, `ImportDatasetJob`, `Services/Import` (gồm `NetcdfConverter`) · `DownloadCopernicusJob`, `CopernicusDownloadController` | ✅ F2.1, F2.2 nhận .nc và tải trực tiếp, F2.3-F2.6 |
| Grid Network | Sinh nút, cạnh, khoảng cách; danh sách láng giềng h bước | F3.1-F3.4 | `NetworkController`, `BuildNetworkJob`, `Services/Grid/NetworkBuilder` | ✅ F3.1-F3.4 · 🔲 danh sách láng giềng h bước (dùng ở F4.5) |
| Clustering | Cấu hình, gợi ý tham số, 3 thuật toán, lô, lịch sử, mẫu cấu hình | F4.1-F4.7, F4.9 | `RunController`, `BatchController`, `TemplateController`, `RunDbscanJob`, `Services/Dbscan` | ✅ F4.1, F4.3-F4.5, F4.7 (`RunController`, `RunDbscanJob`, `Services/Dbscan`) · ✅ F4.6 (`BatchController`, `FinalizeBatchJob`, `Models/RunBatch`, `Services/Dbscan/RunParams`) · ✅ F4.2 (`KDistanceController`, `Services/Dbscan/KDistance`), F4.9 (`TemplateController`, `Models/ConfigTemplate`) |
| Publication | Công bố/hủy công bố, cache bản công bố | F4.8 | `PublicationController`, `Services/Publication` | ✅ (`PublicationController`, `PublishService`) |
| Evaluation | Chỉ số F5.1 (Python), so sánh, ARI, báo cáo | F5.1-F5.5 | `ComparisonController`, `ReportController`, `Services/Metrics`, `Services/Reports`, `GenerateReportJob` | ✅ F5.1 (`PythonMetricsClient`, `python/metrics.py`) · ✅ F5.4 phần tính trong lô (`AriCalculator`, `FinalizeBatchJob`; không có job ARI riêng) · ✅ F5.2-F5.4 (`ComparisonController`, `Services/Evaluation/ComparisonService`) · ✅ F5.5 (`ReportController`, `GenerateReportJob`, `Services/Reports`; PNG xuất ở trình duyệt, `src/components/PngButton.tsx`) |
| Public & Map | API công khai cho bản đồ, so sánh; lọc mùa gió | F6.1-F6.9, F5.2-F5.3, N1 | `PublicController`, `Services/Grid/GridService` + `features/map`, `features/comparison` | ✅ F6.1, F6.2, F6.6 · ✅ F6.3-F6.5 (`PublicController::clusters`, `cell`), F6.7 (giao diện S02 trên `/clusters`), F6.9 (giao diện: `values` + nhãn, ở S01 và S07) · ✅ F6.8 (giao diện: mũi tên từ `u`, `v` của `values`, thưa bớt khi thu nhỏ; `CurrentsLayer` trong `features/map/GridMap.tsx`) |

## 6. Luồng request

`Trình duyệt → (dev: Vite :8888 proxy) → Nginx → PHP-FPM → middleware (Sanctum stateful, session, CSRF, throttle, auth:sanctum, active) → can:<quyền> (Gate từ config/permissions.php) → Controller ($request->validate) → Service → Eloquent/Redis/Storage → Resource (JSON)`. ✅ (`bootstrap/app.php`, `routes/api.php`)

- Việc nặng (thuật toán, nhập dữ liệu, dựng mạng, báo cáo) chỉ tạo bản ghi + đẩy job, trả **202** kèm id; giao diện hỏi trạng thái 2-3 giây/lần.
- API công khai `/api/v1/public/*` không cần đăng nhập, có cache Redis. ⚠️ Đợt 1 chưa có công bố (F4.8): `/public/regions` trả các vùng **có phiên bản dữ liệu đang dùng**, `/months` trả `published: {}`; đổi sang "vùng có bản công bố" ở Đ8.

## 7. Authentication

✅ Sanctum chế độ SPA cookie: `GET /sanctum/csrf-cookie` → `POST /api/v1/auth/login` → cookie phiên HttpOnly; mọi request thay đổi dữ liệu gửi `X-XSRF-TOKEN`. Session lưu Redis. Mật khẩu bcrypt (cost ≥ 12). `SANCTUM_STATEFUL_DOMAINS` chỉ gồm `localhost:8888`; gọi `/auth/login` không từ giao diện → 400 kèm hướng dẫn.

- ✅ `GET /api/v1/auth/session` công khai, luôn 200 `{authenticated, user}`: giao diện gọi khi khởi động để khách không sinh lỗi 401 trên Console; `GET /auth/me` giữ 401 khi chưa đăng nhập.
- ✅ Chỉ ở dev (`KHDB_DEV_TOKENS=true` và `APP_ENV` khác `production`): `POST /api/v1/auth/token` cấp Bearer token 8 giờ cho Swagger/công cụ (bảng `personal_access_tokens`).
- ✅ Đổi mật khẩu (F1.3) đăng xuất mọi phiên, xóa mọi token, trả `{ok, relogin: true}`.

- ✅ Khóa tạm: đếm lần sai trong Redis `khdb:v1:rate_limit:login:{sha1(email)}` (`Services/Auth/LoginService.php`); lần thứ 5 → ghi `users.locked_until = now + 15 phút` (F1.1). Ngoài ra throttle `login` 30 lần/phút/IP.
- ✅ `users.is_active = false` → từ chối đăng nhập (403); phiên/token đang mở bị hủy ở request kế tiếp (`EnsureUserIsActive`) (F1.4).
- ✅ Xóa mềm (N10): `users.deleted_at` khác null → `User` (SoftDeletes) không còn được tìm thấy khi đăng nhập hay khi nạp phiên/token; token Bearer bị xóa ngay lúc xóa (`UserController::destroy`).
- F1.7 "bắt buộc đổi mật khẩu lần đăng nhập kế tiếp": ERD không có cột cờ → khóa Redis `khdb:v1:user:{id}:must_change_password` (§25 G2); `GET /auth/me` trả cờ này để giao diện chuyển sang đổi mật khẩu. ✅ cờ đặt khi admin tạo tài khoản và khi cấp lại mật khẩu (`POST /users/{id}/reset-password`, không áp cho chính mình; đổi mật khẩu làm mọi phiên cookie hết hiệu lực, token Bearer bị xóa)

## 8. Authorization

✅ **Ba vai trò** trong `users.role` (`viewer`, `researcher`, `admin`) ⚠️ đổi so với bản chốt 2026-12-04 (2 vai trò, Người xem không có tài khoản) theo yêu cầu Đợt 1 "mỗi vai trò một tài khoản": `viewer` đăng nhập được nhưng **không có quyền nội bộ nào**, chỉ xem trang công khai như khách; `/app` chặn ở giao diện, API trả 403. Gate theo ma trận mục 7 tài liệu nghiệp vụ, khóa quyền dạng `resource.action` (`config/permissions.php` → `AppServiceProvider`, route dùng `can:`). Frontend chỉ ẩn/hiện menu (`usePermission`), quyền thật kiểm ở API (`tests/Feature/RoleMatrixTest.php`).

| Nhóm quyền | researcher | admin |
|---|---|---|
| `runs.*`, `batches.*`, `templates.*`, `reports.write`, `comparison.read`, `stability.read` | ✓ | đọc (không có `reports.write`) |
| `regions.*`, `datasets.*`, `networks.write`, `runs.publish`, `users.*`, `audit_logs.read`, `feedbacks.manage` | - | ✓ |
| `datasets.stats`, `networks.read`, `notifications.*` | ✓ | ✓ |

Ràng buộc theo chủ sở hữu (service layer): researcher chỉ sửa/xóa lần chạy, mẫu cấu hình của mình; không xóa lần chạy đã công bố.

✅ **Bảo vệ quản trị viên (N17, F1.5)**: `UserController::update/destroy` (`app/Http/Controllers/Api/V1/UserController.php`) trả 422 khi hạ vai trò, khóa (`is_active=false`) hoặc xóa mềm một quản trị viên khác; thứ tự kiểm: tự thao tác → còn ít nhất một admin → bảo vệ admin. Hạ quyền admin chỉ qua lệnh máy chủ `php artisan khdb:set-role {email} {role} [--force]` (`app/Console/Commands/SetRole.php`): hỏi xác nhận khi hạ, giữ ít nhất một admin đang hoạt động, xóa token Sanctum và thu hồi phiên tài khoản bị hạ, ghi `audit_logs` hành động `user.role_cli` (`user_id` là chính tài khoản bị đổi vì CLI không có người đăng nhập). Giao diện `src/pages/admin/UsersPage.tsx` khóa ô Vai trò, tắt nút Khóa/Xóa với admin khác, nâng lên admin cần bấm xác nhận lần hai. Test: `tests/Feature/AdminProtectionTest.php`.

## 9. Database

✅ Đợt 1: `users`, `audit_logs`, `regions`, `dataset_versions`, `cells`, `observations`, `grid_networks`, `grid_edges` · ✅ Đ5: `run_batches`, `clustering_runs`, `cluster_labels` (`database/migrations/2026_12_11_000001_create_clustering_tables.php`; `clustering_runs.dataset_version_id` không CASCADE: xóa phiên bản phải xác nhận xóa lần chạy, F2.6) · ✅ Đ6: `notifications` (`2026_12_11_000002_create_notifications_table.php`, `idx_notifications_user_id_read_at`) · ✅ Đ9: `config_templates` (`2026_12_12_000001_create_config_templates_table.php`, `uniq_config_templates_user_id_name`) · ✅ Đ11: `feedbacks` (`2026_12_14_000002_create_feedbacks_table.php`, `idx_feedbacks_status_created_at`; `user_id`, `handled_by` SET NULL; `image_path` là thư mục ảnh MinIO). MySQL 8.4, **đúng 14 bảng ERD mục 11** (chốt 2026-12-04, không thêm cột; ngoại lệ 2026-12-14: 3 cột `clustering_runs.delta`, `within_cluster_sd`, `largest_cluster_ratio`, G12, `2026_12_14_000001_add_delta_and_quality_metrics_to_clustering_runs.php`); `users.role` thêm giá trị ENUM `viewer` (§8). Bảng hệ thống của framework ngoài ERD: `personal_access_tokens` (Sanctum, token dev), `failed_jobs`, `job_batches`. Trạng thái nhập/dựng mạng không có cột → báo cáo lưu Redis (§18). Kiểu: tọa độ `DECIMAL(9,6)`, tháng `CHAR(7)`, chỉ số `DOUBLE`, số đo `FLOAT`. Cột chi tiết: [nghiệp vụ §11.3](../03-san-pham/nghiep-vu-phan-cum-bien-khanh-hoa.md#113-mức-vật-lý).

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
    double delta "NULL, G12"
    enum status
    double silhouette "NULL"
    double within_cluster_sd "NULL, G12"
    double largest_cluster_ratio "NULL, G12"
    double ari_prev_month "NULL"
    bool is_published
  }
  cluster_labels {
    bigint run_id PK
    bigint cell_id PK
    int label "-1 = nhiễu"
  }
```

✅ N10 (2026-12-19): `users.deleted_at` nullable (`database/migrations/2026_12_19_000001_add_deleted_at_to_users_table.php`, `SoftDeletes` ở `app/Models/User.php`). Email vẫn duy nhất cả với tài khoản đã xóa. Quan hệ `belongsTo(User)` của `RunBatch`, `ClusteringRun`, `AuditLog`, `Feedback` (`user`, `handler`) dùng `withTrashed()` để giữ tên người thực hiện.

✅ N11 (2026-12-21): `regions.deleted_at` nullable (`database/migrations/2026_12_21_000001_add_deleted_at_to_regions_table.php`, `SoftDeletes` ở `app/Models/Region.php`). Mọi truy vấn `Region` (danh sách, route binding kể cả `/public/regions/{id}/*`, `PublicController::regions`) tự bỏ vùng đã xóa; `dataset_versions`, `cells`, `observations`, `grid_networks`, lần chạy, bản công bố giữ nguyên. `RunController::index`, `BatchController::index` lọc bỏ phần của vùng đã xóa; `NetworkController::edges` trả 404.

Ràng buộc, chỉ mục theo ERD: `uniq_users_email`, `uniq_cells_region_id_row_col`, `uniq_observations_dataset_version_id_cell_id_time`, `uniq_grid_edges_network_id_from_cell_id_to_cell_id`, `idx_clustering_runs_month_method_is_published`, `idx_clustering_runs_dataset_version_id_method_month`, PK `(run_id, cell_id)`, `idx_notifications_user_id_read_at`. CASCADE cho `observations`, `grid_edges`, `cluster_labels`; SET NULL cho `batch_id`, `network_id`, `feedbacks.user_id`, `handled_by`.

Cách dùng ERD không thêm cột:

| Yêu cầu | Cách làm | Trạng thái |
|---|---|---|
| Một bản công bố mỗi (vùng, method, month) | Transaction + `SELECT ... FOR UPDATE` dòng `regions` (khóa cả trường hợp chưa có bản công bố nào), tìm bản đang công bố cùng (vùng, method, month) qua join `dataset_versions`; bỏ cờ cũ, đặt cờ mới (`PublishService::publish`) | ✅ |
| Dùng lại lần chạy trùng (10.2 #4) | So khớp `dataset_version_id, network_id, method, month, eps, min_pts, w_t, w_s, w_x, delta` (`delta` NULL so bằng `IS NULL`), `status = done` (chỉ mục `(dataset_version_id, method, month)`); đổi `ALGO_VERSION` thì không dùng lại lần chạy cũ (G1); baseline bỏ qua `w_x` khi so khớp (`Services/Dbscan/RunParams`) | ✅ lần chạy lẻ và lô |
| ENUM `method` | `baseline`, `spatial`, `network`, `network_adaptive` (G4) | ✅ |
| Số lần lỗi của lô | Khi chạy: bộ đếm Redis `batch:{id}:failed` (mất meta hoặc bộ đếm thì đếm từ CSDL); khi xong: chỉ CSDL - lô `done`: `total_runs - done_runs`, lô hủy/lỗi: lần chạy `failed` + lần chạy dùng lại không xong (`RunBatch::progress`, ✅ 2026-12-28) | ✅ |
| Tập so sánh F5.2-F5.4 (chốt 2026-12-12) | Các lần chạy `done` của một lô (`batch_id`) + lần chạy dùng lại (`batch:{id}:meta.reused_run_ids`); mặc định lô `done/cancelled` gần nhất của phiên bản dữ liệu; bảng = một truy vấn `AVG ... GROUP BY method`. Công khai: mọi lần chạy `is_published` của vùng | ✅ |
| Thông tin lô không có cột (G9) | Thuật toán, khoảng tháng, tham số (`w_x` cho F4.4, `w_x_network` cho F4.5), mạng lưới, lần chạy dùng lại, mã `Bus::batch` → Redis `batch:{id}:meta` (không TTL) | ✅ |
| Tham số h của F4.5 | Thuộc `grid_networks.h`; chọn h = chọn mạng lưới | ✅ |
| Khoảng cách kết hợp F4.5 (chốt 2026-12-11) | Ứng viên = ô đi được trong h bước trên mạng lưới; D(p, q) = √[(w_t·ΔzT)² + (w_s·ΔzS)² + (w_x·d_km/d₀)²], d₀ = trung vị `grid_edges.distance`; không dùng trọng số cạnh F3.3 (α, β, γ không có cột). ε thích nghi: ε_p = ε·clamp(k_p/trung vị, 0,5; 2), k_p = D tới ứng viên thứ MinPts − 1 (`NetworkNeighbors`) | ✅ |
| Ngưỡng đồng nhất cụm Δ của F4.5 (G12, chốt 2026-12-14) | Chống nối chuỗi kiểu ST-DBSCAN (Birant & Kut 2007): ô q chỉ vào cụm khi ‖f(q) − trung bình cụm‖ ≤ Δ, f = [w_t·zT, w_s·zS]; xong thì gộp hai cụm có cạnh mạng lưới nối nhau và trung bình cách ≤ Δ (cặp gần nhất trước), đánh lại nhãn theo ô nhỏ nhất (`DbscanService::clusterHomogeneous`, `mergeAdjacent`). `delta` NULL = hành vi cũ; giao diện đặt sẵn Δ = 0,4. Không áp cho F4.3, F4.4 (vẫn khớp sklearn) | ✅ |
| Chỉ số F5.1 bổ sung (G12) | `within_cluster_sd` = √(tổng bình phương lệch trong cụm / số ô không nhiễu) trên (zT, zS), thấp tốt hơn; `largest_cluster_ratio` = số ô cụm lớn nhất / tổng số ô. Lý do: Silhouette, Davies-Bouldin thưởng cho ít cụm tách xa nên thiên về DBSCAN nền; trang so sánh ghi chú điều này (`python/metrics.py`, `ClusteringRun::METRIC_COLUMNS`) | ✅ |
| Số mảnh không gian F5.1 (đổi 2026-12-16) | Số mảnh liên thông trung bình mỗi cụm trên lưới ô biển **kề 8 hướng**, kề chéo theo đúng quy tắc cạnh chéo của F3.2 (không nối khi cả hai ô bên cạnh là đất liền), chung cho 3 phương pháp (`python/metrics.py`). Trước đó kề 4 hướng: cụm F4.5 nối qua góc bị đếm thành nhiều mảnh (lô #6: 1,74 theo 4 hướng, 1,00 theo 8 hướng). Chỉ số đã lưu tính lại bằng `khdb:recompute-metrics` (đọc nhãn đã lưu, không chạy lại thuật toán, làm mới cache công khai vùng có bản công bố) | ✅ |
| Đặc trưng F4.3, F4.4 | z-score theo tháng (ddof 0) × trọng số: [w_t·zT, w_s·zS(, w_x·zLat, w_x·zLon)]; vòng mở rộng cụm chép `sklearn` `_dbscan_inner` nên nhãn khớp `DBSCAN(algorithm='brute')` | ✅ |
| Trọng số cạnh theo T, S, dòng chảy (F3.3) | `grid_edges.distance` lưu khoảng cách không gian (haversine, km); phần theo T, S, dòng chảy tính lúc chạy: w = exp(-α·ΔT² - β·ΔS²)·(1 + γ·\|cos θ\|), ΔT, ΔS theo z-score của tháng (`NetworkBuilder::weights`) | ✅ |
| Nạp số đo một tháng | Dùng tiền tố `dataset_version_id` của khóa UNIQUE rồi lọc `time` (64.560 dòng/phiên bản, đủ nhanh) | ✅ |
| Nhập lại không sinh dòng trùng | Tệp gốc định danh bằng SHA-256; cùng nội dung → cùng phiên bản; `insertOrIgnore` (bỏ qua) hoặc `upsert` (ghi đè) trên UNIQUE `(dataset_version_id, cell_id, time)` | ✅ |
| Nút của mạng lưới | Ô có số đo ở mọi tháng của phiên bản đang dùng; cạnh chéo (8 hướng) chỉ khi ít nhất một ô cạnh bên là nút (không vắt qua mũi đất) | ✅ |

## 10. API

✅ Đợt 1 (🔲 phần còn lại). REST JSON, tiền tố `/api/v1`, danh từ số nhiều; thông báo lỗi tiếng Việt (`bootstrap/app.php`, `lang/vi`). Swagger: `/api/documentation`. Lỗi dạng `{message, errors?}` của Laravel (422 kiểm đầu vào, 401, 403, 404, 409 xung đột công bố/lô đang chạy, 429 khóa tạm/giới hạn tần suất). Danh sách đủ theo chức năng: [đối chiếu chức năng](../03-san-pham/doi-chieu-chuc-nang.md).

| Nhóm | Endpoint chính | Auth |
|---|---|---|
| Auth | ✅ `POST /auth/login`, `POST /auth/logout`, `GET /auth/me`, `POST /auth/change-password`, `GET /auth/session` (công khai); `POST /auth/token` (chỉ dev) | Không / V,R,A |
| Công khai | ✅ `GET /public/regions`, `/public/regions/{id}/grid` (ETag/304), `/months`, `/values?month=` · ✅ `/public/regions/{id}/comparison?from=&to=` (chỉ bản công bố, cache Redis 10 phút; vùng chưa công bố 404 như id không tồn tại, ✅ BUG-R3-13) · ✅ `/clusters?month=&method=` (F6.3, F6.5; 404 khi chưa công bố), `/cells/{cellId}?month=` (F6.4); `/public/regions` chỉ vùng có bản công bố (R3); `/months` kèm `published` theo thuật toán · 🔲 `POST /feedbacks` | Không |
| Khu làm việc, dữ liệu gốc | ✅ (BUG-R2-26, N-05 chốt 2026-12-21): `GET /regions/{id}/grid`, `/months`, `/values?month=`, `/cells/{cellId}?month=` (cần đăng nhập, `can:datasets.read` = nhà nghiên cứu, quản trị; tên route `workspace.*`, dùng chung `PublicController`, `Cache-Control: private`). API công khai `grid`, `months`, `values`, `cells` trả 404 "Vùng chưa công bố kết quả." khi vùng chưa có bản công bố (`PublicController::hiddenFromPublic`). Frontend chọn nguồn ở `useDataSource()` (`src/features/map/useMapData.ts`): nhà nghiên cứu, quản trị đã đổi mật khẩu tạm dùng route khu làm việc |
| Vùng, dữ liệu | ✅ `GET/POST/PATCH /regions`; ✅ N11 `DELETE /regions/{id}` (`{name}` xác nhận; 409 khi còn việc dở), `POST /regions/{id}/restore`, `GET /regions?status=deleted`; `POST /regions/{id}/dataset-versions/preview` (multipart CSV hoặc NetCDF `.nc`, kiểm tệp + lưu MinIO); `POST /regions/{id}/dataset-versions` (`{upload_id, code?, on_duplicate}` → 202); `GET/PATCH/DELETE /dataset-versions/{id}`; `GET /dataset-versions/{id}/stats`, `/observations` · ✅ F2.2 `GET/POST /regions/{id}/downloads` (`{month_from, month_to}` → 202; 409 vùng đang có lần tải chưa xong, 422 khoảng tháng sai/quá 120 tháng/trước 1993-01, 503 thiếu tài khoản), `GET /regions/{id}/downloads/{uuid}` (quyền `datasets.write`) | A (đọc vùng, phiên bản, stats: R,A) |
| Mạng lưới | ✅ `POST /regions/{id}/networks` (202); `GET /regions/{id}/networks`, `/networks/{id}`, `/networks/{id}/edges?month=&alpha=&beta=&gamma=` · ✅ N12 `DELETE /networks/{id}` (409 khi đang dựng hoặc còn lần chạy dùng; `grid_edges` xóa theo) | A / R,A |
| Phân cụm | ✅ `POST /runs` (202; trùng tham số → 200 `reused`), `GET /runs` (lọc `region_id`, `method`, `month`, `status`, `mine`, `published`), `/runs/{id}`, `/runs/{id}/labels` (nhãn theo thứ tự ô `/grid` + tóm tắt cụm), `DELETE /runs/{id}` (chỉ của mình); `DELETE /dataset-versions/{id}?confirm=1` (F2.6; xóa cả lô của phiên bản, 409 khi lô chưa chốt; trả `{deleted_runs, deleted_batches}`) · ✅ `GET /dataset-versions/{id}/k-distance?month=&k=&method=&w_*=&network_id=` (cache Redis 24 giờ); `GET/POST /batches` (N8: `eps_by_method` ε riêng từng thuật toán), `GET /batches/{id}`, `POST /batches/{id}/cancel` (Đ6), ✅ N12 `DELETE /batches/{id}` (chủ lô; 409 khi lô đang chạy hoặc có lần chạy đã công bố; lần chạy lô khác dùng lại giữ, `batch_id` = NULL; trả `{deleted_runs, kept_runs}`); CRUD `/config-templates` (chỉ của mình, tên không trùng); `POST /runs` nhận `template_id` | R |
| Công bố | ✅ `POST /runs/{id}/publish` (`{confirm}`; 409 `{current_id}` khi đã có bản khác), `DELETE /runs/{id}/publish` | A |
| Đánh giá | ✅ `GET /comparison?dataset_version=&batch_id=&from=&to=` (R, A), `GET /comparison/batches?dataset_version=` (R, A), `GET /stability?dataset_version=&method=&batch_id=` (R) · ✅ `GET /reports` (của mình, phân trang), `POST /reports` (202, `{region_id, batch_id?, format: pdf|xlsx|csv, sections, from, to}`; không có lô xong → 422), `GET /reports/{id}/download` (`{filename, mime, encoding: base64, content}`; chưa xong → 409), ✅ N12 `DELETE /reports/{id}` (của mình; đang tạo → 409; xóa tệp MinIO) (R) · ~~`POST /runs/{id}/metrics`~~ (bỏ: chỉ số tính trong job) | R |
| Quản trị | ✅ `GET/POST /users` (`POST` nhận `password` tùy chọn làm mật khẩu tạm; `GET ?status=active|locked|deleted`), `GET/PATCH /users/{id}` (vai trò, khóa/mở, gỡ khóa tạm), ✅ N10 `DELETE /users/{id}` (xóa mềm, 204), `POST /users/{id}/restore`, `POST /users/{id}/reset-password` (trả mật khẩu tạm một lần), `GET /audit-logs?action=&user_id=&from=&to=&page=`, `GET /feedbacks?type=&status=&from=&to=`, `PATCH /feedbacks/{id}` (`type`, `status`, `note`, `in_roadmap`), ✅ N12 `DELETE /feedbacks/{id}` (xóa kèm ảnh MinIO), `GET /feedbacks/{id}/images/{n}` (ảnh, `nosniff`, CSP `default-src 'none'`) · ✅ `GET /queues` (N6: `queues[]{name, pending, delayed, reserved, oldest_wait_s, recent}`, `failed{total, by_queue, latest}`) | A |
| Thông báo | ✅ `GET /notifications`, `/notifications/unread-count`, `POST /notifications/{id}/read`, `POST /notifications/read-all`, ✅ N12 `DELETE /notifications/{id}`, `DELETE /notifications` (xóa mọi thông báo đã đọc) (chỉ của mình) | R,A |
| Hệ thống | ✅ `GET /health` (MySQL, Redis, MinIO; 503 khi lỗi); `/api/documentation` (chỉ dev: Nginx Prod chỉ chuyển `/api/v1`, `/sanctum` tới PHP) | Không |
| Danh sách bổ sung (2026-12-04, giao diện cần) | `GET /regions/{id}/dataset-versions`, `GET /regions/{id}/networks`, `GET /dataset-versions/{id}/observations?month=&page=`, `GET /batches`, `GET /reports`, `POST /notifications/read-all` | như nhóm tương ứng |

Frontend gọi đúng các đường dẫn trên qua `src/services/api.ts`; ở giai đoạn dữ liệu mẫu, `src/services/mock/router.ts` giả lập cùng đường dẫn, mã lỗi (401, 403, 404, 409, 422, 429, 503) và trạng thái hàng đợi. Đổi sang API thật: `VITE_USE_MOCK=false` (compose dev đặt sẵn). Ở chế độ API thật, `client.ts` chỉ gọi các API đã có ở Đợt 1; API khác trả 501 "thuộc đợt sau" ngay ở trình duyệt, trang tương ứng hiện "Chưa có ở Đợt 1" và menu gắn nhãn "Đợt sau". ✅

## 11. Luồng nghiệp vụ chính

### 11.1 Chạy một lần (F4.3-F4.5, F5.1) ✅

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
  W->>W: chuẩn hóa, regionQuery, mở rộng cụm (nhiễu -1); F4.5 có Δ: kiểm đồng nhất + gộp cụm kề
  W->>DB: INSERT cluster_labels gộp 500-1.000 dòng/câu
  W->>PY: JSON {edges, runs:[features, labels]}
  PY-->>W: n_clusters, noise_ratio, silhouette, davies_bouldin, spatial_fragments, within_cluster_sd, largest_cluster_ratio
  W->>DB: UPDATE chỉ số, runtime_ms, status done | failed
```

### 11.2 Chạy hàng loạt (F4.6) ✅

✅ (`BatchController`, `FinalizeBatchJob`) `POST /batches` → kiểm tra người dùng chưa có lô `queued/running` (409 nếu có) → tạo `run_batches` → với mỗi (tháng, thuật toán): dùng lại lần chạy trùng đã xong (`RunParams::reusable`) hoặc đang chờ/đang chạy (`RunParams::inProgress`, ✅ 2026-12-28, số còn chạy ghi ở `batch:{id}:meta.reused_pending`) hoặc tạo `clustering_runs` + `RunDbscanJob` chế độ lô → `Bus::batch` hàng `batch`, `allowFailures` → mỗi job chỉ ghi nhãn, tăng bộ đếm Redis `batch:{id}:done`/`failed` → `finally`: `FinalizeBatchJob` gom chỉ số F5.1 mọi lần chạy vào **một** lần gọi Python; còn lần chạy dùng lại chưa xong thì tự xếp lại sau 15 s (tối đa 240 lần, 1 giờ; ✅ 2026-12-28), rồi tính `ari_prev_month` giữa tháng liền nhau (`AriCalculator`), cập nhật `run_batches.done_runs/status`, tạo `notifications` `batch_done` (F1.10). Hủy lô: hủy `Bus::batch`, xóa lần chạy còn `queued` (trừ lần chạy lô khác dùng lại: tách khỏi lô, đẩy `RunDbscanJob` lẻ hàng `default`; ✅ 2026-12-28), `status = cancelled`; lần chạy đã ghi nhãn vẫn được tính chỉ số. ~~`NeighborCache`~~ (bỏ, 2026-12-11: ứng viên h bước tính trong mỗi job chỉ mất vài ms với 1.076 ô). Nghiệm thu Dev: 180 lần chạy 23 s; lần chạy lẻ gửi giữa lô xong 1,8 s.

### 11.3 Công bố (F4.8) ✅

✅ (`PublishService`) `POST /runs/{id}/publish` (admin, lần chạy `done`) → transaction: khóa dòng `regions` của vùng → nếu đã có bản công bố cùng (vùng, method, month) và chưa xác nhận → 409 `{current_id}` → có `confirm=true` thì bỏ cờ bản cũ, đặt cờ bản mới → ghi `audit_logs` → tăng `khdb:v1:public:region:{id}:ver` (mọi khóa cache công khai của vùng gắn số này nên tự hết dùng). Hủy công bố: bỏ cờ, tăng số phiên bản, audit.

### 11.4 Nhập dữ liệu (F2.2 đọc .nc, F2.3, F2.4, F2.6) ✅

**Bước 1** `POST .../dataset-versions/preview` (CSV ≤ 50 MB): kiểm cột `time,row,col,latitude,longitude,thetao,so,uo,vo` (thiếu → 422) → đọc từng dòng, đếm bỏ qua theo lý do (sai định dạng, NaN/ô đất liền, ngoài khung vùng, trùng ô-tháng), cảnh báo giá trị ngoài khoảng hợp lý → lưu MinIO `raw/{region}/{sha256}.csv` → trả 20 dòng đầu, thống kê, `existing_version` nếu tệp đã nhập. **Bước 2** `POST .../dataset-versions` → tạo/tìm `dataset_versions` theo SHA-256 + `ImportDatasetJob` (hàng `maintenance`, 202) → đọc lại từ MinIO → upsert `cells` → ghi gộp 1.000 dòng/lần `observations` trong một transaction (bỏ qua hoặc ghi đè dòng đã có) → báo cáo Redis `khdb:v1:import:version:{id}` → phiên bản đầu tiên của vùng tự kích hoạt → xóa cache lưới/giá trị/tháng → `audit_logs` `dataset.import`. Đo trên dữ liệu thật: 64.560 dòng trong 1,3 giây.

**Tệp NetCDF (F2.2, không cần tài khoản):** tệp `.nc` ở Bước 1 được kiểm chữ ký (HDF5 hoặc CDF, sai → 422) → `NetcdfConverter` chạy `python/to_csv.py` (timeout 120 s): giải mã `scale_factor`/`add_offset`/`_FillValue`, lấy tầng depth đầu tiên, đánh `row`/`col` neo theo ô có (row, col) nhỏ nhất của vùng (vùng chưa có ô thì neo góc tây nam của tệp), bỏ ô-tháng thiếu thetao/so (đất liền) và ô nằm ngoài lưới → CSV tạm đi tiếp đúng luồng kiểm tra CSV ở trên → lưu thêm `.nc` gốc cạnh CSV, trả `source` (số tháng, ô, dòng bị bỏ). Xóa phiên bản thì xóa cả hai tệp. Tệp thật Khánh Hòa 2020-2024: 64.560 dòng trong 0,6 s, khớp tuyệt đối `data/copernicus/khanh_hoa_2020_2024.csv`.

**Tải trực tiếp (F2.2, cần tài khoản Copernicus Marine):** `POST /regions/{id}/downloads` kiểm khoảng tháng và tài khoản, khóa theo vùng (một lần tải chưa xong mỗi vùng) → `DownloadCopernicusJob` (hàng `maintenance`, timeout 1.200 s): `CopernicusDownloader` chạy `python/download_copernicus.py` bằng venv `/opt/copernicus` (`copernicusmarine.subset`, bộ `cmems_mod_glo_phy_my_0.083deg_P1M-m`, thetao, so, uo, vo, tầng 0,494 m, khung = khung tọa độ vùng; tài khoản chỉ truyền qua biến môi trường của tiến trình) → `.nc` tạm → `NetcdfConverter::preview` như tệp tải lên → lưu bản xem trước (có `source.origin = copernicus`) vào trạng thái lần tải. Trạng thái: `queued` → `downloading` → `converting` → `done` hoặc `failed` (mã lỗi `credentials`, `network`, `request`, `convert`, `unknown`). Giao diện hỏi 2 s/lần, xong thì mở cùng hộp xem trước; người quản trị xác nhận bằng Bước 2 với `upload_id`. Kiểm thật 2026-12-16: tài khoản trong `.env` Dev bị từ chối (`InvalidUsernameOrPassword`, cả `copernicusmarine login --check-credentials-valid`), hệ thống báo đúng lỗi `credentials`; chưa đối chiếu được dữ liệu tải thật.

**Tự dựng mạng lưới sau lần nhập đầu (N9, 2026-12-18) ✅:** `ImportDatasetJob` nhập xong có dòng hợp lệ → transaction khóa dòng `regions` → vùng chưa có `grid_networks` nào và phiên bản vừa nhập đang dùng → tạo mạng `ImportDatasetJob::AUTO_NETWORK` (8 hướng, h=1, như mạng #24) + đặt trạng thái `building` → ghi `auto_network_id` vào báo cáo nhập → xếp `BuildNetworkJob` (hàng `maintenance`, ghi `audit_logs` `network.build` dưới tên người nhập). Vùng đã có mạng lưới thì bỏ qua; mạng tham số khác vẫn dựng tay qua `POST /regions/{id}/networks`.

### 11.5 Xuất báo cáo (F5.5) ✅

`POST /reports` (quyền `reports.write`) → chọn lô (`batch_id` hoặc lô xong gần nhất của phiên bản đang dùng; không có → 422) → ghi `report:{id}` trạng thái `queued` (G11) + `audit_logs` `report.create` → 202 → `GenerateReportJob` (hàng `maintenance`) → `ReportBuilder` đọc kết quả đã lưu qua `ComparisonService` (cấu hình lô, chỉ số theo tháng và trung bình, ARI, nhãn tháng cuối của 3 phương pháp), không chạy lại thuật toán → PDF (dompdf, biểu đồ đường và bản đồ cụm vẽ SVG), Excel (mỗi nội dung một trang tính) hoặc CSV (openspout) → MinIO `reports/{user}/{id}.{ext}` → `done` + kích thước (lỗi → `failed`, ghi log). `GET /reports/{id}/download` chỉ cho chủ báo cáo, trả base64 trong JSON. PNG từng biểu đồ, bản đồ xuất ở trình duyệt (ghép các canvas). Đo trên máy dev: PDF 42 KB, Excel 54 KB, CSV 52 KB, tạo trong 1-4 giây.

## 12. Dependency graph

```mermaid
flowchart TD
  Controllers --> Policies
  Controllers --> Services
  Controllers --> Jobs
  Jobs --> Services
  Services --> Models
  DbscanService --> NeighborStrategies["EuclideanNeighbors (F4.3, F4.4) / NetworkNeighbors (F4.5)"]
  NeighborStrategies --> NetworkBuilder["NetworkBuilder::haversineKm"]
  RunInputLoader --> NeighborStrategies
  RunDbscanJob --> RunInputLoader
  RunDbscanJob --> DbscanService
  RunDbscanJob --> PythonMetricsClient
  BatchController --> RunParams
  RunController --> RunParams
  FinalizeBatchJob --> PythonMetricsClient
  FinalizeBatchJob --> AriCalculator
  PublishService --> Cache["Redis cache"]
  Models --> MySQL
```

Frontend: `pages → features → services (API client, TanStack Query) → hooks/components`; `features/map` dùng chung lớp lưới cho S01, S02. ✅

## 13. External services

| Dịch vụ | Dùng cho | Cách gọi | Trạng thái |
|---|---|---|---|
| Copernicus Marine (GLORYS12V1) | F2.2 tải NetCDF (Could; dữ liệu Khánh Hòa đã có sẵn) | `python/download_copernicus.py` (copernicusmarine 2.5.2) trong `DownloadCopernicusJob` → `to_csv.py` | ✅ đã code, test giả lập lần tải; ⚠️ tài khoản Dev bị từ chối 2026-12-16, chưa tải thật. Vẫn nhập được `.nc` tải thủ công qua preview |
| MinIO (S3) | Tệp gốc, ảnh, báo cáo | Laravel Storage driver S3, path-style (`throw: true`) | ✅ CSV gốc `raw/`, báo cáo `reports/{user}/{id}.{ext}` (chỉ tải qua API có kiểm chủ sở hữu), ảnh phản hồi `feedback/{id}/{n}.{ext}` (chỉ quản trị viên xem qua API) |
| ~~OpenStreetMap tiles~~ (bỏ, 2026-12-23: ghi Hoàng Sa, Trường Sa bằng chữ Trung Quốc) → ~~Esri World Ocean Base~~ (bỏ, 2026-12-23: đất liền nhạt) → Esri World Imagery | Nền bản đồ F6.1 | Leaflet tile layer từ trình duyệt, `https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer` (ảnh vệ tinh, không chữ, không ranh giới, ô gốc tới mức 18; `src/features/map/tiles.ts`); ban đêm làm tối bằng CSS filter (`map-theme.css`, N14); biên giới trên đất liền vẽ từ dữ liệu tĩnh Natural Earth 1:10m (public domain) lọc theo quan điểm Việt Nam, đóng gói sẵn trong `src/features/map/data/borders-bien-dong.json` (tạo bằng `scripts/build-borders.py`, không gọi dịch vụ ngoài lúc chạy); nhãn địa danh tiếng Việt vẽ đè bằng `src/features/map/vn-labels.ts` (Quần đảo Hoàng Sa, Trường Sa ghi "(Việt Nam)"). Đổi bằng `VITE_TILE_URL` (khi đó không vẽ nhãn), `none` để tắt nền. CSP `img-src` Prod phải thêm `https://server.arcgisonline.com` | ✅ |

## 14. Configuration

Chỉ ghi tên biến và mục đích, không ghi giá trị. ✅

| Repo | Biến | Mục đích |
|---|---|---|
| Backend | `APP_ENV`, `APP_KEY`, `APP_URL` | Laravel |
| Backend | `DB_CONNECTION`, `DB_HOST`, `DB_PORT`, `DB_DATABASE`, `DB_USERNAME`, `DB_PASSWORD` | MySQL |
| Backend | `REDIS_HOST`, `REDIS_PORT`, `REDIS_PASSWORD`, `QUEUE_CONNECTION`, `CACHE_STORE`, `SESSION_DRIVER` | Redis cho queue, cache, session |
| Backend | `SANCTUM_STATEFUL_DOMAINS`, `SESSION_DOMAIN`, `SESSION_SECURE_COOKIE` | Cookie SPA |
| Backend | `FILESYSTEM_DISK`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION`, `AWS_BUCKET`, `AWS_ENDPOINT`, `AWS_USE_PATH_STYLE_ENDPOINT` | MinIO |
| Backend | `COPERNICUSMARINE_SERVICE_USERNAME`, `COPERNICUSMARINE_SERVICE_PASSWORD` | Tài khoản Copernicus Marine cho F2.2 tải trực tiếp (`config/khdb.php` `copernicus`); để trống thì API trả 503 và nút tải bị khóa. Có trong `.env.example` Backend, `docker-compose.prod.yml`, `.env.prod.example` ✅ |
| Backend | `KHDB_COPERNICUS_PYTHON` (mặc định `/opt/copernicus/bin/python`), `KHDB_COPERNICUS_DATASET` (mặc định `cmems_mod_glo_phy_my_0.083deg_P1M-m`) | Tùy chọn cho F2.2 tải trực tiếp ✅ |
| Backend | `KHDB_PYTHON_BIN` (mặc định `python3`; thời gian chờ cố định 120 s trong `PythonMetricsClient`) | Gọi `python/metrics.py` ✅ |
| Backend | `CACHE_PREFIX`, `REDIS_PREFIX` | Tiền tố khóa Redis `khdb:v1:` |
| Backend | `KHDB_DEV_TOKENS` | Bật `POST /auth/token` (chỉ khi `APP_ENV` khác production) |
| Backend | `KHDB_API_RATE_PER_MINUTE` (mặc định 600) | Giới hạn chung mọi API, mỗi phút theo người dùng hoặc IP (`config/khdb.php` `api_rate_per_minute`, limiter `api` ở `AppServiceProvider`). Thêm khi sửa BUG-R1-12 ✅ |
| Backend | `KHDB_FEEDBACK_PER_HOUR` (mặc định 5) | Số phản hồi tối đa mỗi giờ mỗi IP (F1.8, limiter `feedback`, `config/khdb.php` `feedback_per_hour`). Chỉ nâng tạm khi chạy E2E lặp trên Dev (`INfra/tests/a2/docker-compose.e2e.yml`) ✅ (vòng 2) |
| Backend | `SEED_ADMIN_PASSWORD`, `SEED_RESEARCHER_PASSWORD`, `SEED_VIEWER_PASSWORD` | Mật khẩu tài khoản thử của `DevAccountSeeder` (chỉ dev) |
| Backend | `FRONTEND_URL`, `L5_SWAGGER_CONST_HOST`, `L5_SWAGGER_GENERATE_ALWAYS` | Origin giao diện; máy chủ hiển thị trong Swagger |
| INfra | `MYSQL_ROOT_PASSWORD`, `MYSQL_DATABASE`, `MYSQL_USER`, `MYSQL_PASSWORD`, `REDIS_PASSWORD`, `MINIO_ROOT_USER`, `MINIO_ROOT_PASSWORD`, `MINIO_BUCKET`, `BATCH_WORKERS` (✅) | Dịch vụ compose; compose truyền DB_*, REDIS_*, AWS_* vào Backend, ghi đè `.env` của Backend |
| Frontend | `VITE_API_BASE_URL` | Mặc định `/api/v1` (cùng origin) |
| Frontend | `VITE_USE_MOCK` | `false` = API thật (compose dev), khác = dữ liệu mẫu |
| Frontend | `VITE_HOST`, `VITE_PROXY_TARGET` | Vite lắng nghe; đích proxy `/api`, `/sanctum` |
| Frontend | `VITE_TILE_URL` | Máy chủ tile nền bản đồ; `none` để tắt |
| INfra (Prod, `.env.prod`) | `HTTP_PORT`, `PUBLIC_HOST`, `PUBLIC_SCHEME`, `SESSION_SECURE_COOKIE` | Cổng Nginx; tên miền/scheme sinh `APP_URL`, `FRONTEND_URL`, `SANCTUM_STATEFUL_DOMAINS` ✅ |
| INfra (Prod) | `APP_KEY` | Khóa mã hóa Laravel, `make prod-init` sinh ✅ |
| INfra (Prod) | `KHDB_DATA_DIR`, `BACKUP_DIR`, `BACKUP_KEEP_DAYS` | Thư mục dữ liệu MySQL/Redis/MinIO, thư mục và số ngày giữ bản sao lưu ✅ |
| INfra (Prod) | `MINIO_APP_USER`, `MINIO_APP_PASSWORD` | Tài khoản MinIO riêng của ứng dụng, `minio/init.sh` tạo với chính sách `khdb-app` chỉ trên bucket `MINIO_BUCKET`; compose Prod truyền vào `AWS_ACCESS_KEY_ID`/`AWS_SECRET_ACCESS_KEY` thay cho root (BUG-R2-10) ✅ |
| INfra (Prod) | `REDIS_MAXMEMORY`, `MINIO_CONSOLE_PORT` | Giới hạn bộ nhớ Redis (N5); cổng console MinIO trên 127.0.0.1 ✅ |

## 15. Logging

✅ Đ5: `RunDbscanJob` ghi `run.done` (run_id, thời gian thuật toán, ghi nhãn, Python, bộ nhớ đỉnh) và `run.failed` (run_id, lỗi). 🔲 Laravel log kênh `stack` (stdout trong container, JSON khi prod). Job ghi bắt đầu/kết thúc, thời gian, bộ nhớ đỉnh, lỗi kèm `run_id` (thay cho cột lỗi không có trong ERD). `failed_jobs` giữ job lỗi. Nghiệp vụ quan trọng ghi `audit_logs` (F1.6): đăng nhập, nhập/xóa dữ liệu, chạy, công bố.

## 16. Error handling

✅ (BUG-R1-13): Redis mất kết nối không làm sập trang công khai. `app/Support/SafeCache.php` (`remember`, `get`) gặp lỗi kho cache thì tính thẳng từ MySQL, còn lỗi trong hàm tính vẫn ném ra; dùng ở `GridService`, `PublicController`, `ComparisonController`, `PublishService::cacheVersion`, `DatasetVersion` (tháng). Middleware `ThrottleApiFailOpen` bỏ qua giới hạn tần suất khi kho đếm mất kết nối, lỗi khác vẫn ném ra. Đẩy job lỗi (hàng đợi không sẵn sàng) thì `POST /runs` xóa lần chạy vừa tạo, `POST /batches` đánh dấu lô `failed`, cả hai trả 503 (BUG-R1-09, R1-10). Chuyển NetCDF quá 100 giây trả lỗi 422 có hướng dẫn, không trả 500 (BUG-R1-19).

✅ (vòng 2): `bootstrap/app.php` trả 503 "Hệ thống tạm thời không sẵn sàng" cho `RedisException` trên `/api/*` (BUG-R2-19) và giữ header `Retry-After`, `X-RateLimit-*` trong phản hồi 429 (BUG-R2-16). `SafeCache` chỉ coi lỗi Redis/kết nối kho cache là mất kho, lỗi MySQL ném ra, không tính lại hai lần (BUG-R2-21). `GET /health` dùng limiter riêng `health` (60/phút/IP, không qua limiter `api` và phiên) và kiểm MinIO chỉ đọc, không ghi tệp (BUG-R2-11). Tạo lần chạy, lô, mạng lưới: ghi rồi kiểm lại, bản ghi tạo sau tự rút lui khi có bản trùng tạo trước (BUG-R2-15).

🔲 Exception handler chung trả JSON; lỗi job → `clustering_runs.status = failed` + log + thông báo F1.10 với lô. Gọi Python có thời gian chờ; quá hạn → `failed`. Job có `tries`/`backoff` cho lỗi tạm (mất kết nối DB/Redis), không thử lại lỗi dữ liệu.

## 17. Security

✅ Đợt 1, Đ10 (tải báo cáo qua API kiểm chủ sở hữu), Đ11 (ảnh phản hồi kiểm MIME và đuôi, ≤ 5 MB, tối đa 3; `POST /feedbacks` chặn 5 lần/giờ/IP bằng rate limiter `feedback`) (🔲 CSP toàn trang, prod). Theo 10.3: bcrypt, khóa tạm 15 phút sau 5 lần sai; Policy cho mọi endpoint; CSRF Sanctum; upload kiểm MIME, dung lượng (CSV ≤ 50 MB, ảnh ≤ 5 MB), tên ngẫu nhiên, lưu MinIO không thực thi; tải tệp qua API sau khi kiểm quyền (không phát link có chữ ký); secret chỉ trong `.env` (gitignore); header `X-Content-Type-Options`, `Referrer-Policy` ở Nginx (✅ vòng 2: `Content-Security-Policy` cùng nguồn + máy chủ ô nền, `Permissions-Policy` trong `nginx/prod/security-headers.conf` (BUG-R2-07); ⚠️ HSTS và cookie `Secure` **chưa có**, Prod mới chạy HTTP, chờ TLS trên VPS: BUG-R2-01); giới hạn tần suất `POST /feedbacks`, `/auth/login`. Prod chỉ mở 80/443; MySQL, Redis, MinIO chỉ trong mạng nội bộ.

✅ (sửa lỗi kiểm thử vòng 3, 2026-12-23): CORS chỉ nhận origin của chính hệ thống (`FRONTEND_URL`, `APP_URL`) thay cho `*` mặc định (`config/cors.php`, BUG-R3-19); Prod không đăng ký route Swagger `api/documentation`, `docs` (`config/l5-swagger.php` khi `APP_ENV=production`, BUG-R3-18), Dev giữ Swagger.

✅ (sửa lỗi kiểm thử vòng 1):
- Nhóm `api` thêm `ThrottleApiFailOpen:api`, 600 lần/phút theo người dùng hoặc IP (BUG-R1-12). `/health` không bị giới hạn.
- `/health`, `/public/regions/*` và `/public/.../comparison` bỏ `EnsureFrontendRequestsAreStateful`, nên không mở phiên (`routes/api.php`).
- `EnsureUserIsActive` chạy trước `Authorize` (`bootstrap/app.php`), nên chưa đăng nhập thì nhận 401 thay vì 403 (BUG-R1-15). Tài khoản có cờ bắt đổi mật khẩu nhận 403 `code=must_change_password` ở mọi route, trừ `auth/me`, `auth/logout`, `auth/change-password` (BUG-R1-03).
- Đăng nhập bằng email không có tài khoản vẫn kiểm một mã băm giả, đếm lần sai và khóa như email có thật, để không dò được email (BUG-R1-14).
- `composer.lock`: guzzle 8.8.1, psr7 3.7.0, symfony 7.4.27; `composer audit` sạch (BUG-R1-01).

## 18. Performance

🔲 Bám mục 10.2; đối chiếu ước tính ở [công nghệ đã chốt §4](cong-nghe-da-chot.md#4-đối-chiếu-với-mục-tiêu-hiệu-năng-mục-102).

| Khóa Redis | Nội dung | TTL |
|---|---|---|
| `khdb:v1:grid:region:{id}` | Lưới gọn `[id,row,col,lat,lon]` + khung, tháng, miền giá trị ✅ | Đến khi nhập/kích hoạt/xóa phiên bản |
| `khdb:v1:public:region:{id}:ver` | Số phiên bản cache công khai của vùng; công bố/hủy công bố tăng nguyên tử (`Cache::increment`) ✅ | Không hết hạn |
| `khdb:v1:public:map:region:{id}:v{ver}:method:{m}:month:{yyyy-mm}` | Nhãn + thông tin cụm bản công bố (F6.3, F6.5) ✅ | 24 giờ (khóa cũ hết dùng khi tăng `ver`) |
| `khdb:v1:values:version:{id}:month:{yyyy-mm}` | Mảng T, S, uo, vo theo thứ tự ô, làm tròn để hiển thị (T, S 3 số lẻ) ✅ | 24 giờ |
| `khdb:v1:values:version:{id}:month:{yyyy-mm}:exact` | Như trên nhưng giữ nguyên giá trị, dùng tính trọng số cạnh F3.3 (`GridService::values(..., exact: true)`) ✅ | 24 giờ |
| `khdb:v1:import:version:{id}` | Trạng thái + báo cáo nhập (G6: không có cột) ✅ | Không hết hạn |
| `khdb:v1:dataset:version:{id}:row_count`, `:months` | Số dòng, danh sách tháng ✅ | 1 giờ / 1 ngày |
| `khdb:v1:network:{id}:build` | Trạng thái + thống kê dựng mạng ✅ | Không hết hạn |
| `khdb:v1:user:{id}:must_change_password` | Cờ bắt đổi mật khẩu (G2) ✅ | Không hết hạn |
| ~~`khdb:v1:upload:{region}:{sha256}`~~ → `khdb:v1:upload:{region}:{upload_id}` | Phiên xem trước chờ xác nhận nhập (`CsvImporter::rememberUpload`); `khdb:prune-raw` không xóa tệp gốc còn phiên ✅ | 1 ngày |
| ~~`khdb:v1:batch:{id}:progress`~~ (bỏ, 2026-12-11) → `khdb:v1:batch:{id}:meta`, `:done`, `:failed` | Thông tin lô (G9), bộ đếm tiến độ ✅; `:done`, `:failed` xóa khi lô chốt, mất khóa thì tiến độ đếm lại từ CSDL (✅ 2026-12-28) | Không hết hạn (bộ đếm: tới khi lô chốt) |
| `khdb:v1:public:comparison:region:{id}:v{ver}:{from}:{to}` | Bảng + chuỗi so sánh trên bản công bố ✅ | 10 phút (khóa cũ hết dùng khi tăng `ver`) |
| `khdb:v1:kdist:version:{id}:{month}:{method}:k{k}:{w_t}:{w_s}:{w_x}:net{id}` | Đồ thị k-distance + ε gợi ý (F4.2) ✅ | 24 giờ |
| `khdb:v1:template:{id}:uses` | Số lần dùng mẫu (G10) ✅ | Không hết hạn |
| `khdb:v1:feedback:{id}:meta` | Phản hồi F1.8, F1.9: trang, email, trình duyệt, ghi chú xử lý, cờ Đưa vào roadmap, lúc xử lý (G13) ✅ | Không hết hạn |
| `khdb:v1:report:{id}`, `khdb:v1:reports:user:{id}`, `khdb:v1:report:seq` | Báo cáo F5.5: tên, định dạng, nội dung, lô, trạng thái, đường dẫn MinIO, kích thước; danh sách theo người (ghi trong khóa `reports:user:{id}:lock`); bộ đếm id (G11) ✅ | Không hết hạn |
| `khdb:v1:run:{id}:meta` | `algo_version`, bộ nhớ đỉnh, thời gian ghi nhãn/Python, lỗi (G1, G5) ✅ | Không hết hạn |
| `khdb:v1:rate_limit:login:{sha1(email)}` | Đếm đăng nhập sai, cho mọi email kể cả email không có tài khoản (BUG-R1-14) ✅ | 15 phút |
| `khdb:v1:login_lock:{sha1(email)}` | Khóa 15 phút cho email không có tài khoản, để phản hồi giống hệt email có thật (BUG-R1-14, `LoginService`) ✅ | 15 phút |
| `khdb:v1:user:{id}:sessions_revoked_at` | Thời điểm (ms) thu hồi mọi phiên khi khóa hoặc xóa tài khoản; `EnsureUserIsActive` so với `auth_at` lưu trong phiên lúc đăng nhập, phiên cũ hơn bị đăng xuất 401 (BUG-R2-03, R2-12) ✅ | Không hết hạn |
| `khdb:v1:batch:{id}:notified` | Chặn gửi thông báo lô xong 2 lần (`FinalizeBatchJob`, BUG-R1-17) ✅ | 30 ngày |
| `khdb:v1:copernicus:download:lock:{region}` | Khóa ngắn khi tạo lần tải Copernicus (G14) ✅ | 10 giây |
| `khdb:v1:run:create:{md5 tham số}` | Khóa khi tạo lần chạy: request trùng tham số xếp hàng, request sau dùng lại lần chạy của request trước; chờ quá 5 giây → 409 (`RunController::createOrReuse`, BUG-R3-01) ✅ | 15 giây |
| `khdb:v1:batch:create:user:{id}` | Khóa khi tạo lô của một người dùng (mỗi người một lô đang chạy; `BatchController::createBatch`, BUG-R2-15) ✅ | 30 giây |
| `khdb:v1:network:create:{region}:{connectivity}:{h}` | Khóa khi dựng mạng lưới cùng tham số; trạng thái `building` ghi trước khi nhả khóa (`NetworkController::createOrReuse`, BUG-R3-02) ✅ | 15 giây |
| `khdb:v1:queue:wait:{hàng}` (db0, kết nối hàng đợi) | 200 lần lấy job gần nhất `{w: giây chờ, t: lúc bắt đầu}` (N6) ✅ | Không hết hạn, LTRIM 200 |

✅ Prod (Đ13): N3 brotli/gzip (JS chính 252 KB → 68 KB; JSON lưới 30 KB → 6 KB), cache `/assets/` 1 năm `immutable`, `index.html` no-cache; N4 opcache `validate_timestamps=0`, `config:cache`/`route:cache`/`event:cache` khi khởi động, PHP-FPM 12 tiến trình; N5 Redis `maxmemory` 512 MB mặc định + `volatile-lru` (mọi khóa dữ liệu G dùng `Cache::forever`, chỉ cache có TTL bị xóa). Đo 2026-12-15 (400 yêu cầu, 10 đồng thời): p95 `/public/regions/36/grid` 45 → 26 ms, `/values` 37 → 21 ms, `/public/regions` 61 → 18 ms (Dev → Prod chạy thử; chi tiết ở [triển khai và sao lưu §7](../04-van-hanh/trien-khai-va-sao-luu.md)).

Đo 2026-12-07 trên máy dev (30 lần/endpoint): mọi API Đợt 1 p95 ≤ 16 ms, `values` khi không có cache ~16 ms (mục tiêu ≤ 1 s). Frontend: tách gói theo route; trang công khai không nạp khu quản trị; Chart.js nạp khi cần; Leaflet canvas, tô màu lại theo mảng giá trị.

## 19. Scalability

Phạm vi thử nghiệm, nhóm người dùng nhỏ (PRD). Điểm mở rộng: tăng `worker-batch` theo `BATCH_WORKERS`; thêm vùng không cần sửa mã; dữ liệu một vùng ~65 nghìn số đo và ~194 nghìn nhãn mỗi lô vẫn nhỏ với MySQL. Không thiết kế nhiều máy chủ.

## 20. Deployment

```mermaid
flowchart TB
  subgraph Dev["Máy local (Docker Desktop 28.4)"]
    d1["✅ vite :8888 · nginx :8080 · mysql :3307 · redis :6380 · minio :9010 (S3) / :9001 (console)"]
  end
  subgraph Prod["Prod: đã chạy thử trên máy dev :8090; VPS thử nghiệm chưa có 🔑"]
    p1["✅ nginx :HTTP_PORT (N3) · 🔲 :443 TLS"] --> p2["✅ app · worker · worker-batch · scheduler<br/>image Backend stage prod (N4)"]
    p2 --> p3[("✅ mysql · redis (N5) · minio<br/>chỉ mạng nội bộ, dữ liệu ở KHDB_DATA_DIR")]
    p3 -. "make prod-backup (cron)" .-> p4[("✅ BACKUP_DIR<br/>mysql.sql.gz · redis.rdb · minio/")]
  end
```

✅ (vòng 2): image MinIO và mc ghim theo digest trong cả hai tệp compose (BUG-R2-09); `scripts/backup.sh` chạy với `umask 077`, thư mục sao lưu 700, tệp chỉ chủ sở hữu đọc (BUG-R2-08, mã hóa bản sao lưu chưa làm); ứng dụng Prod dùng tài khoản MinIO `khdb-app` thay root (BUG-R2-10).

✅ dev: `INfra/docker-compose.yml` + `make dev` (dựng, migrate, seed, kiểm /health); Backend gắn mã nguồn vào container, `../data` gắn chỉ đọc ở `/data`. ✅ Prod: `INfra/docker-compose.prod.yml` (dự án `khdb-prod`): `nginx` (image dựng giao diện từ repo Frontend qua `additional_contexts`), `app`, `worker`, `worker-batch`, `scheduler` (image Backend stage `prod`, mã đóng gói, không `.env`), `mysql`, `redis`, `minio` (không mở cổng; console MinIO chỉ 127.0.0.1); dữ liệu ở `KHDB_DATA_DIR`. `Makefile` luôn kèm `-f docker-compose.prod.yml --env-file .env.prod` (`make prod-init`, `prod-up` gồm migrate, `prod-admin`, `prod-backup`, `prod-restore`). Sao lưu hằng ngày bằng cron gọi `make prod-backup`: MySQL `mysqldump --single-transaction`, Redis RDB (khôi phục: nạp RDB khi tắt AOF rồi bật AOF), MinIO `mc mirror`; đã thử khôi phục bản Dev vào Prod, số dòng và checksum khớp ([vận hành](../04-van-hanh/trien-khai-va-sao-luu.md)). Đã chạy thử trên máy dev cổng 8090. 🔲 🔑 VPS, tên miền, TLS. Gắn tag `vX.Y.Z-rc.N` rồi `vX.Y.Z` đồng thời cho Backend và Frontend (deploy-workflow.md).

## 21. Testing

✅ Đợt 1: 54 test Feature PHPUnit trên CSDL riêng `khdb_test` (chốt chặn trong `tests/TestCase.php` dừng nếu không phải `khdb_test`), gồm ma trận vai trò × endpoint, MinIO thật, dữ liệu thật 1.076 ô/64.560 dòng; E2E bằng Playwright MCP theo từng vai trò, có đọc Console và Network (báo cáo: [kiểm thử Đợt 1](kiem-thu-dot-1.md)). ✅ Đ5: Unit `DbscanSklearnTest` (5 fixture sklearn 1.7.2 trên 1.076 ô thật, khớp nhãn 100%, 10.4), `DbscanNetworkTest` (8 test F4.5); Feature `RunTest` (12), `PythonMetricsTest` (3); tổng 89 test. Vitest cho hàm tiện ích frontend; Playwright cho trang công khai. Bước 14: kịch bản lô 180 lần + tải song song trang công khai và trang so sánh.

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
| G1 | 10.4 lưu phiên bản mã thuật toán mỗi lần chạy | Không có cột | Hằng `ALGO_VERSION` + tag Git; ghi lịch sử đổi thuật toán vào changelog; khi đổi thuật toán thì đánh dấu lần chạy cũ không dùng lại | ✅ `DbscanService::ALGO_VERSION` = 1.1.0 (1.0.0 → 1.1.0 ngày 2026-12-14 khi thêm Δ, G12), lưu ở Redis `run:{id}:meta` (không TTL), lần chạy khác phiên bản không được dùng lại |
| G2 | F1.7 bắt đổi mật khẩu lần sau | Không có cột cờ | Khóa Redis `khdb:v1:user:{id}:must_change_password` (không TTL, Redis bật AOF) | ✅ |
| G3 | F4.7 ghi chú, gắn nhãn lần chạy | Không có cột | Bỏ phần ghi chú/gắn nhãn khỏi v1 | 🔲 |
| G4 | F4.5 tùy chọn ε thích nghi | Không có cột tham số | Thêm giá trị `network_adaptive` vào ENUM `method` (không thêm cột) | ✅ |
| G5 | F4.3 lưu bộ nhớ đỉnh, thông báo lỗi | Không có cột | Ghi log kèm `run_id`; giao diện chỉ hiện "Lỗi" | ✅ log + Redis `run:{id}:meta` (`peak_memory_bytes`, `error`); API trả `peak_memory_bytes`, không trả chi tiết lỗi |
| G6 | F2.1 mô tả vùng; F2.6 nguồn, ngày tải | Không có cột | Ngày nhập = `created_at`; nguồn ghi trong `code`; bỏ mô tả vùng; trạng thái/báo cáo nhập lưu Redis | ✅ |
| G7 | F2.4 chọn z-score hoặc min-max | Không có cột | Cố định z-score; lưu lựa chọn trong `config_templates.params` nếu cần | ✅ z-score trong trọng số F3.3 và đặc trưng F4.3-F4.5 |
| G10 | F4.9 số lần dùng mẫu | Không có cột | Bộ đếm Redis `template:{id}:uses`, tăng khi `POST /runs` gửi `template_id` của chính mình | ✅ |
| G11 | F5.5 danh sách báo cáo đã tạo | ERD không có bảng báo cáo | Thông tin báo cáo ở Redis `report:{id}` + `reports:user:{id}` (không TTL, AOF), tệp ở MinIO `reports/`; mất Redis thì mất danh sách, tệp vẫn còn | ✅ |
| G12 | F4.5 hiệu ứng nối chuỗi: chênh z giữa hai ô kề (trung vị 0,11-0,15) nhỏ hơn nhiều ε (≈ 0,32) nên cả vùng thành 1 cụm; Silhouette thiên về DBSCAN nền | Không có cột cho ngưỡng Δ và chỉ số mới | Thêm 3 cột `clustering_runs.delta`, `within_cluster_sd`, `largest_cluster_ratio` (nới quy tắc không thêm cột, chọn 2026-12-14); Δ tùy chọn, NULL = như cũ. Đo trên Dev 07/2023, ε 0,32, MinPts 6: không Δ 2 cụm, cụm lớn nhất 85%, độ lệch 1,11, Sil 0,54; Δ 0,4: 29 cụm, cụm lớn nhất 15%, độ lệch 0,25, Sil 0,09, nhiễu 13% → 15%. Lô so sánh công bằng N8 (60 tháng, ε gợi ý riêng 0,30 / 0,42 / 0,59, Δ 0,4): cải tiến 29 cụm, cụm lớn nhất 29%, độ lệch 0,25 so với nền 2,5 cụm, 95%, 1,15; đã công bố | ✅ chờ giảng viên xác nhận |
| G13 | F1.8, F1.9 trang, email, trình duyệt, ghi chú, cờ "Đưa vào roadmap" của phản hồi; F1.8 tối đa 3 ảnh | `feedbacks` chỉ có `image_path` một giá trị, không có các cột còn lại | `image_path` = thư mục MinIO `feedback/{id}` (ảnh `1..3.{ext}`, liệt kê từ MinIO); phần còn lại ở Redis `feedback:{id}:meta` (không TTL, AOF) | ✅ |
| G14 | F2.2 theo dõi lần tải Copernicus (trạng thái, lỗi, bản xem trước) | ERD không có bảng cho lần tải | Cache `copernicus:download:{uuid}` + danh sách `copernicus:downloads:{region}` (10 lần gần nhất), TTL 7 ngày; tệp `.nc` giữ ở MinIO cạnh CSV như khi tải lên | ✅ |
| G9 | F4.6 lô: thuật toán, khoảng tháng, tham số, lần chạy dùng lại, số lỗi | `run_batches` chỉ có `total_runs`, `done_runs`, `status` | Redis `batch:{id}:meta` + bộ đếm `batch:{id}:done`/`failed` (không TTL, AOF, xóa khi lô chốt); số lỗi cuối cùng đếm lại từ `clustering_runs`; job chốt lô chọn lần chạy cần tính chỉ số theo `cluster_labels`, không theo cờ `labels_ready` ở Redis (✅ 2026-12-28); N8: `params.eps_by_method` (ε từng thuật toán; ε của từng lần chạy vẫn nằm ở `clustering_runs.eps`) | ✅ |
| G8 | F4.8 một bản công bố | Không có ràng buộc CSDL | Chỉ kiểm ở tầng ứng dụng (transaction + khóa dòng `regions`) | ✅ `PublishService` |
| R1 | l5-swagger với Laravel 13 | ~~Chưa kiểm tra~~ | l5-swagger 12.0.1 chạy với Laravel 13.45 (đóng 2026-12-05) | ✅ |
| R2 | Vai trò `viewer` có tài khoản | Lệch bản chốt §8 (2 vai trò) | Theo yêu cầu Đợt 1; `viewer` không có quyền nội bộ | ⚠️ chờ xác nhận với giảng viên |
| R3 | API công khai Đợt 1 dựa trên phiên bản đang dùng, chưa dựa trên bản công bố | F4.8 ở Đ8 | `/public/regions` chỉ trả vùng có bản công bố (`Region::publishedRuns`); lưới, giá trị T/S vẫn theo phiên bản đang dùng. 2026-12-21 (N-05): lưới, tháng, giá trị, chi tiết ô công khai cũng chỉ mở cho vùng đã công bố (BUG-R2-26) | ✅ (2026-12-12) |

## 26. Đề xuất cải tiến

Sau v1: thêm cột cho G1-G3 nếu giảng viên yêu cầu tái lập chặt; chuyển trang công khai sang bản tĩnh dựng sẵn nếu LCP chưa đạt; ~~thêm Laravel Horizon để theo dõi hàng đợi~~ (thay bằng trang Hàng đợi N6, 2026-12-15).

## 27. Phụ lục

| Service compose | Image | Cổng ngoài dev |
|---|---|---|
| nginx | nginx:1.27-alpine (dev: chỉ API) | 8080 |
| app | Backend stage dev (php:8.4-fpm-alpine) | - |
| worker (✅ hàng default, maintenance) · worker-batch (✅ hàng batch) · scheduler (✅ chỉ Prod) | Backend stage dev (Prod: stage prod) | - |
| nginx (Prod) | `khdb-nginx:prod` (alpine 3.22 + nginx-mod-http-brotli, giao diện đã dựng) | `HTTP_PORT` (chạy thử 8090) |
| mysql | mysql:8.4 | 3307 |
| redis | redis:7-alpine | 6380 |
| minio, minio-init | pgsty/minio, pgsty/mc | 9010 (S3), 9001 (console) |
| frontend (Vite dev) | node:22-alpine | 8888 |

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
- 2026-12-04 · Frontend chưa commit · dựng SPA React đủ 17 màn hình với dữ liệu mẫu (Bước 09); thêm 6 endpoint danh sách; nền bản đồ OSM làm tối bằng CSS theo DESIGN.md; nút thu phóng chuyển xuống góc phải dưới · mục: §1, §2, §3, §10
- 2026-12-04 · Frontend chưa commit · chọn vùng: ô "Vùng làm việc" cho khu nghiên cứu/quản trị (mọi trang theo vùng đang chọn), ô chọn vùng luôn hiện ở S01, S02, S03 công khai; `GET /runs` nhận thêm `region_id`, `POST /batches` và `POST /reports` gửi kèm vùng/phiên bản dữ liệu · mục: §3, §10
- 2026-12-05 · Backend `6bde6da`..`ea3f774`, INfra `d694e78` · Đợt 1: Laravel 13 + Sanctum + l5-swagger, 8 bảng ERD, nhập CSV hai bước qua MinIO + hàng đợi, mạng lưới, API công khai lưới/giá trị; docker compose dev (MinIO bản fork pgsty); cổng thực tế vite 8888, nginx 8080, MinIO console 9001 · mục: §1-§4, §7-§10, §13, §14, §18, §20, §27
- 2026-12-05 · quyết định: thêm vai trò `viewer` có tài khoản, không quyền nội bộ · lý do: yêu cầu Đợt 1 "mỗi vai trò một tài khoản" · mục: §8, §25 R2 · ⚠️ chờ xác nhận
- 2026-12-07 · Backend `95c81c0`, Frontend `cd36ff0`..`8a9fa73` · thêm `GET /auth/session` công khai; giao diện gọi API thật cho Đợt 1, phần đợt sau báo 501; `VITE_TILE_URL` · mục: §1, §3, §7, §10, §13, §14, §21
- 2026-12-07 · Backend `47c864f`, Frontend `7000561`..`3c49de8` · thêm khóa cache `values:...:exact`; trọng số F3.3 tính trên giá trị chưa làm tròn (lệch tối đa 0,052 trước khi sửa); `DatasetVersion::forgetDerivedCache()` xóa cả khóa mới; giao diện thích ứng điện thoại (N2, `src/styles/responsive.css`) · mục: §18
- 2026-12-11 · Backend `2a2fd7f`..`5efa96c`, Frontend `addedd2` · Đ5: bảng `run_batches`, `clustering_runs`, `cluster_labels`; `DbscanService` + 3 cách tìm lân cận (khớp sklearn); quyết định D(p, q) và ε thích nghi của F4.5; `RunDbscanJob` hàng `default`; `python/metrics.py` + Python trong image; API `/runs`; F2.6 xác nhận xóa lần chạy phụ thuộc; biến `KHDB_PYTHON_BIN` · mục: §1-§5, §9, §10, §14, §15, §21, §25
- 2026-12-11 · quyết định: D(p, q) = √[(w_t·ΔzT)² + (w_s·ΔzS)² + (w_x·d_km/d₀)²] trên ứng viên h bước; ε thích nghi kẹp [0,5; 2]; chỉ số F5.1 đo trên (zT, zS) và lưới kề 4 hướng cho mọi phương pháp · lý do: tái lập đủ từ các cột ERD, so sánh được giữa 3 phương pháp · ✅
- 2026-12-11 · Backend `e683921`..`637aad1`, Frontend `e183665`, INfra `5d1314e` · Đ6: bảng `notifications` + API (F1.10); `AriCalculator` (F5.4); `/batches` + `Bus::batch` hàng `batch` + `FinalizeBatchJob` (F4.6, chỉ số gom một lần gọi Python, ARI, thông báo); service `worker-batch`, biến `BATCH_WORKERS`; `retry_after` 960 s; lô dùng `w_x_network` riêng cho F4.5; bỏ `NeighborCache`, `ComputeAriJob` (gộp vào `FinalizeBatchJob`) · mục: §1, §3, §4, §5, §9, §10, §11.2, §14, §20, §25 G9, §27
- 2026-12-12 · Backend `55ad1ac`, Frontend `27c7386` · Đ7: `ComparisonController` + `Services/Evaluation/ComparisonService`; API `/comparison`, `/comparison/batches`, `/stability`, `/public/regions/{id}/comparison` (cache Redis); quyền `comparison.read`, `stability.read` · mục: §1, §3, §5, §9, §10, §18
- 2026-12-12 · quyết định: tập so sánh F5.2-F5.4 là các lần chạy của một lô (mặc định lô xong gần nhất, chọn được lô khác) · lý do: một cấu hình chung cho mọi tháng × thuật toán, không trộn tham số khác nhau · ✅
- 2026-12-12 · Backend `b3b5d09`, Frontend `65c35f7` · Đ8: `PublishService` + `PublicationController` (F4.8, khóa dòng `regions`), `/public/regions/{id}/clusters`, `/cells/{cellId}` (F6.3-F6.5), `/public/regions` theo bản công bố (R3), cache công khai gắn số phiên bản vùng, `ClusterSummary` dùng chung; quyền `runs.publish` · mục: §1, §3, §5, §9, §10, §11.3, §18, §25 G8, R3
- 2026-12-12 · Backend `c90c81f`, Frontend `091d148` · Đ9: `KDistanceController` + `Services/Dbscan/KDistance` (F4.2, tính trong request vì chỉ là một lượt tìm k láng giềng ~0,2 s, có cache), bảng `config_templates` + `TemplateController` (F4.9), G10 số lần dùng mẫu ở Redis, F6.9 ở S07; sửa dòng API Phân cụm còn ghi `/batches` 🔲 từ Đ6 · mục: §1, §3, §5, §9, §10, §18, §25
- 2026-12-14 · Backend `df65fa2`, `feb2dae`, Frontend `7f4f035` · Đ10: `AuditLogController` (F1.6), `UserController::resetPassword` (F1.7), `ReportController` + `GenerateReportJob` + `Services/Reports` (F5.5), quyền `reports.write`, G11 lưu báo cáo ở Redis, MinIO `reports/`, thư viện dompdf/dompdf + openspout/openspout (thay barryvdh/laravel-dompdf), nút Tải PNG ở giao diện; bỏ `POST /runs/{id}/metrics` khỏi §10 · mục: §1, §2, §3, §4, §5, §7, §8, §10, §11, §13, §18, §25
- 2026-12-14 · quyết định: thêm ngưỡng đồng nhất cụm Δ + gộp cụm kề cho F4.5, thêm 2 chỉ số F5.1, thêm 3 cột `clustering_runs` (nới quy tắc 2026-12-04) · lý do: bạn chọn, F4.5 chỉ cho 1 cụm do nối chuỗi; Silhouette thiên về DBSCAN nền · ✅
- 2026-12-14 · Backend `f4a3d2a`, Frontend `760958d` · N7 (G12): migration `2026_12_14_000001`, `DbscanService::clusterHomogeneous`/`mergeAdjacent`, `ALGO_VERSION` 1.1.0, `RunInputLoader::labels`, `ClusteringRun::METRIC_COLUMNS`, tham số `delta` ở `/runs`, `/batches`, `/config-templates`, chỉ số mới ở so sánh, báo cáo, trang công khai · mục: §9, §11.1, §25 G1, G12
- 2026-12-14 · Backend `11ab7e0`, Frontend `c7ee691` · Đ11: bảng `feedbacks` + `FeedbackController` (F1.8 công khai, chặn 5 lần/giờ/IP; F1.9 quyền `feedbacks.manage`), ảnh MinIO `feedback/`, G13 thông tin phản hồi ở Redis, thông báo `feedback_new`/`feedback_handled`; F6.8 xác nhận chạy trên API thật, sửa canvas lớp dòng chảy không được gỡ · mục: §1, §3, §5, §9, §10, §13, §17, §18, §25
- 2026-12-14 · Backend `98a1706`, Frontend `f9b7fd5` · F2.2 (phần không cần tài khoản): `python/to_csv.py` + `Services/Import/NetcdfConverter`, preview nhận `.nc` (gọi Python trong request), lưu `.nc` gốc trên MinIO, image thêm `py3-h5py`, cạnh API → Python ở §4 · mục: §1, §2, §3, §4, §5, §10, §11.4, §13
- 2026-12-15 · Backend `d3389bf`, `5e578b1`, Frontend `22cfef7`, `dbce561`, INfra `8e4e15d` · Đ13 phần code: N6 `QueueController` + `QueueMonitor` (`GET /queues`, quyền `queues.read`, khóa `queue:wait:*`); image Backend stage prod (N4 opcache, cache cấu hình), lệnh `khdb:create-admin`, lịch `scheduler`; `docker-compose.prod.yml` + Nginx Prod (N3) + Redis `maxmemory`/`volatile-lru` (N5); `scripts/backup.sh`, `restore.sh`; biến `.env.prod` · mục: §1, §3, §4, §10, §14, §18, §20, §26, §27
- 2026-12-16 · Backend `3313000`, Frontend `6684275` · N8: `POST /batches` nhận `eps_by_method`, lưu `params.eps_by_method` trong `batch:{id}:meta` (G9); lô so sánh công bằng #6 trên Dev đã công bố (G12) · mục: §10, §25 G9, G12
- 2026-12-16 · quyết định: số mảnh F5.1 đo trên lưới kề 8 hướng theo quy tắc cạnh chéo F3.2, thay kề 4 hướng (quyết định 2026-12-11) · lý do: bạn chọn; 4 hướng đếm cụm nối qua góc thành nhiều mảnh, nghiệp vụ F5.1 định nghĩa số mảnh trên mạng lưới · ✅
- 2026-12-16 · Backend `7066416` · `python/metrics.py` `fragments` kề 8 hướng; lệnh `khdb:recompute-metrics` (`app/Console/Commands/RecomputeMetrics.php`); Dev đã tính lại 452 lần chạy (444 đổi), cache công khai 2 vùng làm mới · mục: §3, §9
- 2026-12-16 · Backend `1da5aaf`, Frontend `435c1fa`, INfra `97e9cc4` · F2.2 tải trực tiếp: image thêm Copernicus Marine Toolbox (venv `/opt/copernicus`), `python/download_copernicus.py`, `DownloadCopernicusJob` (hàng maintenance), `CopernicusDownloader`, API `/regions/{id}/downloads`, cạnh Python → Copernicus ở §4, biến tài khoản trong compose Prod; trạng thái lần tải ở cache (G14) · mục: §1, §2, §3, §4, §5, §10, §11.4, §13, §14, §25
- 2026-12-18 · Backend `c67ab88`, Frontend `20624ae` · N9: `ImportDatasetJob` tự tạo mạng lưới mặc định (8 hướng, h=1) và xếp `BuildNetworkJob` sau lần nhập đầu của vùng; báo cáo nhập thêm `auto_network_id` (Redis, không thêm cột) · mục: §11.4
- 2026-12-19 · Backend `06e3796`, Frontend `ca78fa7` · N10 xóa mềm tài khoản: cột `users.deleted_at`, `DELETE /users/{id}`, `POST /users/{id}/restore`, lọc `status=deleted`; `belongsTo(User)` dùng `withTrashed()` · mục: §7, §9, §10
- 2026-12-21 · Backend `3b2bd6a`, Frontend `1fe14c8` · N11 xóa mềm vùng: cột `regions.deleted_at`, `DELETE /regions/{id}`, `POST /regions/{id}/restore`, `GET /regions?status=deleted`; danh sách lần chạy, lô bỏ vùng đã xóa · mục: §9, §10
- 2026-12-21 · Backend `41e7f6e`, Frontend `93ef302` · N12 xóa cứng: `DELETE /batches/{id}`, `/networks/{id}`, `/feedbacks/{id}`, `/reports/{id}`, `/notifications/{id}`, `/notifications` (đã đọc); nhật ký `batch.delete`, `network.delete`, `feedback.delete`, `report.delete` · mục: §10
- 2026-12-21 · Frontend `82eb8ea` · N13 vẽ khung vùng trên bản đồ (F2.1): `src/features/map/BBoxPreview.tsx` thêm chế độ vẽ, 4 góc kéo được; mặt nạ đất liền Natural Earth 1:10m (public domain) cắt cửa sổ Biển Đông `src/features/map/data/land-bien-dong.json`, tạo bằng `scripts/build-land-mask.py`, chặn khung dưới 50% biển (chỉ kiểm ở giao diện, máy chủ không đổi) · mục: §3
- 2026-12-23 · Frontend `016abc9` · nền bản đồ OSM → Esri World Ocean Base (không chữ) + lớp nhãn tiếng Việt `vn-labels.ts`: Quần đảo Hoàng Sa, Trường Sa (Việt Nam) · mục: §4, §13
- 2026-12-23 · Backend `1b50180`, `f7625cf` · Frontend `f8ab896`, `5bf0e6b` · INfra `b9011c5` · commit và push các sửa lỗi kiểm thử 7 tầng vòng 1-3 (người dùng đồng ý 23/12; các mục trước ghi ✅ local nay là ✅) · mục: §10, §14-§18, §20
- 2026-12-23 · local (chưa commit, phần kiểm thử 7 tầng) · BUG-R3-18 tắt route Swagger ở Prod, BUG-R3-19 CORS chỉ origin của hệ thống (`config/cors.php` mới) · mục: §17
- 2026-12-23 · Frontend `b903f02` · N14: nền → Esri World Imagery (cùng máy chủ, CSP không đổi); chế độ sáng/tối theo giờ máy + nút chọn (`useDayNight.ts`, localStorage `khdb:v1:map_theme`); biên giới Natural Earth đóng gói tĩnh (`borders.ts`); viền cụm (`zones.ts`); các lớp trang trí của `GridMap` vẽ trong pane `pointer-events: none` · mục: §3, §4, §13
- 2026-12-20 · local (chưa commit, phần kiểm thử 7 tầng) · sửa lỗi vòng 1: middleware `ThrottleApiFailOpen` (600/phút, biến `KHDB_API_RATE_PER_MINUTE`), `SafeCache` khi Redis mất kết nối, route công khai không mở phiên, `EnsureUserIsActive` trước `Authorize` và chặn `must_change_password`, khóa giả `login_lock:*`, `batch:{id}:notified`, lịch `khdb:prune-raw` hằng tuần, khóa upload theo `upload_id` (1 ngày), job/hàng đợi lỗi trả 503 · mục: §14, §16, §17, §18
- 2026-12-21 · local (chưa commit, phần kiểm thử 7 tầng) · sửa lỗi vòng 2: CSP + Permissions-Policy Nginx Prod, tài khoản MinIO riêng cho ứng dụng (`MINIO_APP_USER`, `MINIO_APP_PASSWORD`), ghim digest image MinIO/mc, quyền bản sao lưu, limiter `health` và /health chỉ đọc, khóa `user:{id}:sessions_revoked_at` + `auth_at` trong phiên, 503 cho lỗi Redis, 429 giữ header, `KHDB_FEEDBACK_PER_HOUR`, preconnect máy chủ ô nền trong `index.html` · mục: §14, §16, §17, §18, §20
- 2026-12-21 · local (chưa commit, phần kiểm thử 7 tầng) · sửa lỗi vòng 3: 3 khóa Redis chống gửi trùng song song (`run:create`, `batch:create:user`, `network:create`), xóa mạng lưới có điều kiện trong một câu SQL, `comparison` công khai 404 với vùng chưa công bố, API thiếu `Accept` trả 401 (`redirectGuestsTo`), vùng xóa mềm chặn tạo việc mới · mục: §10, §18
- 2026-12-21 · local (chưa commit, phần kiểm thử 7 tầng) · BUG-R2-26 (N-05 người dùng chốt: dữ liệu gốc vùng chưa công bố không công khai): API công khai lưới/tháng/giá trị/ô trả 404 khi vùng chưa công bố; nhóm route khu làm việc `GET /regions/{id}/grid|months|values|cells/{cellId}` (`can:datasets.read`); `useDataSource()` ở Frontend · mục: §10, R3
- 2026-12-28 · Backend `96f6a5b`, `0674ec9`, `49c172e` · rà soát backend: `DELETE /runs/{id}` 409 khi lần chạy thuộc lô hoặc lô khác dùng lại; bộ đếm đăng nhập sai tăng nguyên tử (`LoginService`); lô dùng lại lần chạy đang chờ/đang chạy, `FinalizeBatchJob` tự xếp lại tới khi chúng xong, hủy lô tách lần chạy lô khác dùng lại thành lần chạy lẻ, khóa meta mới `reused_pending` · mục: §11.2
- 2026-12-28 · Backend `80804d4` · bộ đếm Redis của lô: `FinalizeBatchJob` chọn lần chạy theo `cluster_labels` (không theo `labels_ready`), xóa `batch:{id}:done`/`failed` khi chốt; `RunBatch::progress` lô đã chốt đọc CSDL, lô đang chạy mất khóa thì đếm từ CSDL; `RunDbscanJob` khóa dòng lần chạy khi ghi nhãn để đếm tiến độ một lần · mục: §9 (bảng lách), §15 (khóa Redis), §25 G9
- 2026-12-28 · Backend `95d60d7`, Frontend `9c61ef0` · N17: chặn hạ quyền, khóa, xóa quản trị viên khác trên web; lệnh máy chủ `khdb:set-role`; nhật ký `user.role_cli` · mục: §8
- 2026-12-28 · Backend `483440e` · rà soát backend lượt 2: xóa phiên bản dữ liệu xóa cả lô của phiên bản (409 khi lô chưa chốt); `PublishService::bumpCache` tăng nguyên tử; `ReportStore` ghi danh sách báo cáo trong khóa · mục: §10, §15
