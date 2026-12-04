# PRD - Hệ thống phân cụm vùng biển theo nhiệt độ và độ mặn bằng DBSCAN cải tiến

> Cập nhật: 2026-12-03 · Bước 07 (`/build`) · Trạng thái: **chờ duyệt**
>
> Nguồn: tài liệu phân tích chức năng bản trên Google Drive (có mục 8.3, 10.2 mở rộng, 11 ERD) và [nghiep-vu-phan-cum-bien-khanh-hoa.md](nghiep-vu-phan-cum-bien-khanh-hoa.md) (cùng 43 chức năng); thiết kế [DESIGN.md](../06-design/DESIGN.md).
> PRD giữ phần "làm gì". Phần "làm thế nào" ở [kế hoạch kỹ thuật](../02-ky-thuat/ke-hoach-ky-thuat.md).

## 1. Vấn đề

Nhiệt độ và độ mặn bề mặt biển thay đổi mạnh theo mùa và khu vực (ven bờ Nam Trung Bộ có nước trồi mùa gió Tây Nam), nhưng dữ liệu tái phân tích chỉ là hàng chục nghìn con số rời rạc. DBSCAN gốc phân cụm được mà không cần biết trước số vùng, nhưng tạo cụm rời rạc trên bản đồ. Đề tài cần một hệ thống web thử nghiệm để chạy, so sánh và công bố kết quả của DBSCAN cải tiến trên mạng lưới ô lưới, chứng minh cụm liền mạch hơn mà vẫn giữ chất lượng.

## 2. Người dùng

| Vai trò | Đăng nhập | Nhu cầu chính | Khó khăn hiện tại |
|---|---|---|---|
| Người xem (viewer) | Không | Xem bản đồ nhiệt độ, độ mặn, cụm đã công bố; so sánh phương pháp | Không đọc được NetCDF/CSV |
| Nhà nghiên cứu (researcher) | Có | Cấu hình, chạy 3 thuật toán, chạy hàng loạt, đánh giá, so sánh, xuất báo cáo | Chạy tay từng tháng, không có chỗ lưu và so sánh kết quả |
| Quản trị viên (admin) | Có | Khai báo vùng, nhập dữ liệu, dựng mạng lưới, quản lý tài khoản, công bố | Không kiểm soát được bản nào hiển thị công khai |

Hệ thống nội bộ: bộ xử lý Python (NetCDF sang CSV; Silhouette, Davies-Bouldin). Hệ thống ngoài: Copernicus Marine Service (GLORYS12V1).

## 3. Phạm vi và mức ưu tiên

Có 43 chức năng (mã `Fx.y` theo tài liệu phân tích). Mức ưu tiên dưới đây là **đề xuất để vừa 7 tuần**, chờ bạn và giảng viên duyệt.

| Mức | Chức năng | Lý do |
|---|---|---|
| **Must** (bắt buộc cho bảo vệ) | F1.1-F1.5 · F2.1, F2.3, F2.4, F2.6 · F3.1-F3.3 · F4.1, F4.3-F4.8 · F5.1-F5.4 · F6.1-F6.7 | Chuỗi dữ liệu → mạng lưới → 3 thuật toán → chỉ số → so sánh → công bố → bản đồ |
| **Should** | F1.6, F1.7, F1.10 · F2.5 · F3.4 · F4.2, F4.9 · F5.5 · F6.9 | Tăng giá trị nghiên cứu và vận hành, không chặn luồng chính |
| **Could** | F1.8, F1.9 · F2.2 · F6.8 | F2.2: dữ liệu Khánh Hòa đã có sẵn trong CSV; phản hồi và dòng chảy là phần phụ |

Ngoài phạm vi v1: dữ liệu theo ngày hoặc thời gian thực; tầng sâu, diệp lục; dự báo, cảnh báo; số liệu đo thực địa; đánh giá kết quả cho vùng khác Khánh Hòa; ứng dụng di động, desktop; landing page Next.js; vận hành chính thức nhiều người dùng.

## 4. Danh sách màn hình (tạm, chờ thiết kế màn hình)

DESIGN.md đã có token và thành phần nhưng **chưa có danh sách màn hình và luồng**. Danh sách dưới đây suy ra từ chức năng; cần thiết kế duyệt lại.

| Mã | Màn hình | Vai trò | Chức năng |
|---|---|---|---|
| S01 | Bản đồ công khai (chọn vùng, tháng, lớp, thanh trượt thời gian, chi tiết ô, thông tin cụm) | Tất cả | F6.1-F6.6, F6.8, F6.9 |
| S02 | So sánh hai bản đồ song song | Tất cả | F6.7 |
| S03 | So sánh phương pháp (bảng, biểu đồ) | Tất cả (viewer chỉ bản công bố) | F5.2, F5.3 |
| S04 | Đăng nhập, đổi mật khẩu | Researcher, admin | F1.1-F1.3, F1.7 |
| S05 | Cấu hình và chạy (gợi ý tham số k-distance) | Researcher | F4.1-F4.5 |
| S06 | Chạy hàng loạt và tiến độ lô | Researcher | F4.6 |
| S07 | Lịch sử lần chạy, chi tiết lần chạy | Researcher | F4.7, F5.1 |
| S08 | Độ ổn định theo thời gian (ARI) | Researcher | F5.4 |
| S09 | Xuất báo cáo | Researcher | F5.5 |
| S10 | Mẫu cấu hình | Researcher | F4.9 |
| S11 | Dữ liệu và thống kê | Researcher, admin | F2.5 |
| S12 | Vùng nghiên cứu và phiên bản dữ liệu (nhập, tải, tiền xử lý) | Admin | F2.1-F2.4, F2.6 |
| S13 | Mạng lưới (dựng, xem trên bản đồ) | Admin (xem: researcher) | F3.1-F3.4 |
| S14 | Công bố kết quả | Admin | F4.8 |
| S15 | Tài khoản, phân quyền, đặt lại mật khẩu | Admin | F1.4, F1.5, F1.7 |
| S16 | Nhật ký hệ thống | Admin | F1.6 |
| S17 | Phản hồi: gửi (hộp thoại) và quản lý | Tất cả / admin | F1.8, F1.9 |
| - | Chuông thông báo (trên thanh đầu trang) | Researcher, admin | F1.10 |

## 5. User story chính

| # | Là... | Tôi muốn... | Để... |
|---|---|---|---|
| 1 | Admin | khai báo vùng Khánh Hòa và nhập CSV 64.560 dòng thành một phiên bản dữ liệu | có dữ liệu chuẩn để chạy và tái lập |
| 2 | Admin | dựng mạng lưới 4 hướng cho vùng một lần | DBSCAN cải tiến chỉ lan cụm qua ô biển kề nhau |
| 3 | Researcher | chọn vùng, tháng, thuật toán, ε, MinPts, trọng số rồi chạy | có một lần chạy với nhãn cụm và chỉ số, không phải chờ trang tải |
| 4 | Researcher | chạy một cấu hình cho 60 tháng × 3 thuật toán | có đủ 180 lần chạy để so sánh mà không làm chậm trang công khai |
| 5 | Researcher | xem bảng, biểu đồ so sánh 3 phương pháp và ARI giữa các tháng | chứng minh phương pháp cải tiến tốt hơn và biết tháng nào thay đổi mạnh |
| 6 | Admin | công bố một lần chạy cho mỗi bộ (vùng, thuật toán, tháng) | người xem luôn thấy đúng một kết quả đã kiểm tra |
| 7 | Viewer | chọn vùng, tháng, xem bản đồ cụm và hai bản đồ song song | hiểu các vùng nước và khác biệt giữa hai phương pháp |
| 8 | Researcher | xuất bảng chỉ số, bản đồ, báo cáo PDF | đưa thẳng vào báo cáo thực tập |

## 6. Tiêu chí nghiệm thu

Mục tiêu hiệu năng theo mục 10.2 tài liệu phân tích (bản Drive); tất cả là mục tiêu đề xuất, cần giảng viên xác nhận.

**Chức năng và tính đúng**

- [ ] Nhập CSV Khánh Hòa: đủ 1.076 ô, 64.560 số đo, gắn một `dataset_version`; nhập lại cùng tệp không tạo trùng.
- [ ] Mạng lưới 4 hướng của Khánh Hòa: 1.076 nút; không có cạnh nối qua ô đất liền.
- [ ] Cả 3 biến thể DBSCAN tự cài bằng PHP, không dùng thư viện phân cụm; nhiễu = `-1`; MinPts tính cả điểm đang xét.
- [ ] F4.3 và F4.4 khớp `sklearn.cluster.DBSCAN` trên cùng dữ liệu và tham số (cho phép khác số thứ tự cụm và điểm biên); có test tự động.
- [ ] Mọi lần chạy đi qua hàng đợi; API tạo lần chạy trả về ngay mã lần chạy.
- [ ] Mỗi lần chạy lưu đủ tham số và phiên bản dữ liệu; chạy lại ra cùng nhãn. (Phiên bản mã thuật toán: ERD không có cột, xem [architecture.md](../02-ky-thuat/architecture.md) §25.)
- [ ] Mỗi bộ (vùng, thuật toán, tháng) có tối đa một bản công bố; công bố bản mới thay bản cũ sau khi xác nhận.
- [ ] Viewer chỉ đọc được kết quả đã công bố; mọi quyền kiểm tra ở API theo ma trận mục 7.
- [ ] Khóa tạm 15 phút sau 5 lần đăng nhập sai; mật khẩu băm bcrypt.

**Hiệu năng** (đo ở Bước 14 với dữ liệu thật)

- [ ] Một lần chạy (một tháng, 1.076 ô), kể cả tính chỉ số: ≤ 10 giây.
- [ ] Lô 180 lần chạy: ≤ 20 phút.
- [ ] Ghi nhãn một lần chạy (1.076 dòng): ≤ 0,5 giây.
- [ ] API bản đồ một tháng (bản công bố, có cache): p95 ≤ 500 ms; API khác p95 ≤ 300 ms, lỗi 5xx < 1%.
- [ ] Trang so sánh F5.2-F5.4: ≤ 1 giây, chỉ đọc chỉ số đã lưu.
- [ ] Trang bản đồ công khai: LCP ≤ 2,5 s, CLS ≤ 0,1, INP ≤ 200 ms; chuyển tháng vẽ lại ≤ 1 giây.
- [ ] Trong lúc lô 180 lần chạy đang chạy: p95 của trang công khai và trang so sánh tăng không quá 20%.

**Sử dụng**

- [ ] Giao diện tiếng Việt, đơn vị °C, PSU, m/s; theo token DESIGN.md.
- [ ] Chrome, Edge, Firefox bản mới nhất; ưu tiên ≥ 1280 px; trang bản đồ công khai xem được trên máy tính bảng và điện thoại.

## 7. Cần xác nhận

1. **Mức ưu tiên Must/Should/Could** ở mục 3.
2. ~~"Bản đồ theo mùa gió"~~ **Đã chốt 03/12:** thêm tính năng mới **N1** - lọc nhanh nhóm tháng mùa gió Đông Bắc / Tây Nam trên thanh thời gian, không đổi ERD (xem [roadmap](roadmap.md)). Ranh giới tháng của hai mùa cần giảng viên xác nhận.
3. **Danh sách màn hình** mục 4: cần thiết kế màn hình và luồng.
4. Các mục tiêu hiệu năng mục 6: giảng viên xác nhận.
