# Roadmap

> Cập nhật: 2026-12-04 · Phiên bản mới nhất: chưa có (chưa có code) · Trạng thái: ✅ Đã chốt (2026-12-04)
>
> Ký hiệu: ✅ xong · 🟡 một phần · ⬜ chưa làm · 🔑 cần credential · 🏗 subsystem lớn.
> App: **CK** = trang công khai (Người xem) · **NC** = khu nghiên cứu (Nhà nghiên cứu) · **QT** = khu quản trị (Quản trị viên) · **HT** = toàn hệ thống.
> Màn hình `Sxx` lấy từ [PRD §4](prd.md#4-danh-sách-màn-hình-tạm-chờ-thiết-kế-màn-hình): **tạm, chờ thiết kế** (DESIGN.md chưa có danh sách màn hình và luồng).
> Kiến trúc: [architecture.md](../02-ky-thuat/architecture.md) · Đối chiếu chức năng → màn hình → API → đợt: [doi-chieu-chuc-nang.md](doi-chieu-chuc-nang.md).
> Hạn thực tập: 10/01/2027. Ưu tiên Must/Should/Could theo PRD §3 (chờ duyệt).

## 1. Tổng quan tiến độ

| Module | App | Trạng thái | Còn lại |
|---|---|---|---|
| M0 Hạ tầng (compose, khung 3 repo, triển khai) | HT | ⬜ | Đ0, Đ13 |
| M1 Tài khoản và hệ thống (F1) | QT, NC, CK | ⬜ | F1.1-F1.10 (Đ1, Đ6, Đ10, Đ11) |
| M2 Quản lý dữ liệu (F2) | QT, NC | ⬜ | F2.1-F2.6 (Đ2, Đ9, Đ11) |
| M3 Mạng lưới ô lưới (F3) | QT, NC | ⬜ | F3.1-F3.4 (Đ4, Đ9) |
| M4 Phân cụm (F4) | NC, QT | ⬜ | F4.1-F4.9 (Đ5, Đ6, Đ8, Đ9) |
| M5 Đánh giá và so sánh (F5) | NC, CK | ⬜ | F5.1-F5.5 (Đ5, Đ7, Đ10) |
| M6 Trực quan hóa và tra cứu (F6) | CK, NC, QT | ⬜ | F6.1-F6.9 (Đ3, Đ8, Đ9, Đ11) |

| Tính năng mới | Xong | Còn lại |
|---|---|---|
| N1 | 0/1 | [N1](#n1) |

## 2. Việc cần làm

### 2.1 Làm được ngay

| Mã | Chức năng | Tính năng | App | Ưu tiên | Đợt | Trạng thái |
|---|---|---|---|---|---|---|
| M0 | - | Docker compose dev (mysql, redis, minio, nginx), khung Laravel 13, khung React, `GET /health` | HT | Must | Đ0 | ⬜ |
| M1 | F1.1 | Đăng nhập email + mật khẩu, khóa tạm 15 phút sau 5 lần sai | NC, QT | Must | Đ1 | ⬜ |
| M1 | F1.2 | Đăng xuất | NC, QT | Must | Đ1 | ⬜ |
| M1 | F1.3 | Đổi mật khẩu, kiểm mật khẩu cũ | NC, QT | Must | Đ1 | ⬜ |
| M1 | F1.4 | Thêm, sửa, khóa, mở khóa tài khoản | QT | Must | Đ1 | ⬜ |
| M1 | F1.5 | Gán vai trò researcher/admin | QT | Must | Đ1 | ⬜ |
| M1 | F1.6 | Xem nhật ký hệ thống | QT | Should | Đ10 | ⬜ |
| M1 | F1.7 | Đặt lại mật khẩu tạm, bắt đổi lần sau (⚠️ G2) | QT | Should | Đ10 | ⬜ |
| M1 | F1.8 | Gửi phản hồi/báo lỗi kèm ảnh | CK, NC, QT | Could | Đ11 | ⬜ |
| M1 | F1.9 | Quản lý phản hồi | QT | Could | Đ11 | ⬜ |
| M1 | F1.10 | Thông báo trong ứng dụng (chuông) | NC, QT | Should | Đ6 | ⬜ |
| M2 | F2.1 | Khai báo vùng nghiên cứu theo khung tọa độ (⚠️ G6 không có mô tả) | QT | Must | Đ2 | ⬜ |
| M2 | F2.3 | Upload CSV, kiểm cột, nhập `cells`, `observations` | QT | Must | Đ2 | ⬜ |
| M2 | F2.4 | Tiền xử lý: loại NaN, ô đất liền; chuẩn hóa z-score lúc chạy (⚠️ G7) | QT | Must | Đ2 | ⬜ |
| M2 | F2.5 | Bảng dữ liệu theo tháng, thống kê min/max/TB/độ lệch chuẩn | NC, QT | Should | Đ9 | ⬜ |
| M2 | F2.6 | Phiên bản dữ liệu: kích hoạt, xóa, thay đợt | QT | Must | Đ2 | ⬜ |
| M3 | F3.1 | Sinh nút từ ô biển hợp lệ | QT | Must | Đ4 | ⬜ |
| M3 | F3.2 | Sinh cạnh 4/8 hướng, không qua đất liền | QT | Must | Đ4 | ⬜ |
| M3 | F3.3 | Khoảng cách cạnh; phần theo T, S, dòng chảy tính lúc chạy | QT | Must | Đ4 | ⬜ |
| M3 | F3.4 | Xem mạng lưới trên bản đồ, thống kê nút/cạnh | NC, QT | Should | Đ9 | ⬜ |
| M4 | F4.1 | Cấu hình vùng, tháng, thuật toán, ε, MinPts, trọng số | NC | Must | Đ5 | ⬜ |
| M4 | F4.2 | Gợi ý tham số bằng đồ thị k-distance | NC | Should | Đ9 | ⬜ |
| M4 | F4.3 | Chạy DBSCAN nền (khớp sklearn) | NC | Must | Đ5 | ⬜ |
| M4 | F4.4 | Chạy DBSCAN có không gian (khớp sklearn) | NC | Must | Đ5 | ⬜ |
| M4 | F4.5 | Chạy DBSCAN cải tiến trên mạng lưới (⚠️ G4 ε thích nghi) | NC | Must | Đ5 | ⬜ |
| M4 | F4.6 | Chạy hàng loạt nhiều tháng × thuật toán qua hàng `batch` | NC | Must | Đ6 | ⬜ |
| M4 | F4.7 | Lịch sử lần chạy: lọc, xem, chạy lại, xóa (v1 không có ghi chú/gắn nhãn, G3) | NC | Must | Đ5 | ⬜ |
| M4 | F4.8 | Công bố/hủy công bố, mỗi (vùng, thuật toán, tháng) một bản | QT | Must | Đ8 | ⬜ |
| M4 | F4.9 | Quản lý mẫu cấu hình | NC | Should | Đ9 | ⬜ |
| M5 | F5.1 | Tính chỉ số sau mỗi lần chạy (Python) | NC | Must | Đ5 | ⬜ |
| M5 | F5.2 | Bảng so sánh 3 phương pháp | NC, CK | Must | Đ7 | ⬜ |
| M5 | F5.3 | Biểu đồ so sánh đường/cột | NC, CK | Must | Đ7 | ⬜ |
| M5 | F5.4 | ARI giữa các tháng liền nhau | NC | Must | Đ6 (job), Đ7 (trang) | ⬜ |
| M5 | F5.5 | Xuất CSV, Excel, PNG, PDF | NC | Should | Đ10 | ⬜ |
| M6 | F6.1 | Hiển thị vùng, lưới ô trên OpenStreetMap | CK | Must | Đ3 | ⬜ |
| M6 | F6.2 | Bản đồ nhiệt độ, độ mặn có chú giải | CK | Must | Đ3 | ⬜ |
| M6 | F6.3 | Bản đồ cụm, nhiễu màu xám | CK | Must | Đ8 | ⬜ |
| M6 | F6.4 | Chi tiết ô lưới | CK | Must | Đ8 | ⬜ |
| M6 | F6.5 | Thông tin cụm | CK | Must | Đ8 | ⬜ |
| M6 | F6.6 | Thanh trượt tháng, nút phát | CK | Must | Đ3 | ⬜ |
| M6 | F6.7 | Hai bản đồ song song đồng bộ | CK | Must | Đ8 | ⬜ |
| M6 | F6.8 | Vector dòng chảy | CK | Could | Đ11 | ⬜ |
| M6 | F6.9 | Biểu đồ T-S | CK | Should | Đ9 | ⬜ |

### 2.2 Tính năng mới

| Mã | Tính năng | App | Đợt | Trạng thái |
|---|---|---|---|---|
| <a id="n1"></a>N1 | Lọc nhanh nhóm tháng mùa gió Đông Bắc / Tây Nam trên thanh thời gian bản đồ (không đổi ERD; ranh giới tháng chờ giảng viên xác nhận) | CK | Đ3 | ⬜ |

### 2.3 Cần credential 🔑

| Mã | Tính năng | App | Cần | Đợt | Trạng thái |
|---|---|---|---|---|---|
| M2 | F2.2 Tải NetCDF từ Copernicus → CSV (Could; dữ liệu Khánh Hòa đã có ở `../de_tai_bien/`) | QT | Tài khoản Copernicus Marine | Đ11 | ⬜ 🔑 |
| M0 | Triển khai máy chủ thử nghiệm, HTTPS | HT | VPS, tên miền, chứng chỉ SSL | Đ13 | ⬜ 🔑 |

### 2.4 Subsystem lớn 🏗

Chưa có.

## 3. Ưu tiên tiếp theo

Các đợt theo thứ tự. Mỗi đợt kết thúc bằng nghiệm thu chạy được; chưa đạt thì không sang đợt sau.

| Đợt | Thời gian | Màn hình (tạm) | Chức năng | Phụ thuộc | Trạng thái |
|---|---|---|---|---|---|
| [Đ0](#d0) | 04-07/12 | Khung bố cục | M0 | Kiến trúc được chốt | ⬜ |
| [Đ1](#d1) | 07-09/12 | S04, S15 | F1.1-F1.5 | Đ0 | ⬜ |
| [Đ2](#d2) | 09-11/12 | S12 | F2.1, F2.3, F2.4, F2.6 | Đ1 | ⬜ |
| [Đ3](#d3) | 11-13/12 | S01 | F6.1, F6.2, F6.6, N1 | Đ2 | ⬜ |
| [Đ4](#d4) | 14-15/12 | S13 | F3.1-F3.3 | Đ2 | ⬜ |
| [Đ5](#d5) | 15-18/12 | S05, S07 | F4.1, F4.3-F4.5, F4.7, F5.1 | Đ4 | ⬜ |
| [Đ6](#d6) | 21-23/12 | S06 | F4.6, F1.10, F5.4 (job) | Đ5 | ⬜ |
| [Đ7](#d7) | 23-24/12 | S03, S08 | F5.2, F5.3, F5.4 | Đ6 | ⬜ |
| [Đ8](#d8) | 25-27/12 | S14, S01, S02 | F4.8, F6.3-F6.5, F6.7 | Đ5, Đ3 | ⬜ |
| [Đ9](#d9) | 28-30/12 | S05, S10, S11, S13, S01 | F4.2, F4.9, F2.5, F3.4, F6.9 | Đ8 | ⬜ |
| [Đ10](#d10) | 30/12-02/01 | S09, S16, S15, S04 | F5.5, F1.6, F1.7 | Đ7 | ⬜ |
| [Đ11](#d11) | 02-03/01 | S17, S12, S01 | F1.8, F1.9, F2.2 🔑, F6.8 (Could) | Đ10 | ⬜ |
| [Đ12](#d12) | 04-06/01 | - | Bước 12 kiểm thử, Bước 13 bảo mật | Đ10 | ⬜ |
| [Đ13](#d13) | 07-10/01 | - | Bước 14 hiệu năng, Bước 17 sao lưu, tag `v1.0.0`, triển khai 🔑 | Đ12 | ⬜ |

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
- **Trạng thái:** ⬜

<a id="d1"></a>
### Đ1 - Tài khoản và phân quyền

- **Frontend:** S04 đăng nhập, đổi mật khẩu; S15 danh sách, thêm/sửa/khóa tài khoản, gán vai trò; `useAuth`, `usePermission`, chặn route.
- **Backend:** migration `users`, `audit_logs`; Sanctum SPA; `/auth/*`; khóa tạm (Redis + `locked_until`); CRUD `/users`; Policy theo ma trận mục 7; seeder 1 admin, 1 researcher.
- **Nghiệm thu:** đăng nhập/đăng xuất được; sai 5 lần bị khóa 15 phút; researcher gọi `/users` nhận 403; test ma trận vai trò × endpoint đạt.

<a id="d2"></a>
### Đ2 - Vùng và nhập dữ liệu

- **Frontend:** S12 khai báo vùng (vẽ khung trên bản đồ để xác nhận), upload CSV, xem trạng thái nhập, danh sách phiên bản dữ liệu.
- **Backend:** migration `regions`, `dataset_versions`, `cells`, `observations`; `ImportDatasetJob` (hàng `maintenance`), ghi gộp trong transaction; test tích hợp MinIO (ghi/đọc luồng, xóa, tải qua API).
- **Nghiệm thu:** nhập `../de_tai_bien/khanh_hoa_2020_2024.csv` ra đúng 1.076 ô, 64.560 số đo; nhập lại không trùng; tệp gốc nằm trong MinIO `raw/`.

<a id="d3"></a>
### Đ3 - Bản đồ công khai cơ bản

- **Frontend:** S01 chọn vùng, tháng; Leaflet canvas vẽ 1.076 ô; tô nhiệt độ/độ mặn có chú giải; thanh trượt tháng + nút phát; nút lọc mùa gió (N1).
- **Backend:** `/public/regions`, `/grid`, `/months`, `/values` + cache Redis.
- **Nghiệm thu:** chuyển tháng vẽ lại ≤ 1 giây; hình lưới chỉ tải một lần; xem được trên điện thoại.

<a id="d4"></a>
### Đ4 - Mạng lưới

- **Frontend:** S13 dựng mạng (chọn 4/8 hướng, h), xem trạng thái job.
- **Backend:** migration `grid_networks`, `grid_edges`; `NetworkBuilder`, `BuildNetworkJob`, `NeighborCache`.
- **Nghiệm thu:** mạng 4 hướng Khánh Hòa có 1.076 nút; không có cạnh qua ô đất liền.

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

## 4. Cách thêm tính năng

Tính năng mới ngoài 43 chức năng gốc → mục 2.2, mã N tiếp theo (**hiện tại: N2**). Cần tài khoản/hạ tầng ngoài → 2.3.

## 5. Đã xong

Chưa có tính năng nào xong.
