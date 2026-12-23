# Tiến độ dự án theo quy trình 20 bước

> Cập nhật: 2026-12-23 · ĐANG Ở: Bước 12/20 - Kiểm thử dự án theo bảy tầng (vòng 3/3 xong, ĐẠT CÓ ĐIỀU KIỆN: mọi cổng đạt, heap-10 9/9 sau khi chốt so đỉnh, R2-06 người dùng chọn không sửa, R3-18/19/20 xong; còn R2-01 chờ TLS 🔑) · Xen ngang: N14 bản đồ (Frontend `b903f02`) · Đã soạn kịch bản demo `docs/04-van-hanh/kich-ban-demo.md` · 23/12: commit và push các sửa lỗi kiểm thử (Backend `1b50180`/`f7625cf`, Frontend `f8ab896`/`5bf0e6b`, INfra `b9011c5`) · TIẾP THEO: Bước 13 bảo mật

Ký hiệu: ✅ xong · 🟡 đang làm / một phần · ⬜ chưa làm · ⏭ bỏ qua.
Bước nào không có bằng chứng trong dự án thì ghi ⬜.

| Bước | Tên | Trạng thái | Bằng chứng |
|---|---|---|---|
| 01 | Chuẩn bị yêu cầu và tài liệu nghiệp vụ | ✅ | [nghiep-vu-phan-cum-bien-khanh-hoa.md](../03-san-pham/nghiep-vu-phan-cum-bien-khanh-hoa.md) |
| 02 | Khởi tạo thư mục dự án và cấu hình AI | ✅ | `.claude/` (agents, commands, rules, skills) |
| 03 | Tổ chức tài liệu và khởi tạo ngữ cảnh dự án | ✅ | `CLAUDE.md`, [docs/README.md](../README.md) |
| 04 | Tạo kho mã nguồn trên GitHub | ✅ | 4 repo leviha1702/KhanhHoa-Marine-DBSCAN(-Frontend, -Backend, -INfra) |
| 05 | Đưa mã nguồn về máy | ✅ | 3 thư mục repo con trong gốc dự án |
| 06 | Thiết kế (Claude Design) | ✅ | [DESIGN.md](../06-design/DESIGN.md), [design-preview.html](../06-design/design-preview.html) |
| 07 | Chọn công nghệ và lập kế hoạch build (`/build`) | ✅ | [cong-nghe-da-chot.md](../02-ky-thuat/cong-nghe-da-chot.md), [ke-hoach-build.md](../02-ky-thuat/ke-hoach-build.md) |
| 08 | Lập kiến trúc và lộ trình phát triển | ✅ | [architecture.md](../02-ky-thuat/architecture.md) (chốt 2026-12-04), [roadmap.md](../03-san-pham/roadmap.md) |
| 09 | Dựng giao diện bằng React (dữ liệu mẫu) | ✅ | Repo Frontend, `src/mock/`; roadmap ghi Bước 09 (2026-12-04) |
| 10 | Phát triển backend và tích hợp API | ✅ | Repo Backend; roadmap Đ5-Đ11 xong, 42/43 chức năng (F2.2 tải trực tiếp chờ tài khoản Copernicus hợp lệ) |
| 11 | Kiểm tra kết nối và mức độ tích hợp | ✅ | [kiem-tra-tich-hop-dot-1.md](../02-ky-thuat/kiem-tra-tich-hop-dot-1.md) |
| 12 | Kiểm thử dự án theo bảy tầng | 🟡 | Đã có [kiem-thu-dot-1.md](../02-ky-thuat/kiem-thu-dot-1.md) và các lỗi KT-xx trong roadmap. 2026-12-18: Bước 0 xong (4 skill qa-testing, e2e-testing, unit-tests, unit-tests-rules ở b5897b4; cài chrome-devtools MCP). 2026-12-18: vòng 1/3 chạy xong, không đạt ([báo cáo vòng 1](../02-ky-thuat/2026-12-18-kiem-thu-7-tang-vong-1.md), 24 lỗi BUG-R1-01..24, 2 Cao). 2026-12-20: đã sửa cả 24 lỗi, còn ở local; sửa 2 spec E2E cũ (XSS, S06); 2026-12-20: vòng 2/3 chạy xong, không đạt ([báo cáo vòng 2](../02-ky-thuat/2026-12-20-kiem-thu-7-tang-vong-2.md)): 20/24 lỗi vòng 1 hết, 4 một phần; 24 lỗi mới BUG-R2-01..24 (1 Cao, 10 Trung bình, 13 Thấp). 2026-12-21: sửa 21/24 lỗi vòng 2 ở local (R2-06, R2-08 một phần; R2-01 chờ TLS/VPS), sửa test E2E S06 (dương tính giả, khớp lô cũ), thêm `KHDB_FEEDBACK_PER_HOUR` cho E2E lặp; Prod-thử 8090 dựng lại với CSP, tài khoản MinIO riêng, digest ghim. Cùng ngày: người dùng chốt N-05 (dữ liệu gốc vùng chưa công bố không công khai, sửa BUG-R2-26: route khu làm việc `/regions/{id}/grid|months|values|cells`) và cách đo heap (a); sửa BUG-R2-25 CLS Nhật ký; A3 trên 8090 595/597. 2026-12-21..23: vòng 3/3 xong, đạt một phần ([báo cáo vòng 3](../02-ky-thuat/2026-12-21-kiem-thu-7-tang-vong-3.md)): 20 lỗi BUG-R3-01..20 (3 Trung bình), 15 đã sửa ở local; phủ mã mới Backend 98,2%, Frontend 93,0%; E2E Chromium ×3 165/165, A2 60/60, trình duyệt khác 36/36; cổng trình duyệt 1052/1053; k6 lỗi 0%, p95 40 ms; ZAP 0 FAIL; restore 18/18; chaos ×2 đạt; R2-02 thời gian đăng nhập ~172 ms cả hai loại email. Còn: Lighthouse mobile `/` 78, `/so-sanh-ban-do` 77 (R2-06), heap-10, R2-01. 2026-12-23: người dùng chốt heap-10 so đỉnh (9/9 đạt), R2-06 không sửa, R3-18/R3-19 sửa local, R3-20 chmod 600; vòng 3 ĐẠT CÓ ĐIỀU KIỆN (còn R2-01 chờ TLS 🔑). |
| 13 | Rà soát bảo mật | ⬜ | Chưa có báo cáo riêng; mới có các lỗi KT-BM-01..03 từ kiểm thử |
| 14 | Đo hiệu năng (benchmark) và tối ưu | 🟡 | Roadmap N3-N6 (tối ưu một phần); chưa có báo cáo benchmark |
| 15 | Triển khai dự án | ⬜ | Prod mới chạy thử trên máy (khdb-prod, cổng 8090); chưa có VPS |
| 16 | Giám sát hệ thống | 🟡 | N6 theo dõi hàng đợi; chưa có giám sát đầy đủ |
| 17 | Sao lưu và khôi phục | 🟡 | [trien-khai-va-sao-luu.md](../04-van-hanh/trien-khai-va-sao-luu.md), `backup.sh`/`restore.sh` trong INfra; chưa chạy trên môi trường thật |
| 18 | Kiểm thử sau triển khai và tiếp nhận lỗi | ⬜ | Chưa triển khai |
| 19 | Phát triển phiên bản tiếp theo | ⬜ | - |
| 20 | (tài liệu quy trình chỉ có 19 bước, chưa rõ tên bước 20) | ⬜ | - |
