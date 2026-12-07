# Báo cáo kiểm thử Đợt 1 - Nền tảng tài khoản, dữ liệu và mạng lưới

> Ngày: 2026-12-07 · Backend `95c81c0` · Frontend `8a9fa73` · INfra `d694e78` · Môi trường: docker compose dev trên macOS

Phạm vi: F1.1-F1.5, F2.1, F2.3-F2.6, F3.1-F3.4, F6.1, F6.2 (kèm F6.6, N1 đã có giao diện từ Bước 09, nay kiểm với API thật). Ngoài phạm vi: F2.2, F4, F5, F6.3-F6.5, F6.7-F6.9, F1.6-F1.10.

## 1. Kết quả theo chức năng

| Chức năng | Kết quả | Bằng chứng chính |
|---|---|---|
| F1.1 Đăng nhập, khóa tạm | Đạt | PHPUnit `AuthTest` (khóa sau 5 lần sai, 15 phút, thông báo chung cho email lạ); Playwright: mật khẩu sai báo "Còn 4 lần thử", tài khoản bị khóa báo 403 |
| F1.2 Đăng xuất | Đạt | `test_logout_ends_session`; Playwright: header xóa người dùng ngay sau đăng xuất |
| F1.3 Đổi mật khẩu | Đạt | `test_change_password_validates_and_requires_relogin`; Playwright: tài khoản mật khẩu tạm bị chuyển tới `/doi-mat-khau?batbuoc=1`, đổi xong phải đăng nhập lại |
| F1.4 Quản lý tài khoản | Đạt | `UserManagementTest` (8 test); Playwright: tạo `viewer-e2e@khdb.test`, mật khẩu tạm hiện 1 lần, `audit_logs` có `user.create`; khóa/mở khóa; admin không tự khóa được |
| F1.5 Gán vai trò | Đạt | `RoleMatrixTest`; researcher gọi `GET /users`, `POST /regions` nhận 403; viewer vào `/app/*` bị chuyển `/khong-co-quyen` |
| F2.1 Vùng nghiên cứu | Đạt | `test_region_validation_and_coordinate_lock_after_data`; giao diện chặn tên trống, thứ tự vĩ/kinh độ trước khi gửi |
| F2.3 Nhập CSV | Đạt | Nhập `data/copernicus/khanh_hoa_2020_2024.csv` qua giao diện 3 lần: 1 phiên bản, 1.076 ô, 64.560 số đo, 0 nhóm trùng; lần 1 mất 1,3 s; tệp gốc ở MinIO `raw/36/5212033e….csv` |
| F2.4 Tiền xử lý | Đạt | `test_preview_reports_rows_skipped_by_reason_and_stores_raw_file`, `test_missing_column_or_non_csv_rejected`; xem trước tệp thật: 64.560 hợp lệ, 0 loại |
| F2.5 Bảng + thống kê tháng | Đạt | 07/2023: 1.076 ô; T 26,99-30,92, TB 29,05, ĐLC 0,48; S 31,25-33,63, TB 32,60, ĐLC 0,32 - khớp truy vấn SQL |
| F2.6 Phiên bản dữ liệu | Đạt | `test_versions_activate_archive_and_delete_rules`; nút xóa khóa khi đang nhập |
| F3.1 Nút | Đạt | Mạng #23: 1.076 nút |
| F3.2 Cạnh 4/8 hướng | Đạt | #23 (4 hướng): 2.076 cạnh; #24 (8 hướng): 4.090 cạnh; số dòng `grid_edges` khớp; 3 test về ô đất liền và đường chéo |
| F3.3 Khoảng cách, trọng số | Đạt | Khoảng cách 9,01-9,27 km (chéo tới ~13 km); trọng số tháng: min 0,000, TB 1,250, max 1,499; `test_weight_formula` |
| F3.4 Xem mạng lưới | Đạt | S13 vẽ cạnh, bậc trung bình, số nút cô lập |
| F6.1 Vùng, lưới trên bản đồ | Đạt | `/public/regions`, `/grid` 200; vẽ 1.076 ô; 0 lỗi console |
| F6.2 Bản đồ T/S có chú giải | Đạt | Ô (17,7) tháng 12/2024: 26,84 °C, 32,73 PSU, uo -0,177, vo -0,521 - khớp CSDL; chú giải độ mặn 28,5-34,1 bằng min/max trong CSDL |
| F6.6 Thanh trượt, nút phát | Đạt | Chuyển tháng 35 ms; tháng đã tải không gọi lại API; nút phát chạy qua các tháng |
| N1 Lọc mùa gió | Đạt | Lọc Đông Bắc còn 30 tháng (6 tháng × 5 năm). Ranh giới tháng chờ giảng viên xác nhận |

Các trang thuộc đợt sau (công bố, lần chạy, nhật ký, phản hồi, so sánh, độ ổn định, thông báo, hai bản đồ song song) hiện "Chưa có ở Đợt 1", không gửi request và không có lỗi JS. Menu có nhãn "Đợt sau".

## 2. Ba vòng chạy → ghi lỗi → sửa → chạy lại

| Vòng | Nội dung | Kết quả |
|---|---|---|
| 1 | PHPUnit toàn bộ | 7 lỗi / 46 đạt. **Sự cố:** `RefreshDatabase` xóa CSDL dev vì biến môi trường của compose đè `phpunit.xml`. Sửa: `<server ... force="true">` trong `phpunit.xml`, `TestCase` từ chối chạy nếu CSDL không phải `khdb_test`; nạp lại dữ liệu dev |
| 2 | PHPUnit sau sửa | 53/53 đạt (369 assertion) |
| 3 | PHPUnit + Playwright từng trang (khách, admin, researcher, viewer), console và network | 54/54 đạt (378 assertion); Playwright phát hiện và sửa 10 lỗi ở bảng dưới |
| Cuối | Chạy lại sau khi sửa | 54/54 đạt (378 assertion, 8,25 s); `npm run build` đạt; CSDL dev nguyên vẹn (64.560 số đo, 4 tài khoản) |

Lỗi tìm thấy ở vòng 3 và cách sửa:

| # | Lỗi | Sửa |
|---|---|---|
| 1 | Khách vào trang chủ: console báo 401 từ `/auth/me` | Thêm `GET /api/v1/auth/session` công khai, luôn trả 200 |
| 2 | Trang đợt sau chậm hiện thông báo vì lỗi 501 bị thử lại 3 lần | Thêm 501 vào danh sách không thử lại |
| 3 | Tên vùng trống vẫn gửi request, nhận 422 | Kiểm tên và thứ tự tọa độ ở giao diện |
| 4 | Bảng chi tiết mở tab "Cụm" (chưa có dữ liệu) và chữ gây hiểu nhầm | Mặc định tab "Ô lưới", ghi "đợt sau" |
| 5 | Sau đăng xuất header vẫn hiện người dùng cũ | Thay `queryClient.clear()` bằng đặt `['me']` = null và xóa các truy vấn khác |
| 6 | Researcher đăng nhập với `next=/app/quan-tri/vung` rơi vào `/khong-co-quyen` | `nextFor()` chọn trang theo vai trò; đồng thời chặn chuyển hướng mở (`//evil`, `/\`) |
| 7 | Đổi mật khẩu xong URL thành `/dang-nhap?next=/doi-mat-khau` | `RequireAuth` bỏ `next` khi đang ở `/doi-mat-khau` |
| 8 | Cảnh báo tài khoản bị khóa không có `role=alert` | Thêm thuộc tính `announce` cho `Alert` |
| 9 | Ô bản đồ OSM báo `ERR_NAME_NOT_RESOLVED` | Do môi trường thử không có DNS ra ngoài. Đổi sang `tile.openstreetmap.org`, thêm `VITE_TILE_URL` (`none` để tắt nền) |
| 10 | Test `session` thất bại do guard còn lưu người dùng cũ | Gọi `forgetGuards()` trước khi kiểm tài khoản bị khóa |

## 3. Hiệu năng

30 lần gọi tuần tự mỗi API, dữ liệu thật:

| API | p95 |
|---|---|
| `/public/regions/{id}/grid` | 13 ms |
| `/public/regions/{id}/values` | 16 ms (khi xóa khóa Redis: ~16 ms) |
| `/public/regions/{id}/months` | 12 ms |
| `/dataset-versions/{id}/stats` | 13 ms |
| `/dataset-versions/{id}/observations` | 11 ms |
| `/networks/{id}/edges` | 14 ms (kèm trọng số: 15 ms) |
| `/auth/me` | 7 ms |

Nhập CSV 64.560 dòng: 1,3 s trong job hàng đợi. Chưa chạy thử tải đồng thời (k6 chưa cài; `ab` có sẵn nhưng chưa dùng).

## 4. Bảo mật

- Ma trận vai trò × endpoint: `RoleMatrixTest` (khách, viewer, researcher, admin), kiểm thêm bằng Playwright.
- CSRF: cookie Sanctum + `X-XSRF-TOKEN`; đăng nhập phiên không có Origin của SPA bị từ chối (400). Token Bearer chỉ bật khi `KHDB_DEV_TOKENS=true` (dùng cho Swagger).
- Chuyển hướng mở: `next` chỉ nhận đường dẫn nội bộ.
- Tải tệp: chỉ CSV, kiểm đủ cột; `upload_id` phải đến từ bước xem trước (`test_upload_id_must_come_from_preview`).
- Tài khoản bị khóa: token cũ bị hủy ở request kế tiếp.
- Chưa chạy: quét secret (trufflehog, gitleaks chưa cài), SAST (semgrep chưa cài), quét phụ thuộc (`composer audit`, `npm audit`).

## 5. Toàn vẹn dữ liệu và phục hồi

| Kiểm tra | Kết quả |
|---|---|
| Nhập lại cùng tệp (2 lần) | Không sinh dòng: 1 phiên bản, 1.076 ô, 64.560 số đo, 0 nhóm (ô, tháng) trùng |
| Ghi đè (`on_duplicate=overwrite`) | `test_preview_flags_existing_version_and_overwrite_updates_values` |
| Khởi động lại `mysql`, `redis` | Số dòng giữ nguyên (1 / 1.076 / 64.560 / 6.166 cạnh / 4 tài khoản); `/health` 200; `values` 200 trong 12 ms |
| Sao lưu `mysqldump` → khôi phục vào CSDL tạm | Số dòng khớp; `CHECKSUM TABLE observations, cells` khớp; đã xóa CSDL tạm |
| MinIO | `MinioStorageTest` ghi/đọc/xóa trên MinIO thật |

## 6. Hạn chế và ghi chú

- Không có test frontend tự động (chưa cài Vitest) và không có lệnh lint; frontend được kiểm bằng `tsc` trong `npm run build` và Playwright MCP.
- Playwright chạy trong ngữ cảnh riêng `claude-e2e`; ô bản đồ OSM được thay bằng ảnh 1×1 vì môi trường không ra được Internet. Cần xem nền bản đồ thật trên máy có mạng.
- Tab mặc định của trình duyệt dùng chung ghi nhận một lần đăng nhập sai lúc 07:00:31 với UA Android, không phải từ phiên kiểm thử.
- MinIO còn tệp mồ côi `raw/1/…` từ lần CSDL dev bị xóa ở vòng 1; chưa xóa.
- Quyết định lệch kế hoạch: thêm vai trò `viewer` (R2), `/public/regions` trả vùng có phiên bản dữ liệu đang dùng vì chưa có công bố (R3) - xem [architecture.md](architecture.md) §25.

## 7. Kiểm tra thủ công đề xuất

1. Mở http://localhost:8888 trên máy có mạng: nền OpenStreetMap, kéo thanh tháng, bấm phát.
2. Đăng nhập từng tài khoản thử (seeder), đi hết menu, xem nhãn "Đợt sau".
3. Quản trị → Vùng → nhập lại tệp CSV: phải báo trùng phiên bản và "Mới 0".
4. Swagger http://localhost:8080/api/documentation: `POST /auth/token` → Authorize → gọi `GET /users` bằng token researcher (mong đợi 403).
5. MinIO console http://localhost:9001: xem bucket, tệp `raw/36/…`; quyết định xóa `raw/1/…`.
