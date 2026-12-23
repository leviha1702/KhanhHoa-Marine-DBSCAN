# Kịch bản demo hệ thống phân cụm vùng biển Khánh Hòa

> Cập nhật: 2026-12-23 · Thời lượng: 15 phút (+ 5 phút hỏi đáp) · Môi trường: Prod trên máy, http://localhost:8090

Mục tiêu buổi demo: cho thấy hệ thống làm đủ vòng **dữ liệu → mạng lưới → phân cụm → đánh giá, so sánh → công bố → bản đồ**, và nhấn vào phần cốt lõi của đề tài: **DBSCAN cải tiến trên mạng lưới (F4.5) cho cụm liền mạch hơn hai phương pháp còn lại**.

## 1. Chuẩn bị

### Trước 1 ngày

1. Dùng bản **Prod (8090)**, không dùng Dev (8888). Dev có nhiều vùng và tài khoản do kiểm thử tạo ra (ví dụ vùng tên `<script>…`, hơn 100 tài khoản nhà nghiên cứu), nhìn không đẹp khi demo.
2. Sao lưu Prod để có thể hoàn tác các thao tác trong buổi demo:
   ```bash
   cd KhanhHoa-Marine-DBSCAN-INfra && make prod-backup
   ```
3. Danh sách vùng trên Prod hiện có 2 vùng thử: "Vùng thử tích hợp (đã sửa)" (có 1 lần chạy đã công bố, nên hiện trên bản đồ công khai) và "Vùng thử bảo mật KT 2026-12-11". Nếu muốn danh sách gọn, xóa mềm 2 vùng này ở **Vùng và dữ liệu** (khôi phục lại được bằng bộ lọc Đã xóa).
4. Đi thử toàn bộ kịch bản một lần, bấm giờ.

### Trước 30 phút

| Việc | Cách kiểm |
|---|---|
| Container Prod đang chạy | `cd KhanhHoa-Marine-DBSCAN-INfra && make prod-ps`; dừng thì `make prod-up` |
| Hệ thống sống | Mở http://localhost:8090/api/v1/health thấy trạng thái ok |
| Có internet | Nền bản đồ là ảnh vệ tinh Esri, tải từ mạng. Mất mạng thì ô màu vẫn hiện, nền trống |
| Tài khoản | `admin@khdb.test`, `researcher@khdb.test`, `viewer@khdb.test`; mật khẩu là các biến `SEED_ADMIN_PASSWORD`, `SEED_RESEARCHER_PASSWORD`, `SEED_VIEWER_PASSWORD` trong `KhanhHoa-Marine-DBSCAN-Backend/.env` (đã thử đăng nhập được cả 3 trên Prod ngày 23/12). **Gõ sai 5 lần sẽ bị khóa 15 phút** |
| Trình duyệt | Mở 3 tab, dùng cửa sổ ẩn danh cho tab thứ hai để đăng nhập 2 vai cùng lúc: tab 1 bản đồ công khai (chưa đăng nhập), tab 2 nhà nghiên cứu, tab 3 để sau mới đăng nhập quản trị |
| Màn hình chiếu | Phóng trình duyệt 110-125% cho người xem dễ đọc; tắt thông báo hệ điều hành |

## 2. Số liệu dùng trong buổi demo (Prod, vùng Khánh Hòa)

Dữ liệu GLORYS12V1, lưới 1/12°, 60 tháng (01/2020-12/2024). Cả 3 phương pháp đã công bố đủ 60 tháng, cùng ε = 0,3, MinPts = 6.

**Tháng nhấn mạnh: 01/2024** (mùa gió Đông Bắc).

| Phương pháp | Lần chạy | Số cụm | Silhouette | Davies-Bouldin | Mảnh không gian | Nhiễu |
|---|---|---|---|---|---|---|
| DBSCAN nền (F4.3) | #151 | 2 | 0,25 | 0,80 | 3,5 | 0,7% |
| DBSCAN có không gian (F4.4) | #152 | 3 | 0,25 | 0,71 | 2,0 | 1,5% |
| **DBSCAN cải tiến (F4.5)** | **#236** | 4 | **0,65** | **0,62** | **1,0** | 12,5% |

Ý chính: DBSCAN cải tiến cho cụm tách nhau rõ hơn (Silhouette cao hơn, Davies-Bouldin thấp hơn) và **mỗi cụm là một khối liền** (1 mảnh). Đổi lại, nhiều ô hơn bị coi là nhiễu, thường là các ô ở ranh giới giữa hai khối nước. Nói rõ đánh đổi này, đừng giấu.

Tháng dự phòng: **10/2023** (cả 3 phương pháp đều 3 cụm; DBSCAN cải tiến Silhouette 0,60, 1 mảnh; hai phương pháp kia 1,3-1,7 mảnh).

Lưu ý nếu bị hỏi: ở 07/2024 (giữa mùa gió Tây Nam) DBSCAN cải tiến có Silhouette âm (-0,15). Đây là tháng khó, khối nước trộn mạnh; trang **Độ ổn định (ARI)** và chạy hàng loạt là công cụ để xem những tháng như vậy.

## 3. Kịch bản từng bước

### Phần A - Người xem, không đăng nhập (4 phút)

| # | Màn hình | Thao tác | Nói |
|---|---|---|---|
| A1 | **Bản đồ** (`/`) | Mở trang. Chọn vùng Khánh Hòa, phương pháp DBSCAN cải tiến, tháng 01/2024 | "Đây là trang công khai, ai cũng xem được, chỉ thấy kết quả đã được quản trị viên công bố." |
| A2 | Bản đồ | Bấm nút **Sáng**, rồi **Tối**, rồi **Tự động** ở góc dưới trái | "Bản đồ tự sáng ban ngày, tối ban đêm theo giờ máy; người dùng chọn tay được. Biên giới vẽ theo quan điểm Việt Nam, Hoàng Sa, Trường Sa ghi rõ (Việt Nam)." |
| A3 | Bản đồ | Nhấp 2-3 ô khác nhau thuộc các cụm khác nhau | Bảng chi tiết: nhiệt độ, độ mặn, cụm, biểu đồ T-S. "Viền giữa các cụm cho thấy ranh giới khối nước." |
| A4 | Bản đồ | Đổi **Lớp hiển thị** sang Nhiệt độ, rồi Độ mặn; bật **Vector dòng chảy** | "Ngoài cụm còn xem được trường nhiệt, mặn và dòng chảy bề mặt để giải thích vì sao cụm có hình như vậy." |
| A5 | Bản đồ | Kéo thanh **Tháng**, dùng bộ lọc **mùa gió** | "So nhanh mùa gió Đông Bắc và Tây Nam." |
| A6 | **Hai bản đồ song song** (`/so-sanh-ban-do`) | Bên trái DBSCAN nền, bên phải DBSCAN cải tiến, cùng tháng 01/2024 | "Bên trái cụm bị vụn thành nhiều mảnh (3,5 mảnh), bên phải mỗi cụm một khối liền." **Đây là hình ảnh quan trọng nhất buổi demo.** |
| A7 | **So sánh phương pháp** (`/so-sanh`) | Lướt bảng và biểu đồ chỉ số | "Số liệu chứng minh điều mắt vừa thấy." |

### Phần B - Nhà nghiên cứu (7 phút)

Đăng nhập `researcher@khdb.test` (vào **Khu làm việc**).

| # | Màn hình | Thao tác | Nói |
|---|---|---|---|
| B1 | **Cấu hình và chạy** | Chọn Khánh Hòa, tháng 01/2024, thuật toán DBSCAN cải tiến, ε 0,3, MinPts 6. Bấm **Gợi ý tham số** để cho thấy có gợi ý, rồi **Chạy** | "3 thuật toán đều tự cài, không gọi thư viện. DBSCAN nền và có không gian được test tự động đối chiếu với scikit-learn. Thuật toán chạy trong hàng đợi, không chạy trong request web." Kết quả ra dưới 1 giây |
| B2 | Kết quả lần chạy | Chỉ vào các chỉ số (số cụm, Silhouette, Davies-Bouldin, số mảnh không gian, tỷ lệ nhiễu), bấm **Xem bản đồ cụm** | "Mỗi lần chạy lưu đủ tham số, phiên bản dữ liệu, phiên bản mã thuật toán để tái lập." |
| B3 | **Lịch sử lần chạy** → mở #236 | Xem trang chi tiết | "Mọi lần chạy đều tra lại được." |
| B4 | **So sánh phương pháp** (khu làm việc) | Chọn tháng 01/2024 | "Trang so sánh chỉ đọc chỉ số đã lưu, không chạy lại, nên mở nhanh." |
| B5 | **Độ ổn định (ARI)** | Xem đường ARI theo tháng, ngưỡng thay đổi mạnh | "Cụm tháng này giống tháng trước bao nhiêu; tháng nào đổi mạnh thì đánh dấu." |
| B6 | **Chạy hàng loạt** | Mở danh sách lô; chỉ lô 180 lần chạy đã xong. Mở form **Tạo lô mới** để cho thấy ε riêng cho từng thuật toán (so sánh công bằng), **không bấm tạo** | "Chạy 60 tháng × 3 phương pháp bằng một lô, trên hàng đợi riêng để không làm chậm hệ thống." |
| B7 | **Xuất báo cáo** | Chỉ 2 định dạng PDF và Excel; nếu còn thời gian tạo 1 báo cáo nhỏ rồi **Tải về** | "Báo cáo có cấu hình, bảng chỉ số, biểu đồ, bản đồ." |

### Phần C - Quản trị viên (3 phút)

Đăng xuất, đăng nhập `admin@khdb.test`.

| # | Màn hình | Thao tác | Nói |
|---|---|---|---|
| C1 | **Vùng và dữ liệu** | Mở form **Khai báo vùng**, bấm vẽ khung trên bản đồ, kéo thử 1 khung trên đất liền (bị chặn) rồi trên biển (nhận). **Hủy, không lưu** | "Hệ thống dùng cho nhiều vùng, thêm vùng không cần sửa mã. Dữ liệu nhập bằng CSV, NetCDF (.nc), hoặc tải trực tiếp từ Copernicus Marine." |
| C2 | **Mạng lưới** | Xem 2 mạng lưới của Khánh Hòa: 1.076 ô biển, kề 4 hướng (2.076 cạnh) và kề 8 hướng (4.090 cạnh) | "Mạng lưới ô lưới là nền của DBSCAN cải tiến: ô chỉ nối với ô biển kề bên, không nối qua đất liền." |
| C3 | **Công bố kết quả** | Chọn tháng 01/2024, chỉ cột Đang công bố của 3 phương pháp | "Chỉ kết quả được công bố mới ra trang công khai; công bố, hủy công bố đều ghi nhật ký." |
| C4 | **Tài khoản**, **Nhật ký hệ thống**, **Hàng đợi** | Lướt mỗi trang 10-15 giây | "Phân quyền 3 vai; mọi thao tác quan trọng có nhật ký; theo dõi hàng đợi chạy thuật toán." |

### Phần D - Kết (1 phút)

- Đủ 43 chức năng F1-F6 và 14 tính năng thêm (N1-N14).
- Kiểm thử 3 vòng theo 7 tầng: test đơn vị và tích hợp (PHPUnit 189 test), E2E trên 5 trình duyệt, đo tải (p95 40 ms, lỗi 0%), quét bảo mật ZAP, sao lưu và khôi phục khớp 18/18 bảng, tắt từng dịch vụ hệ thống tự hồi phục.
- Việc còn lại: triển khai lên VPS có HTTPS, tài liệu bàn giao.

## 4. Câu hỏi có thể gặp

| Câu hỏi | Gợi ý trả lời |
|---|---|
| Vì sao không dùng thư viện DBSCAN có sẵn? | Đề tài yêu cầu tự cài để cải tiến được trên mạng lưới. Hai bản nền được test tự động đối chiếu với `sklearn.cluster.DBSCAN` trên cùng dữ liệu, cùng tham số. |
| DBSCAN cải tiến khác gì? | Láng giềng không tìm trong cả không gian đặc trưng mà đi theo cạnh của mạng lưới ô biển, nên cụm luôn liền về không gian và không nối qua đất liền. |
| Sao nhiễu của DBSCAN cải tiến cao hơn? | Các ô ở ranh giới hai khối nước không đủ láng giềng giống mình trên mạng lưới nên thành nhiễu. Đổi lại cụm rõ, liền khối. Có thể chỉnh bằng ε, MinPts hoặc ngưỡng Δ. |
| Chọn ε, MinPts thế nào? | Có nút Gợi ý tham số (F4.2); lô so sánh công bằng cho mỗi thuật toán ε riêng để so trên cùng mức số cụm. |
| Dữ liệu lấy ở đâu? | Copernicus Marine Service, sản phẩm GLORYS12V1, nhiệt độ và độ mặn bề mặt, lưới 1/12°, theo tháng 2020-2024. |
| Thêm vùng khác được không? | Được: khai báo vùng, nhập dữ liệu, dựng mạng lưới, chạy. Đã thử với Quy Nhơn, Đà Nẵng trên bản Dev. |
| Chạy có chậm không? | Một lần chạy cho Khánh Hòa dưới 0,3 giây; lô 180 lần chạy trên hàng đợi riêng. |

## 5. Khi có sự cố

| Sự cố | Cách xử lý |
|---|---|
| Nền bản đồ trắng | Mất mạng. Nói rõ nền là ảnh vệ tinh tải từ mạng; ô màu và chỉ số vẫn đúng, demo tiếp. |
| Đăng nhập báo khóa | Đã gõ sai 5 lần, đợi 15 phút. Chuyển sang phần khác (phần A không cần đăng nhập). |
| Trang báo lỗi hoặc trắng | Tải lại trang. Vẫn lỗi thì kiểm `make prod-ps`, `make prod-logs`. |
| Lỡ công bố, xóa nhầm | Sau buổi demo khôi phục bằng bản sao lưu đã tạo ở mục 1: `make prod-restore` (xem [Triển khai và sao lưu](trien-khai-va-sao-luu.md)). |
