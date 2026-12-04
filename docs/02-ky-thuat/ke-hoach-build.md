# Kế hoạch build - 7 tuần thực tập

> Cập nhật: 2026-12-03 · Bước 07 (`/build`) · Trạng thái: **chờ duyệt** · Đầu vào cho `roadmap.md` (Bước 08)
>
> Đi kèm: [PRD](../03-san-pham/prd.md) · [Công nghệ đã chốt](cong-nghe-da-chot.md) · [Kế hoạch kỹ thuật](ke-hoach-ky-thuat.md)
> **Từ 04/12/2026 lịch và đợt chính thức nằm ở [roadmap.md](../03-san-pham/roadmap.md)** (Đ0-Đ13); tệp này giữ làm danh sách task chi tiết theo phase.
> Độ phức tạp: **S** < 1 giờ · **M** 1-4 giờ · **L** > 4 giờ. Mỗi task là một đơn vị kiểm thử được.

## Lịch tổng

Thực tập 23/11/2026 (thứ Hai) - 10/01/2027 (Chủ nhật). Hôm nay 03/12 đang ở tuần 2; còn khoảng 5,5 tuần để build.

| Tuần | Ngày | Phase | Kết quả cuối tuần (cổng nghiệm thu) |
|---|---|---|---|
| 1 | 23/11-29/11 | Phân tích | Tài liệu phân tích, dữ liệu CSV 64.560 dòng (đã xong) |
| 2 | 30/11-06/12 | Bước 07-08 + **Phase 0** | Công nghệ chốt; `architecture.md`, `roadmap.md`; 3 repo có khung chạy được |
| 3 | 07/12-13/12 | **Phase 1** Nền tảng | `make dev` chạy đủ dịch vụ; đăng nhập; nhập xong Khánh Hòa; bản đồ hiện 1.076 ô |
| 4 | 14/12-20/12 | **Phase 2** Thuật toán | 3 biến thể DBSCAN chạy qua hàng đợi; test đối chiếu sklearn đạt; 1 lần chạy ≤ 10 s |
| 5 | 21/12-27/12 | **Phase 3** Lô, so sánh, công bố | Lô 180 lần ≤ 20 phút; trang so sánh ≤ 1 s; công bố và bản đồ công khai chạy trọn |
| 6 | 28/12-03/01 | **Phase 4** Hoàn thiện + Bước 12, 13 | Chức năng Should; kiểm thử chức năng; rà bảo mật (nghỉ 01/01) |
| 7 | 04/01-10/01 | **Phase 5** Đo hiệu năng, triển khai, bàn giao | Bước 14 đạt mục tiêu 10.2; sao lưu/khôi phục thử; bản demo ổn định |

Nếu trễ: giữ đủ mức **Must** (PRD mục 3) trước, cắt Could rồi tới Should.

## Phase 0: Khởi tạo (04-06/12)

- [ ] [M] INfra: `docker-compose.yml` + `.dev.yml` với mysql, redis, minio, minio-init, nginx; cổng 8088/3307/6380/9010/9011; `make dev`, `make down`, `make logs`
- [ ] [M] Backend: tạo mới Laravel `^13.17` (PHP 8.4), chép `CsvImporter` và 3 migration từ `../web`; `Dockerfile` 2 stage (php-fpm, worker có Python 3.12)
- [ ] [S] Backend: cấu hình `.env.example` (MySQL, Redis cho queue/cache/session, S3 MinIO như kế hoạch kỹ thuật mục 5)
- [ ] [S] Backend: `GET /api/v1/health` kiểm tra MySQL, Redis, MinIO
- [ ] [M] Frontend: Vite + React + TypeScript, React Router, TanStack Query, `tokens.css` từ DESIGN.md mục 9, khung bố cục công khai và khu quản trị
- [ ] [S] Kiểm tra l5-swagger hỗ trợ Laravel 13 (cài thử, sinh trang `/api/documentation`)

## Phase 1: Nền tảng dữ liệu và tài khoản (07-13/12)

- [ ] [L] Migration đúng 14 bảng ERD (không thêm cột, chốt 03/12), chỉ mục và khóa ngoại đúng ERD
- [ ] [M] Kiểm tra thao tác MinIO: test tích hợp ghi luồng, đọc luồng, xóa, tải qua API cho `raw/`, `feedback/`, `reports/`
- [ ] [M] Sanctum SPA: đăng nhập, đăng xuất, `me`, đổi mật khẩu; khóa 15 phút sau 5 lần sai (F1.1-F1.3)
- [ ] [M] Policy theo ma trận mục 7 + test ma trận vai trò × endpoint
- [ ] [M] Quản lý tài khoản, vai trò, khóa/mở (F1.4, F1.5); seeder 1 admin, 1 researcher
- [ ] [S] Vùng nghiên cứu CRUD (F2.1); seed vùng Khánh Hòa 10,5-13,5°N, 108,8-111,5°E
- [ ] [L] `ImportDatasetJob`: upload CSV lên MinIO → kiểm cột → ghi `cells`, `observations` gộp theo lô trong transaction → `dataset_versions` (F2.3, F2.6)
- [ ] [M] Tiền xử lý: loại NaN, chỉ giữ ô biển; chuẩn hóa z-score/min-max làm ở lúc chạy (F2.4)
- [ ] [S] **Nghiệm thu:** nhập `../de_tai_bien/khanh_hoa_2020_2024.csv` → 1.076 ô, 64.560 số đo; nhập lại không trùng
- [ ] [M] API công khai `grid`, `values`, `months` + cache Redis
- [ ] [M] Trang S01: chọn vùng, tháng; vẽ 1.076 ô bằng Leaflet canvas; tô nhiệt độ/độ mặn có chú giải (F6.1, F6.2)
- [ ] [S] Trang S04 đăng nhập; `usePermission` ẩn/hiện menu

## Phase 2: Mạng lưới và thuật toán (14-20/12)

- [ ] [M] `NetworkBuilder`: nút từ ô biển, cạnh 4 hoặc 8 hướng, không nối qua đất liền, `distance` không gian (F3.1-F3.3) qua `BuildNetworkJob`
- [ ] [S] **Nghiệm thu:** mạng 4 hướng Khánh Hòa có 1.076 nút; kiểm tra không có cạnh qua ô đất liền
- [ ] [M] `Normalizer` + lớp mở rộng cụm dùng chung (nhiễu `-1`, MinPts tính cả điểm đang xét)
- [ ] [M] `BaselineNeighbors` (F4.3)
- [ ] [M] `SpatialNeighbors` có trọng số (F4.4)
- [ ] [L] `NetworkNeighbors`: ứng viên trong h bước, khoảng cách kết hợp D(p, q), ε thích nghi tùy chọn (F4.5); `NeighborCache`
- [ ] [M] `python/make_sklearn_fixtures.py` + test PHPUnit đối chiếu F4.3, F4.4 với sklearn (10.4)
- [ ] [M] `POST /runs` + `RunDbscanJob` hàng `default`: trạng thái, ghi nhãn gộp, lỗi ghi vào log/`failed_jobs` (ERD không có cột lỗi)
- [ ] [M] `python/metrics.py` + `PythonMetricsClient`: số cụm, tỷ lệ nhiễu, Silhouette, Davies-Bouldin (bỏ nhiễu, < 2 cụm trả null), số mảnh không gian (F5.1)
- [ ] [M] Trang S05 cấu hình và chạy (F4.1), theo dõi trạng thái; S07 lịch sử, chi tiết lần chạy (F4.7)
- [ ] [S] **Nghiệm thu:** 1 lần chạy mỗi biến thể cho 07/2023 ≤ 10 s, kể cả chỉ số

## Phase 3: Chạy hàng loạt, so sánh, công bố (21-27/12)

- [ ] [L] `POST /batches`: tạo `run_batches`, bỏ qua lần chạy trùng, đẩy job vào hàng `batch`, giới hạn 1 lô đang chạy mỗi người; tiến độ Redis; hủy lô (F4.6)
- [ ] [M] Gom chỉ số cả lô vào một lần gọi Python
- [ ] [M] `ComputeAriJob`: ARI giữa 2 tháng liền nhau, lưu `ari_prev_month` (F5.4)
- [ ] [S] Thông báo trong ứng dụng khi lô xong/lỗi + chuông (F1.10)
- [ ] [S] **Nghiệm thu:** lô 60 tháng × 3 thuật toán ≤ 20 phút; 180 lần chạy có đủ chỉ số
- [ ] [M] `PublishService`: transaction + `SELECT ... FOR UPDATE`, thay bản cũ sau xác nhận, xóa cache; trang S14 (F4.8)
- [ ] [M] API và trang S03, S08: bảng so sánh, biểu đồ đường/cột (Chart.js), ARI theo tháng (F5.2-F5.4)
- [ ] [M] Bản đồ cụm, chi tiết ô, thông tin cụm (F6.3-F6.5)
- [ ] [M] Thanh trượt tháng, nút phát (F6.6); hai bản đồ song song đồng bộ (F6.7)
- [ ] [S] **Nghiệm thu:** trang so sánh ≤ 1 s; viewer chỉ thấy bản công bố; mỗi (vùng, thuật toán, tháng) đúng 1 bản

## Phase 4: Hoàn thiện và kiểm thử (28/12-03/01)

- [ ] [M] Gợi ý tham số k-distance (F4.2)
- [ ] [M] Mẫu cấu hình (F4.9)
- [ ] [M] Xem mạng lưới trên bản đồ (F3.4); dữ liệu và thống kê (F2.5)
- [ ] [M] Biểu đồ T-S (F6.9)
- [ ] [L] Xuất báo cáo CSV, Excel, PDF; PNG bản đồ, biểu đồ chụp ở trình duyệt (F5.5)
- [ ] [M] Nhật ký hệ thống (F1.6); đặt lại mật khẩu, bắt đổi lần sau (F1.7)
- [ ] [M] Could, nếu còn thời gian: phản hồi (F1.8, F1.9), tải từ Copernicus (F2.2), vector dòng chảy (F6.8)
- [ ] [L] **Bước 12:** kiểm thử chức năng theo tiêu chí PRD mục 6; E2E Playwright trang công khai
- [ ] [M] **Bước 13:** rà bảo mật theo 10.3 (quyền API, upload, biến môi trường, header bảo mật, CSRF)

## Phase 5: Hiệu năng, triển khai, bàn giao (04-10/01)

- [ ] [L] **Bước 14:** kịch bản đo: chạy lô 180 lần, đồng thời gọi liên tục trang công khai và trang so sánh; đo p95, LCP, thời gian lô; so với 10.2
- [ ] [M] Sửa điểm nghẽn nếu vượt mục tiêu (giảm worker `batch`, thêm chỉ mục, cache)
- [ ] [M] `docker-compose.prod.yml`: thư mục dữ liệu trên máy chủ, giới hạn tài nguyên, chỉ mở 80/443 (khi có VPS)
- [ ] [M] **Bước 17:** sao lưu MySQL hằng ngày + khôi phục thử thành công trước khi công bố bản chính thức
- [ ] [S] Gắn tag `v1.0.0` cho Backend và Frontend cùng lúc (deploy-workflow.md)
- [ ] [M] Cập nhật tài liệu: `architecture.md`, `roadmap.md`, hướng dẫn chạy

## Handoff prompt (dán vào phiên mới để bắt đầu Phase 0)

```markdown
Bạn đang xây "Hệ thống phân cụm vùng biển theo nhiệt độ và độ mặn bằng DBSCAN cải tiến trên mạng lưới ô lưới - thử nghiệm tại vùng biển Khánh Hòa".

Bối cảnh: hệ thống web thử nghiệm chạy 3 biến thể DBSCAN tự cài bằng PHP (gốc, có tọa độ, cải tiến trên mạng lưới ô kề nhau) trên dữ liệu Copernicus GLORYS12V1 (1.076 ô × 60 tháng), so sánh chỉ số và công bố bản đồ cho người xem. Thực tập đến 10/01/2027.

Stack: Laravel ^13.17 (PHP 8.4) + Sanctum SPA cookie + Laravel Queue (Redis) + l5-swagger; MySQL 8.4; Redis 7; MinIO (S3); Python 3.12 chỉ cho NetCDF→CSV và Silhouette/Davies-Bouldin; React + Vite + TypeScript + Leaflet + Chart.js; Nginx; docker compose. Ba repo: KhanhHoa-Marine-DBSCAN-Backend, -Frontend, -INfra (đều rỗng).

PRD tóm tắt:
- Người dùng: người xem (không đăng nhập), nhà nghiên cứu, quản trị viên.
- Lõi: nhập dữ liệu theo vùng, dựng mạng lưới, chạy 3 thuật toán qua hàng đợi (lẻ và lô 180 lần), so sánh chỉ số đã lưu, công bố mỗi (vùng, thuật toán, tháng) một bản.
- Nghiệm thu chính: F4.3/F4.4 khớp sklearn; 1 lần chạy ≤ 10 s; lô 180 lần ≤ 20 phút.

Đọc trước: CLAUDE.md, docs/02-ky-thuat/ke-hoach-ky-thuat.md (mục 2, 3, 5), docs/02-ky-thuat/ke-hoach-build.md (Phase 0).

Bắt đầu với: trong KhanhHoa-Marine-DBSCAN-INfra, tạo docker-compose.yml và docker-compose.dev.yml gồm mysql:8.4 (cổng ngoài 3307), redis:7-alpine (6380), minio + minio-init tạo bucket riêng tư `khdb` (9010/9011), nginx (8088); Makefile có dev/down/logs; .env.example không chứa giá trị bí mật. Kiểm tra `make dev` lên đủ dịch vụ.

Không được:
- Thêm tính năng hoặc nền tảng ngoài phạm vi trên (không Next.js, không app di động, không thư viện phân cụm).
- Chạy thuật toán trong request web.
- Đưa .env hoặc khóa thật lên Git.
```
