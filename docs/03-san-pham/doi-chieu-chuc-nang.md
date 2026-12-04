# Đối chiếu chức năng → màn hình → API → đợt

> Cập nhật: 2026-12-04 · Bước 08 · Nguồn: [tài liệu nghiệp vụ](nghiep-vu-phan-cum-bien-khanh-hoa.md) (43 chức năng) · [PRD](prd.md) · [roadmap](roadmap.md) · [architecture §10](../02-ky-thuat/architecture.md#10-api)
>
> Màn hình `Sxx` là **tạm, chờ thiết kế** (DESIGN.md mới có token, chưa có danh sách màn hình và luồng). API có tiền tố `/api/v1`. ⚠️ Gx = thiếu chỗ lưu do giữ đúng ERD; cách xử lý đã chốt 2026-12-04 ở architecture §25.

## 1. Bảng đối chiếu

| F | Chức năng | Ưu tiên | Màn hình (chờ thiết kế) | API | Đợt | Ghi chú |
|---|---|---|---|---|---|---|
| F1.1 | Đăng nhập | Must | S04 | `GET /sanctum/csrf-cookie`, `POST /auth/login`, `GET /auth/me` | Đ1 | |
| F1.2 | Đăng xuất | Must | Thanh đầu trang | `POST /auth/logout` | Đ1 | Không có màn hình riêng |
| F1.3 | Đổi mật khẩu | Must | S04 | `POST /auth/change-password` | Đ1 | |
| F1.4 | Quản lý tài khoản | Must | S15 | `GET/POST/PATCH /users`, `/users/{id}` | Đ1 | |
| F1.5 | Phân quyền | Must | S15 | `PATCH /users/{id}` (role) | Đ1 | |
| F1.6 | Xem nhật ký hệ thống | Should | S16 | `GET /audit-logs` | Đ10 | |
| F1.7 | Đặt lại mật khẩu | Should | S15, S04 | `POST /users/{id}/reset-password` | Đ10 | ⚠️ G2 cờ bắt đổi mật khẩu |
| F1.8 | Gửi phản hồi / báo lỗi | Could | S17 (hộp thoại) | `POST /feedbacks` | Đ11 | |
| F1.9 | Quản lý phản hồi | Could | S17 | `GET /feedbacks`, `PATCH /feedbacks/{id}` | Đ11 | |
| F1.10 | Thông báo trong ứng dụng | Should | Chuông trên thanh đầu trang | `GET /notifications`, `/notifications/unread-count`, `POST /notifications/{id}/read` | Đ6 | Không có màn hình riêng |
| F2.1 | Quản lý vùng nghiên cứu | Must | S12 | `GET/POST/PATCH /regions` | Đ2 | ⚠️ G6 không lưu mô tả |
| F2.2 | Tải dữ liệu từ Copernicus | Could 🔑 | S12 | `POST /regions/{id}/downloads` | Đ11 | Cần tài khoản Copernicus |
| F2.3 | Nhập dữ liệu vào CSDL | Must | S12 | `POST /regions/{id}/dataset-versions` | Đ2 | |
| F2.4 | Tiền xử lý dữ liệu | Must | S12 (một bước của nhập) | (trong `ImportDatasetJob`) | Đ2 | Chạy nền; ⚠️ G7 cố định z-score |
| F2.5 | Xem và thống kê dữ liệu | Should | S11 | `GET /dataset-versions/{id}/stats` | Đ9 | |
| F2.6 | Quản lý phiên bản dữ liệu | Must | S12 | `GET/PATCH/DELETE /dataset-versions/{id}` | Đ2 | ⚠️ G6 nguồn, ngày tải |
| F3.1 | Sinh nút | Must | S13 | `POST /regions/{id}/networks` | Đ4 | |
| F3.2 | Sinh cạnh | Must | S13 | `POST /regions/{id}/networks` | Đ4 | |
| F3.3 | Tính trọng số cạnh | Must | S13 | `POST /regions/{id}/networks` | Đ4 | Phần T, S, dòng chảy tính lúc chạy |
| F3.4 | Xem mạng lưới trên bản đồ | Should | S13 | `GET /networks/{id}`, `/networks/{id}/edges` | Đ9 | |
| F4.1 | Cấu hình tham số | Must | S05 | `POST /runs` (kiểm đầu vào) | Đ5 | |
| F4.2 | Gợi ý tham số | Should | S05 | `GET /dataset-versions/{id}/k-distance` | Đ9 | |
| F4.3 | Chạy DBSCAN nền | Must | S05 | `POST /runs`, `GET /runs/{id}` | Đ5 | Khớp sklearn |
| F4.4 | Chạy DBSCAN có không gian | Must | S05 | `POST /runs`, `GET /runs/{id}` | Đ5 | Khớp sklearn |
| F4.5 | Chạy DBSCAN cải tiến | Must | S05 | `POST /runs`, `GET /runs/{id}` | Đ5 | ⚠️ G4 ε thích nghi |
| F4.6 | Chạy hàng loạt | Must | S06 | `POST /batches`, `GET /batches/{id}`, `POST /batches/{id}/cancel` | Đ6 | |
| F4.7 | Quản lý lịch sử lần chạy | Must | S07 | `GET /runs`, `/runs/{id}`, `/runs/{id}/labels`, `DELETE /runs/{id}` | Đ5 | ⚠️ G3 ghi chú, gắn nhãn |
| F4.8 | Công bố kết quả | Must | S14 | `POST/DELETE /runs/{id}/publish` | Đ8 | Ràng buộc ở tầng ứng dụng (G8) |
| F4.9 | Quản lý mẫu cấu hình | Should | S10 | CRUD `/config-templates` | Đ9 | |
| F5.1 | Tính chỉ số đánh giá | Must | S07 (hiển thị) | `POST /runs/{id}/metrics` (tính lại) | Đ5 | Tự chạy sau mỗi lần chạy |
| F5.2 | Bảng so sánh phương pháp | Must | S03 | `GET /comparison`, `GET /public/regions/{id}/comparison` | Đ7 | |
| F5.3 | Biểu đồ so sánh | Must | S03 | như F5.2 | Đ7 | |
| F5.4 | Đánh giá độ ổn định | Must | S08 | `GET /stability` | Đ6 (job), Đ7 (trang) | |
| F5.5 | Xuất báo cáo | Should | S09 | `POST /reports`, `GET /reports/{id}/download` | Đ10 | |
| F6.1 | Hiển thị vùng nghiên cứu | Must | S01 | `GET /public/regions`, `/public/regions/{id}/grid` | Đ3 | |
| F6.2 | Bản đồ nhiệt độ và độ mặn | Must | S01 | `GET /public/regions/{id}/values` | Đ3 | |
| F6.3 | Bản đồ cụm | Must | S01 | `GET /public/regions/{id}/clusters` | Đ8 | |
| F6.4 | Xem chi tiết ô lưới | Must | S01 | `GET /public/regions/{id}/cells/{cellId}` | Đ8 | |
| F6.5 | Xem thông tin cụm | Must | S01 | `GET /public/regions/{id}/clusters` (tóm tắt) | Đ8 | |
| F6.6 | Xem theo thời gian | Must | S01 | `GET /public/regions/{id}/months` + `/values` | Đ3 | |
| F6.7 | So sánh song song hai bản đồ | Must | S02 | `/grid` + `/clusters` (2 lần, song song) | Đ8 | |
| F6.8 | Hiển thị vector dòng chảy | Could | S01 | `GET /public/regions/{id}/values` (uo, vo) | Đ11 | |
| F6.9 | Biểu đồ T-S | Should | S01 | `/values` + `/clusters` | Đ9 | |
| N1 | Lọc nhanh mùa gió | Mới | S01 | `GET /public/regions/{id}/months` | Đ3 | Lọc ở frontend |

## 2. Chỗ thiếu

**Thiếu màn hình được thiết kế:** cả 17 màn hình S01-S17 đều tạm, suy ra từ chức năng. Cần thiết kế màn hình và luồng (danh sách màn hình, wireframe) để bổ sung vào bảng trên và vào roadmap.

**Không có màn hình riêng** (hợp lý, không cần thêm): F1.2 (nút đăng xuất), F1.10 (chuông), F2.4 (bước trong quy trình nhập), F5.1 (chạy nền, hiển thị ở S07).

**Chưa có đợt:** không có. Đủ 43 chức năng + N1 đều có đợt trong roadmap.

**Thiếu chỗ lưu dữ liệu do giữ đúng ERD** (đã chốt cách lách 2026-12-04, architecture §25):

| Mã | Chức năng ảnh hưởng | Khoảng trống |
|---|---|---|
| G1 | 10.4, F4.6 | Phiên bản mã thuật toán của mỗi lần chạy |
| G2 | F1.7 | Cờ bắt đổi mật khẩu |
| G3 | F4.7 | Ghi chú, gắn nhãn lần chạy |
| G4 | F4.5 | Tùy chọn ε thích nghi |
| G5 | F4.3 | Bộ nhớ đỉnh, thông báo lỗi |
| G6 | F2.1, F2.6 | Mô tả vùng; nguồn, ngày tải |
| G7 | F2.4 | Chọn z-score hoặc min-max |
