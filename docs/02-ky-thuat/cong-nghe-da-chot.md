# Công nghệ đã chốt

> Cập nhật: 2026-12-03 · Bước 07 (`/build`) · Trạng thái: **chờ duyệt**
>
> Nguồn quyết định: (U) bạn chỉ định trong yêu cầu Bước 07 · (T) tài liệu phân tích · (Đ) mình đề xuất, cần bạn duyệt.
> Đi kèm: [PRD](../03-san-pham/prd.md) · [Kế hoạch kỹ thuật](ke-hoach-ky-thuat.md) · [Kế hoạch build](ke-hoach-build.md)

## 1. Bảng công nghệ

| Khối | Lựa chọn | Phiên bản | Lý do | Nguồn |
|---|---|---|---|---|
| Backend | PHP + Laravel | PHP 8.4 (thỏa `^8.3`), Laravel `^13.17` | Giữ đúng phiên bản trong `composer.json` của `../web`; Backend **tạo mới** trong repo Backend, chỉ chép 3 migration và `CsvImporter` từ `../web` rồi sửa cho khớp ERD. Tài liệu phân tích ghi Laravel 11 → thay bằng 13 | U |
| Xác thực | Laravel Sanctum, chế độ **SPA cookie** (session + CSRF `XSRF-TOKEN`) | Sanctum 4.x | Giao diện và API cùng tên miền sau Nginx nên dùng cookie HttpOnly, không giữ token trong JS (đúng khuyến nghị auth-flow.md). Không cần JWT, refresh token | U (Sanctum) / Đ (chế độ) |
| Phân quyền | Cột `users.role` (researcher, admin) + Gate/Policy của Laravel với khóa quyền `resource.action` | - | Chỉ 2 vai trò đăng nhập và ma trận cố định (mục 7 tài liệu phân tích) → mức "Stage 2: single role enum" của RBAC.md là đủ; không dựng bảng roles/permissions | T / Đ |
| Hàng đợi | Laravel Queue, driver Redis; 3 hàng: `default` (lần chạy lẻ), `batch` (lô F4.6), `maintenance` (nhập dữ liệu, dựng mạng lưới, báo cáo) | - | Thuật toán không chạy trong request web; lô dài không chặn lần chạy lẻ (10.2 #1, #2) | U / T |
| API docs | l5-swagger (OpenAPI 3) | bản mới nhất hỗ trợ Laravel 13 | Có trong tài liệu phân tích. **Rủi ro:** phải kiểm tra l5-swagger đã hỗ trợ Laravel 13 ở Phase 1 | U |
| CSDL | MySQL 8 (InnoDB, utf8mb4) | 8.4 LTS | ERD mục 11 thiết kế cho MySQL 8; 64.560 số đo và ~194 nghìn nhãn mỗi lô là nhẹ | U |
| Cache, tiến độ, session | Redis | 7.x | Cache bản công bố, bộ đếm tiến độ lô, session Sanctum, khóa đăng nhập (RateLimiter) | U |
| Lưu trữ tệp | MinIO, Laravel Storage driver S3 (`league/flysystem-aws-s3-v3`) | bản ổn định mới nhất | NetCDF/CSV gốc (F2.2, F2.3), ảnh phản hồi (F1.8), báo cáo (F5.5). `../web` đang dùng disk `local` (mặc định khi tạo Laravel, chưa có dữ liệu thật) → chuyển MinIO theo yêu cầu | U |
| Python phụ trợ | Python 3.12: xarray, netCDF4, pandas, numpy, scikit-learn, copernicusmarine | - | Chỉ 2 việc: NetCDF → CSV (dựa `../de_tai_bien/to_csv.py`, thêm tham số dòng lệnh) và tính chỉ số F5.1 (số cụm, tỷ lệ nhiễu, Silhouette, Davies-Bouldin, số mảnh không gian). ARI tính bằng PHP | U (chốt 03/12) |
| Frontend | React + Vite + TypeScript, React Router, TanStack Query | React 19, Vite 7 | SPA một ứng dụng: phần công khai và phần nghiên cứu/quản trị tách gói theo route (lazy load) để trang công khai nhẹ. TypeScript giúp giữ đúng kiểu dữ liệu API | U (React) / Đ (Vite, TS, Router, Query) |
| Bản đồ | Leaflet.js + react-leaflet, renderer `L.canvas` | Leaflet 1.9 | 1.076 ô vẽ bằng canvas nhanh hơn SVG; tô màu lại theo mảng giá trị, không tải lại hình học | U |
| Biểu đồ | Chart.js + react-chartjs-2 | Chart.js 4 | Biểu đồ đường, cột (F5.3), tán xạ T-S (F6.9), k-distance (F4.2), ARI (F5.4) | U |
| Báo cáo | PDF: barryvdh/laravel-dompdf · Excel/CSV: openspout · PNG bản đồ, biểu đồ: chụp ở trình duyệt (canvas) rồi gửi lên | - | Không cần trình duyệt headless trên máy chủ | Đ |
| Proxy | Nginx | 1.27 | `/` → React đã build; `/api`, `/sanctum` → PHP-FPM. Tệp trong MinIO tải về qua API (kiểm quyền), không mở MinIO ra ngoài | U |
| Đóng gói | Docker + docker compose (base / dev / prod override, Makefile) | Docker 28.4 có sẵn trên máy | Theo docker.md; chạy giống nhau ở máy local và máy chủ thử nghiệm | U |
| Kiểm thử | PHPUnit 12 (backend), Vitest (frontend), Playwright (E2E trang công khai), k6 hoặc script đo cho Bước 14 | - | PHPUnit có sẵn trong `composer.json`; test đối chiếu sklearn dùng dữ liệu mẫu do Python sinh | Đ |

Không dùng: Next.js landing, ứng dụng di động, desktop, thư viện phân cụm PHP/JS, JWT tự làm, PostGIS (lọc vùng bằng min-max theo tài liệu).

## 2. Ba repo

| Repo | Nội dung |
|---|---|
| `KhanhHoa-Marine-DBSCAN-Backend` | Laravel 13 (API, job, DbscanService), thư mục `python/` (2 script + `requirements.txt`), `Dockerfile` (php-fpm và worker), test PHPUnit |
| `KhanhHoa-Marine-DBSCAN-Frontend` | React SPA (Vite), `Dockerfile` build tĩnh, test Vitest/Playwright |
| `KhanhHoa-Marine-DBSCAN-INfra` | `docker-compose.yml` + `.dev.yml` + `.prod.yml`, cấu hình Nginx, khởi tạo bucket MinIO, `Makefile`, `.env.example` cấp hệ thống, script sao lưu |

Gắn tag phiên bản cùng lúc cho Backend và Frontend (deploy-workflow.md).

## 3. Đối chiếu công nghệ với các luồng quan trọng

| Luồng | Cách stack đáp ứng | Đạt? |
|---|---|---|
| **Chạy hàng loạt 180 lần chạy** (F4.6) | Tạo 1 `run_batches` + 180 job trên hàng `batch`, 1-2 worker riêng; trước khi tạo job, bỏ qua lần chạy trùng (cùng vùng, tháng, thuật toán, tham số, phiên bản dữ liệu, phiên bản mã); danh sách láng giềng trên mạng lưới tính 1 lần cho cả lô; tiến độ đọc bộ đếm Redis; xong lô tạo thông báo F1.10 | Có |
| **Trang so sánh chỉ đọc chỉ số đã lưu** (F5.2-F5.4) | Chỉ số nằm sẵn trong `clustering_runs`; ARI tính trong hàng đợi khi đủ 2 tháng liền nhau và lưu vào `ari_prev_month`; trang so sánh là 1 truy vấn có chỉ mục `(dataset_version_id, method, month)`; bản công bố cache Redis | Có |
| **Bản đồ chọn theo vùng/tháng** (F6.1-F6.7) | API trả hình học lưới của vùng 1 lần (cache dài, ETag); mỗi tháng chỉ tải mảng giá trị hoặc mảng nhãn theo thứ tự ô (~10 KB); Leaflet canvas tô màu lại; F6.7 hai bản đồ dùng chung hình học, tải song song | Có |
| **Công bố mỗi bộ (vùng, thuật toán, tháng) một bản** (F4.8) | Giữ đúng ERD (chốt 03/12): công bố chạy trong transaction, khóa các lần chạy cùng (vùng qua `dataset_version_id`, method, month) bằng `SELECT ... FOR UPDATE`, bỏ cờ bản cũ rồi đặt cờ bản mới, xóa cache | Có (bảo đảm ở tầng ứng dụng, không có ràng buộc CSDL) |
| Màn hình S01-S17 (PRD mục 4) | React + Leaflet + Chart.js đủ cho bản đồ, bảng, biểu đồ, biểu mẫu; token lấy từ DESIGN.md mục 9 | Có (màn hình còn tạm) |

## 4. Đối chiếu với mục tiêu hiệu năng (mục 10.2)

Ước tính dựa trên kích thước dữ liệu thật (1.076 ô); số đo thật ở Bước 14.

| Mục tiêu | Ước tính với stack đã chọn | Đánh giá |
|---|---|---|
| 1 lần chạy ≤ 10 s | DBSCAN vét cạn 1.076² ≈ 1,16 triệu phép tính khoảng cách 2-4 chiều trong PHP 8.4: dưới 1 s; F4.5 chỉ xét ứng viên trong h bước mạng lưới nên ít hơn. Gọi Python 1 lần: 1-2 s (chủ yếu nạp thư viện) | Đạt, dư nhiều |
| Lô 180 lần ≤ 20 phút | ~2-4 s/lần × 180 / 2 worker ≈ 3-6 phút; gom chỉ số cả lô vào 1 lần gọi Python | Đạt |
| Ghi nhãn 1.076 dòng ≤ 0,5 s | `INSERT` gộp 500-1.000 dòng/câu, trong transaction: 2 câu lệnh | Đạt |
| API bản đồ p95 ≤ 500 ms | Bản công bố đọc từ Redis; mảng giá trị ~10 KB | Đạt |
| API khác p95 ≤ 300 ms | Truy vấn có chỉ mục, phân trang danh sách | Đạt nếu giữ chỉ mục theo ERD |
| Trang so sánh ≤ 1 s | Đọc ≤ 180 dòng chỉ số đã lưu | Đạt |
| LCP ≤ 2,5 s trang công khai | Tách gói theo route; trang công khai chỉ nạp React, Leaflet, phần bản đồ; Chart.js nạp khi mở tab biểu đồ | Đạt nếu gói công khai < ~250 KB gzip |
| Chuyển tháng ≤ 1 s | Chỉ tải mảng giá trị, tô màu lại trên canvas | Đạt |
| p95 tăng ≤ 20% khi đang chạy lô | Worker ở container riêng, giới hạn CPU (`cpus`), PHP-FPM riêng phục vụ web; MySQL ghi gộp | Rủi ro trung bình: phải đo ở Bước 14; nếu vượt thì giảm còn 1 worker `batch` |

## 5. Rủi ro

| Rủi ro | Ảnh hưởng | Cách xử lý |
|---|---|---|
| l5-swagger chưa hỗ trợ Laravel 13 | Không sinh được tài liệu API | Kiểm tra ngay Phase 1; nếu chưa hỗ trợ, báo bạn trước khi đổi |
| Tiến độ 43 chức năng trong ~5,5 tuần còn lại, làm một mình | Trễ hạn 10/01/2027 | Làm theo mức Must → Should → Could (PRD mục 3) |
| Link tải MinIO có chữ ký dùng tên máy nội bộ `minio:9000` | Trình duyệt không mở được link | Không phát link có chữ ký; tải tệp qua API (`Storage::download`) |
| Cổng 3306/6379 trùng MySQL, Redis cài bằng Homebrew trên máy | Container không khởi động | Dev dùng cổng ngoài riêng (mục 5 kế hoạch kỹ thuật) |
| Máy chủ thử nghiệm (VPS), tên miền, SSL chưa có | Chưa triển khai được | Chạy bằng Docker trên máy local đến khi có VPS |
