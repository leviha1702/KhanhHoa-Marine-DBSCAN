# Roadmap

> Cập nhật: 2026-12-28 · Phiên bản mới nhất: chưa gắn tag (N17 bảo vệ quản trị viên: Backend `95d60d7`, Frontend `9c61ef0`; [rà soát backend](#xong-ra-soat-be): xóa lần chạy thuộc lô, bộ đếm đăng nhập, lô dùng lại lần chạy đang chạy, bộ đếm Redis của lô, lô mồ côi khi xóa phiên bản, cache công khai và danh sách báo cáo khi chạy song song: Backend `96f6a5b`, `0674ec9`, `49c172e`, `80804d4`, `483440e`; F2.5 dòng chảy trung bình thay ô Tháng lặp: Frontend `0a89735`; N16 mã chức năng chỉ cho quản trị viên: Frontend `77795eb`; N15 chú giải cụm gọn, bản đồ gọn trên điện thoại, nút sáng/tối và phóng to: Frontend `69448f6`, `7066c5d`; sửa lỗi kiểm thử 7 tầng vòng 1-3: Backend `1b50180`, Frontend `f8ab896`, INfra `b9011c5`; N14 bản đồ sáng/tối, nền vệ tinh, biên giới: Frontend `b903f02`; N13 vẽ khung vùng trên bản đồ: Frontend `82eb8ea`; N12 nút xóa cho lô, mạng lưới, phản hồi, báo cáo, thông báo: Backend `41e7f6e`, Frontend `93ef302`; N11 xóa mềm vùng: Backend `3b2bd6a`, Frontend `1fe14c8`; N10 xóa mềm tài khoản: Backend `06e3796`, Frontend `ca78fa7`; F1.4 form thêm tài khoản: Frontend `d49c9d0`; N9 tự dựng mạng lưới: Backend `c67ab88`, Frontend `20624ae`; bản đồ nền màu, ô trong suốt: Frontend `2fa3798`; F2.2 tải trực tiếp: Backend `1da5aaf`, Frontend `435c1fa`, INfra `97e9cc4`; N8 đã push: Backend `3313000`, Frontend `6684275`; Đ13 phần code: Backend `5e578b1`, Frontend `dbce561`, INfra `8e4e15d`; F2.2 nhập .nc: Backend `98a1706`, Frontend `f9b7fd5`; Đ11: Backend `11ab7e0`, Frontend `c7ee691`; INfra `5d1314e`) · Trạng thái: ✅ Đã chốt (2026-12-04)
>
> **Kiểm thử 7 tầng vòng 1 (2026-12-18, Bước 12):** không đạt - 24 lỗi BUG-R1-xx (2 Cao) ở mục 2.1; KT-BM-02/03, KT-TH-05/06/08, KT-E2E-01 hết với bản sửa chưa commit ([báo cáo](../02-ky-thuat/2026-12-18-kiem-thu-7-tang-vong-1.md)).
>
> **Kiểm thử 7 tầng vòng 2 (2026-12-20):** không đạt - 20/24 lỗi vòng 1 hết (chưa commit), 4 còn một phần; 24 lỗi mới BUG-R2-xx (1 Cao: HTTPS/HSTS/cookie `Secure` ở Prod) ở mục 2.1 ([báo cáo](../02-ky-thuat/2026-12-20-kiem-thu-7-tang-vong-2.md)).
>
> **Kiểm thử 7 tầng Đợt 1 (2026-12-11):** các lỗi KT-xx ở mục 2.1 (vòng lặp Bước 10: viết test tái hiện trước rồi mới sửa). Báo cáo các vòng đã xóa (2026-12-11); kiểm thử lại sau khi code xong.
>
> **N7 (2026-12-14):** F4.5 thêm ngưỡng đồng nhất cụm Δ + gộp cụm kề để hết "cả vùng 1 cụm"; thêm 2 chỉ số đánh giá công bằng hơn ([chi tiết](#xong-n7)).
>
> **N8 (2026-12-16):** lô so sánh công bằng: mỗi thuật toán một ε gợi ý riêng (nền 0,30 · có không gian 0,42 · cải tiến 0,59 + Δ 0,4), 60 tháng, đã công bố thay bản cũ ([kết quả](#xong-n8)).
>
> **N9 (2026-12-18):** vùng mới tự dựng mạng lưới mặc định (8 hướng, h=1) sau lần nhập dữ liệu đầu, không cần bước tay ([chi tiết](#xong-n9)). F2.2 tải trực tiếp đã tải thật được với tài khoản Copernicus mới.
>
> **Đ11 (2026-12-14):** gửi phản hồi kèm ảnh (không cần đăng nhập), quản lý phản hồi, vector dòng chảy: F1.8, F1.9, F6.8 ([chi tiết](#xong-d11)); F2.2 phần nhập tệp .nc (tự chuyển sang CSV) cũng xong; nút tải trực tiếp code xong 16/12, tải thật đạt 18/12 (vùng Quy Nhơn 60 tháng).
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
| M0 Hạ tầng (compose, khung 3 repo, triển khai) | HT | 🟡 | Compose dev, khung 3 repo, `/health`, Swagger [xong](#xong-0); compose Prod, sao lưu/khôi phục [xong](#xong-d13); lỗi kiểm thử [xong](#xong-kt); còn triển khai VPS 🔑, tag `v1.0.0` (Đ13); lỗi còn: [R2-01](#bug-r2-01) (HTTPS, đi cùng triển khai 🔑), [R2-08](#bug-r2-08) (mã hóa bản sao lưu), [R2-09](#bug-r2-09) (phần Dev), [R3-21](#bug-r3-21) (đổi mật khẩu mặc định trước khi ra internet) |
| M1 Tài khoản và hệ thống (F1) | QT, NC, CK | 🟡 | F1.1-F1.5 [xong](#xong-1); F1.10 [xong](#xong-d6); F1.6, F1.7 [xong](#xong-d10); F1.8, F1.9 [xong](#xong-d11); lỗi kiểm thử [xong](#xong-kt); còn: [KT-TH-09](#kt-th-09), [R3-15](#bug-r3-15) (cờ phiên chỉ ở Redis) |
| M2 Quản lý dữ liệu (F2) | QT, NC | 🟡 | F2.1, F2.3-F2.6 [xong](#xong-2), F2.2 nhập .nc [xong](#xong-d11); F2.2 tải trực tiếp [xong](#xong-d11) (tải thật 18/12); lỗi kiểm thử [xong](#xong-kt); còn: [KT-TH-07](#kt-th-07) (kiểm khi chạy thật), [R3-11](#bug-r3-11) (phía API) |
| M3 Mạng lưới ô lưới (F3) | QT, NC | ✅ | - (F3.1-F3.4 [xong](#xong-3); láng giềng h bước dùng ở F4.5 [xong](#xong-d5); lỗi kiểm thử [xong](#xong-kt)) |
| M4 Phân cụm (F4) | NC, QT | ✅ | - (F4.1, F4.3-F4.5, F4.7 [xong](#xong-d5); F4.6 [xong](#xong-d6); F4.8 [xong](#xong-d8); F4.2, F4.9 [xong](#xong-d9); lỗi kiểm thử [xong](#xong-kt)) |
| M5 Đánh giá và so sánh (F5) | NC, CK | ✅ | - (Giao diện [xong](#xong-5); F5.1 [xong](#xong-d5); F5.4 phần tính [xong](#xong-d6); F5.2-F5.4 [xong](#xong-d7); F5.5 [xong](#xong-d10)) |
| M6 Trực quan hóa và tra cứu (F6) | CK, NC, QT | ✅ | - (F6.1, F6.2, F6.6 [xong](#xong-6); F6.3-F6.5, F6.7 [xong](#xong-d8); F6.9 [xong](#xong-d9); F6.8 [xong](#xong-d11); lỗi kiểm thử [xong](#xong-kt); [R2-06](#bug-r2-06) bỏ theo quyết định người dùng 23/12) |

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
| N9 | 1/1 ✅ [xong](#xong-n9) | - |
| N10 | 1/1 ✅ [xong](#xong-n10) | - |
| N11 | 1/1 ✅ [xong](#xong-n11) | - |
| N12 | 1/1 ✅ [xong](#xong-n12) | - |
| N13 | 1/1 ✅ [xong](#xong-n13) | - |
| N14 | 1/1 ✅ [xong](#xong-n14) | - |
| N15 | 1/1 ✅ [xong](#xong-n15) | - |
| N16 | 1/1 ✅ [xong](#xong-n16) | - |
| N17 | 1/1 ✅ [xong](#xong-n17) | - |

## 2. Việc cần làm

### 2.1 Làm được ngay

| Mã | Chức năng | Tính năng | App | Ưu tiên | Đợt | Trạng thái |
|---|---|---|---|---|---|---|
| <a id="kt-th-07"></a>M2 | F2.5 | Sửa KT-TH-07: trang Dữ liệu lấy tháng theo phiên bản đang chọn (hiện gọi `stats` tháng không có → 404) | NC | Must | KT 7 tầng | 🟡 đã sửa (Frontend `f8ab896`), chưa kiểm khi chạy thật |
| <a id="kt-tc-02"></a>M0 | F2.3, F3.2 | Sửa KT-TC-02: `retry_after` hàng đợi Redis (90 s) nhỏ hơn timeout job (900 s): job chạy > 90 s bị chạy lần 2 và đánh dấu lỗi | HT | Must | KT 7 tầng | ✅ đã sửa cùng F4.6 (Backend `25e4bda`) |
| <a id="kt-th-09"></a>M1 | F1.7 | KT-TH-09 (G2): cờ bắt đổi mật khẩu, trạng thái nhập, dựng mạng chỉ ở Redis; giữ AOF, ghi runbook sao lưu Redis | HT | Should | Đ13 | ⬜ |
| <a id="bug-r2-01"></a>M0 | - | BUG-R2-01 (Cao khi Prod ra internet): bật HTTPS + HSTS, cookie `Secure` ở Prod (đi cùng triển khai TLS) | HT | Must | KT vòng 2 | ⬜ |
| <a id="bug-r2-06"></a>M6 | F6.1 | BUG-R2-06: Lighthouse mobile `/`, `/so-sanh-ban-do` ≥ 90 (preconnect ô nền, LCP ≤ 2,5 s) | CK | Should | KT vòng 2 | ~~🟡 vòng 3 chưa đạt (A3: mobile `/` 73, `/so-sanh-ban-do` 75; agent chính ×3 ngày 23/12: 78, 77; desktop 91-96; LCP là ô nền tải từ máy chủ ô nền ngoài ≈ 4,8-5,4 s)~~ (bỏ, 2026-12-23: người dùng chọn không sửa, không thêm Nginx proxy cache ô nền; chấp nhận mobile 76-78, desktop ≥ 91) |
| <a id="bug-r2-08"></a>M0 | - | BUG-R2-08: bản sao lưu quyền 600/700 và mã hóa | HT | Should | KT vòng 2 | 🟡 một phần (INfra `b9011c5`): bản mới 700/600 đã kiểm vòng 3; bản cũ 20/12 vẫn 755/644; mã hóa chưa làm (cần chọn cách giữ khóa) |
| <a id="bug-r2-09"></a>M0 | - | BUG-R2-09: ghim phiên bản image MinIO, mc (không dùng `:latest`) | HT | Should | KT vòng 2 | 🟡 Prod: đã kiểm vòng 3 (INfra `b9011c5`); MinIO Dev chưa tạo lại container theo digest |
| <a id="bug-r3-11"></a>M2 | N13 | BUG-R3-11: bấm lưu khi mặt nạ đất liền chưa tải xong vẫn lưu được khung trên đất → kiểm lúc bấm lưu, chờ mặt nạ (phía client); phía API chưa kiểm tỷ lệ biển | QT | Could | KT vòng 3 | 🟡 phía client đã sửa (Frontend `f8ab896`, E2E đỏ trước, xanh 3/3 sau); phía API để sau |
| <a id="bug-r3-15"></a>M1 | F1.4 | BUG-R3-15 (A4-R3-11): mốc thu hồi phiên và cờ bắt đổi mật khẩu nằm trong cache Redis, xóa cache là R2-03/R2-12 quay lại → chuyển sang cột CSDL (cần migration) | HT | Could | KT vòng 3 | ⬜ để sau |
| <a id="bug-r3-21"></a>M0 | F1.1 | BUG-R3-21: 3 tài khoản trên Prod (8090) đăng nhập bằng mật khẩu mặc định `SEED_*_PASSWORD`, vốn công khai trong `.env.example` và `phpunit.xml` của repo Backend → đổi mật khẩu (hoặc tạo quản trị viên bằng `make prod-admin`) trước khi Prod ra internet | HT | Must | rà soát trước commit 23/12 | ⬜ (đi cùng triển khai 🔑) |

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
| <a id="n9"></a>N9 | F3 tự dựng mạng lưới: lần nhập dữ liệu đầu của vùng (vùng chưa có mạng lưới nào) tự xếp job dựng mạng mặc định 8 hướng, h=1 như mạng #24; mạng khác vẫn dựng tay | QT | ngoài đợt | ✅ [xong](#xong-n9) |
| <a id="n10"></a>N10 | F1.4 xóa mềm tài khoản: nút Xóa (cột `users.deleted_at`) ẩn tài khoản, hủy phiên, không đăng nhập được; bộ lọc Đã xóa và Khôi phục; lần chạy, nhật ký vẫn giữ tên người thực hiện (tài liệu nghiệp vụ chỉ cho khóa, người dùng yêu cầu thêm 2026-12-19) | QT | ngoài đợt | ✅ [xong](#xong-n10) |
| <a id="n11"></a>N11 | F2.1 xóa mềm vùng (yêu cầu 2026-12-21): nút Xóa ở trang Vùng, gõ lại đúng tên vùng để xác nhận; vùng bị ẩn khỏi danh sách, bản đồ công khai, lần chạy, lô (cột `regions.deleted_at`), dữ liệu giữ nguyên; bộ lọc Đã xóa và Khôi phục; chặn khi vùng còn việc chạy dở | QT | ngoài đợt | ✅ [xong](#xong-n11) |
| <a id="n12"></a>N12 | Thêm xóa cho các bảng chỉ có thêm, sửa (yêu cầu 2026-12-21): lô chạy (giữ lần chạy lô khác dùng lại), mạng lưới (khi không còn lần chạy dùng), phản hồi (kèm ảnh), báo cáo đã tạo, thông báo (từng cái và mọi thông báo đã đọc) | Toàn hệ thống | ngoài đợt | ✅ [xong](#xong-n12) |
| <a id="n13"></a>N13 | F2.1 vẽ khung vùng trên bản đồ (yêu cầu 2026-12-21): không cần biết tọa độ, kéo chuột vẽ khung, kéo 4 góc để chỉnh, tọa độ tự điền theo lưới 1/12°; hiện số ô, km, tỷ lệ biển; chặn khung dưới 50% biển | QT | ngoài đợt | ✅ [xong](#xong-n13) |
| <a id="n14"></a>N14 | Bản đồ đẹp hơn (yêu cầu 2026-12-23): tự sáng ban ngày, tự tối ban đêm theo giờ máy; nút Tự động/Sáng/Tối; nền đất liền đẹp hơn; hiện rõ biên giới các nước; sửa lỗi nhấp một ô rồi không chọn được ô khác | Toàn hệ thống | ngoài đợt | ✅ [xong](#xong-n14) |
| <a id="n15"></a>N15 | Chú giải cụm gọn và bản đồ gọn trên điện thoại (yêu cầu 2026-12-28): chú giải thu gọn được, kèm số ô mỗi cụm, bấm một cụm để làm nổi trên bản đồ; điện thoại: tiêu đề nhỏ, mùa gió một hàng, nút sáng/tối nhỏ | CK | ngoài đợt | ✅ [xong](#xong-n15) |
| <a id="n16"></a>N16 | Mã chức năng (Fx.y, Nx) cạnh tiêu đề trang và tiêu đề mục chỉ hiện cho quản trị viên (yêu cầu 2026-12-28); người xem, nhà nghiên cứu thấy tiêu đề gọn | Toàn hệ thống | ngoài đợt | ✅ [xong](#xong-n16) |
| <a id="n17"></a>N17 | F1.5 bảo vệ quản trị viên (yêu cầu 2026-12-28, cách 1): trên web hạ quyền người xem ↔ nhà nghiên cứu tự do; không hạ quyền, khóa, xóa quản trị viên khác; nâng lên quản trị viên phải xác nhận lần hai; hạ quyền quản trị viên chỉ bằng lệnh máy chủ `khdb:set-role` (ghi nhật ký) | QT | ngoài đợt | ✅ [xong](#xong-n17) |

### 2.3 Cần credential 🔑

| Mã | Tính năng | App | Cần | Đợt | Trạng thái |
|---|---|---|---|---|---|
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
| [Đ11](#d11) | 02-03/01 | S17, S12, S01 | F1.8, F1.9, F2.2, F6.8 (Could) | Đ10 | ✅ F1.8, F1.9, F6.8, F2.2 nhập .nc xong sớm 14/12, F2.2 tải trực tiếp code xong 16/12, tải thật đạt 18/12 ([xong](#xong-d11)) |
| [Đ12](#d12) | 04-06/01 | - | Bước 12 kiểm thử, Bước 13 bảo mật | Đ10 | 🟡 vòng 3/3 xong 23/12 ([vòng 1](../02-ky-thuat/2026-12-18-kiem-thu-7-tang-vong-1.md), [vòng 2](../02-ky-thuat/2026-12-20-kiem-thu-7-tang-vong-2.md), [vòng 3](../02-ky-thuat/2026-12-21-kiem-thu-7-tang-vong-3.md)): đạt phủ mã, E2E ×3 không flaky, tải, ZAP, audit, restore, chaos; còn 1 Cao chờ TLS 🔑 (R2-01); 23/12: heap-10 đạt 9/9 sau khi người dùng chốt so đỉnh, R2-06 người dùng chọn không sửa; 20 lỗi vòng 3 (3 Trung bình), 18 đã sửa |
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
- **Backend:** `/feedbacks`; `DownloadCopernicusJob` + `to_csv.py`.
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

Tính năng mới ngoài 43 chức năng gốc → mục 2.2, mã N tiếp theo (**hiện tại: N18**). Cần tài khoản/hạ tầng ngoài → 2.3.

## 5. Đã xong

<a id="xong-ra-soat-be"></a>
### Rà soát backend - lỗi đã sửa (2026-12-28, Backend `96f6a5b`, `0674ec9`, `49c172e`, `80804d4`, `483440e`)

- M4 · F4.7 · Xóa lẻ lần chạy thuộc lô hoặc được lô khác dùng lại (`reused_run_ids`) làm bảng so sánh của lô mất tháng → `DELETE /runs/{id}` trả 409, xóa cả lô ở trang Lô chạy (test đỏ trước, xanh sau)
- M1 · F1.1 · Bộ đếm đăng nhập sai không nguyên tử: 20 request song song trên dev được kiểm 10 mật khẩu → tăng nguyên tử trước khi kiểm, giữ bộ đếm khi khóa, quản trị viên mở khóa tạm thì xóa bộ đếm; đo lại đúng 5 lượt
- M4 · F4.6 · Lô chỉ dùng lại lần chạy đã xong nên tính trùng lần chạy cùng tham số đang chạy → dùng lại cả lần chạy đang chờ/đang chạy; job chốt lô chờ chúng xong (tối đa 1 giờ) rồi mới tính ARI, số lần chạy xong; hủy lô không xóa lần chạy lô khác đang dùng lại; chạy thật trên hàng đợi dev (3 kịch bản: dùng lại một phần, chờ, hủy lô): không lần chạy trùng, không lỗi ([kiến trúc §11.2](../02-ky-thuat/architecture.md#112-chạy-hàng-loạt-f46-))
- M4 · F4.6 · Bộ đếm Redis của lô (Backend `80804d4`): Redis mất khóa của lô thì lần chạy đã ghi nhãn kẹt "running" mãi (job chốt chọn theo cờ `labels_ready` ở Redis), tiến độ báo thiếu, số lỗi lô đã xong về 0 → chọn theo `cluster_labels`, lô đã chốt đọc CSDL và xóa bộ đếm, lô đang chạy mất khóa thì đếm từ CSDL; hai lần giao job chồng nhau chỉ đếm một lần (test đỏ trước, xanh sau)
- M2 · F2.6 · Xóa phiên bản dữ liệu chỉ xóa lần chạy, để lại lô rỗng vẫn hiện "xong" và trỏ tới phiên bản đã xóa → xóa cả lô của phiên bản, chặn 409 khi lô chưa chốt, câu xác nhận báo số lô (Backend `483440e`, test đỏ trước, xanh sau)
- M4 · F4.8 · Số phiên bản cache công khai tăng kiểu đọc rồi ghi: 10 tiến trình × 30 lần trên Redis dev chỉ tăng 113/300, bản đồ công khai có thể giữ kết quả cũ 24 giờ → `Cache::increment`, đo lại đủ 300/300 (Backend `483440e`)
- M5 · F5.5 · Danh sách báo cáo của người dùng ghi kiểu đọc rồi ghi: 10 tiến trình × 20 báo cáo trên Redis dev chỉ còn 140/200 mục → ghi trong khóa, đo lại đủ 200/200 (Backend `483440e`)

<a id="xong-kt"></a>
### Kiểm thử 7 tầng - lỗi đã sửa (vòng 1-3, commit 2026-12-23: Backend `1b50180` + test `f7625cf`, Frontend `f8ab896` + test `5bf0e6b`, INfra `b9011c5`)

Báo cáo: [vòng 1](../02-ky-thuat/2026-12-18-kiem-thu-7-tang-vong-1.md), [vòng 2](../02-ky-thuat/2026-12-20-kiem-thu-7-tang-vong-2.md), [vòng 3](../02-ky-thuat/2026-12-21-kiem-thu-7-tang-vong-3.md). Mỗi lỗi có test tái hiện (đỏ trước, xanh sau) trong commit test.

- <a id="kt-bm-03"></a>M0 · F1.1 · Sửa KT-BM-03 (Cao): chặn vượt giới hạn đăng nhập bằng `X-Forwarded-For` giả (Nginx ghi đè header, Laravel chỉ tin header cần thiết) → đã sửa; vòng 1 hết: 429 ở lần 31 với XFF giả
- <a id="kt-bm-01"></a>M0 · Sửa KT-BM-01: nâng `laravel/framework` ≥ 13.46.0, `guzzlehttp/guzzle` ≥ 7.17.4 (7 cảnh báo `composer audit`) → thay bằng [BUG-R1-01](#bug-r1-01)
- <a id="kt-th-05"></a>M1 · F1.4 · Sửa KT-TH-05: form sửa tài khoản chỉ gửi trường đã đổi, không gửi `is_active` → đã sửa; vòng 1 hết
- <a id="kt-e2e-01"></a>M1 · F1.2 · Sửa KT-E2E-01: đăng xuất ở `/app` về trang chủ, không giữ `next` của người trước → đã sửa; vòng 1 hết
- <a id="kt-bm-02"></a>M1 · F1.5 · Sửa KT-BM-02: API quản trị trả 403 trước khi tìm bản ghi (không dò được id tài khoản) → đã sửa; vòng 1 hết, gây [BUG-R1-15](#bug-r1-15)
- <a id="kt-th-06"></a>M2 · F2.1 · Sửa KT-TH-06: trang Vùng giữ vùng đang chọn sau khi tải lại (`?region=`) → đã sửa; vòng 1 hết
- <a id="kt-th-08"></a>M1 · F1.10 · Sửa KT-TH-08: ẩn mục "Thông báo" với viewer tới khi có F1.10 → đã sửa; vòng 1 hết
- <a id="kt-th-10"></a>M2 · F2.6 · Sửa KT-TH-10: lệnh dọn tệp MinIO không thuộc phiên bản nào (`raw/1/…`) → sửa một phần, còn [BUG-R1-20](#bug-r1-20)
- <a id="kt-tc-01"></a>M6 · F6.2 · KT-TC-01: `values` trả 500 khi Redis tắt; đề xuất đọc thẳng CSDL khi cache lỗi → ⬜ còn, gộp vào [BUG-R1-13](#bug-r1-13)
- <a id="bug-r1-01"></a>M0 · BUG-R1-01 (Cao): nâng `guzzlehttp/guzzle` ≥ 8.8.1, `symfony/*` ≥ 7.4.27 (`composer audit` 8 cao) → ✅ đã kiểm vòng 2
- <a id="bug-r1-02"></a>M1 · F1.8 · BUG-R1-02 (Cao): nút "Phản hồi" ở `AppLayout.tsx:82` không có tên khi < 768px (axe `button-name`) → ✅ đã kiểm vòng 2
- <a id="bug-r1-03"></a>M1 · F1.3, F1.7 · BUG-R1-03: API chặn tài khoản đang phải đổi mật khẩu (hiện chỉ chặn ở giao diện) → ✅ đã kiểm vòng 2
- <a id="bug-r1-04"></a>M6 · F6.2, F6.3 · BUG-R1-04: lỗi Console `clearRect` khi mở bản đồ (`GridMap.tsx`) - phiên N9 đã sửa, chưa commit, chờ E2E vòng 2 → ✅ đã kiểm vòng 2
- <a id="bug-r1-05"></a>M6 · BUG-R1-05: trang công khai cuộn ngang ở 360px (nút "Đăng nhập" tràn) → ✅ đã kiểm vòng 2
- <a id="bug-r1-06"></a>M6 · F6.1 · BUG-R1-06: tương phản mục lớp bản đồ đang chọn 3,92:1 (`map.css:31`), cần 4,5:1 → ✅ đã kiểm vòng 2
- <a id="bug-r1-07"></a>M0 · BUG-R1-07: `.table-wrap` cuộn ngang nhận focus bàn phím (axe `scrollable-region-focusable`) → vòng 2 còn một phần: [BUG-R2-04](#bug-r2-04), [BUG-R2-20](#bug-r2-20)
- <a id="bug-r1-08"></a>M0 · BUG-R1-08: Lighthouse mobile ≥ 90 trên 5 trang chính (hiện 73-87; CSS chặn hiển thị, preload chunk thừa) → vòng 2 còn một phần: [BUG-R2-06](#bug-r2-06)
- <a id="bug-r1-09"></a>M4 · F4.3-F4.5 · BUG-R1-09: lần chạy không kẹt `queued` khi đẩy job lỗi (`RunController.php:117`) → ✅ đã kiểm vòng 2
- <a id="bug-r1-10"></a>M4 · F4.6 · BUG-R1-10: lô không kẹt `running` khi đẩy job lỗi (`BatchController.php:108,138`) → ✅ đã kiểm vòng 2
- <a id="bug-r1-11"></a>M4 · F4.3-F4.5 · BUG-R1-11: gửi 2 lần cùng tham số khi lần đầu còn `queued` chỉ tạo 1 lần chạy → ✅ đã kiểm vòng 2
- <a id="bug-r1-12"></a>M0 · BUG-R1-12: bật giới hạn tần suất chung cho API (`throttleApi()`) → ✅ đã kiểm vòng 2
- <a id="bug-r1-13"></a>M0 · F6.2 · BUG-R1-13: Redis tắt thì `/health` trả 503 và API công khai không 500 (gồm KT-TC-01) → ✅ đã kiểm vòng 2
- <a id="bug-r1-14"></a>M1 · F1.1 · BUG-R1-14: đăng nhập không lộ email có tài khoản (cùng mã, cùng thời gian) và không cho người lạ khóa tài khoản → vòng 2 còn một phần: [BUG-R2-02](#bug-r2-02)
- <a id="bug-r1-15"></a>M1 · F1.4 · BUG-R1-15: tài khoản bị khóa nhận 401 (không phải 403) ở route có `can:` → ✅ đã kiểm vòng 2
- <a id="bug-r1-16"></a>M3 · F3.1-F3.3 · BUG-R1-16: gửi 2 lần không tạo 2 mạng lưới trùng → ✅ đã kiểm vòng 2
- <a id="bug-r1-17"></a>M4 · F4.6 · BUG-R1-17: `FinalizeBatchJob` chạy lại không gửi 2 thông báo → ✅ đã kiểm vòng 2
- <a id="bug-r1-18"></a>M0 · F2.2 · BUG-R1-18: `DownloadCopernicusJob` timeout nhỏ hơn `retry_after` → ✅ đã kiểm vòng 2
- <a id="bug-r1-19"></a>M2 · F2.2 · BUG-R1-19: chuyển .nc quá thời gian trả lỗi rõ ràng, không 500/504 → ✅ đã kiểm vòng 2
- <a id="bug-r1-20"></a>M2 · F2.6 · BUG-R1-20: `khdb:prune-raw` dọn cả `.nc`, lên lịch chạy → ✅ đã kiểm vòng 2
- <a id="bug-r1-21"></a>M2 · F2.2 · BUG-R1-21: `download_copernicus.py` không xếp nhầm lỗi tọa độ chứa "401" thành lỗi tài khoản → vòng 2 còn một phần: [BUG-R2-22](#bug-r2-22)
- <a id="bug-r1-22"></a>M0 · BUG-R1-22: bỏ `aria-label` trên `div` không role (`States.tsx:12`) → ✅ đã kiểm vòng 2
- <a id="bug-r1-23"></a>M2 · F2.1 · BUG-R1-23: bản đồ xem trước khung vùng không lồng nút trong `role=img` (`BBoxPreview.tsx:25`) → ✅ đã kiểm vòng 2
- <a id="bug-r1-24"></a>M0 · BUG-R1-24: có `robots.txt` thật (không trả `index.html`) → ✅ đã kiểm vòng 2
- <a id="bug-r2-02"></a>M1 · F1.1 · BUG-R2-02: thời gian đăng nhập sai không lộ email có tài khoản (`dummyHash` cố định, không `Hash::make` mỗi request) → ✅ đã kiểm vòng 3
- <a id="bug-r2-03"></a>M1 · F1.4 · BUG-R2-03: xóa tài khoản hủy cả phiên cookie, khôi phục không làm sống lại phiên cũ → ✅ đã kiểm vòng 3; kẽ hở mốc thu hồi nằm trong cache: [BUG-R3-15](#bug-r3-15)
- <a id="bug-r2-04"></a>M1 · F1.10 · BUG-R2-04: `useScrollableRegions` không gắn `role=region` lên `<ul>` (axe `listitem` ở `/app/thong-bao` 360 px) → ✅ đã kiểm vòng 3
- <a id="bug-r2-05"></a>M4 · F4.8 · BUG-R2-05: trang Công bố giữ focus khi nút đang gửi và trả focus sau khi đóng hộp thoại 409 → ✅ đã kiểm vòng 3
- <a id="bug-r2-07"></a>M0 · BUG-R2-07: thêm header CSP, Permissions-Policy ở Nginx Prod → ✅ đã kiểm vòng 3
- <a id="bug-r2-10"></a>M0 · BUG-R2-10: app dùng tài khoản MinIO riêng, quyền chỉ trên bucket → ✅ đã kiểm vòng 3
- <a id="bug-r2-11"></a>M0 · BUG-R2-11: `/health` công khai có giới hạn riêng hoặc không ghi MinIO mỗi lần gọi → ✅ đã kiểm vòng 3
- <a id="bug-r2-12"></a>M1 · F1.4 · BUG-R2-12: khóa tài khoản hủy phiên đang mở (mở khóa không làm sống lại phiên) → ✅ đã kiểm vòng 3; kẽ hở: [BUG-R3-15](#bug-r3-15)
- <a id="bug-r2-13"></a>M1 · F1.7 · BUG-R2-13: không gọi `notifications/unread-count` khi đang phải đổi mật khẩu (403 lặp mỗi 5 s) → ✅ đã kiểm vòng 3
- <a id="bug-r2-14"></a>M2 · F2.2 · BUG-R2-14: khóa vùng đang bị giữ khi tải Copernicus trả 409, không 500 → ✅ đã kiểm vòng 3
- <a id="bug-r2-15"></a>M4 · F4.3-F4.6 · BUG-R2-15: kiểm-rồi-tạo có khóa (mỗi người một lô, lần chạy trùng, mạng lưới trùng) → ✅ đã kiểm vòng 3: sửa lại ở [BUG-R3-01](#bug-r3-01), [BUG-R3-02](#bug-r3-02) bằng khóa Redis, E2E 5 request song song ×3 không còn bản trùng
- <a id="bug-r2-16"></a>M0 · BUG-R2-16: phản hồi 429 giữ `Retry-After`, `X-RateLimit-*` → ✅ đã kiểm vòng 3
- <a id="bug-r2-17"></a>M2 · F2.3 · BUG-R2-17: `ImportDatasetJob` chạy lại giữ `auto_network_id` (N9) → ✅ đã kiểm vòng 3
- <a id="bug-r2-18"></a>M4 · F4.6 · BUG-R2-18: job lần chạy của lô giao 2 lần không đếm tiến độ 2 lần → ✅ đã kiểm vòng 3
- <a id="bug-r2-19"></a>M0 · BUG-R2-19: Redis tắt thì API cần đăng nhập trả 503, không 500 (KT-TH-09) → ✅ đã kiểm vòng 3
- <a id="bug-r2-20"></a>M0 · BUG-R2-20: `useScrollableRegions` chỉ gỡ thuộc tính do nó gắn → ✅ đã kiểm vòng 3
- <a id="bug-r2-21"></a>M0 · F6.2 · BUG-R2-21: `SafeCache` không coi lỗi MySQL là lỗi Redis (không chạy truy vấn 2 lần) → ✅ đã kiểm vòng 3
- <a id="bug-r2-22"></a>M2 · F2.2 · BUG-R2-22: phân loại 401/403 ở cuối câu là lỗi tài khoản Copernicus → ✅ đã kiểm vòng 3
- <a id="bug-r2-23"></a>M6 · F6.3 · BUG-R2-23: nút "Tải PNG bản đồ" báo khi bản đồ chưa vẽ xong → ✅ đã kiểm vòng 3
- <a id="bug-r2-24"></a>M0 · BUG-R2-24: Pint sạch trên 3 tệp vừa thêm `SafeCache` → ✅ đã kiểm vòng 3
- <a id="bug-r2-25"></a>M1 · F1.6 · BUG-R2-25: trang Nhật ký không xê dịch khi danh sách người dùng tải sau bảng (CLS 0,19 > 0,1, tái hiện 2/2 ngày 21/12; nghi vấn N-01 vòng 2) → ✅ đã kiểm vòng 3
- <a id="bug-r2-26"></a>M6 · F6.1, F6.4 · BUG-R2-26 (N-05, người dùng chốt 21/12: dữ liệu gốc của vùng chưa công bố không công khai): API công khai `grid`, `months`, `values`, `cells` trả 404 với vùng chưa công bố; khu làm việc đọc qua `GET /regions/{id}/...` (nhà nghiên cứu, quản trị) → ✅ đã kiểm vòng 3; kẽ hở dò id qua `comparison` đã sửa: [BUG-R3-13](#bug-r3-13)
- <a id="bug-r3-01"></a>M4 · F4.3 · BUG-R3-01 (Trung bình): 5 `POST /runs` trùng tham số gửi song song có lúc tạo 2 lần chạy hoặc trả id lần chạy đã tự xóa (404); sửa: khóa Redis theo bộ tham số, dùng lại bản cũ nhất → ✅ đã sửa, test khóa xanh, E2E 5 request song song ×3 đạt
- <a id="bug-r3-02"></a>M3 · F3.1 · BUG-R3-02 (Trung bình): 5 `POST /regions/{id}/networks` song song tạo 2 mạng lưới (trạng thái "đang dựng" ghi sau bước kiểm lại); sửa: khóa Redis theo vùng + tham số → ✅ đã sửa, test khóa và test đan xen xanh, E2E 5 request song song ×3 đạt
- <a id="bug-r3-03"></a>M1 · F1.10 · BUG-R3-03 (Trung bình): trang Thông báo ở 360 px tràn ngang, nút xóa nằm ngoài khung (WCAG 1.4.10); sửa: dòng thông báo xuống dòng → ✅ đã sửa, test E2E đỏ trước, xanh 3/3 sau
- <a id="bug-r3-04"></a>M2 · N11 · BUG-R3-04: vùng đã xóa mềm vẫn nhận `POST /runs`, `/batches`, công bố, `PATCH` phiên bản, k-distance (gọi bằng id phiên bản dữ liệu) → 404 → ✅ đã sửa, 4 test tái hiện xanh
- <a id="bug-r3-05"></a>M4 · N12 · BUG-R3-05: lô đã hủy còn lần chạy đang chạy dở vẫn xóa được → 409 như xóa lần chạy (Đã chọn: 409 vì khớp luật `RunController::destroy`, đổi được sau) → ✅ đã sửa, test xanh
- <a id="bug-r3-06"></a>M4 · N12 · BUG-R3-06: xóa lô để lại khóa Redis không hết hạn (`batch:{id}:done/failed/notified`), job xong sau khi xóa còn ghi meta lần chạy → ✅ đã sửa, test xanh
- <a id="bug-r3-07"></a>M4 · N12 · BUG-R3-07: `FinalizeBatchJob` gửi thông báo về lô vừa bị xóa → ✅ đã sửa, test xanh
- <a id="bug-r3-08"></a>M4 · N12 · BUG-R3-08: `POST /runs` trả 500 khi mạng lưới bị xóa giữa bước kiểm và lúc ghi → 422 → ✅ đã sửa, test xanh
- <a id="bug-r3-09"></a>M3 · N12 · BUG-R3-09: `DELETE /networks/{id}` trả 200 khi lần chạy mới chen giữa bước đếm và lúc xóa → xóa có điều kiện trong một câu, 409 → ✅ đã sửa, test xanh
- <a id="bug-r3-10"></a>M3 · N11 · BUG-R3-10: dựng mạng lưới của vùng vừa xóa mềm hiện nguyên lỗi PHP trên giao diện → báo "Vùng của mạng lưới đã bị xóa" → ✅ đã sửa, test xanh
- <a id="bug-r3-12"></a>M1 · F1.2 · BUG-R3-12: `GET /auth/session` báo `authenticated: true` cho phiên đã bị thu hồi (khóa, xóa, đổi mật khẩu) → ✅ đã sửa, E2E phiên ×3 đạt
- <a id="bug-r3-13"></a>M6 · F6.4 · BUG-R3-13 (A4-R3-05): so sánh công khai của vùng chưa công bố trả 200 rỗng, id không tồn tại trả 404 → dò được id; nay cùng 404 → ✅ đã sửa, tái hiện 2/2 trước, test xanh sau
- <a id="bug-r3-14"></a>M0 · BUG-R3-14 (A4-R3-01): API cần đăng nhập gọi thiếu `Accept: application/json` trả 500 (`Route [login] not defined`) → 401 JSON → ✅ đã sửa, tái hiện 2/2 trước, test xanh sau
- <a id="bug-r3-16"></a>M0 · BUG-R3-16 (A4-R3-06): thư mục `test-results/` của Frontend (có cookie phiên Playwright) chưa trong `.gitignore` → ✅ đã sửa theo đồng ý của người dùng 21/12
- <a id="bug-r3-17"></a>M1 · F1.2 · BUG-R3-17 (nghi vấn A3 vòng 3, agent chính tái hiện 6 lần ở cổng 22/12): `/auth/session` trả 429 (giới hạn tần suất) hoặc 5xx thì giao diện coi là chưa đăng nhập, đá về trang Đăng nhập → thử lại 2 lần, rồi báo "máy chủ đang bận" kèm nút Thử lại → ✅ đã sửa, test đỏ trước, xanh 3/3 sau
- <a id="bug-r3-18"></a>M0 · BUG-R3-18 (A4-R3-09): route l5-swagger (`api/documentation`, `docs`) còn đăng ký trong app Prod; Nginx hiện không chuyển tới → tắt l5-swagger khi `APP_ENV=production` → ✅ 2026-12-23: `config/l5-swagger.php` không khai báo tài liệu khi production; PHPUnit đỏ trước, xanh 3/3 sau; Prod 8090 `route:list` 0 route swagger 2/2, Dev vẫn có Swagger
- <a id="bug-r3-19"></a>M0 · BUG-R3-19 (A4-R3-10): CORS `Access-Control-Allow-Origin: *` (không có `config/cors.php`; không gửi kèm cookie nên không đọc chéo được dữ liệu cần phiên) → giới hạn ở `APP_URL` → ✅ 2026-12-23: `config/cors.php` chỉ nhận `FRONTEND_URL`, `APP_URL`; PHPUnit đỏ trước, xanh 3/3 sau; header thật: Dev origin lạ không có ACAO, Prod (1 origin) trả cố định `http://localhost:8090` nên trình duyệt origin lạ vẫn chặn, 2/2
- <a id="bug-r3-20"></a>M0 · BUG-R3-20 (A4-R3-13): `.env` Dev của Backend và INfra quyền 644 (`.env.prod` 600) → `chmod 600` (người dùng nhờ chạy) → ✅ 2026-12-23: cả 2 tệp `-rw-------`; Dev vẫn chạy (container đọc được `.env`, health, API công khai, `csrf-cookie` đạt)

<a id="xong-d13"></a>
### Đ13 - Prod, tối ưu, sao lưu (2026-12-15, chưa gắn tag; còn đo tải, triển khai 🔑)

Kiểm chứng: PHPUnit 147/147 (QueueMonitorTest 2, CreateAdminCommandTest 1); Prod chạy thử trên máy cổng 8090, khôi phục bản sao lưu Dev vào Prod rồi chạy E2E Chromium: 50/52 đạt (2 kịch bản hỏng do chính test, cũng hỏng trên Dev). Hướng dẫn: [triển khai và sao lưu](../04-van-hanh/trien-khai-va-sao-luu.md).

- Compose Prod (`INfra/docker-compose.prod.yml`): image Backend stage prod, Nginx Prod dựng giao diện, `scheduler`, MySQL/Redis/MinIO không mở cổng, dữ liệu ở `KHDB_DATA_DIR`; `make prod-init`, `prod-up`, `prod-admin` (lệnh `khdb:create-admin` tạo quản trị viên đầu tiên) (Backend `5e578b1`, Frontend `dbce561`, INfra `8e4e15d`)
- N3 Nginx Prod: brotli + gzip (tệp tĩnh nén sẵn, JSON nén khi trả; JS chính 252 KB → 68 KB), `/assets/` cache 1 năm `immutable`, `index.html` no-cache
- N4 PHP Prod: opcache không kiểm lại tệp, `config:cache`, `route:cache`, `event:cache` khi khởi động; p95 API công khai Dev → Prod: 45 → 26 ms (lưới), 37 → 21 ms (giá trị tháng), 61 → 18 ms (danh sách vùng)
- N5 Redis Prod: `maxmemory` (mặc định 512 MB) + `volatile-lru`, giữ AOF; dữ liệu G đều không TTL nên không bị xóa
- N6 Theo dõi hàng đợi: trang Quản trị → Hàng đợi (`GET /queues`): đang chờ, đang chạy, hẹn giờ, chờ lâu nhất, chờ TB/p95 của 200 job gần nhất, 20 job lỗi gần nhất, cảnh báo job chờ quá 5 phút; tự làm mới 10 giây (Backend `d3389bf`, Frontend `22cfef7`)
  - 2026-12-21 (Backend `2092639`, Frontend `6ca9fb3`): job lỗi có diễn giải tiếng Việt: việc bị lỗi, đối tượng (vùng, tháng, lần chạy), nguyên nhân (quá thời gian, bị ngắt, Python lỗi, CSDL, Redis/MinIO), cách xử lý; dòng lỗi gốc thu vào "Chi tiết kỹ thuật" (`app/Services/Queue/FailedJobExplainer.php`). PHPUnit QueueMonitorTest 3/3, xem trên Dev với job tải Copernicus quá 900 s
- Sao lưu/khôi phục (Bước 17): `make backup`/`prod-backup` gồm MySQL, Redis (dữ liệu G), MinIO, giữ 7 ngày; `make restore`/`prod-restore`; đã khôi phục bản Dev vào Prod, số dòng, checksum bảng, khóa Redis, tệp MinIO khớp

<a id="xong-d11"></a>
### Đ11 - phản hồi và vector dòng chảy (2026-12-14, chưa gắn tag; F2.2 tải thật đạt 2026-12-18)

Kiểm chứng: PHPUnit FeedbackTest 5/5 (toàn bộ 139/139), Playwright Chromium 48 đạt, 1 bỏ qua trên Dev, Vitest 73/73; đã xem bằng mắt ảnh chụp lớp dòng chảy.

- F1.8 Gửi phản hồi: Báo lỗi/Góp ý/Câu hỏi, tối đa 3 ảnh PNG/JPG/WebP ≤ 5 MB (lưu MinIO `feedback/`), email liên hệ khi chưa đăng nhập, tự ghi trang, trình duyệt, tài khoản; chặn 5 lần/giờ/IP; báo quản trị viên qua chuông (Backend `11ab7e0`, Frontend `c7ee691`)
- F1.9 Quản lý phản hồi (S17): lọc loại, trạng thái, khoảng ngày; xem chi tiết và ảnh; đổi trạng thái, ghi chú, đánh dấu Đưa vào roadmap; người gửi có tài khoản nhận thông báo khi Đã xử lý/Không xử lý
- F6.8 Vector dòng chảy: chạy trên API thật (`uo`, `vo` của `values`); sửa lỗi tắt lớp không gỡ canvas
- F2.2 Nhập tệp NetCDF (.nc) GLORYS12V1 ở khung nhập trang Vùng: tự chuyển sang CSV (giải mã scale/offset/giá trị trống, tầng mặt, hàng/cột neo theo ô có sẵn), lưu .nc gốc trên MinIO; tệp thật 2020-2024 chuyển trong 0,6 s, khớp tuyệt đối CSV cũ. Kiểm chứng: PHPUnit NetcdfImportTest 5/5 (toàn bộ 144/144), E2E nhập .nc vào vùng thử rồi xóa (Backend `98a1706`, Frontend `f9b7fd5`) - 🟡 tải trực tiếp ở 2.3
- F2.2 Tải trực tiếp từ Copernicus Marine ở trang Vùng (2026-12-16): chọn khoảng tháng, job hàng maintenance tải GLORYS12V1 tầng mặt theo khung vùng, chuyển sang CSV rồi mở cùng hộp xem trước để xác nhận nhập; báo lỗi theo mã (tài khoản, mạng, khoảng tháng). Kiểm chứng: PHPUnit CopernicusDownloadTest 4/4 (toàn bộ 154/154), E2E trên Dev với tài khoản thật báo đúng lỗi tài khoản (Backend `1da5aaf`, Frontend `435c1fa`, INfra `97e9cc4`). Tải thật 2026-12-18 với tài khoản mới: vùng Quy Nhơn (#38, 13,0-14,5°N, 109,0-110,5°E) 01/2020-12/2024, NetCDF 208 KB, khoảng 20 s, 17.760/17.760 dòng hợp lệ (296 ô), nhập thành phiên bản #58; đối chiếu 103 ô trùng tọa độ với Khánh Hòa × 60 tháng (6.180 cặp): thetao, so, uo, vo khớp tuyệt đối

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
- F1.4 Thêm, sửa, khóa, mở khóa, gỡ khóa tạm tài khoản; không tự khóa/hạ quyền, luôn còn ≥ 1 admin. Form thêm: ô mật khẩu tạm (tùy chọn), không nhảy focus khi gõ (Frontend `d49c9d0`, 2026-12-19); xóa mềm xem [N10](#xong-n10)
- F1.5 Gán vai trò viewer/researcher/admin; ma trận quyền mục 7 ở API
<a id="xong-2"></a>
- F2.1 Khai báo, sửa vùng; khóa tọa độ khi đã có dữ liệu
- F2.3 Nhập CSV hai bước qua MinIO + hàng đợi; nhập lại không sinh dòng trùng
- F2.4 Tiền xử lý khi nhập: loại sai định dạng, NaN/ô đất liền, ngoài khung, trùng; cảnh báo giá trị ngoài khoảng
- F2.5 Bảng số đo theo tháng, thống kê min/max/TB/độ lệch chuẩn; ô "Tháng" lặp lại ô chọn tháng thay bằng dòng chảy trung bình vùng (tốc độ, mũi tên, hướng nước chảy về) từ AVG(uo), AVG(vo) (2026-12-28, Frontend `0a89735`; 07/2023 Khánh Hòa 0,27 m/s Đông Bắc, 12/2024 0,39 m/s Tây Nam, khớp SQL và hướng gió mùa; đã đồng bộ Prod 8090 cùng Backend `0674ec9`, sao lưu `backups/2026-12-28-150040-prod`)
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
<a id="xong-n16"></a>
- N16 mã chức năng chỉ cho quản trị viên (2026-12-28, Frontend `77795eb`): thành phần `FnCode` dùng cho `PageHeader` (17 trang) và tiêu đề mục (F2.2, F2.6, F3.3, F4.2, F6.9, N8); vai trò khác không thấy. Cách tiêu đề bằng dấu cách thật để trình đọc màn hình không đọc dính "phápF5.2". Kiểm: test đơn vị `fn-code` 4 ca (đã thử làm hỏng điều kiện: 2 ca đỏ), Vitest 100/100; Playwright trên Dev với khách, nhà nghiên cứu (5 trang) không thấy mã, quản trị viên thấy; E2E 67/70 (2 ca phản hồi vướng giới hạn 5 phản hồi/giờ do chạy nhiều lần trong ngày, 1 ca thông báo lô chập chờn khi chạy cả bộ, chạy riêng xanh 2/2). Đã đồng bộ Prod 8090 (2026-12-28, chỉ dựng lại nginx vì Backend đang có thay đổi chưa commit của phiên khác; sao lưu `backups/2026-12-28-144118-prod`): khách không thấy mã, quản trị viên thấy
<a id="xong-n17"></a>
- N17 bảo vệ quản trị viên (2026-12-28, Backend `95d60d7`, Frontend `9c61ef0`): API `PATCH`/`DELETE /api/v1/users/{id}` trả 422 khi hạ vai trò, khóa hoặc xóa quản trị viên khác (sửa tên, mở khóa tạm, nâng quyền vẫn được); lệnh `php artisan khdb:set-role {email} {role} [--force]` hỏi xác nhận khi hạ, giữ ít nhất một quản trị viên đang hoạt động, thu hồi token và phiên, ghi nhật ký `user.role_cli`; trang Tài khoản khóa ô Vai trò, tắt Khóa/Xóa với quản trị viên khác kèm ghi chú, nâng lên quản trị viên cần bấm "Xác nhận nâng quyền"; dữ liệu mẫu áp cùng luật. Kiểm: `AdminProtectionTest` 7 test, Backend 204/204; Vitest 112/112 (4 test mới, đã thử tắt luật: 4 ca đỏ); E2E admin-flows, auth-rbac, admin-reports 23/23 (chromium); Playwright trên Dev 1440 và 390 px: nút của quản trị viên khác tắt, hộp xác nhận nâng quyền hiện đúng, 0 lỗi Console. Đã đồng bộ Prod 8090 (2026-12-28 15:34, `make prod-up`, giữ dữ liệu Prod; sao lưu `backups/2026-12-28-153255-prod`): md5 Backend khớp ở app, worker, worker-batch, scheduler; lệnh `khdb:set-role` có; trang Tài khoản tắt Khóa/Xóa của chính mình, hộp nâng quyền hiện ở 1440 và 390 px (bấm Hủy, không đổi vai trò), 0 lỗi Console
<a id="xong-n15"></a>
- N15 chú giải cụm gọn, bản đồ gọn trên điện thoại (2026-12-28, Frontend `69448f6`): nút "Chú giải · N cụm + nhiễu", tự thu gọn khi trên 8 cụm hoặc trên điện thoại; mỗi cụm kèm số ô; rê chuột hoặc Tab làm nổi tạm, bấm để giữ (cụm khác phủ tối, chỉ còn viền cụm đang nổi), nút × để bỏ; trên điện thoại chọn xong tự thu chú giải. Điện thoại: tiêu đề nhỏ sát trên, mùa gió một hàng cuộn ngang, nút Sáng/Tối và ghi nguồn bản đồ nhỏ lại; khung tiêu đề đục hơn, làm mờ nền. Kiểm: tsc, Vitest 96/96, E2E 70/70 (Chromium, WebKit, mobile-safari, mobile-chrome), chụp 1440, 390, 360 px, 0 lỗi trang. Sửa thêm trên máy tính (Frontend `7066c5d`): nút Tự động/Sáng/Tối thành 3 nút biểu tượng ở góc dưới phải ngay trên nút phóng to (góc dưới trái cũ đè chữ Vũng Tàu); bảng chi tiết giới hạn chiều cao, không che nút phóng to; màn cảm ứng các nút này 40 px. Đo vị trí ở 1440, 1280, 820, 390 px không chồng nhau; E2E 70/70. Khung chú giải rộng theo số mục (Frontend `ae48d27`, thấy trên Prod chỉ 1-2 cụm). Đã đồng bộ Prod 8090 (2026-12-28, chỉ mã, giữ dữ liệu; sao lưu `backups/2026-12-28-141648-prod`)
<a id="xong-n14"></a>
- N14 bản đồ sáng/tối, nền vệ tinh, biên giới (2026-12-23, Frontend `b903f02`): nền Esri World Imagery (ảnh vệ tinh, không chữ, không ranh giới, cùng máy chủ với nền cũ nên CSP không đổi); 06:00-18:00 theo giờ máy là ban ngày, ngoài khoảng đó nền tối lại, ô đậm hơn, kiểm lại mỗi phút; nút Tự động/Sáng/Tối ở góc dưới trái, nhớ lựa chọn, đổi một bản đồ thì mọi bản đồ đang mở đổi theo; biên giới trên đất liền Natural Earth 1:10m lọc theo quan điểm Việt Nam (không có đường nào trên Biển Đông, Hoàng Sa, Trường Sa), nét đứt có viền; viền ranh giới giữa các cụm ở lớp cụm, so sánh bản đồ, chi tiết lần chạy. Sửa lỗi F6.1/F6.4: khung vàng của ô đang chọn vẽ trên canvas phủ kín bản đồ nên nuốt cú nhấp, nay vẽ trong lớp không nhận chuột (E2E đỏ trước khi sửa, xanh 3/3 sau). Kiểm: Vitest 96/96 + 17 test N14, E2E Chromium 66/66 và n14-map ×3, cổng trình duyệt A3 trên 8090 352/353 (chỉ heap-10 đã biết), 1280 và 360 px axe 0 vi phạm, 0 lỗi Console. Đã thử và loại: CARTO (phải có khóa API), Esri Dark Gray (có chữ, biên giới tiếng Anh), Terrain (đất trắng), Physical (thiếu Hoàng Sa ở mức 8)
<a id="xong-n13"></a>
- N13 vẽ khung vùng trên bản đồ (2026-12-21, Frontend `82eb8ea`): nút Vẽ khung trên bản đồ ở form khai báo vùng (kéo chuột hoặc ngón tay, Esc hủy), 4 góc kéo được để chỉnh, tọa độ làm tròn ra mép ô lưới 1/12°; dòng cỡ khung hiện số ô, km, tỷ lệ biển; khung dưới 50% biển đổi đỏ, không nhận, không cho lưu (cả khi gõ tọa độ). Tỷ lệ biển ước bằng mặt nạ Natural Earth 1:10m, lệch 1-2% so với ô thật trong CSDL (Khánh Hòa 88,9% so với 88,1%, Quy Nhơn 83,3% so với 82,0%); ngoài cửa sổ Biển Đông thì chỉ báo không kiểm được. Kiểm trên Dev bằng Playwright: vẽ trên đất bị chặn và trả khung cũ, vẽ trên biển nhận, kéo góc, gõ tọa độ đất liền không gửi request, vùng đã có dữ liệu không có nút vẽ, 0 lỗi trang
<a id="xong-n12"></a>
- N12 xóa cho lô, mạng lưới, phản hồi, báo cáo, thông báo (2026-12-21, Backend `41e7f6e`, Frontend `93ef302`): `DELETE /batches/{id}` (chủ lô; lô đang chạy hoặc có lần chạy đã công bố → 409; lần chạy lô khác dùng lại được giữ), `DELETE /networks/{id}` (quản trị viên; đang dựng hoặc còn lần chạy dùng → 409 để giữ khả năng tái lập), `DELETE /feedbacks/{id}` (kèm ảnh MinIO), `DELETE /reports/{id}` (của mình; đang tạo → 409), `DELETE /notifications/{id}` và `DELETE /notifications` (đã đọc). Bảng `users`, `regions` đã có xóa mềm (N10, N11); `config_templates`, `clustering_runs`, `dataset_versions` đã có xóa; `audit_logs` cố ý không cho xóa. PHPUnit 160/160 trên đúng commit (thêm `DeleteActionsTest` 5 test), 181/181 ở thư mục làm việc. Kiểm trên giao diện Dev bằng dữ liệu tạm cho cả 5 trang: hộp xác nhận, thông báo kết quả, dòng biến mất, 0 lỗi trang
<a id="xong-n11"></a>
- N11 xóa mềm vùng (2026-12-21, Backend `3b2bd6a`, Frontend `1fe14c8`): `DELETE /regions/{id}` (body `name` phải khớp tên vùng; vùng đang tải, nhập, dựng mạng hoặc có lần chạy chưa xong → 409), `POST /regions/{id}/restore`, `GET /regions?status=deleted` (chỉ quản trị viên); xóa/khôi phục tăng phiên bản cache công khai, ghi `audit_logs`. PHPUnit 153/154 trên đúng commit (thêm 2 test; `FeedbackTest` giới hạn 5 phản hồi/giờ đỏ cả ở commit trước, không liên quan). Kiểm trên giao diện Dev bằng vùng tạm: nút Xóa chỉ bật khi gõ đúng tên, vùng biến khỏi danh sách, hiện ở bộ lọc Đã xóa, khôi phục hiện lại, 0 lỗi trang; vùng tạm đã xóa hẳn sau khi thử
<a id="xong-n10"></a>
- N10 xóa mềm tài khoản (2026-12-19, Backend `06e3796`, Frontend `ca78fa7`): `DELETE /users/{id}` (không tự xóa, không xóa admin hoạt động cuối), `POST /users/{id}/restore`, `GET /users?status=deleted`; quan hệ tới `User` dùng `withTrashed()` nên lần chạy, lô, nhật ký, phản hồi vẫn hiện tên; email của tài khoản đã xóa không tạo lại được (gợi ý khôi phục). PHPUnit `tests/Feature` 140/140 (thêm 2 test xóa mềm); kiểm tra trên giao diện mock: xóa, lọc Đã xóa, khôi phục, tạo trùng email
<a id="xong-n9"></a>
- N9 tự dựng mạng lưới sau lần nhập đầu (2026-12-18, Backend `c67ab88`, Frontend `20624ae`): `ImportDatasetJob` tạo mạng 8 hướng, h=1 khi vùng chưa có mạng lưới nào (khóa dòng vùng để không tạo trùng), xếp `BuildNetworkJob`; báo cáo nhập có `auto_network_id`, trang Vùng hiện "tự dựng mạng lưới #N". PHPUnit 155/155 (thêm `test_first_import_auto_builds_default_network_once`). Vùng Quy Nhơn đã có từ trước khi có N9 nên dựng tay mạng #27 (296 nút, 1.078 cạnh, bậc TB 7,28, 0 nút cô lập)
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
