# Roadmap

> Cập nhật: 2026-12-16 · Phiên bản mới nhất: chưa gắn tag (F2.2 tải trực tiếp: Backend `1da5aaf`, Frontend `435c1fa`, INfra `97e9cc4`; N8 đã push: Backend `3313000`, Frontend `6684275`; Đ13 phần code: Backend `5e578b1`, Frontend `dbce561`, INfra `8e4e15d`; F2.2 nhập .nc: Backend `98a1706`, Frontend `f9b7fd5`; Đ11: Backend `11ab7e0`, Frontend `c7ee691`; INfra `5d1314e`) · Trạng thái: ✅ Đã chốt (2026-12-04)
>
> **N7 (2026-12-14):** F4.5 thêm ngưỡng đồng nhất cụm Δ + gộp cụm kề để hết "cả vùng 1 cụm"; thêm 2 chỉ số đánh giá công bằng hơn ([chi tiết](#xong-n7)).
>
> **N8 (2026-12-16):** lô so sánh công bằng: mỗi thuật toán một ε gợi ý riêng (nền 0,30 · có không gian 0,42 · cải tiến 0,59 + Δ 0,4), 60 tháng, đã công bố thay bản cũ ([kết quả](#xong-n8)).
>
> **Đ11 (2026-12-14):** gửi phản hồi kèm ảnh (không cần đăng nhập), quản lý phản hồi, vector dòng chảy: F1.8, F1.9, F6.8 ([chi tiết](#xong-d11)); F2.2 phần nhập tệp .nc (tự chuyển sang CSV) cũng xong; nút tải trực tiếp code xong 16/12, còn tải thật 🔑 (tài khoản Copernicus trong .env bị từ chối).
>
> **Đ10 (2026-12-14):** nhật ký hệ thống, đặt lại mật khẩu, xuất báo cáo PDF/Excel/CSV và tải PNG: F1.6, F1.7, F5.5 ([chi tiết](#xong-d10)).
>
> **Đ9 (2026-12-12):** công cụ nghiên cứu - gợi ý tham số k-distance, mẫu cấu hình, biểu đồ T-S: F4.2, F4.9, F6.9 ([chi tiết](#xong-d9)).
>
> **Đ8 (2026-12-12):** công bố kết quả, bản đồ cụm và chi tiết ô trên trang công khai, hai bản đồ song song: F4.8, F6.3-F6.5, F6.7 ([chi tiết](#xong-d8)).
>
> **Đ7 (2026-12-12):** so sánh 3 phương pháp (bảng + biểu đồ) và độ ổn định ARI trên một lô, chỉ đọc chỉ số đã lưu: F5.2, F5.3, F5.4 ([chi tiết](#xong-d7)).
>
> **Đ6 (2026-12-11):** chạy hàng loạt trên hàng đợi riêng, thông báo trong ứng dụng, ARI trong lô: F4.6, F1.10, F5.4 (job) ([chi tiết](#xong-d6)).
>
> **Đ5 (2026-12-11):** 3 thuật toán DBSCAN tự cài + chạy lẻ qua hàng đợi + chỉ số Python: F4.1, F4.3-F4.5, F4.7, F5.1 ([chi tiết](#xong-d5)).
>
> **Đợt 1 (2026-12-07):** backend + API thật cho F1.1-F1.5, F2.1, F2.3-F2.6, F3.1-F3.4, F6.1, F6.2; kiểm chứng bằng PHPUnit (54 test) và Playwright theo từng vai trò. Báo cáo: [kiểm thử Đợt 1](../02-ky-thuat/kiem-thu-dot-1.md), [kiểm tra kết nối và tích hợp](../02-ky-thuat/kiem-tra-tich-hop-dot-1.md).
>
> **Bước 09 (2026-12-04):** giao diện React đủ 17 màn hình chạy với dữ liệu mẫu tại http://localhost:8888; 64/64 kiểm tra Playwright đạt. 🟡 ở mục 2 và 3 nghĩa là **giao diện xong (dữ liệu mẫu), còn backend và nối API thật**.
>
> Ký hiệu: ✅ xong · 🟡 một phần · ⬜ chưa làm · 🔑 cần credential · 🏗 subsystem lớn.
> App: **CK** = trang công khai (Người xem) · **NC** = khu nghiên cứu (Nhà nghiên cứu) · **QT** = khu quản trị (Quản trị viên) · **HT** = toàn hệ thống.
> Màn hình `Sxx` lấy từ [PRD §4](prd.md#4-danh-sách-màn-hình-tạm-chờ-thiết-kế-màn-hình): **tạm, chờ thiết kế** (DESIGN.md chưa có danh sách màn hình và luồng).
> Kiến trúc: [architecture.md](../02-ky-thuat/architecture.md) · Đối chiếu chức năng → màn hình → API → đợt: [doi-chieu-chuc-nang.md](doi-chieu-chuc-nang.md).
> Hạn thực tập: 10/01/2027. Ưu tiên Must/Should/Could theo PRD §3 (chờ duyệt).

## 1. Tổng quan tiến độ

| Module | App | Trạng thái | Còn lại |
|---|---|---|---|
| M0 Hạ tầng (compose, khung 3 repo, triển khai) | HT | 🟡 | Compose dev, khung 3 repo, `/health`, Swagger [xong](#xong-0); compose Prod, sao lưu/khôi phục [xong](#xong-d13); còn triển khai VPS 🔑, tag `v1.0.0` (Đ13) |
| M1 Tài khoản và hệ thống (F1) | QT, NC, CK | ✅ | - (F1.1-F1.5 [xong](#xong-1); F1.10 [xong](#xong-d6); F1.6, F1.7 [xong](#xong-d10); F1.8, F1.9 [xong](#xong-d11)) |
| M2 Quản lý dữ liệu (F2) | QT, NC | 🟡 | F2.1, F2.3-F2.6 [xong](#xong-2), F2.2 nhập .nc [xong](#xong-d11); F2.2 tải trực tiếp đã code [xong](#xong-d11), còn kiểm tải thật 🔑 (Đ11) |
| M3 Mạng lưới ô lưới (F3) | QT, NC | ✅ | - (F3.1-F3.4 [xong](#xong-3); láng giềng h bước dùng ở F4.5 [xong](#xong-d5)) |
| M4 Phân cụm (F4) | NC, QT | ✅ | - (F4.1, F4.3-F4.5, F4.7 [xong](#xong-d5); F4.6 [xong](#xong-d6); F4.8 [xong](#xong-d8); F4.2, F4.9 [xong](#xong-d9)) |
| M5 Đánh giá và so sánh (F5) | NC, CK | ✅ | - (Giao diện [xong](#xong-5); F5.1 [xong](#xong-d5); F5.4 phần tính [xong](#xong-d6); F5.2-F5.4 [xong](#xong-d7); F5.5 [xong](#xong-d10)) |
| M6 Trực quan hóa và tra cứu (F6) | CK, NC, QT | ✅ | - (F6.1, F6.2, F6.6 [xong](#xong-6); F6.3-F6.5, F6.7 [xong](#xong-d8); F6.9 [xong](#xong-d9); F6.8 [xong](#xong-d11)) |

| Tính năng mới | Xong | Còn lại |
|---|---|---|
| N1 | 1/1 ✅ [xong](#xong-n1) | - |
| N2 | 1/1 ✅ [xong](#xong-n2) | - |
| N3 | 1/1 ✅ [xong](#xong-d13) | - |
| N4 | 1/1 ✅ [xong](#xong-d13) | - |
| N5 | 1/1 ✅ [xong](#xong-d13) | - |
| N6 | 1/1 ✅ [xong](#xong-d13) | - |
| N7 | 0/1 🟡 [phần xong](#xong-n7) | [N7](#n7): chờ giảng viên xác nhận Δ |
| N8 | 1/1 ✅ [xong](#xong-n8) | - |

## 2. Việc cần làm

### 2.1 Làm được ngay

| Mã | Chức năng | Tính năng | App | Ưu tiên | Đợt | Trạng thái |
|---|---|---|---|---|---|---|

### 2.2 Tính năng mới

| Mã | Tính năng | App | Đợt | Trạng thái |
|---|---|---|---|---|
| <a id="n1"></a>N1 | Lọc nhanh nhóm tháng mùa gió Đông Bắc / Tây Nam trên thanh thời gian bản đồ (không đổi ERD; ranh giới tháng chờ giảng viên xác nhận) | CK | Đ3 | ✅ [xong](#xong-n1) |
| <a id="n2"></a>N2 | Giao diện thích ứng điện thoại, máy tính bảng: không tràn ngang 320-1920 px, vùng chạm đủ lớn trên màn cảm ứng, chiều cao theo phần nhìn thấy (dvh), chừa tai thỏ | HT | Đợt 1 | ✅ [xong](#xong-n2) |
| <a id="n3"></a>N3 | Nginx Prod: nén gzip/brotli cho API JSON và tệp tĩnh; cache dài (`Cache-Control: immutable`) cho tệp build có hash của giao diện | HT | Đ13 | ✅ [xong](#xong-d13) |
| <a id="n4"></a>N4 | PHP Prod: bật opcache (không kiểm lại tệp), `php artisan config:cache`, `route:cache`; đo p95 API trước/sau | HT | Đ13 | ✅ [xong](#xong-d13) |
| <a id="n5"></a>N5 | Redis Prod: đặt `maxmemory` và chính sách xóa khóa có TTL khi đầy (`volatile-lru`), giữ khóa không TTL (G1, G2, G9) và AOF | HT | Đ13 | ✅ [xong](#xong-d13) |
| <a id="n6"></a>N6 | Theo dõi hàng đợi: độ dài hàng `default`, `batch`, `maintenance`, job lỗi (`failed_jobs`), thời gian chờ; xem ở trang quản trị (không dùng Laravel Horizon) | QT | Đ13 | ✅ [xong](#xong-d13) |
| <a id="n7"></a>N7 | F4.5 chống nối chuỗi: ngưỡng đồng nhất cụm Δ kiểu ST-DBSCAN + gộp cụm kề (tùy chọn, mặc định giao diện 0,4); F5.1 thêm "độ lệch trong cụm" và "tỷ lệ cụm lớn nhất", ghi chú Silhouette thiên về DBSCAN nền (G12, thêm 3 cột `clustering_runs`). Đã chạy lô 60 tháng × 3 thuật toán với Δ 0,4 ([N8](#xong-n8)). Còn: chờ giảng viên xác nhận Δ (29 cụm/tháng có thể là chia nhỏ quá) | NC, CK | ngoài đợt | 🟡 [phần xong](#xong-n7) |
| <a id="n8"></a>N8 | F4.6 so sánh công bằng: lô nhận ε riêng cho từng thuật toán (`eps_by_method`, thường lấy ε gợi ý k-distance của từng thuật toán), cả lô vẫn là một tập so sánh F5.2-F5.4 | NC | ngoài đợt | ✅ [xong](#xong-n8) |

### 2.3 Cần credential 🔑

| Mã | Tính năng | App | Cần | Đợt | Trạng thái |
|---|---|---|---|---|---|
| M2 | F2.2 Tải NetCDF trực tiếp từ Copernicus (Could); phần chuyển tệp .nc tải tay → CSV và nút tải theo khung vùng đã code ([xong](#xong-d11)); còn tải thật để đối chiếu dữ liệu vì tài khoản trong .env bị Copernicus từ chối (16/12) | QT | Tài khoản Copernicus Marine hợp lệ | Đ11 | 🟡 🔑 |
| M0 | Triển khai máy chủ thử nghiệm, HTTPS | HT | VPS, tên miền, chứng chỉ SSL | Đ13 | ⬜ 🔑 |

### 2.4 Subsystem lớn 🏗

Chưa có.

## 3. Ưu tiên tiếp theo

Các đợt theo thứ tự. Mỗi đợt kết thúc bằng nghiệm thu chạy được; chưa đạt thì không sang đợt sau.

| Đợt | Thời gian | Màn hình (tạm) | Chức năng | Phụ thuộc | Trạng thái |
|---|---|---|---|---|---|
| [Đ0](#d0) | 04-07/12 | Khung bố cục | M0 | Kiến trúc được chốt | ✅ |
| [Đ1](#d1) | 07-09/12 | S04, S15 | F1.1-F1.5 | Đ0 | ✅ |
| [Đ2](#d2) | 09-11/12 | S12 | F2.1, F2.3, F2.4, F2.6 | Đ1 | ✅ |
| [Đ3](#d3) | 11-13/12 | S01 | F6.1, F6.2, F6.6, N1 | Đ2 | ✅ |
| [Đ4](#d4) | 14-15/12 | S13 | F3.1-F3.3 | Đ2 | ✅ (`NeighborCache` chuyển sang Đ5) |
| [Đ5](#d5) | 15-18/12 | S05, S07 | F4.1, F4.3-F4.5, F4.7, F5.1 | Đ4 | ✅ xong sớm 11/12 ([xong](#xong-d5)) |
| [Đ6](#d6) | 21-23/12 | S06 | F4.6, F1.10, F5.4 (job) | Đ5 | ✅ xong sớm 11/12 ([xong](#xong-d6)) |
| [Đ7](#d7) | 23-24/12 | S03, S08 | F5.2, F5.3, F5.4 | Đ6 | ✅ xong sớm 12/12 ([xong](#xong-d7)) |
| [Đ8](#d8) | 25-27/12 | S14, S01, S02 | F4.8, F6.3-F6.5, F6.7 | Đ5, Đ3 | ✅ xong sớm 12/12 ([xong](#xong-d8)) |
| [Đ9](#d9) | 28-30/12 | S05, S10, S11, S13, S01 | F4.2, F4.9, F2.5, F3.4, F6.9 | Đ8 | ✅ xong sớm 12/12 ([xong](#xong-d9); F2.5, F3.4 ở Đợt 1) |
| [Đ10](#d10) | 30/12-02/01 | S09, S16, S15, S04 | F5.5, F1.6, F1.7 | Đ7 | ✅ xong sớm 14/12 ([xong](#xong-d10)) |
| [Đ11](#d11) | 02-03/01 | S17, S12, S01 | F1.8, F1.9, F2.2 🔑, F6.8 (Could) | Đ10 | 🟡 F1.8, F1.9, F6.8, F2.2 nhập .nc xong sớm 14/12, F2.2 tải trực tiếp code xong 16/12 ([xong](#xong-d11)); còn kiểm tải thật 🔑 |
| [Đ12](#d12) | 04-06/01 | - | Bước 12 kiểm thử, Bước 13 bảo mật | Đ10 | ⬜ |
| [Đ13](#d13) | 07-10/01 | - | Bước 14 hiệu năng + N3-N6, Bước 17 sao lưu, tag `v1.0.0`, triển khai 🔑 | Đ12 | 🟡 compose Prod, N3-N6, sao lưu/khôi phục xong sớm 15/12 ([xong](#xong-d13)); còn Bước 14 đo tải (sau Đ12), tag, triển khai 🔑 |

Nếu trễ: giữ đủ Must (Đ0-Đ8, Đ12, Đ13), cắt Đ11 trước rồi đến Đ9, Đ10. 01/01 nghỉ.

<a id="d0"></a>
### Đ0 - Hạ tầng và khung (đợt đầu, đã chốt 2026-12-04)

- **Frontend:** khởi tạo Vite + React + TypeScript; React Router với 2 bố cục (công khai, khu đăng nhập); TanStack Query + axios (`withCredentials`, XSRF); `styles/tokens.css` từ DESIGN.md §9; trang chủ tạm gọi `/api/v1/health`.
- **Backend:** tạo mới Laravel `^13.17` (PHP 8.4); cấu hình MySQL, Redis (queue, cache, session), disk S3 → MinIO; `GET /api/v1/health` kiểm MySQL, Redis, MinIO; Dockerfile 2 stage (php-fpm, worker có Python 3.12 + `requirements.txt`); cài thử l5-swagger.
- **Hạ tầng:** `docker-compose.yml` + `.dev.yml` (nginx 8088, mysql 3307, redis 6380, minio 9010/9011, minio-init tạo bucket `khdb` riêng tư, vite 5173); `Makefile` (`dev`, `down`, `logs`, `health`); `.env.example` ba repo không chứa giá trị bí mật; `.gitignore` chặn `.env`.
- **Phụ thuộc:** kiến trúc được chốt; Docker Desktop đang chạy.
- **Nghiệm thu:**
  - `make dev` lên đủ dịch vụ; `make health` trả OK cho MySQL, Redis, MinIO.
  - Mở `http://localhost:8088` thấy trang khung dùng font và màu theo token.
  - `GET /api/documentation` hiện trang OpenAPI, hoặc ghi rõ l5-swagger chưa hỗ trợ Laravel 13 (rủi ro R1).
  - Mỗi repo có commit đầu trên `main`; không có `.env` trong Git.
- **Trạng thái:** ✅ 2026-12-05. Cổng thực tế khác kế hoạch: giao diện Vite **8888**, Nginx/API **8080**, MinIO S3 9010, console **9001** (không có `docker-compose.dev.yml` riêng, Nginx dev chỉ phục vụ API). l5-swagger 12 chạy với Laravel 13 (R1 đóng). MinIO dùng bản fork `pgsty/minio` vì image chính thức ngừng phát hành.

<a id="d1"></a>
### Đ1 - Tài khoản và phân quyền

- **Frontend:** S04 đăng nhập, đổi mật khẩu; S15 danh sách, thêm/sửa/khóa tài khoản, gán vai trò; `useAuth`, `usePermission`, chặn route.
- **Backend:** migration `users`, `audit_logs`; Sanctum SPA; `/auth/*`; khóa tạm (Redis + `locked_until`); CRUD `/users`; Policy theo ma trận mục 7; seeder 1 admin, 1 researcher.
- **Nghiệm thu:** đăng nhập/đăng xuất được; sai 5 lần bị khóa 15 phút; researcher gọi `/users` nhận 403; test ma trận vai trò × endpoint đạt.
- **Trạng thái:** ✅ 2026-12-07. Thêm vai trò `viewer` (Người xem có tài khoản, không quyền nội bộ) theo yêu cầu Đợt 1; seeder 1 tài khoản mỗi vai trò. Quyền dùng Gate từ `config/permissions.php` thay cho Policy.

<a id="d2"></a>
### Đ2 - Vùng và nhập dữ liệu

- **Frontend:** S12 khai báo vùng (vẽ khung trên bản đồ để xác nhận), upload CSV, xem trạng thái nhập, danh sách phiên bản dữ liệu.
- **Backend:** migration `regions`, `dataset_versions`, `cells`, `observations`; `ImportDatasetJob` (hàng `maintenance`), ghi gộp trong transaction; test tích hợp MinIO (ghi/đọc luồng, xóa, tải qua API).
- **Nghiệm thu:** nhập `../de_tai_bien/khanh_hoa_2020_2024.csv` ra đúng 1.076 ô, 64.560 số đo; nhập lại không trùng; tệp gốc nằm trong MinIO `raw/`.
- **Trạng thái:** ✅ 2026-12-07. Nhập `data/copernicus/khanh_hoa_2020_2024.csv` qua giao diện 3 lần: 1 phiên bản, 1.076 ô, 64.560 dòng, 0 dòng trùng; tệp ở MinIO `raw/{vùng}/{sha256}.csv`. Nhập hai bước (kiểm tệp → xác nhận).

<a id="d3"></a>
### Đ3 - Bản đồ công khai cơ bản

- **Frontend:** S01 chọn vùng, tháng; Leaflet canvas vẽ 1.076 ô; tô nhiệt độ/độ mặn có chú giải; thanh trượt tháng + nút phát; nút lọc mùa gió (N1).
- **Backend:** `/public/regions`, `/grid`, `/months`, `/values` + cache Redis.
- **Nghiệm thu:** chuyển tháng vẽ lại ≤ 1 giây; hình lưới chỉ tải một lần; xem được trên điện thoại.
- **Trạng thái:** ✅ 2026-12-07. API `/public/*` + cache Redis, `values` p95 16 ms; chuyển tháng bằng thanh trượt 35 ms (tháng đã tải không gọi lại API); nút phát chạy qua các tháng; lọc Đông Bắc còn 30 tháng; khung 390 px không tràn ngang. Đợt 1 `/public/regions` trả vùng có phiên bản dữ liệu đang dùng (chưa có công bố). Ranh giới tháng mùa gió (N1) vẫn chờ giảng viên xác nhận.

<a id="d4"></a>
### Đ4 - Mạng lưới

- **Frontend:** S13 dựng mạng (chọn 4/8 hướng, h), xem trạng thái job.
- **Backend:** migration `grid_networks`, `grid_edges`; `NetworkBuilder`, `BuildNetworkJob`, `NeighborCache`.
- **Nghiệm thu:** mạng 4 hướng Khánh Hòa có 1.076 nút; không có cạnh qua ô đất liền.
- **Trạng thái:** ✅ 2026-12-07. 4 hướng: 1.076 nút, 2.076 cạnh; 8 hướng: 4.090 cạnh; khoảng cách 9,01-13 km; trọng số theo tháng (α, β, γ) xem được ở S13. `NeighborCache` làm cùng F4.5 (Đ5).

<a id="d5"></a>
### Đ5 - Ba thuật toán và chạy lẻ

- **Frontend:** S05 cấu hình và chạy, theo dõi trạng thái; S07 lịch sử, chi tiết (tham số, chỉ số, bản đồ cụm).
- **Backend:** migration `clustering_runs`, `cluster_labels`; `DbscanService` + 3 chiến lược; `RunDbscanJob` (hàng `default`); `metrics.py` + `PythonMetricsClient`; fixture sklearn + test đối chiếu.
- **Nghiệm thu:** F4.3, F4.4 khớp sklearn; 1 lần chạy mỗi biến thể cho 07/2023 ≤ 10 giây kể cả chỉ số; ghi nhãn ≤ 0,5 giây; nhiễu = -1.

<a id="d6"></a>
### Đ6 - Chạy hàng loạt và thông báo

- **Frontend:** S06 tạo lô, tiến độ, hủy; chuông thông báo.
- **Backend:** migration `run_batches`, `notifications`; `/batches`; hàng `batch` 1-2 worker; dùng lại lần chạy trùng; gom chỉ số gọi Python một lần; tiến độ Redis; `ComputeAriJob`.
- **Nghiệm thu:** lô 60 tháng × 3 thuật toán ≤ 20 phút; lần chạy lẻ không phải chờ hết lô; có thông báo khi lô xong.

<a id="d7"></a>
### Đ7 - So sánh và độ ổn định

- **Frontend:** S03 bảng + biểu đồ (Chart.js); S08 ARI theo tháng, đánh dấu tháng thay đổi mạnh.
- **Backend:** `/comparison`, `/stability`, `/public/regions/{id}/comparison`.
- **Nghiệm thu:** trang so sánh ≤ 1 giây, không gọi lại thuật toán hay Python.

<a id="d8"></a>
### Đ8 - Công bố và bản đồ cụm

- **Frontend:** S14 công bố/hủy, xác nhận thay bản cũ; S01 lớp cụm, chi tiết ô, thông tin cụm; S02 hai bản đồ song song.
- **Backend:** `PublishService`; `/runs/{id}/publish`; `/public/.../clusters`, `/cells/{id}`; cache bản công bố.
- **Nghiệm thu:** mỗi (vùng, thuật toán, tháng) đúng 1 bản công bố; viewer chỉ thấy bản công bố; API bản đồ p95 ≤ 500 ms.

<a id="d9"></a>
### Đ9 - Công cụ nghiên cứu

- **Frontend:** k-distance trong S05; S10 mẫu cấu hình; S11 dữ liệu và thống kê; xem mạng trong S13; biểu đồ T-S trong S01.
- **Backend:** `/k-distance`, `/config-templates`, `/stats`, `/networks/{id}/edges`.
- **Nghiệm thu:** ε gợi ý hiện trên đồ thị; mẫu trùng tên bị từ chối.

<a id="d10"></a>
### Đ10 - Báo cáo và quản trị

- **Frontend:** S09 xuất báo cáo (chụp bản đồ, biểu đồ ở trình duyệt); S16 nhật ký; đặt lại mật khẩu trong S15, bắt đổi ở S04.
- **Backend:** `GenerateReportJob` (dompdf, openspout); `/reports`; `/audit-logs`; `/users/{id}/reset-password` (G2).
- **Nghiệm thu:** tải được CSV, Excel, PDF qua API; nhật ký có đăng nhập, nhập dữ liệu, chạy, công bố.

<a id="d11"></a>
### Đ11 - Phần Could (nếu còn thời gian)

- **Frontend:** hộp thoại phản hồi + S17 quản lý; tải Copernicus trong S12; lớp vector dòng chảy trong S01.
- **Backend:** `/feedbacks`; `DownloadCopernicusJob` + `to_csv.py` 🔑.
- **Nghiệm thu:** phản hồi tạo thông báo cho admin; ảnh lưu MinIO `feedback/`.

<a id="d12"></a>
### Đ12 - Kiểm thử và bảo mật (Bước 12, 13)

- Kiểm thử theo tiêu chí PRD §6; E2E Playwright trang công khai; rà bảo mật theo mục 10.3.

<a id="d13"></a>
### Đ13 - Hiệu năng, sao lưu, bàn giao (Bước 14, 17)

- Kịch bản lô 180 lần + tải song song trang công khai, trang so sánh; sao lưu và khôi phục thử MySQL; tag `v1.0.0` cho Backend và Frontend; triển khai khi có VPS 🔑.
- Tối ưu khi lên Prod: N3 nén + cache tệp tĩnh, N4 opcache + cache cấu hình Laravel, N5 giới hạn bộ nhớ Redis, N6 theo dõi hàng đợi; đo trước/sau ([xong](#xong-d13)).
- **Trạng thái:** 🟡 phần code xong 2026-12-15; còn kịch bản lô 180 lần + tải song song (Bước 14, làm cùng kiểm thử), tag `v1.0.0`, triển khai VPS 🔑. Hướng dẫn: [triển khai và sao lưu](../04-van-hanh/trien-khai-va-sao-luu.md).

## 4. Cách thêm tính năng

Tính năng mới ngoài 43 chức năng gốc → mục 2.2, mã N tiếp theo (**hiện tại: N9**). Cần tài khoản/hạ tầng ngoài → 2.3.

## 5. Đã xong

<a id="xong-d13"></a>
### Đ13 - Prod, tối ưu, sao lưu (2026-12-15, chưa gắn tag; còn đo tải, triển khai 🔑)

Kiểm chứng: PHPUnit 147/147 (QueueMonitorTest 2, CreateAdminCommandTest 1); Prod chạy thử trên máy cổng 8090, khôi phục bản sao lưu Dev vào Prod rồi chạy E2E Chromium: 50/52 đạt (2 kịch bản hỏng do chính test, cũng hỏng trên Dev). Hướng dẫn: [triển khai và sao lưu](../04-van-hanh/trien-khai-va-sao-luu.md).

- Compose Prod (`INfra/docker-compose.prod.yml`): image Backend stage prod, Nginx Prod dựng giao diện, `scheduler`, MySQL/Redis/MinIO không mở cổng, dữ liệu ở `KHDB_DATA_DIR`; `make prod-init`, `prod-up`, `prod-admin` (lệnh `khdb:create-admin` tạo quản trị viên đầu tiên) (Backend `5e578b1`, Frontend `dbce561`, INfra `8e4e15d`)
- N3 Nginx Prod: brotli + gzip (tệp tĩnh nén sẵn, JSON nén khi trả; JS chính 252 KB → 68 KB), `/assets/` cache 1 năm `immutable`, `index.html` no-cache
- N4 PHP Prod: opcache không kiểm lại tệp, `config:cache`, `route:cache`, `event:cache` khi khởi động; p95 API công khai Dev → Prod: 45 → 26 ms (lưới), 37 → 21 ms (giá trị tháng), 61 → 18 ms (danh sách vùng)
- N5 Redis Prod: `maxmemory` (mặc định 512 MB) + `volatile-lru`, giữ AOF; dữ liệu G đều không TTL nên không bị xóa
- N6 Theo dõi hàng đợi: trang Quản trị → Hàng đợi (`GET /queues`): đang chờ, đang chạy, hẹn giờ, chờ lâu nhất, chờ TB/p95 của 200 job gần nhất, 20 job lỗi gần nhất, cảnh báo job chờ quá 5 phút; tự làm mới 10 giây (Backend `d3389bf`, Frontend `22cfef7`)
- Sao lưu/khôi phục (Bước 17): `make backup`/`prod-backup` gồm MySQL, Redis (dữ liệu G), MinIO, giữ 7 ngày; `make restore`/`prod-restore`; đã khôi phục bản Dev vào Prod, số dòng, checksum bảng, khóa Redis, tệp MinIO khớp

<a id="xong-d11"></a>
### Đ11 - phản hồi và vector dòng chảy (2026-12-14, chưa gắn tag; F2.2 tải trực tiếp chờ tài khoản hợp lệ để kiểm tải thật 🔑)

Kiểm chứng: PHPUnit FeedbackTest 5/5 (toàn bộ 139/139), Playwright Chromium 48 đạt, 1 bỏ qua trên Dev, Vitest 73/73; đã xem bằng mắt ảnh chụp lớp dòng chảy.

- F1.8 Gửi phản hồi: Báo lỗi/Góp ý/Câu hỏi, tối đa 3 ảnh PNG/JPG/WebP ≤ 5 MB (lưu MinIO `feedback/`), email liên hệ khi chưa đăng nhập, tự ghi trang, trình duyệt, tài khoản; chặn 5 lần/giờ/IP; báo quản trị viên qua chuông (Backend `11ab7e0`, Frontend `c7ee691`)
- F1.9 Quản lý phản hồi (S17): lọc loại, trạng thái, khoảng ngày; xem chi tiết và ảnh; đổi trạng thái, ghi chú, đánh dấu Đưa vào roadmap; người gửi có tài khoản nhận thông báo khi Đã xử lý/Không xử lý
- F6.8 Vector dòng chảy: chạy trên API thật (`uo`, `vo` của `values`); sửa lỗi tắt lớp không gỡ canvas
- F2.2 Nhập tệp NetCDF (.nc) GLORYS12V1 ở khung nhập trang Vùng: tự chuyển sang CSV (giải mã scale/offset/giá trị trống, tầng mặt, hàng/cột neo theo ô có sẵn), lưu .nc gốc trên MinIO; tệp thật 2020-2024 chuyển trong 0,6 s, khớp tuyệt đối CSV cũ. Kiểm chứng: PHPUnit NetcdfImportTest 5/5 (toàn bộ 144/144), E2E nhập .nc vào vùng thử rồi xóa (Backend `98a1706`, Frontend `f9b7fd5`) - 🟡 tải trực tiếp ở 2.3
- F2.2 Tải trực tiếp từ Copernicus Marine ở trang Vùng (2026-12-16): chọn khoảng tháng, job hàng maintenance tải GLORYS12V1 tầng mặt theo khung vùng, chuyển sang CSV rồi mở cùng hộp xem trước để xác nhận nhập; báo lỗi theo mã (tài khoản, mạng, khoảng tháng). Kiểm chứng: PHPUnit CopernicusDownloadTest 4/4 (toàn bộ 154/154), E2E trên Dev với tài khoản thật báo đúng lỗi tài khoản (Backend `1da5aaf`, Frontend `435c1fa`, INfra `97e9cc4`) - 🟡 tải thật chờ tài khoản hợp lệ ở 2.3

<a id="xong-d10"></a>
### Đ10 - báo cáo và quản trị (2026-12-14, chưa gắn tag)

Kiểm chứng: PHPUnit 126/126, Playwright Chromium 45/45 trên Dev (1 bỏ qua); báo cáo PDF 42 KB, Excel 54 KB, CSV 52 KB tạo trong hàng đợi 1-4 s; đã xem bằng mắt PDF và ảnh PNG bản đồ, biểu đồ.

- F1.6 Nhật ký hệ thống (S16): lọc theo nhóm thao tác, người thực hiện, khoảng ngày; mới nhất trước (Backend `df65fa2`, Frontend `7f4f035`)
- F1.7 Đặt lại mật khẩu (S15): cấp mật khẩu tạm hiện một lần, hủy phiên và token cũ, bắt đổi ở lần đăng nhập sau (G2); không áp cho chính mình
- F5.5 Xuất báo cáo (S09): chọn lô, nội dung (cấu hình, chỉ số, biểu đồ, bản đồ), định dạng PDF/Excel/CSV; máy chủ tạo trong hàng đợi, lưu MinIO, chỉ chủ báo cáo tải được (Backend `feb2dae`); nút Tải PNG cho biểu đồ so sánh, ARI, T-S và bản đồ cụm

<a id="xong-d9"></a>
### Đ9 - công cụ nghiên cứu (2026-12-12, chưa gắn tag)

Kiểm chứng: PHPUnit 118/118, Playwright Chromium 38/38 trên Dev (1 bỏ qua); k-distance 1.076 ô lần đầu ≤ 0,2 s, có cache 12 ms.

- F4.2 Gợi ý tham số: đồ thị k-distance theo đúng thước đo của thuật toán và trọng số đang chọn, ε gợi ý tại điểm gãy, "Dùng giá trị gợi ý" điền vào F4.1 (Backend `c90c81f`, Frontend `091d148`)
- F4.9 Mẫu cấu hình: lưu, đổi tên, sửa tham số, xóa, dùng mẫu; tên trùng trong tài khoản bị từ chối; đếm số lần dùng
- F6.9 Biểu đồ T-S tô màu theo cụm ở bản đồ công khai (S01) và chi tiết lần chạy (S07), bấm điểm làm nổi ô

<a id="xong-d8"></a>
### Đ8 - công bố và bản đồ cụm (2026-12-12, chưa gắn tag)

Kiểm chứng: PHPUnit 114/114, Playwright Chromium trên Dev; công bố 180 kết quả lô 60 tháng × 3 thuật toán: 0 bộ (vùng, thuật toán, tháng) trùng bản công bố; API bản đồ cụm p95 14 ms, chi tiết ô p95 20 ms (mục tiêu ≤ 500 ms).

- F4.8 Công bố/hủy công bố: mỗi (vùng, thuật toán, tháng) một bản, thay bản cũ phải xác nhận, khóa dòng vùng khi công bố (Backend `b3b5d09`, Frontend `65c35f7`)
- F6.3 Bản đồ cụm công khai, nhiễu màu xám; F6.5 thông tin cụm (số ô, diện tích, T, S, mô tả so với trung bình vùng)
- F6.4 Chi tiết ô: tọa độ, T, S, uo, vo, tốc độ, cụm theo từng bản công bố
- F6.7 Hai bản đồ song song đồng bộ, chỉ số dưới mỗi bản đồ
- Trang công khai chỉ hiện vùng có bản công bố (R3); cache công khai tự làm mới khi công bố/hủy

<a id="xong-d7"></a>
### Đ7 - so sánh và độ ổn định (2026-12-12, chưa gắn tag)

Kiểm chứng: PHPUnit 108/108 (gồm kiểm không gọi Python, không tạo lần chạy khi xem), Playwright Chromium 35/35 trên Dev; API so sánh, ổn định ≤ 82 ms với lô 180 lần chạy (mục tiêu trang ≤ 1 s).

- F5.2 Bảng so sánh: trung bình từng chỉ số theo phương pháp trên một lô (tập so sánh, mặc định lô xong gần nhất), tô đậm giá trị tốt nhất (Backend `55ad1ac`, Frontend `27c7386`)
- F5.3 Biểu đồ: đường theo tháng + cột trung bình, một lần gọi API cho cả khoảng tháng
- F5.4 Độ ổn định: ARI đã lưu theo tháng, ngưỡng thay đổi mạnh, mở bản đồ cụm của tháng đó
- So sánh công khai `/public/regions/{id}/comparison` chỉ đọc bản công bố, cache Redis - 🟡 có dữ liệu khi công bố (F4.8, Đ8)

<a id="xong-d6"></a>
### Đ6 - chạy hàng loạt và thông báo (2026-12-11, chưa gắn tag)

Kiểm chứng: PHPUnit 102/102, Playwright Chromium trên Dev (tạo lô, tiến độ, thông báo trên chuông); nghiệm thu lô 60 tháng × 3 thuật toán (180 lần chạy): xong 23 s (≤ 20 phút), 0 lỗi; lần chạy lẻ gửi giữa lô xong 1,8 s; lô thứ hai cùng cấu hình dùng lại 120 lần chạy, xong 8 s.

- F4.6 Chạy hàng loạt: dải tháng × thuật toán, hàng đợi riêng `batch` (`worker-batch`), mỗi người một lô đang chạy, dùng lại lần chạy trùng, gom chỉ số một lần gọi Python, tiến độ bộ đếm Redis, hủy lô (Backend `25e4bda`, `637aad1`; INfra `5d1314e`; Frontend `e183665`)
- F1.10 Thông báo trong ứng dụng: chuông + trang thông báo; lô xong (`batch_done`), lần chạy lẻ lỗi (`run_failed`) (Backend `e683921`)
- F5.4 phần tính: ARI giữa tháng liền nhau bằng PHP khớp sklearn, tính khi lô xong (Backend `355d8b8`) - 🟡 trang S08 ở Đ7
- Sửa trong lúc nghiệm thu: lô dùng `w_x` cho DBSCAN có không gian, `w_x_network` riêng cho DBSCAN cải tiến (trước đó 60 lần F4.5 ra 100% nhiễu)

<a id="xong-d5"></a>
### Đ5 - ba thuật toán và chạy lẻ (2026-12-11, chưa gắn tag)

Kiểm chứng: PHPUnit 89/89 (gồm 5 fixture sklearn trên dữ liệu thật khớp nhãn 100%), Playwright Chromium 32/32 trên Dev; nghiệm thu 07/2023 (1.076 ô): mỗi biến thể 3,4-3,7 s kể cả chỉ số (≤ 10 s), ghi nhãn 15-30 ms (≤ 0,5 s).

- F4.1 Cấu hình: phiên bản dữ liệu, tháng, thuật toán, ε > 0, MinPts nguyên ≥ 2, trọng số ≥ 0; F4.5 bắt buộc mạng lưới sẵn sàng cùng vùng (Backend `0ec5a94`, Frontend `addedd2`)
- F4.3 DBSCAN nền, F4.4 DBSCAN có không gian: tự cài, nhãn khớp `sklearn.cluster.DBSCAN` (Backend `c0f4872`)
- F4.5 DBSCAN cải tiến trên mạng lưới: ứng viên h bước, D(p, q) gồm T, S, khoảng cách; biến thể ε thích nghi `network_adaptive` (G4); cụm liền khối (số mảnh = 1 trên 07/2023)
- F4.7 Lịch sử lần chạy: lọc, xem chi tiết + bản đồ cụm, chạy lại (chép cấu hình), xóa lần chạy của mình; dùng lại lần chạy trùng tham số (10.2 #4) - không có ghi chú/gắn nhãn (G3)
- F5.1 Chỉ số sau mỗi lần chạy bằng Python: số cụm, tỷ lệ nhiễu, Silhouette, Davies-Bouldin, số mảnh không gian (Backend `91946ae`) - 🟡 "tính lại chỉ số" theo yêu cầu ở đợt sau
- F2.6 bổ sung: xóa phiên bản có lần chạy phụ thuộc phải xác nhận, có bản công bố thì chặn (Backend `5efa96c`)

### Đợt 1 - backend và API thật (2026-12-07, chưa gắn tag)

Kiểm chứng: PHPUnit 54/54, Playwright theo vai trò khách/admin/researcher/viewer, đối chiếu CSDL ([báo cáo](../02-ky-thuat/kiem-thu-dot-1.md)).

<a id="xong-0"></a>
- M0: docker compose dev (MySQL 8.4, Redis 7, MinIO, Nginx, PHP-FPM, worker, Vite), `make dev`, `GET /api/v1/health`, Swagger `/api/documentation`, 3 repo có commit trên `main`
<a id="xong-1"></a>
- F1.1 Đăng nhập (cookie Sanctum), khóa tạm 15 phút sau 5 lần sai; `GET /auth/session` công khai
- F1.2 Đăng xuất
- F1.3 Đổi mật khẩu, kiểm mật khẩu cũ, đăng xuất mọi phiên; bắt đổi khi dùng mật khẩu tạm
- F1.4 Thêm, sửa, khóa, mở khóa, gỡ khóa tạm tài khoản; không tự khóa/hạ quyền, luôn còn ≥ 1 admin
- F1.5 Gán vai trò viewer/researcher/admin; ma trận quyền mục 7 ở API
<a id="xong-2"></a>
- F2.1 Khai báo, sửa vùng; khóa tọa độ khi đã có dữ liệu
- F2.3 Nhập CSV hai bước qua MinIO + hàng đợi; nhập lại không sinh dòng trùng
- F2.4 Tiền xử lý khi nhập: loại sai định dạng, NaN/ô đất liền, ngoài khung, trùng; cảnh báo giá trị ngoài khoảng
- F2.5 Bảng số đo theo tháng, thống kê min/max/TB/độ lệch chuẩn
- F2.6 Phiên bản dữ liệu: tự kích hoạt bản đầu, kích hoạt/lưu trữ, xóa (chặn bản đang dùng)
<a id="xong-3"></a>
- F3.1 Sinh nút; F3.2 cạnh 4/8 hướng không vắt qua đất liền; F3.3 khoảng cách + trọng số theo tháng; F3.4 xem cạnh trên bản đồ, bậc TB, nút cô lập
<a id="xong-6"></a>
- F6.1 Chọn và hiển thị vùng, lưới 1.076 ô
- F6.2 Bản đồ nhiệt độ, độ mặn theo tháng có chú giải
- F6.6 Thanh trượt tháng, nút phát tự động (với API thật)

<a id="xong-n1"></a>
- N1 Lọc nhanh tháng gió mùa Đông Bắc (11-4) / Tây Nam (5-10) trên thanh thời gian
<a id="xong-n2"></a>
- N2 Giao diện thích ứng điện thoại, máy tính bảng (Frontend `3c49de8`); đo bằng Playwright 10 cỡ màn hình × 11 trang × 4 vai trò
<a id="xong-n8"></a>
- N8 ε riêng từng thuật toán trong lô (2026-12-16, Backend `3313000`, Frontend `6684275`): PHPUnit 148/148. ε gợi ý k-distance (MinPts 6, trung vị 60 tháng): nền 0,30 (0,16-0,64), có không gian 0,42 (0,30-0,71), cải tiến 0,59 (0,37-1,00). Lô #6 trên Dev (180 lần chạy, 19 giây, 0 lỗi, w_x 0,5, mạng #24 8 hướng h 1, Δ 0,4) đã công bố thay bản cũ. Trung bình 60 tháng (nền / có không gian / cải tiến): số cụm 2,5 / 2,2 / 29,4; cụm lớn nhất 95% / 96% / 29%; độ lệch trong cụm 1,15 / 1,20 / 0,25; nhiễu 3,4% / 2,6% / 6,5%; Silhouette 0,43 / 0,30 / 0,10; thời gian 59 / 92 / 6 ms
<a id="xong-n7"></a>
- N7 Δ đồng nhất cụm cho F4.5 + 2 chỉ số F5.1 (2026-12-14, Backend `f4a3d2a`, Frontend `760958d`): PHPUnit 134/134 (F4.3, F4.4 vẫn khớp sklearn), build giao diện đạt; chạy thật trên Dev 07/2023, ε 0,32, MinPts 6: không Δ 2 cụm, cụm lớn nhất 85%; Δ 0,4: 29 cụm, cụm lớn nhất 15%, độ lệch trong cụm 1,11 → 0,25, nhiễu 13% → 15%; 2026-12-16 số mảnh F5.1 đổi sang kề 8 hướng (theo cạnh chéo của mạng lưới, Backend `7066416`), lệnh `khdb:recompute-metrics` tính lại 452 lần chạy trên Dev, lô #6 số mảnh nền/không gian/cải tiến 1,52/1,29/1,00 - 🟡 phần còn lại ở 2.2

Phần giao diện (dữ liệu mẫu) đã xong và đã kiểm chứng bằng Playwright ngày 2026-12-04:

### Giao diện (Bước 09, dữ liệu mẫu)

- M1: đăng nhập, khóa tạm, đổi mật khẩu, bắt đổi mật khẩu, tài khoản, vai trò, nhật ký, phản hồi, chuông thông báo (S04, S15, S16, S17)

- M2: vùng (xem khung trên bản đồ), chọn vùng làm việc ở mọi trang và chọn vùng ở trang công khai, nhập CSV, phiên bản dữ liệu, tải Copernicus (theo dõi job, xem trước rồi nhập), thống kê (S11, S12) - 🟡 phần còn lại ở 2.1, 2.3

- M3: dựng mạng lưới, xem cạnh trên bản đồ (S13) - 🟡 phần còn lại ở 2.1

<a id="xong-4"></a>
- M4: cấu hình và chạy qua hàng đợi, k-distance, chạy hàng loạt + hủy, lịch sử + chi tiết, mẫu cấu hình, công bố có xác nhận thay (S05, S06, S07, S10, S14) - 🟡 phần còn lại ở 2.1

<a id="xong-5"></a>
- M5: chỉ số mỗi lần chạy, bảng + biểu đồ so sánh, ARI, xuất báo cáo (S03, S07, S08, S09)

- M6: bản đồ nhiệt độ/độ mặn/cụm, chi tiết ô (phím mũi tên), thông tin cụm, thanh thời gian, hai bản đồ song song, vector dòng chảy, biểu đồ T-S, lọc mùa gió N1 (S01, S02)
