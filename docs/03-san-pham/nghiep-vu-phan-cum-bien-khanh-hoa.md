# Phân tích chức năng: Hệ thống phân cụm vùng biển theo nhiệt độ và độ mặn bằng DBSCAN cải tiến trên mạng lưới ô lưới – thử nghiệm tại vùng biển Khánh Hòa

> **Thay đổi so với bản .docx gốc**
>
> 1. **Giữ PHP (Laravel) làm công nghệ chính** như bản gốc: API, nghiệp vụ và cả 3 thuật toán DBSCAN đều viết bằng PHP. CSDL dùng **MySQL 8** như bản gốc. Phần còn lại lấy theo quy trình: Redis (hàng đợi Laravel Queue), MinIO, React, Nginx, Docker. Python chỉ làm 2 việc phụ trợ: tải/đọc NetCDF và tính chỉ số đánh giá. Công nghệ chốt chính thức ở Bước 07 (`/build`).
> 2. Thêm **F1.7 Đặt lại mật khẩu**, **F1.8 Gửi phản hồi / báo lỗi**, **F1.9 Quản lý phản hồi**, **F1.10 Thông báo trong ứng dụng**, **F4.9 Quản lý mẫu cấu hình**. Tổng số chức năng: 38 → 43.
> 3. Làm rõ kênh thông báo của F4.6 (dùng F1.10).
> 4. Thêm **mục 10 – Yêu cầu phi chức năng** (khối lượng dữ liệu, hiệu năng, bảo mật, trình duyệt) làm mục tiêu cho Bước 12–14.
> 5. Các hình sơ đồ giữ từ bản gốc. Sơ đồ BFD, use case (chưa có 5 chức năng mới) và sơ đồ tuần tự (chưa có hàng đợi) cần vẽ lại theo mục 9 mới.
> 6. **Theo góp ý của người hướng dẫn (02/12/2026):** đổi tên đề tài cho bao quát (hệ thống dùng được cho nhiều vùng biển, Khánh Hòa là vùng thử nghiệm); thêm phần **Mở đầu** (bối cảnh, mục tiêu, phạm vi, ứng dụng thực tế); làm rõ dữ liệu, mạng lưới, lần chạy và bản công bố gắn theo vùng (F2.1, F4.1, F4.8, F6.1); bổ sung biện pháp giữ hiệu năng khi chạy hàng loạt và so sánh (F4.6, F5.2–F5.4, F6.7, mục 10.2).
> 7. **Đồng bộ với bản trên Google Drive (03/12/2026):** cập nhật DFD mức 1 (6 tiến trình, 6 kho), thêm mục 8.3 DFD mức 2, cập nhật mục 9 (đã có hàng đợi), thay 10.1 và 10.2 bằng số liệu đã kiểm tra trên dữ liệu thật, thêm mục 11 ERD. Các hình sơ đồ vẫn nằm trong bản Drive.

## Mở đầu

### Bối cảnh

Nhiệt độ và độ mặn nước biển bề mặt thay đổi theo không gian và theo mùa, tạo thành các vùng nước có đặc trưng khác nhau. Biết được ranh giới và sự dịch chuyển của các vùng nước này giúp ích cho khai thác và nuôi trồng thủy sản, quản lý môi trường biển và nghiên cứu hải dương. Dữ liệu tái phân tích như GLORYS12V1 của Copernicus Marine Service cung cấp miễn phí các biến nhiệt độ, độ mặn và dòng chảy theo lưới đều 1/12°, đủ để phân vùng tự động bằng thuật toán phân cụm.

DBSCAN phù hợp với bài toán này vì không cần biết trước số cụm và tách được điểm nhiễu. Tuy vậy, DBSCAN gốc chỉ xét khoảng cách trong không gian đặc trưng, nên có thể gộp hai ô ở hai phía đất liền hoặc tạo cụm rời rạc. Đề tài đề xuất DBSCAN cải tiến chỉ mở rộng cụm qua mạng lưới các ô biển kề nhau, để cụm vừa đồng nhất về nhiệt độ, độ mặn vừa liền khối trên biển.

### Mục tiêu hệ thống

1. Xây dựng hệ thống web thu thập, tiền xử lý và lưu trữ dữ liệu nhiệt độ, độ mặn, dòng chảy cho **bất kỳ vùng biển nào** khai báo theo khung tọa độ (F2).
2. Cài đặt và so sánh 3 phương pháp: DBSCAN nền, DBSCAN có thông tin không gian và DBSCAN cải tiến trên mạng lưới ô lưới (F3, F4).
3. Đánh giá kết quả bằng chỉ số định lượng (Silhouette, Davies–Bouldin, tỷ lệ nhiễu, tính liên tục không gian, độ ổn định theo thời gian) để chứng minh mức cải thiện của phương pháp đề xuất (F5).
4. Trực quan hóa kết quả trên bản đồ tương tác và công bố cho người không chuyên xem, không cần đăng nhập (F6).
5. Thử nghiệm trên vùng biển Khánh Hòa, dữ liệu theo tháng giai đoạn 01/2020–12/2024.

### Phạm vi

- **Không gian:** hệ thống quản lý được nhiều vùng nghiên cứu (F2.1). Mỗi vùng có dữ liệu, mạng lưới, lần chạy và kết quả công bố riêng; thêm vùng mới chỉ cần khai báo khung tọa độ và tải dữ liệu, không sửa mã. Vùng thử nghiệm của đề tài là vùng biển Khánh Hòa.
- **Thời gian:** dữ liệu trung bình tháng; thử nghiệm 60 tháng (01/2020–12/2024), có thể mở rộng.
- **Dữ liệu:** tầng mặt của GLORYS12V1 gồm nhiệt độ (thetao), độ mặn (so) và dòng chảy (uo, vo).
- **Ngoài phạm vi:** dự báo nhiệt độ, độ mặn trong tương lai; dữ liệu thời gian thực; ứng dụng di động riêng; các tầng sâu.

### Ứng dụng thực tế

Kết quả phân cụm là thông tin tham khảo, không thay thế bản tin dự báo hay quan trắc chính thức. Các hướng sử dụng:

- **Khai thác thủy sản:** ranh giới giữa các cụm là nơi nhiệt độ, độ mặn thay đổi nhanh. Các vùng này thường được xem xét khi tìm ngư trường, nên bản đồ cụm theo tháng có thể làm tư liệu tham khảo cho nghiên cứu ngư trường.
- **Nuôi trồng thủy sản:** so sánh đặc trưng nhiệt độ, độ mặn của các cụm qua các mùa để tham khảo khi chọn hoặc theo dõi khu vực nuôi.
- **Quản lý môi trường và bảo tồn biển:** phát hiện tháng có cấu trúc vùng nước thay đổi mạnh (F5.4) để chú ý theo dõi; hỗ trợ chọn vị trí đặt điểm quan trắc đại diện cho từng vùng nước.
- **Nghiên cứu và giảng dạy:** quan sát biến động theo mùa gió và các hiện tượng như nước trồi ven bờ; bộ dữ liệu, kết quả và chỉ số có thể tái lập để đối chiếu với các phương pháp khác.
- **Mở rộng cho vùng biển khác:** cùng quy trình áp dụng cho vùng khác chỉ bằng thao tác khai báo vùng và tải dữ liệu (F2.1, F2.2).

## 1. Tổng quan hệ thống và các tác nhân

Hệ thống gồm 6 nhóm chức năng với 43 chức năng con, phục vụ 3 tác nhân người dùng và 2 tác nhân hệ thống. Kiến trúc dự kiến (chốt ở Bước 07) gồm các khối, tất cả chạy bằng Docker:

| Khối | Công nghệ | Vai trò |
|---|---|---|
| Web công khai + Web nghiên cứu/quản trị | React + Leaflet.js (biểu đồ: thư viện chart cho React) | Bản đồ, cấu hình chạy, so sánh, quản trị. Người xem dùng phần công khai, không cần đăng nhập |
| Landing (tùy chọn) | Next.js | Chỉ làm nếu cần trang giới thiệu đề tài có SEO. Không làm Mobile/Desktop |
| Backend chính | **PHP 8.3 + Laravel 11** (Laravel Sanctum, Laravel Queue, Swagger qua l5-swagger) | Xác thực, phân quyền, quản lý dữ liệu, tiền xử lý, sinh mạng lưới, **cài đặt 3 thuật toán DBSCAN (DbscanService)**, trả GeoJSON/JSON |
| Bộ xử lý phụ trợ (Python) | Python: copernicusmarine, xarray/netCDF4, scikit-learn | Chỉ 2 việc: tải NetCDF → CSV (F2.2) và tính Silhouette, Davies–Bouldin (F5.1). Laravel gọi qua job trong hàng đợi |
| Cơ sở dữ liệu | **MySQL 8** (InnoDB, utf8mb4) | Ô lưới, số đo theo tháng, mạng lưới, lần chạy, nhãn cụm, chỉ số |
| Hàng đợi, cache | Redis | Driver của Laravel Queue (chạy thuật toán nền, chạy hàng loạt), tiến độ lô, cache GeoJSON bản đồ đã công bố |
| Lưu trữ tệp | MinIO (Laravel Storage, driver S3) | File NetCDF gốc, CSV, báo cáo xuất ra (CSV/Excel/PNG/PDF), ảnh phản hồi |
| Proxy | Nginx | HTTPS, định tuyến web/API |

Nguyên tắc:

- Thuật toán DBSCAN (F4.3–F4.5) là đóng góp chính của đề tài nên **tự cài bằng PHP** trong `DbscanService`, không gọi thư viện có sẵn.
- Dùng scikit-learn (Python) làm **thước đo đối chiếu**: kết quả DBSCAN nền viết bằng PHP phải khớp với `sklearn.cluster.DBSCAN` trên cùng dữ liệu (xem 10.4). Đây là bằng chứng thuật toán cài đúng.
- Thuật toán chạy trong job của Laravel Queue (Redis), không chạy trong request web, để không bị timeout và không làm chậm trang công khai.
- Tọa độ lưu bằng `DECIMAL(9,6)` (vĩ độ, kinh độ) kèm chỉ số hàng/cột (i, j) của ô lưới; lọc vùng bằng điều kiện min–max, không cần kiểu dữ liệu không gian. GeoJSON cho bản đồ do Laravel dựng từ tâm ô và bước lưới 1/12°.
- Đánh chỉ mục cho các truy vấn chính: số đo theo (ô, tháng) là khóa duy nhất; cạnh theo (nút đầu, nút cuối); nhãn cụm theo (lần chạy, ô).
- Ghi nhãn cụm và số đo theo lô (insert nhiều dòng một lần, trong transaction) để nhập dữ liệu và lưu kết quả nhanh.

| Tác nhân                  | Loại                        | Mô tả                                                     | Mục đích sử dụng                                                          |
|---------------------------|-----------------------------|-----------------------------------------------------------|---------------------------------------------------------------------------|
| Người xem (Khách)         | Người dùng, không đăng nhập | Sinh viên, giảng viên, người quan tâm đến môi trường biển | Xem bản đồ nhiệt độ, độ mặn và kết quả phân cụm đã được công bố           |
| Nhà nghiên cứu            | Người dùng, có đăng nhập    | Người thực hiện đề tài, giảng viên hướng dẫn              | Cấu hình tham số, chạy thuật toán, đánh giá và so sánh, xuất báo cáo      |
| Quản trị viên             | Người dùng, có đăng nhập    | Người quản lý hệ thống và dữ liệu                         | Nhập dữ liệu, xây dựng mạng lưới, quản lý tài khoản, công bố kết quả      |
| Bộ xử lý dữ liệu (Python) | Hệ thống nội bộ             | Script Python chạy trong container riêng, được job Laravel gọi | Tải/đọc NetCDF, chuyển sang CSV, tính chỉ số Silhouette và Davies–Bouldin |
| Copernicus Marine Service | Hệ thống bên ngoài          | Nguồn dữ liệu GLORYS12V1                                  | Cung cấp dữ liệu thetao, so, uo, vo dạng NetCDF                           |

Quy ước mã chức năng: **Fx.y**, trong đó x là nhóm chức năng, y là chức năng con. Mã này dùng thống nhất trong danh sách, sơ đồ và phần phân tích quy trình.

## 2. Danh sách chức năng chi tiết

43 chức năng chia thành 6 nhóm. Nhóm F4 (Phân cụm) và F5 (Đánh giá) là phần nghiên cứu cốt lõi; các nhóm còn lại phục vụ dữ liệu đầu vào và hiển thị kết quả.

### F1. Quản lý tài khoản và hệ thống

| Mã   | Chức năng            | Mô tả                                                                  | Tác nhân                      |
|------|----------------------|------------------------------------------------------------------------|-------------------------------|
| F1.1 | Đăng nhập            | Xác thực bằng email và mật khẩu, tạo phiên làm việc theo vai trò       | Nhà nghiên cứu, Quản trị viên |
| F1.2 | Đăng xuất            | Kết thúc phiên, xóa session                                            | Nhà nghiên cứu, Quản trị viên |
| F1.3 | Đổi mật khẩu         | Đổi mật khẩu của chính mình, kiểm tra mật khẩu cũ                      | Nhà nghiên cứu, Quản trị viên |
| F1.4 | Quản lý tài khoản    | Thêm, sửa, khóa, mở khóa, xóa mềm, khôi phục tài khoản người dùng      | Quản trị viên                 |
| F1.5 | Phân quyền           | Gán vai trò Nhà nghiên cứu hoặc Quản trị viên cho tài khoản            | Quản trị viên                 |
| F1.6 | Xem nhật ký hệ thống | Tra cứu lịch sử thao tác: ai nhập dữ liệu, ai chạy thuật toán, lúc nào | Quản trị viên                 |
| F1.7 | Đặt lại mật khẩu *(mới)* | Quản trị viên cấp mật khẩu tạm cho người quên mật khẩu; bắt buộc đổi ở lần đăng nhập kế tiếp | Quản trị viên |
| F1.8 | Gửi phản hồi / báo lỗi *(mới)* | Gửi mô tả lỗi hoặc góp ý, kèm ảnh chụp và trang đang xem | Tất cả |
| F1.9 | Quản lý phản hồi *(mới)* | Xem, phân loại, đổi trạng thái phản hồi; chuyển lỗi cần xử lý vào roadmap | Quản trị viên |
| F1.10 | Thông báo trong ứng dụng *(mới)* | Biểu tượng chuông: lô chạy xong, lần chạy lỗi, phản hồi được xử lý | Nhà nghiên cứu, Quản trị viên |

### F2. Quản lý dữ liệu

| Mã   | Chức năng                 | Mô tả                                                                                              | Tác nhân                                   |
|------|---------------------------|----------------------------------------------------------------------------------------------------|--------------------------------------------|
| F2.1 | Quản lý vùng nghiên cứu   | Khai báo vùng theo kinh độ, vĩ độ (min–max), tên vùng, mô tả                                       | Quản trị viên                              |
| F2.2 | Tải dữ liệu từ Copernicus | Sinh lệnh hoặc chạy script tải NetCDF theo vùng, thời gian, biến (thetao, so, uo, vo), tầng mặt    | Quản trị viên, Bộ xử lý Python, Copernicus |
| F2.3 | Nhập dữ liệu vào CSDL     | Tải lên file CSV do Python xuất, kiểm tra cấu trúc cột, ghi vào bảng ô lưới                        | Quản trị viên                              |
| F2.4 | Tiền xử lý dữ liệu        | Loại ô đất liền và giá trị NaN, chọn tầng mặt, chuẩn hóa nhiệt độ và độ mặn (z-score hoặc min–max) | Quản trị viên, Bộ xử lý Python             |
| F2.5 | Xem và thống kê dữ liệu   | Bảng dữ liệu có lọc theo tháng; số ô hợp lệ, min, max, trung bình, độ lệch chuẩn của từng biến     | Nhà nghiên cứu, Quản trị viên              |
| F2.6 | Quản lý phiên bản dữ liệu | Ghi nhận nguồn, ngày tải, phiên bản GLORYS; xóa hoặc thay thế một đợt dữ liệu                      | Quản trị viên                              |

### F3. Xây dựng mạng lưới ô lưới biển

| Mã   | Chức năng                 | Mô tả                                                                                     | Tác nhân                      |
|------|---------------------------|-------------------------------------------------------------------------------------------|-------------------------------|
| F3.1 | Sinh nút                  | Mỗi ô biển hợp lệ thành một nút, lưu chỉ số hàng, cột, tọa độ                             | Quản trị viên                 |
| F3.2 | Sinh cạnh                 | Nối các ô biển kề nhau theo kiểu lân cận 4 hoặc 8 hướng; không nối qua ô đất liền         | Quản trị viên                 |
| F3.3 | Tính trọng số cạnh        | Trọng số từ chênh lệch nhiệt độ, độ mặn và (tùy chọn) mức đồng hướng của dòng chảy uo, vo | Quản trị viên                 |
| F3.4 | Xem mạng lưới trên bản đồ | Vẽ nút và cạnh, độ đậm cạnh theo trọng số; thống kê số nút, số cạnh, bậc trung bình       | Nhà nghiên cứu, Quản trị viên |

### F4. Phân cụm

| Mã   | Chức năng                           | Mô tả                                                                                        | Tác nhân       |
|------|-------------------------------------|----------------------------------------------------------------------------------------------|----------------|
| F4.1 | Cấu hình tham số                    | Chọn vùng, tháng, thuật toán, ε, MinPts, trọng số không gian / nhiệt độ / độ mặn / mạng            | Nhà nghiên cứu |
| F4.2 | Gợi ý tham số                       | Vẽ đồ thị k-distance, đề xuất ε tại điểm gãy và MinPts theo số chiều dữ liệu                 | Nhà nghiên cứu |
| F4.3 | Chạy DBSCAN nền                     | DBSCAN trên (nhiệt độ, độ mặn) đã chuẩn hóa, khoảng cách Euclidean                           | Nhà nghiên cứu |
| F4.4 | Chạy DBSCAN có thông tin không gian | DBSCAN trên (nhiệt độ, độ mặn, kinh độ, vĩ độ) có trọng số                                   | Nhà nghiên cứu |
| F4.5 | Chạy DBSCAN cải tiến                | Vùng lân cận xác định trên mạng lưới: chỉ xét ô có cạnh nối và khoảng cách kết hợp nhỏ hơn ε | Nhà nghiên cứu |
| F4.6 | Chạy hàng loạt nhiều tháng          | Chạy một cấu hình cho một dải tháng (ví dụ 01/2020–12/2024), xử lý nền qua hàng đợi          | Nhà nghiên cứu |
| F4.7 | Quản lý lịch sử lần chạy            | Danh sách lần chạy với tham số, thời gian, trạng thái; xem lại, chạy lại, xóa                | Nhà nghiên cứu |
| F4.8 | Công bố kết quả                     | Chọn lần chạy để hiển thị công khai cho Người xem                                            | Quản trị viên  |
| F4.9 | Quản lý mẫu cấu hình *(mới)*        | Xem, đổi tên, sửa, xóa các mẫu cấu hình đã lưu ở F4.1                                        | Nhà nghiên cứu |

### F5. Đánh giá và so sánh

| Mã   | Chức năng                          | Mô tả                                                                                                                     | Tác nhân                        |
|------|------------------------------------|---------------------------------------------------------------------------------------------------------------------------|---------------------------------|
| F5.1 | Tính chỉ số đánh giá               | Silhouette, Davies–Bouldin (không tính điểm nhiễu), tỷ lệ nhiễu, số cụm, thời gian chạy, bộ nhớ, tính liên tục không gian | Nhà nghiên cứu, Bộ xử lý Python |
| F5.2 | Bảng so sánh phương pháp           | Đặt 3 phương pháp (F4.3, F4.4, F4.5) cạnh nhau theo từng chỉ số, tô nổi giá trị tốt nhất                                  | Nhà nghiên cứu, Người xem       |
| F5.3 | Biểu đồ so sánh                    | Biểu đồ cột theo chỉ số, biểu đồ đường theo tháng                                                                         | Nhà nghiên cứu, Người xem       |
| F5.4 | Đánh giá độ ổn định theo thời gian | So sánh kết quả hai tháng liên tiếp bằng chỉ số ARI, phát hiện tháng có thay đổi lớn                                      | Nhà nghiên cứu                  |
| F5.5 | Xuất báo cáo                       | Xuất bảng chỉ số ra CSV/Excel, ảnh bản đồ ra PNG, báo cáo tổng hợp ra PDF                                                 | Nhà nghiên cứu                  |

### F6. Trực quan hóa và tra cứu

| Mã   | Chức năng                    | Mô tả                                                                                   | Tác nhân |
|------|------------------------------|-----------------------------------------------------------------------------------------|----------|
| F6.1 | Hiển thị vùng nghiên cứu     | Khung vùng biển và lưới ô trên nền bản đồ OpenStreetMap                                 | Tất cả   |
| F6.2 | Bản đồ nhiệt độ và độ mặn    | Tô màu từng ô theo giá trị, có chú giải thang màu, chuyển đổi giữa hai biến             | Tất cả   |
| F6.3 | Bản đồ cụm                   | Tô màu ô theo cụm, ô nhiễu màu xám                                                      | Tất cả   |
| F6.4 | Xem chi tiết ô lưới          | Nhấp vào ô để xem tọa độ, nhiệt độ, độ mặn, dòng chảy, cụm                              | Tất cả   |
| F6.5 | Xem thông tin cụm            | Số ô, diện tích xấp xỉ, nhiệt độ và độ mặn trung bình, min, max của cụm                 | Tất cả   |
| F6.6 | Xem theo thời gian           | Thanh trượt chọn tháng, nút phát tự động qua các tháng                                  | Tất cả   |
| F6.7 | So sánh song song hai bản đồ | Hai bản đồ cạnh nhau, đồng bộ thu phóng, ví dụ DBSCAN nền bên trái và cải tiến bên phải | Tất cả   |
| F6.8 | Hiển thị vector dòng chảy    | Mũi tên hướng và độ lớn dòng chảy từ uo, vo trên mỗi ô                                  | Tất cả   |
| F6.9 | Biểu đồ T–S                  | Biểu đồ tán xạ nhiệt độ – độ mặn, mỗi điểm là một ô, tô màu theo cụm                    | Tất cả   |

"Tất cả" nghĩa là Người xem (chỉ với kết quả đã công bố), Nhà nghiên cứu và Quản trị viên (với mọi lần chạy).

## 3. Sơ đồ phân rã chức năng (BFD)

<img src="./media/image1.png" style="width:6in;height:4.79464in" alt="Sơ đồ phân rã chức năng · 6 nhóm, 38 chức năng" />

Sơ đồ phân rã chức năng · 6 nhóm, 38 chức năng

> **Cần vẽ lại:** sơ đồ phía trên là bản gốc 38 chức năng, chưa có F1.7–F1.10 và F4.9.

Sơ đồ đọc từ trên xuống: hệ thống chia thành 6 nhóm, mỗi nhóm gồm các chức năng lá có mã tương ứng với mục 2. Ô được tô màu (F4.5) là phần cải tiến thuật toán, đóng góp chính của đề tài.

## 4. Sơ đồ use case tổng quát

<img src="./media/image2.png" style="width:6in;height:5.77678in" alt="Sơ đồ use case tổng quát · 5 tác nhân, 15 use case" />

Sơ đồ use case tổng quát · 5 tác nhân, 15 use case

> **Cần vẽ lại:** sơ đồ phía trên cần bổ sung use case Gửi phản hồi (mọi tác nhân người dùng), Đặt lại mật khẩu, Quản lý phản hồi (Quản trị viên), Quản lý mẫu cấu hình (Nhà nghiên cứu).

Tác nhân người dùng ở bên trái, tác nhân hệ thống ở bên phải. Nhà nghiên cứu và Quản trị viên cũng dùng được hai use case của Người xem (không vẽ để sơ đồ đỡ rối); mũi tên nét đứt «include» là bước luôn được gọi kèm.

## 5. Phân tích quy trình nghiệp vụ từng chức năng

Mỗi chức năng được đặc tả theo mẫu use case: tác nhân, tiền điều kiện, luồng chính, ngoại lệ và kết quả. Các quy trình quan trọng nhất với đề tài là F2.2–F2.4 (chuẩn bị dữ liệu), F3.1–F3.3 (xây mạng) và F4.5 (DBSCAN cải tiến).

### 5.1. Nhóm F1 – Quản lý tài khoản và hệ thống

#### F1.1 Đăng nhập

- **Tác nhân:** Nhà nghiên cứu, Quản trị viên.

- **Tiền điều kiện:** Tài khoản đã được tạo và đang hoạt động.

- **Luồng chính:**

  1.  Người dùng mở trang đăng nhập, nhập email và mật khẩu.

  2.  Hệ thống kiểm tra email tồn tại và so khớp mật khẩu với bản băm (bcrypt).

  3.  Hệ thống kiểm tra trạng thái tài khoản.

  4.  Hệ thống tạo phiên, ghi nhật ký và chuyển trang theo vai trò: Quản trị viên đến trang quản trị, Nhà nghiên cứu đến trang phân cụm.

- **Ngoại lệ:** Sai email hoặc mật khẩu thì báo lỗi chung, không nói rõ sai trường nào. Sai 5 lần liên tiếp thì tạm khóa 15 phút. Tài khoản bị khóa thì yêu cầu liên hệ Quản trị viên.

- **Kết quả:** Người dùng có phiên làm việc với quyền theo vai trò.

#### F1.2 Đăng xuất

- **Tác nhân:** Nhà nghiên cứu, Quản trị viên.

- **Luồng chính:** Người dùng nhấn Đăng xuất; hệ thống hủy phiên, ghi nhật ký và chuyển về trang bản đồ công khai.

- **Kết quả:** Phiên bị hủy, người dùng trở thành Người xem.

#### F1.3 Đổi mật khẩu

- **Tác nhân:** Nhà nghiên cứu, Quản trị viên.

- **Tiền điều kiện:** Đã đăng nhập.

- **Luồng chính:**

  1.  Người dùng nhập mật khẩu cũ, mật khẩu mới và xác nhận.

  2.  Hệ thống kiểm tra mật khẩu cũ đúng, mật khẩu mới từ 8 ký tự, hai lần nhập khớp nhau.

  3.  Hệ thống lưu bản băm mới, hủy các phiên khác và yêu cầu đăng nhập lại.

- **Ngoại lệ:** Mật khẩu cũ sai, mật khẩu mới quá ngắn hoặc xác nhận không khớp thì báo lỗi tại ô tương ứng.

#### F1.4 Quản lý tài khoản

- **Tác nhân:** Quản trị viên.

- **Luồng chính:**

  1.  Quản trị viên mở danh sách tài khoản (tìm theo tên, email, vai trò, trạng thái).

  2.  Thêm: nhập họ tên, email, vai trò, mật khẩu tạm; hệ thống kiểm tra email chưa tồn tại rồi lưu.

  3.  Sửa: cập nhật họ tên, email.

  4.  Khóa hoặc mở khóa: đổi trạng thái; tài khoản bị khóa bị hủy phiên đang mở.

  5.  Xóa (xóa mềm): Quản trị viên xác nhận; hệ thống ghi thời điểm xóa, ẩn tài khoản khỏi danh sách, hủy mọi phiên; tài khoản không đăng nhập được nữa.

  6.  Khôi phục: ở bộ lọc Đã xóa, Quản trị viên khôi phục tài khoản; vai trò và trạng thái khóa giữ như trước khi xóa.

- **Ngoại lệ:** Email trùng thì từ chối, kể cả email của tài khoản đã xóa (hệ thống gợi ý khôi phục tài khoản đó). Quản trị viên không được tự khóa hoặc tự xóa chính mình. Không khóa hoặc xóa quản trị viên đang hoạt động cuối cùng.

- **Ghi chú:** Không xóa cứng tài khoản, chỉ xóa mềm, để giữ lịch sử: lần chạy, lô, bản công bố, nhật ký, phản hồi vẫn hiện người thực hiện. Khóa là tạm chặn đăng nhập, tài khoản vẫn hiện trong danh sách; xóa mềm là ngừng dùng hẳn, ẩn khỏi danh sách nhưng khôi phục được. (Bổ sung xóa mềm 2026-12-19, mã N10.)

#### F1.5 Phân quyền

- **Tác nhân:** Quản trị viên.

- **Luồng chính:** Chọn tài khoản, chọn vai trò mới, lưu; quyền mới có hiệu lực từ yêu cầu kế tiếp của tài khoản đó.

- **Ngoại lệ:** Hệ thống luôn phải còn ít nhất một Quản trị viên đang hoạt động.

#### F1.6 Xem nhật ký hệ thống

- **Tác nhân:** Quản trị viên.

- **Luồng chính:** Lọc theo người dùng, loại thao tác, khoảng thời gian; hệ thống hiển thị bảng gồm thời điểm, người thực hiện, thao tác, đối tượng, kết quả.

- **Kết quả:** Truy vết được ai nhập dữ liệu, ai chạy hoặc công bố kết quả.

#### F1.7 Đặt lại mật khẩu *(mới)*

- **Tác nhân:** Quản trị viên.

- **Tiền điều kiện:** Người dùng báo quên mật khẩu (qua F1.8 hoặc liên hệ trực tiếp); trang đăng nhập có dòng hướng dẫn "Quên mật khẩu? Liên hệ Quản trị viên".

- **Luồng chính:**

  1.  Quản trị viên mở tài khoản cần đặt lại trong danh sách F1.4, nhấn Đặt lại mật khẩu.
  2.  Hệ thống sinh mật khẩu tạm ngẫu nhiên, hiển thị một lần để Quản trị viên chuyển cho người dùng.
  3.  Hệ thống hủy mọi phiên đang mở của tài khoản đó, đánh dấu "bắt buộc đổi mật khẩu" và ghi nhật ký.
  4.  Ở lần đăng nhập kế tiếp, người dùng bị chuyển thẳng tới F1.3 và chỉ dùng được hệ thống sau khi đổi.

- **Ngoại lệ:** Quản trị viên đặt lại mật khẩu của chính mình thì dùng F1.3. Tài khoản đang khóa vẫn đặt lại được nhưng vẫn giữ trạng thái khóa.

- **Ghi chú:** Không gửi email ở phiên bản đầu để không phụ thuộc máy chủ mail. Có thể bổ sung đặt lại qua email ở phiên bản sau (Bước 19).

#### F1.8 Gửi phản hồi / báo lỗi *(mới)*

- **Tác nhân:** Tất cả (Người xem không cần đăng nhập).

- **Luồng chính:**

  1.  Người dùng nhấn nút Phản hồi cố định ở góc màn hình.
  2.  Chọn loại (Lỗi, Góp ý, Câu hỏi), nhập mô tả, tùy chọn đính kèm ảnh chụp (tối đa 3 ảnh, mỗi ảnh ≤ 5 MB) và email liên hệ.
  3.  Hệ thống tự ghi kèm đường dẫn trang, trình duyệt, thời điểm và tài khoản (nếu đã đăng nhập).
  4.  Ảnh lưu vào MinIO; phản hồi lưu với trạng thái "Mới" và báo cho Quản trị viên qua F1.10.

- **Ngoại lệ:** Chặn gửi quá 5 phản hồi mỗi giờ từ cùng một địa chỉ IP. Tệp không phải ảnh hoặc quá dung lượng thì từ chối.

- **Kết quả:** Có kênh thu nhận lỗi thật từ người dùng, phục vụ Bước 18.

#### F1.9 Quản lý phản hồi *(mới)*

- **Tác nhân:** Quản trị viên.

- **Luồng chính:** Lọc phản hồi theo loại, trạng thái, thời gian; xem chi tiết và ảnh; đổi trạng thái Mới → Đang xử lý → Đã xử lý / Không xử lý, ghi chú; đánh dấu "Đưa vào roadmap" cho lỗi cần sửa ở đợt sau.

- **Kết quả:** Mọi phản hồi đều có trạng thái và người phụ trách.

#### F1.10 Thông báo trong ứng dụng *(mới)*

- **Tác nhân:** Nhà nghiên cứu, Quản trị viên.

- **Luồng chính:** Hệ thống tạo thông báo khi lô chạy hàng loạt xong (F4.6), một lần chạy lỗi (F4.3–F4.5), có phản hồi mới (F1.8, cho Quản trị viên). Biểu tượng chuông hiển thị số chưa đọc; nhấn vào thông báo thì mở đúng trang liên quan và đánh dấu đã đọc.

- **Ghi chú:** Ở phiên bản đầu, giao diện hỏi lại số thông báo mới định kỳ (khoảng 30 giây); không cần WebSocket.

### 5.2. Nhóm F2 – Quản lý dữ liệu

#### F2.1 Quản lý vùng nghiên cứu

- **Tác nhân:** Quản trị viên.

- **Luồng chính:**

  1.  Nhập tên vùng, vĩ độ min–max, kinh độ min–max, mô tả.

  2.  Hệ thống kiểm tra min nhỏ hơn max và tọa độ nằm trong giới hạn hợp lệ.

  3.  Hệ thống vẽ khung vùng lên bản đồ để Quản trị viên xác nhận, rồi lưu.

- **Ngoại lệ:** Vùng đã có dữ liệu thì không cho sửa tọa độ, chỉ sửa tên và mô tả.

- **Kết quả:** Một vùng nghiên cứu mới. Dữ liệu (F2), mạng lưới (F3), lần chạy (F4) và bản công bố đều gắn với vùng, nên các vùng không ảnh hưởng nhau và thêm vùng không cần sửa mã.

#### F2.2 Tải dữ liệu từ Copernicus

- **Tác nhân:** Quản trị viên (khởi động), Bộ xử lý Python (thực hiện), Copernicus Marine Service (cung cấp).

- **Tiền điều kiện:** Đã có vùng nghiên cứu; máy chạy script đã đăng nhập Copernicus (copernicusmarine login).

- **Luồng chính:**

  1.  Quản trị viên chọn vùng, khoảng thời gian (ví dụ 01/2020–12/2024), các biến thetao, so, uo, vo và dữ liệu theo tháng.

  2.  Hệ thống sinh lệnh copernicusmarine subset với bộ dữ liệu cmems_mod_glo_phy_my_0.083deg_P1M-m, tầng mặt.

  3.  Bộ xử lý Python gửi yêu cầu, Copernicus trả về file NetCDF.

  4.  Python kiểm tra file đọc được và đủ 4 biến.

  5.  Python chuyển sang CSV với các cột lat, lon, time, depth, thetao, so, uo, vo.

  6.  Hệ thống ghi nhận đợt tải: ngày tải, phiên bản sản phẩm, dung lượng.

- **Ngoại lệ:** Lỗi đăng nhập thì báo cần chạy lại lệnh login. Mất kết nối thì cho phép thử lại. Thiếu biến thì dừng và báo biến thiếu.

- **Ghi chú:** Script Python chạy trong container Docker trên máy chủ nên tải trực tiếp được; Laravel tạo job, job gọi script và theo dõi kết quả; thông tin đăng nhập Copernicus để trong biến môi trường, không lưu trong mã nguồn. File NetCDF gốc lưu vào MinIO. Vẫn giữ đường dự phòng: chạy script trên máy cá nhân rồi đưa CSV vào qua F2.3.

#### F2.3 Nhập dữ liệu vào CSDL

- **Tác nhân:** Quản trị viên.

- **Tiền điều kiện:** Có file CSV từ F2.2.

- **Luồng chính:**

  1.  Chọn vùng nghiên cứu, tải file CSV lên.

  2.  Hệ thống kiểm tra đủ cột, kiểu số, tọa độ nằm trong vùng.

  3.  Hệ thống hiển thị 20 dòng đầu và tổng số dòng để xem trước.

  4.  Quản trị viên xác nhận; hệ thống ghi vào bảng ô lưới và bảng số đo trong một giao dịch (transaction).

  5.  Hệ thống báo số dòng nhập thành công và số dòng bị bỏ qua.

- **Ngoại lệ:** Thiếu cột thì từ chối cả file. Dòng lỗi thì bỏ qua và liệt kê. Trùng cặp (ô, tháng) thì hỏi ghi đè hay bỏ qua.

#### F2.4 Tiền xử lý dữ liệu

- **Tác nhân:** Quản trị viên (khởi động), Bộ xử lý Python (thực hiện).

- **Tiền điều kiện:** Đợt dữ liệu đã nhập.

- **Luồng chính:**

  1.  Chọn đợt dữ liệu và phương pháp chuẩn hóa (z-score hoặc min–max; theo từng tháng hoặc toàn giai đoạn).

  2.  Giữ tầng mặt (độ sâu nhỏ nhất, khoảng 0,5 m).

  3.  Đánh dấu ô đất liền hoặc có giá trị rỗng là không hợp lệ.

  4.  Cảnh báo giá trị ngoài khoảng hợp lý (ngưỡng do Quản trị viên đặt).

  5.  Chuẩn hóa nhiệt độ, độ mặn; lưu giá trị chuẩn hóa cùng tham số (trung bình, độ lệch chuẩn).

  6.  Đổi trạng thái đợt thành "Đã xử lý".

- **Ngoại lệ:** Số ô hợp lệ quá ít thì cảnh báo và gợi ý mở rộng vùng.

- **Kết quả:** Dữ liệu sẵn sàng cho F3 và F4.

#### F2.5 Xem và thống kê dữ liệu

- **Tác nhân:** Nhà nghiên cứu, Quản trị viên.

- **Luồng chính:** Chọn vùng và tháng; hệ thống hiển thị bảng phân trang, thẻ thống kê (số ô hợp lệ, min, max, trung bình, độ lệch chuẩn) và biểu đồ phân bố của từng biến.

- **Kết quả:** Đánh giá được mức biến thiên dữ liệu trước khi phân cụm.

#### F2.6 Quản lý phiên bản dữ liệu

- **Tác nhân:** Quản trị viên.

- **Luồng chính:**

  1.  Xem danh sách đợt dữ liệu và thông tin nguồn.

  2.  Thay thế: nhập đợt mới, đợt cũ chuyển sang "Lưu trữ".

  3.  Xóa: hệ thống kiểm tra các lần chạy phụ thuộc, liệt kê và yêu cầu xác nhận.

- **Ngoại lệ:** Đợt có kết quả đã công bố thì không cho xóa cho đến khi hủy công bố.

### 5.3. Nhóm F3 – Xây dựng mạng lưới ô lưới biển

#### F3.1 Sinh nút

- **Tác nhân:** Quản trị viên.

- **Tiền điều kiện:** Dữ liệu đã tiền xử lý (F2.4).

- **Luồng chính:**

  1.  Chọn vùng nghiên cứu.

  2.  Hệ thống lấy các ô hợp lệ ở mọi tháng, để mạng cố định qua thời gian.

  3.  Tính chỉ số hàng i, cột j từ vĩ độ, kinh độ và bước lưới 1/12°.

  4.  Lưu vào bảng nút.

- **Kết quả:** Danh sách nút và tổng số nút.

#### F3.2 Sinh cạnh

- **Tác nhân:** Quản trị viên.

- **Tiền điều kiện:** Đã có nút (F3.1).

- **Luồng chính:**

  1.  Chọn kiểu lân cận 4 hướng hoặc 8 hướng.

  2.  Với mỗi nút (i, j), xét các ô kề (i±1, j±1).

  3.  Nếu ô kề là nút hợp lệ thì tạo cạnh, mỗi cặp lưu một lần.

  4.  Với lân cận 8 hướng, cạnh chéo chỉ tạo khi hai ô bên cạnh không đều là đất liền, tránh nối vắt qua mũi đất.

- **Ngoại lệ:** Nút cô lập (không có cạnh) được đánh dấu và báo số lượng.

- **Kết quả:** Danh sách cạnh và bậc của từng nút.

#### F3.3 Tính trọng số cạnh

- **Tác nhân:** Quản trị viên.

- **Tiền điều kiện:** Đã có cạnh (F3.2).

- **Luồng chính:**

  1.  Chọn tháng và các hệ số α, β, γ.

  2.  Với mỗi cạnh (i, j), tính chênh lệch nhiệt độ ΔT và độ mặn ΔS đã chuẩn hóa.

  3.  Nếu bật dòng chảy: tính góc θ giữa vector dòng chảy trung bình của hai ô và hướng cạnh.

  4.  Kết hợp thành trọng số theo công thức bên dưới và lưu theo tháng.

- **Kết quả:** Trọng số trong khoảng (0, 1+γ\]; càng lớn thì hai ô càng liên kết chặt.

w\_{ij} = \exp\left(-\alpha\\\Delta T\_{ij}^{2} - \beta\\\Delta S\_{ij}^{2}\right)\cdot\left(1 + \gamma\\\lvert\cos\theta\_{ij}\rvert\right)

Công thức này là đề xuất ban đầu; dạng cụ thể sẽ điều chỉnh sau thực nghiệm. Khi γ = 0, trọng số chỉ phụ thuộc nhiệt độ và độ mặn.

#### F3.4 Xem mạng lưới trên bản đồ

- **Tác nhân:** Nhà nghiên cứu, Quản trị viên.

- **Luồng chính:** Chọn vùng và tháng; hệ thống vẽ nút tại tâm ô, cạnh là đoạn thẳng có độ dày theo trọng số, kèm thống kê số nút, số cạnh, bậc trung bình, số nút cô lập.

- **Kết quả:** Kiểm tra trực quan mạng trước khi chạy F4.5.

### 5.4. Nhóm F4 – Phân cụm

#### F4.1 Cấu hình tham số

- **Tác nhân:** Nhà nghiên cứu.

- **Tiền điều kiện:** Đã đăng nhập; có dữ liệu đã xử lý.

- **Luồng chính:**

  1.  Chọn vùng, tháng (hoặc khoảng tháng) và thuật toán: DBSCAN nền, DBSCAN có không gian hoặc DBSCAN cải tiến.

  2.  Nhập ε, MinPts và các trọng số đặc trưng phù hợp với thuật toán đã chọn.

  3.  Hệ thống kiểm tra ε \> 0, MinPts là số nguyên từ 2, trọng số không âm.

  4.  Người dùng có thể lưu cấu hình thành mẫu để dùng lại.

- **Ngoại lệ:** Chọn DBSCAN cải tiến khi vùng chưa có mạng lưới thì báo cần thực hiện F3 trước.

- **Kết quả:** Cấu hình hợp lệ, sẵn sàng chạy F4.3, F4.4, F4.5 hoặc F4.6.

#### F4.2 Gợi ý tham số

- **Tác nhân:** Nhà nghiên cứu.

- **Luồng chính:**

  1.  Chọn tháng, thuật toán và giá trị k. Mặc định k = MinPts = 2 × số chiều đặc trưng (4 với 2 chiều, 8 với 4 chiều).

  2.  Hệ thống tính khoảng cách từ mỗi ô đến láng giềng thứ k, sắp xếp tăng dần và vẽ đồ thị k-distance.

  3.  Hệ thống tìm điểm gãy (khuỷu) của đường cong và đề xuất ε tại đó.

  4.  Nhà nghiên cứu chấp nhận (điền vào F4.1) hoặc tự chỉnh.

- **Kết quả:** Cặp ε, MinPts có căn cứ, dùng để viết phần lựa chọn tham số trong báo cáo.

#### F4.3 Chạy DBSCAN nền

- **Tác nhân:** Nhà nghiên cứu.

- **Tiền điều kiện:** Cấu hình hợp lệ (F4.1).

- **Luồng chính:**

  1.  Nhà nghiên cứu nhấn Chạy; hệ thống tạo bản ghi lần chạy với trạng thái "Đang chạy".

  2.  Hệ thống nạp vector (nhiệt độ, độ mặn) đã chuẩn hóa của các ô trong tháng.

  3.  Với mỗi ô chưa xét: tìm các ô có khoảng cách Euclidean ≤ ε.

  4.  Nếu số láng giềng ≥ MinPts thì ô là điểm lõi: tạo cụm mới và mở rộng bằng hàng đợi. Nếu không thì tạm gán là nhiễu.

  5.  Lưu nhãn cụm của từng ô, thời gian chạy và bộ nhớ đỉnh.

  6.  Đổi trạng thái thành "Hoàn thành" và tự động gọi F5.1.

- **Ngoại lệ:** Tất cả ô là nhiễu hoặc chỉ có 1 cụm thì vẫn lưu, cảnh báo và gợi ý dùng F4.2. Lỗi khi chạy thì đổi trạng thái thành "Lỗi" kèm thông báo.

- **Kết quả:** Một lần chạy với nhãn cụm cho mọi ô.

#### F4.4 Chạy DBSCAN có thông tin không gian

- **Tác nhân:** Nhà nghiên cứu.

- **Luồng chính:** Giống F4.3, nhưng mỗi ô là vector 4 chiều (nhiệt độ, độ mặn, vĩ độ, kinh độ) đã chuẩn hóa. Khoảng cách là Euclidean có trọng số theo F4.1.

- **Kết quả:** Phương pháp so sánh trung gian, cho biết phần cải thiện đến từ tọa độ hay từ cấu trúc mạng.

#### F4.5 Chạy DBSCAN cải tiến dựa trên mạng lưới

- **Tác nhân:** Nhà nghiên cứu.

- **Tiền điều kiện:** Mạng lưới đã xây dựng (F3.1–F3.3) cho vùng và tháng được chọn.

- **Luồng chính:**

  1.  Nhà nghiên cứu chọn DBSCAN cải tiến, nhập ε, MinPts, số bước tối đa h trên mạng và các trọng số; nhấn Chạy.

  2.  Với mỗi ô p, tập ứng viên là các ô đi được từ p qua tối đa h cạnh của mạng.

  3.  Với mỗi ứng viên q, tính khoảng cách kết hợp D(p, q) từ chênh lệch nhiệt độ, độ mặn, khoảng cách không gian và trọng số cạnh.

  4.  Vùng lân cận N(p) gồm các ứng viên có D(p, q) ≤ ε.

  5.  Tùy chọn ε thích nghi: ε của p được nhân với hệ số theo mật độ cục bộ trong không gian đặc trưng (k-distance của p so với trung vị).

  6.  Mở rộng cụm như DBSCAN nhưng chỉ lan qua cạnh của mạng, nên cụm luôn liền khối và không vượt qua đất liền.

  7.  Lưu nhãn, thời gian, bộ nhớ; gọi F5.1.

- **Ngoại lệ:** Chưa có mạng thì yêu cầu chạy F3. Nút cô lập luôn là nhiễu và được ghi chú riêng.

- **Kết quả:** Các cụm vừa tương đồng về nhiệt độ, độ mặn, vừa liên thông trên mạng lưới biển.

#### F4.6 Chạy hàng loạt nhiều tháng

- **Tác nhân:** Nhà nghiên cứu.

- **Luồng chính:**

  1.  Chọn cấu hình, khoảng tháng và một hoặc nhiều thuật toán.

  2.  Hệ thống tạo N job (số tháng × số thuật toán) và đưa vào Laravel Queue (driver Redis); queue worker của Laravel chạy lần lượt.

  3.  Tiến trình nền chạy lần lượt; trang tiến độ hiển thị số công việc đã xong trên N.

  4.  Xong toàn bộ thì tạo thông báo trong ứng dụng (F1.10) kèm số công việc thành công/lỗi và đường dẫn tới bảng so sánh.

- **Ngoại lệ:** Một tháng lỗi thì ghi lỗi tháng đó và tiếp tục tháng sau. Nhà nghiên cứu có thể hủy cả lô.

- **Giữ hiệu năng khi chạy hàng loạt** (chi tiết ở 10.2):

  1.  Job của lô vào **hàng đợi riêng** (`batch`), tách với lần chạy lẻ; số worker của hàng đợi này có giới hạn, chạy ở tiến trình riêng với web, để lô dài không làm chậm trang công khai và không chặn lần chạy lẻ.
  2.  Mỗi người dùng chỉ có **một lô đang chạy**; lô mới xếp hàng hoặc bị từ chối kèm thông báo.
  3.  Trước khi tạo job, hệ thống kiểm tra lần chạy đã có với **cùng vùng, tháng, thuật toán, tham số, phiên bản dữ liệu và phiên bản mã**; có rồi thì dùng lại kết quả, không chạy lại.
  4.  Dữ liệu dùng chung cho cả lô (danh sách láng giềng trên mạng lưới, trọng số cạnh) được tính một lần và dùng lại cho mọi tháng, không tính lại trong từng job.
  5.  Tiến độ lô lưu ở bộ đếm trong Redis; trang tiến độ hỏi định kỳ vài giây một lần và chỉ đọc bộ đếm này, không truy vấn MySQL.

#### F4.7 Quản lý lịch sử lần chạy

- **Tác nhân:** Nhà nghiên cứu.

- **Luồng chính:**

  1.  Xem danh sách lần chạy, lọc theo thuật toán, tháng, người chạy, trạng thái.

  2.  Xem chi tiết: tham số, chỉ số, bản đồ cụm.

  3.  Chạy lại: sao chép cấu hình vào F4.1 để chỉnh rồi chạy.

  4.  Ghi chú hoặc gắn nhãn (ví dụ "cấu hình tốt nhất").

  5.  Xóa lần chạy của chính mình.

- **Ngoại lệ:** Lần chạy đã công bố thì không xóa được.

#### F4.8 Công bố kết quả

- **Tác nhân:** Quản trị viên.

- **Tiền điều kiện:** Lần chạy ở trạng thái "Hoàn thành".

- **Luồng chính:**

  1.  Quản trị viên xem danh sách lần chạy hoàn thành, chọn một lần và xem trước.

  2.  Nhấn Công bố; kết quả xuất hiện trên trang công khai.

  3.  Có thể Hủy công bố để ẩn khỏi Người xem.

- **Ngoại lệ:** Mỗi bộ (vùng, thuật toán, tháng) chỉ có một bản công bố; công bố bản mới sẽ thay bản cũ sau khi xác nhận.

#### F4.9 Quản lý mẫu cấu hình *(mới)*

- **Tác nhân:** Nhà nghiên cứu.

- **Luồng chính:**

  1.  Xem danh sách mẫu của mình: tên, thuật toán, tham số, ngày tạo, số lần dùng.
  2.  Đổi tên hoặc sửa tham số (hệ thống kiểm tra như F4.1).
  3.  Nhấn Dùng mẫu thì điền sẵn vào F4.1.
  4.  Xóa mẫu không còn dùng.

- **Ngoại lệ:** Tên mẫu trùng trong cùng tài khoản thì từ chối. Xóa mẫu không ảnh hưởng các lần chạy đã dùng mẫu đó (lần chạy lưu bản sao tham số).

### 5.5. Nhóm F5 – Đánh giá và so sánh

#### F5.1 Tính chỉ số đánh giá

- **Tác nhân:** Bộ xử lý Python (tự động sau mỗi lần chạy), Nhà nghiên cứu (yêu cầu tính lại).

- **Luồng chính:**

  1.  Job Laravel xuất nhãn cụm và đặc trưng của lần chạy ra file JSON tạm rồi gọi script Python.

  2.  Python tính Silhouette và Davies–Bouldin trên các ô không phải nhiễu (dùng scikit-learn).

  3.  Python tính tỷ lệ nhiễu, số cụm và tính liên tục không gian (số mảnh liên thông trung bình của mỗi cụm trên mạng lưới; bằng 1 là liền khối hoàn toàn).

  4.  Python trả kết quả dạng JSON; Laravel lưu vào CSDL cùng thời gian chạy và bộ nhớ đỉnh (đo ở PHP).

- **Ngoại lệ:** Ít hơn 2 cụm thì Silhouette và Davies–Bouldin để trống, ghi "không xác định".

- **Kết quả:** Bộ chỉ số đầy đủ cho mỗi lần chạy.

#### F5.2 Bảng so sánh phương pháp

- **Tác nhân:** Nhà nghiên cứu, Người xem (chỉ kết quả đã công bố).

- **Luồng chính:** Chọn một tháng hoặc trung bình một khoảng tháng; hệ thống hiển thị bảng 3 cột phương pháp, mỗi hàng một chỉ số, ghi rõ chiều tốt (Silhouette càng cao càng tốt, Davies–Bouldin càng thấp càng tốt) và tô đậm giá trị tốt nhất.

- **Hiệu năng:** Bảng chỉ đọc chỉ số đã lưu ở F5.1, không chạy lại thuật toán hay gọi Python khi xem. Trung bình theo khoảng tháng tính bằng một truy vấn tổng hợp có chỉ mục theo (vùng, thuật toán, tháng). Kết quả của bản đã công bố được cache trong Redis và xóa cache khi công bố hoặc hủy công bố.

#### F5.3 Biểu đồ so sánh

- **Tác nhân:** Nhà nghiên cứu, Người xem.

- **Luồng chính:** Chọn chỉ số và khoảng tháng; hệ thống vẽ biểu đồ đường theo tháng (mỗi phương pháp một đường) và biểu đồ cột giá trị trung bình.

- **Hiệu năng:** Dùng chung nguồn dữ liệu với F5.2 (chỉ số đã lưu, có cache). Một lần gọi API trả đủ chuỗi giá trị của cả khoảng tháng cho các phương pháp, không gọi riêng từng tháng.

#### F5.4 Đánh giá độ ổn định theo thời gian

- **Tác nhân:** Nhà nghiên cứu.

- **Luồng chính:**

  1.  Chọn phương pháp và khoảng tháng.

  2.  Với mỗi cặp tháng liên tiếp, hệ thống tính chỉ số ARI giữa hai bộ nhãn trên cùng tập ô.

  3.  Vẽ ARI theo tháng và đánh dấu các tháng có ARI thấp để mở bản đồ xem.

- **Hiệu năng:** ARI giữa hai tháng liên tiếp được tính trong hàng đợi ngay sau khi có đủ kết quả hai tháng (ví dụ khi lô F4.6 xong) và lưu lại; mở trang chỉ đọc giá trị đã lưu. Khoảng tháng chưa có ARI thì hệ thống tạo job tính và báo tiến độ, không tính trong request.

- **Kết quả:** Biết cụm nào ổn định, tháng nào cấu trúc thay đổi mạnh; có thể đối chiếu với mùa gió.

#### F5.5 Xuất báo cáo

- **Tác nhân:** Nhà nghiên cứu.

- **Luồng chính:** Chọn nội dung (bảng chỉ số, bản đồ, biểu đồ) và định dạng (CSV, Excel, PNG, PDF); hệ thống tạo file và cho tải về. File PDF gồm cấu hình, bảng chỉ số, ảnh bản đồ và biểu đồ.

- **Kết quả:** Tài liệu đưa thẳng vào báo cáo thực tập.

### 5.6. Nhóm F6 – Trực quan hóa và tra cứu

Các chức năng F6 dùng chung một trang bản đồ (Leaflet.js). Người xem chỉ chọn được kết quả đã công bố; Nhà nghiên cứu và Quản trị viên chọn được mọi lần chạy.

#### F6.1 Hiển thị vùng nghiên cứu

- **Tác nhân:** Tất cả.

- **Luồng chính:** Mở trang bản đồ; hệ thống tải nền OpenStreetMap, vẽ khung vùng nghiên cứu, lưới ô (bật/tắt được) và thu phóng vừa vùng. Khi có nhiều vùng, người dùng chọn vùng trước (mặc định là vùng có kết quả công bố mới nhất); Người xem chỉ thấy vùng đã có kết quả công bố.

#### F6.2 Bản đồ nhiệt độ và độ mặn

- **Tác nhân:** Tất cả.

- **Luồng chính:**

  1.  Chọn biến (nhiệt độ hoặc độ mặn) và tháng.

  2.  Trình duyệt gọi API; máy chủ trả GeoJSON các ô kèm giá trị.

  3.  Tô màu từng ô theo thang màu riêng của mỗi biến, hiển thị chú giải có đơn vị (°C, PSU).

- **Ngoại lệ:** Ô không hợp lệ không được vẽ. Tháng chưa có dữ liệu thì báo "chưa có dữ liệu".

#### F6.3 Bản đồ cụm

- **Tác nhân:** Tất cả.

- **Luồng chính:**

  1.  Chọn thuật toán và tháng (Người xem) hoặc chọn một lần chạy cụ thể (Nhà nghiên cứu).

  2.  Hệ thống tô mỗi cụm một màu, ô nhiễu màu xám.

  3.  Chú giải liệt kê từng cụm với màu và số ô.

- **Ngoại lệ:** Người xem chọn cặp chưa công bố thì báo "chưa có kết quả công bố".

#### F6.4 Xem chi tiết ô lưới

- **Tác nhân:** Tất cả.

- **Luồng chính:** Nhấp vào một ô; hệ thống mở hộp thông tin gồm tọa độ tâm ô, nhiệt độ, độ mặn, uo, vo, tốc độ dòng chảy và cụm (nếu đang xem bản đồ cụm).

#### F6.5 Xem thông tin cụm

- **Tác nhân:** Tất cả.

- **Luồng chính:**

  1.  Nhấp vào một cụm trong chú giải hoặc trên bản đồ.

  2.  Hệ thống làm nổi các ô của cụm, làm mờ các ô khác.

  3.  Hiển thị bảng: số ô, diện tích xấp xỉ (khoảng 84 km² mỗi ô ở vĩ độ 12°N), nhiệt độ và độ mặn trung bình, min, max.

  4.  Sinh mô tả tự động so với trung bình vùng, ví dụ "nhiệt độ cao hơn, độ mặn thấp hơn trung bình".

#### F6.6 Xem theo thời gian

- **Tác nhân:** Tất cả.

- **Luồng chính:** Kéo thanh trượt tháng; hệ thống tải dữ liệu tháng mới và vẽ lại, giữ nguyên lớp và mức thu phóng. Nút Phát tự chuyển tháng mỗi giây; nút Dừng để dừng.

#### F6.7 So sánh song song hai bản đồ

- **Tác nhân:** Tất cả.

- **Luồng chính:**

  1.  Chọn nội dung bên trái và bên phải: hai thuật toán cùng tháng, hoặc một thuật toán ở hai tháng.

  2.  Hệ thống hiển thị hai bản đồ đồng bộ thu phóng và di chuyển.

  3.  Dưới mỗi bản đồ là tóm tắt chỉ số của lần chạy tương ứng.

- **Hiệu năng:** Hình học lưới ô của vùng không đổi nên chỉ tải một lần và dùng chung cho cả hai bản đồ. Mỗi bên chỉ tải thêm mảng nhãn cụm hoặc giá trị theo ô (nhẹ hơn nhiều so với GeoJSON đầy đủ). Hai yêu cầu chạy song song; cách này cũng dùng cho F6.6 khi chuyển tháng.

#### F6.8 Hiển thị vector dòng chảy

- **Tác nhân:** Tất cả.

- **Luồng chính:** Bật lớp Dòng chảy; hệ thống vẽ mũi tên tại tâm mỗi ô, hướng tính từ uo và vo, độ dài theo tốc độ. Khi thu nhỏ bản đồ, mũi tên được thưa bớt để không chồng lên nhau.

#### F6.9 Biểu đồ T–S

- **Tác nhân:** Tất cả.

- **Luồng chính:**

  1.  Chọn lần chạy (hoặc thuật toán và tháng).

  2.  Hệ thống vẽ biểu đồ tán xạ: trục ngang độ mặn, trục dọc nhiệt độ, mỗi điểm là một ô, tô màu theo cụm.

  3.  Nhấp một điểm thì ô tương ứng được làm nổi trên bản đồ.

- **Kết quả:** Thấy được các cụm tách nhau thế nào trong không gian nhiệt độ – độ mặn, bổ sung cho bản đồ không gian.

## 6. Sơ đồ hoạt động các quy trình chính

Hai sơ đồ dưới đây mô tả quy trình xuyên suốt cả hệ thống và quy trình bên trong thuật toán cải tiến.

### 6.1. Quy trình tổng thể từ dữ liệu đến kết quả công bố

<img src="./media/image3.png" style="width:6in;height:7.83036in" alt="Sơ đồ hoạt động tổng thể · 5 làn tác nhân" />

Sơ đồ hoạt động tổng thể · 5 làn tác nhân

Mỗi cột là một tác nhân. Nếu kết quả chưa hợp lý, Nhà nghiên cứu quay lại chọn tham số và chạy lại; chỉ khi kết quả ổn mới chuyển cho Quản trị viên công bố.

### 6.2. Thuật toán DBSCAN cải tiến (F4.5)

<img src="./media/image4.png" style="width:6in;height:6.95536in" alt="Sơ đồ hoạt động thuật toán F4.5" />

Sơ đồ hoạt động thuật toán F4.5

Hai bước được tô màu là chỗ khác với DBSCAN gốc: láng giềng chỉ được tìm trong các ô nối với p qua mạng lưới, và khoảng cách D kết hợp nhiệt độ, độ mặn, vị trí và trọng số cạnh. Các bước còn lại giữ nguyên như DBSCAN gốc.

## 7. Ma trận phân quyền tác nhân – chức năng

Người xem chỉ đọc kết quả đã công bố; Nhà nghiên cứu làm thí nghiệm; Quản trị viên lo dữ liệu, mạng lưới, tài khoản và quyết định công bố. Quyền này dùng trực tiếp để cấu hình middleware phân quyền của Laravel (Gate/Policy); giao diện React chỉ ẩn/hiện menu, kiểm tra quyền thật luôn nằm ở API.

| Mã               | Chức năng                                                           | Người xem    | Nhà nghiên cứu | Quản trị viên |
|------------------|---------------------------------------------------------------------|--------------|----------------|---------------|
| F1.1–F1.3        | Đăng nhập, đăng xuất, đổi mật khẩu                                  | —            | ✓              | ✓             |
| F1.4–F1.7, F1.9  | Quản lý tài khoản, phân quyền, nhật ký, đặt lại mật khẩu, quản lý phản hồi | — | — | ✓ |
| F1.8             | Gửi phản hồi / báo lỗi                                              | ✓            | ✓              | ✓             |
| F1.10            | Thông báo trong ứng dụng                                            | —            | ✓              | ✓             |
| F2.1–F2.4, F2.6  | Vùng nghiên cứu, tải, nhập, tiền xử lý, phiên bản dữ liệu           | —            | —              | ✓             |
| F2.5             | Xem và thống kê dữ liệu                                             | —            | ✓              | ✓             |
| F3.1–F3.3        | Sinh nút, sinh cạnh, tính trọng số                                  | —            | —              | ✓             |
| F3.4             | Xem mạng lưới                                                       | —            | ✓              | ✓             |
| F4.1–F4.7, F4.9  | Cấu hình, gợi ý tham số, chạy 3 thuật toán, chạy hàng loạt, lịch sử, mẫu cấu hình | — | ✓ | — |
| F4.8             | Công bố kết quả                                                     | —            | —              | ✓             |
| F5.1, F5.4, F5.5 | Tính chỉ số, độ ổn định, xuất báo cáo                               | —            | ✓              | —             |
| F5.2, F5.3       | Bảng và biểu đồ so sánh                                             | ✓ đã công bố | ✓              | ✓             |
| F6.1–F6.9        | Toàn bộ trực quan hóa và tra cứu                                    | ✓ đã công bố | ✓              | ✓             |

Nếu thực tập chỉ có một người vừa quản trị vừa nghiên cứu, có thể gộp hai vai trò này và giữ riêng Người xem.

## 8. Sơ đồ luồng dữ liệu (DFD)

DFD mô tả dữ liệu đi từ đâu, qua tiến trình nào và được lưu ở kho nào, không mô tả thứ tự thực hiện. Ký hiệu theo Gane–Sarson: hình chữ nhật là tác nhân ngoài, hình bo góc là tiến trình, hình hở một đầu là kho dữ liệu.

### 8.1. DFD mức ngữ cảnh (mức 0)

<img src="./media/image5.png" style="width:6in;height:3.5625in" alt="DFD mức ngữ cảnh · 1 tiến trình, 4 tác nhân" />

DFD mức ngữ cảnh · 1 tiến trình, 4 tác nhân

Toàn bộ hệ thống là một tiến trình duy nhất. Copernicus chỉ cung cấp dữ liệu thô; Quản trị viên đưa dữ liệu vào và quyết định công bố; Nhà nghiên cứu đưa tham số và nhận kết quả; Người xem chỉ nhận kết quả đã công bố.

### 8.2. DFD mức 1

DFD mức 1 · 6 tiến trình, 6 kho dữ liệu (hình nằm trong bản tài liệu trên Google Drive, chưa đưa vào repo)

| Tiến trình | Chức năng tương ứng | Đọc từ | Ghi vào |
|---|---|---|---|
| 1.0 Thu thập, tiền xử lý | F2.1–F2.6 | Copernicus, Quản trị viên | D1, Quản trị viên (thống kê) |
| 2.0 Xây dựng mạng lưới | F3.1–F3.4 | D1, Quản trị viên | D2 |
| 3.0 Phân cụm DBSCAN | F4.1–F4.7, F4.9 | D1, D2, D6, Nhà nghiên cứu | D3, D6 |
| 4.0 Đánh giá, so sánh | F5.1–F5.5 | D1, D3 | D3, Nhà nghiên cứu |
| 5.0 Trực quan hóa, công bố | F4.8, F6.1–F6.9 | D1, D3, Quản trị viên, Người xem | D3 (cờ công bố), Người xem |
| 6.0 Tài khoản, phản hồi | F1.1–F1.10 | D4, D5, cả 3 nhóm người dùng | D4, D5, cả 3 nhóm người dùng |

Kho D1 lưu vùng, phiên bản dữ liệu, ô lưới và số đo theo tháng; D2 lưu mạng lưới (nút, cạnh, trọng số); D3 lưu lần chạy, nhãn cụm và chỉ số; D4 lưu tài khoản và nhật ký; D5 lưu phản hồi và thông báo; D6 lưu mẫu cấu hình. Thông báo khi lô chạy xong (F4.6) cũng được ghi vào D5 nhưng không vẽ để sơ đồ dễ đọc.

### 8.3. DFD mức 2

Mỗi tiến trình ở mức 1 được tách thành các tiến trình con, đánh số theo tiến trình cha (1.1, 1.2…) và ghi mã chức năng ở dòng trên. Luồng vào, ra của mỗi sơ đồ khớp với tiến trình cha ở mức 1 (nguyên tắc cân bằng). Kho bắt đầu bằng chữ T là kho cục bộ, chỉ dùng bên trong một tiến trình nên không xuất hiện ở mức 1. Các hình nằm trong bản tài liệu trên Google Drive.

| Tiến trình cha | Số tiến trình con | Ghi chú |
|---|---|---|
| 1.0 Thu thập, tiền xử lý | 6, 1 kho cục bộ | Tệp NetCDF gốc và CSV nằm trong MinIO (kho T1). Tiền xử lý (1.4) đọc số đo thô từ D1, loại ô đất liền và giá trị thiếu rồi ghi lại số đo sạch; phiên bản dữ liệu (1.6) chỉ tạo được sau bước này. |
| 2.0 Xây dựng mạng lưới | 4 | Mỗi ô biển hợp lệ thành một nút, cạnh nối các ô kề nhau theo 4 hướng trong bán kính h, trọng số tính từ tọa độ hai ô. Quản trị viên xem lại mạng (2.4) trước khi cho chạy phân cụm. |
| 3.0 Phân cụm DBSCAN | 5, hàng đợi là kho cục bộ | Cấu hình hợp lệ không chạy ngay mà thành một job trong hàng đợi Redis (kho cục bộ T2). Tiến trình 3.4 là phần cải tiến của đề tài: đọc T, S từ D1 và mạng lưới từ D2, ghi nhãn cụm vào D3. |
| 4.0 Đánh giá, so sánh | 4 | Tiến trình 4.1 gửi nhãn cụm cùng giá trị T, S cho script Python để tính Silhouette, Davies–Bouldin và tính liên tục không gian, rồi ghi chỉ số vào D3. Các tiến trình còn lại chỉ đọc D3. |
| 5.0 Trực quan hóa, công bố | 4 | Chỉ lần chạy được Quản trị viên duyệt (5.1) mới có cờ công bố; mọi bản đồ cho Người xem chỉ đọc những lần chạy này. |
| 6.0 Tài khoản, phản hồi | 6 | Nhật ký thao tác do mọi tiến trình ghi vào D4; tiến trình 6.3 chỉ đọc ra cho Quản trị viên. Phản hồi mới tạo thông báo cho Quản trị viên, lô chạy xong tạo thông báo cho Nhà nghiên cứu. |

## 9. Sơ đồ tuần tự

Sơ đồ tuần tự mô tả chức năng F4.5 Chạy DBSCAN cải tiến theo thứ tự thời gian, từ trên xuống. Mũi tên nét liền là lời gọi, nét đứt là kết quả trả về. Thuật toán chạy trong job của hàng đợi, không chạy trong request web.

Sơ đồ tuần tự F4.5 · 7 thành phần, 20 thông điệp, có hàng đợi (hình nằm trong bản tài liệu trên Google Drive, chưa đưa vào repo)

| Thành phần | Công nghệ | Vai trò |
|---|---|---|
| Giao diện web | React + Leaflet.js | Nhận tham số, hiển thị tiến độ, bản đồ và chỉ số |
| RunController | Laravel Controller + FormRequest | Kiểm tra quyền và đầu vào, kiểm tra vùng đã có mạng lưới, tạo lần chạy "Đang chạy", đẩy RunDbscanJob vào hàng đợi, trả mã lần chạy |
| Hàng đợi | Laravel Queue + Redis | Giữ job, queue worker lấy ra chạy, lưu tiến độ |
| DbscanService | Lớp PHP (trong RunDbscanJob) | Nạp dữ liệu và mạng lưới, chạy DBSCAN cải tiến, ghi nhãn cụm |
| Python | Script scikit-learn | Tính Silhouette, Davies–Bouldin, tỷ lệ nhiễu, tính liên tục (F5.1) |
| MySQL 8 | Cơ sở dữ liệu | Lưu ô lưới, mạng lưới, lần chạy, nhãn và chỉ số |

Luồng tóm tắt: giao diện gửi tham số → RunController kiểm tra, tạo lần chạy, đẩy RunDbscanJob vào hàng đợi, trả mã lần chạy ngay → giao diện hỏi trạng thái định kỳ → queue worker chạy job: DbscanService đọc dữ liệu và mạng lưới từ CSDL, chạy thuật toán (khung **loop**, chi tiết ở mục 6.2), ghi nhãn → gọi Python tính chỉ số → lưu chỉ số, đổi trạng thái "Hoàn thành" hoặc "Lỗi" → giao diện tải bản đồ cụm. Khung **alt**: vùng chưa có mạng lưới thì RunController từ chối ngay, không tạo job. Chạy hàng loạt (F4.6) dùng đúng luồng này, mỗi (tháng, thuật toán) là một công việc trong hàng đợi.

## 10. Yêu cầu phi chức năng *(mới)*

Các con số dưới đây là **mục tiêu đề xuất**, dùng làm tiêu chí cho Bước 12 (kiểm thử), Bước 13 (bảo mật) và Bước 14 (đo hiệu năng). Cần xác nhận lại với giảng viên hướng dẫn và điều chỉnh sau khi có dữ liệu thật.

### 10.1. Khối lượng dữ liệu

Số liệu đã được kiểm tra trên dữ liệu thật tải về (vùng 10,5–13,5°N, 108,8–111,5°E).

| Hạng mục | Giá trị | Ghi chú |
|---|---|---|
| Độ phân giải lưới | 1/12° (≈ 9,2 km ở 12°N) | GLORYS12V1 |
| Số ô biển hợp lệ | 1.076 ô (trên lưới 37 × 33 = 1.221 ô) | Đã kiểm tra |
| Số tháng | 60 (01/2020–12/2024) | Có thể mở rộng |
| Số bản ghi số đo | 64.560 dòng | 1.076 ô × 60 tháng; rất nhẹ với MySQL |
| Số lần chạy cho một lô đầy đủ | 180 | 60 tháng × 3 thuật toán (F4.6) |
| Số nhãn cụm của một lô đầy đủ | 193.680 | 180 lần chạy × 1.076 ô |

### 10.2. Hiệu năng

| Chỉ số | Mục tiêu |
|---|---|
| Một lần chạy DBSCAN bằng PHP (một tháng, 1.076 ô) | ≤ 10 giây, kể cả gọi Python tính chỉ số |
| Lô 180 lần chạy | ≤ 20 phút, không làm chậm trang công khai |
| API trả GeoJSON bản đồ một tháng | p95 ≤ 500 ms (kết quả đã công bố được cache trong Redis) |
| Các API còn lại | p95 ≤ 300 ms, tỷ lệ lỗi 5xx < 1% |
| Trang bản đồ công khai | LCP ≤ 2,5 s, CLS ≤ 0,1, INP ≤ 200 ms |
| Chuyển tháng bằng thanh trượt (F6.6) | Vẽ lại ≤ 1 giây |
| Trang so sánh (F5.2–F5.4) | ≤ 1 giây, chỉ đọc chỉ số đã lưu |
| Ghi nhãn một lần chạy (1.076 dòng) | ≤ 0,5 giây (ghi gộp) |
| Trang công khai và trang so sánh trong lúc lô 180 lần chạy đang chạy | p95 tăng không quá 20% so với lúc không có lô |

Những chỗ dễ làm chậm hệ thống và biện pháp tương ứng:

| # | Vấn đề | Biện pháp |
|---|---|---|
| 1 | Chạy thuật toán ngay trong request web, quá thời gian chờ | Đưa vào hàng đợi Redis (F4.5, F4.6) |
| 2 | Lô chiếm hết worker, chặn lần chạy đơn lẻ | Hàng đợi riêng cho lô, giới hạn 1–2 worker |
| 3 | Nhiều lô chạy chồng lên nhau | Mỗi người dùng chỉ một lô đang chạy |
| 4 | Chạy lại cấu hình đã có | Dùng lại lần chạy trùng tham số |
| 5 | Tính lại láng giềng, trọng số cạnh cho từng tháng | Tính một lần cho cả lô |
| 6 | Ghi nhãn từng dòng một | Ghi gộp 500–1.000 dòng mỗi câu lệnh |
| 7 | Mỗi lần chạy gọi Python riêng, tốn thời gian nạp thư viện | Gom nhiều lần chạy vào một tệp JSON, gọi Python một lần |
| 8 | Trang tiến độ truy vấn CSDL liên tục | Đọc bộ đếm trong Redis |
| 9 | Trang so sánh tính lại chỉ số và ARI | Chỉ đọc chỉ số đã lưu; ARI tính trong hàng đợi (F5.4) |
| 10 | Bản đồ tải lại hình lưới ô mỗi lần | Tải hình lưới một lần, sau đó chỉ tải mảng giá trị theo ô (F6.7) |
| 11 | Trang công khai truy vấn lặp lại cùng một kết quả | Cache GeoJSON đã công bố trong Redis; chỉ mục (month, method, is_published) |

Bước 14 (kiểm thử hiệu năng) phải có kịch bản: chạy lô 180 lần chạy, đồng thời mở liên tục trang công khai và trang so sánh; đo thời gian hoàn thành lô và độ trễ p95 của hai trang, so với các mục tiêu ở bảng trên.

### 10.3. Bảo mật

- Mật khẩu băm bằng bcrypt; khóa tạm 15 phút sau 5 lần đăng nhập sai (F1.1).
- Kiểm tra quyền ở API cho mọi chức năng theo ma trận mục 7; Người xem chỉ đọc được kết quả đã công bố.
- Tệp tải lên (CSV ở F2.3, ảnh ở F1.8) kiểm tra loại, dung lượng (CSV ≤ 50 MB) và lưu trong MinIO, không chạy được.
- Thông tin đăng nhập Copernicus, CSDL, MinIO để trong biến môi trường, không đưa lên Git.
- Toàn bộ truy cập qua HTTPS; ghi nhật ký (F1.6) cho đăng nhập, nhập/xóa dữ liệu, chạy và công bố.

### 10.4. Tính đúng và tái lập kết quả

- Kết quả DBSCAN nền (F4.3) và DBSCAN có không gian (F4.4) cài bằng PHP phải khớp với `sklearn.cluster.DBSCAN` trên cùng dữ liệu và tham số (cho phép khác thứ tự đánh số cụm; điểm biên nằm giữa hai cụm có thể khác). Viết test tự động cho việc đối chiếu này.
- Mỗi lần chạy lưu đủ tham số, phiên bản dữ liệu (F2.6) và phiên bản mã thuật toán để chạy lại ra cùng kết quả.

### 10.5. Sử dụng và tương thích

- Giao diện tiếng Việt; đơn vị °C, PSU, m/s.
- Trình duyệt: Chrome, Edge, Firefox bản mới nhất. Ưu tiên màn hình máy tính (≥ 1280 px); trang bản đồ công khai dùng được trên máy tính bảng và điện thoại (xem, chưa cần cấu hình chạy).
- Sao lưu CSDL hằng ngày; khôi phục thử thành công trước khi công bố bản chính thức (Bước 17).

## 11. Mô hình dữ liệu (ERD)

Mô hình dữ liệu đi từ mức khái niệm (thực thể và quan hệ), qua mức logic (bảng, khóa chính, khóa ngoại) tới mức vật lý (kiểu dữ liệu MySQL 8, ràng buộc). Ba hình ERD (khái niệm: 13 thực thể, 17 quan hệ; logic và vật lý: 14 bảng) nằm trong bản tài liệu trên Google Drive; bảng dưới chép lại nội dung mức vật lý.

| Kho DFD | Bảng |
|---|---|
| D1 Dữ liệu ô lưới | regions, dataset_versions, cells, observations |
| D2 Mạng lưới | grid_networks, grid_edges |
| D3 Kết quả phân cụm | run_batches, clustering_runs, cluster_labels |
| D4 Người dùng | users, audit_logs |
| D5 Phản hồi, thông báo | feedbacks, notifications |
| D6 Mẫu cấu hình | config_templates |

### 11.1. Mức khái niệm

Lần chạy và Ô lưới có quan hệ nhiều–nhiều: một lần chạy gán nhãn cho mọi ô, một ô có nhãn ở nhiều lần chạy; nhãn cụm là thuộc tính của chính quan hệ này. Mỗi cạnh nối đúng hai ô nên quan hệ "nối" xuất hiện hai lần ở mức logic.

### 11.2. Mức logic

Quan hệ nhiều–nhiều ở trên tách thành bảng `cluster_labels` với khóa chính ghép (run_id, cell_id). Bảng `feedbacks` có hai khóa ngoại tới `users`: người gửi (`user_id`, để trống khi Người xem không đăng nhập) và người xử lý (`handled_by`). Bảng `clustering_runs` giữ cả tham số lẫn chỉ số đánh giá của một lần chạy; `network_id` chỉ có giá trị với DBSCAN cải tiến.

### 11.3. Mức vật lý

Kiểu dữ liệu MySQL 8: tọa độ `DECIMAL(9,6)`, tháng `CHAR(7)`, chỉ số `DOUBLE`; cột `id` là `BIGINT UNSIGNED` tự tăng. Khóa ngoại in nghiêng trong hình được ghi là *(FK)*.

| Bảng | Cột (kiểu) |
|---|---|
| `users` | id, name VARCHAR(100), email VARCHAR(191), password VARCHAR(255), role ENUM, is_active BOOLEAN, locked_until TIMESTAMP, deleted_at TIMESTAMP NULL *(xóa mềm F1.4, N10)* |
| `regions` | id, name VARCHAR(100), lat_min, lat_max, lon_min, lon_max DECIMAL(9,6) |
| `dataset_versions` | id, region_id *(FK)*, code VARCHAR(20), period_from CHAR(7), period_to CHAR(7), file_path VARCHAR(255), is_active BOOLEAN |
| `cells` | id, region_id *(FK)*, row SMALLINT, col SMALLINT, latitude DECIMAL(9,6), longitude DECIMAL(9,6) |
| `observations` | id, cell_id *(FK)*, dataset_version_id *(FK)*, time CHAR(7), thetao FLOAT, so FLOAT, uo FLOAT NULL, vo FLOAT NULL |
| `grid_networks` | id, region_id *(FK)*, h TINYINT, connectivity TINYINT, node_count INT, edge_count INT |
| `grid_edges` | id, network_id *(FK)*, from_cell_id *(FK)*, to_cell_id *(FK)*, distance DOUBLE |
| `run_batches` | id, user_id *(FK)*, total_runs INT, done_runs INT, status ENUM |
| `clustering_runs` | id, user_id *(FK)*, batch_id *(FK)* NULL, dataset_version_id *(FK)*, network_id *(FK)* NULL, method ENUM, month CHAR(7), eps DOUBLE, min_pts INT, w_t DOUBLE, w_s DOUBLE, w_x DOUBLE, status ENUM, n_clusters INT, noise_ratio DOUBLE, silhouette DOUBLE NULL, davies_bouldin DOUBLE NULL, spatial_fragments DOUBLE, ari_prev_month DOUBLE NULL, runtime_ms INT, is_published BOOLEAN |
| `cluster_labels` | run_id *(FK, PK)*, cell_id *(FK, PK)*, label INT (-1 = nhiễu) |
| `config_templates` | id, user_id *(FK)*, name VARCHAR(100), method ENUM, params JSON |
| `notifications` | id, user_id *(FK)*, type VARCHAR(50), title VARCHAR(255), link VARCHAR(255), read_at TIMESTAMP |
| `feedbacks` | id, user_id *(FK)* NULL, handled_by *(FK)* NULL, type ENUM, content TEXT, image_path VARCHAR(255), status ENUM, created_at TIMESTAMP |
| `audit_logs` | id, user_id *(FK)*, action VARCHAR(50), target_type VARCHAR(50), target_id BIGINT, created_at TIMESTAMP |

Ràng buộc và chỉ mục cần tạo thêm trong migration:

| Bảng | Ràng buộc, chỉ mục | Lý do |
|---|---|---|
| users | UNIQUE (email) | Đăng nhập bằng email |
| cells | UNIQUE (region_id, row, col) | Mỗi ô lưới chỉ có một bản ghi |
| observations | UNIQUE (dataset_version_id, cell_id, time) | Không nhập trùng một tháng của một ô |
| grid_edges | UNIQUE (network_id, from_cell_id, to_cell_id) | Không trùng cạnh |
| clustering_runs | INDEX (month, method, is_published) | Trang bản đồ công khai lọc theo ba cột này |
| clustering_runs | INDEX (dataset_version_id, method, month) | Tìm nhanh lần chạy trùng tham số để dùng lại (F4.6) |
| clustering_runs | Mỗi bộ (vùng, method, month) chỉ một dòng is_published = 1, kiểm tra trong transaction khi công bố | F4.8; vùng lấy qua dataset_version_id |
| cluster_labels | PRIMARY KEY (run_id, cell_id) | Mỗi ô một nhãn trong một lần chạy |
| notifications | INDEX (user_id, read_at) | Đếm thông báo chưa đọc cho biểu tượng chuông |

Khóa ngoại tới bảng con thuần dữ liệu (observations, grid_edges, cluster_labels) dùng ON DELETE CASCADE; các cột được để trống (clustering_runs.batch_id, clustering_runs.network_id, feedbacks.user_id, feedbacks.handled_by) dùng ON DELETE SET NULL. Cột created_at, updated_at mà Laravel tự thêm không vẽ hết để sơ đồ gọn. Với dữ liệu thật, observations có 64.560 dòng và cluster_labels thêm 193.680 dòng cho mỗi lô 180 lần chạy.
