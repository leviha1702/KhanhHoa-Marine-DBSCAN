# Hệ thống phân cụm vùng biển theo nhiệt độ và độ mặn bằng DBSCAN cải tiến trên mạng lưới ô lưới – thử nghiệm tại vùng biển Khánh Hòa

Repo chính của đề tài thực tập (23/11/2026 - 10/01/2027): tài liệu, nghiên cứu, thuật toán, dữ liệu và kết quả thực nghiệm. Mã nguồn ứng dụng nằm ở 3 repo riêng (bên dưới).

Đề tài phân cụm các ô lưới biển 1/12° theo nhiệt độ và độ mặn bề mặt (Copernicus GLORYS12V1, 2020-2024) bằng 3 biến thể DBSCAN tự cài đặt: DBSCAN nền, DBSCAN có thông tin không gian và **DBSCAN cải tiến chỉ mở rộng cụm qua mạng lưới các ô biển kề nhau**, để mỗi cụm là một vùng nước liền mạch. Kết quả được đánh giá (Silhouette, Davies-Bouldin, tỷ lệ nhiễu, số mảnh không gian, ARI theo tháng), so sánh và công bố trên bản đồ web. Hệ thống dùng được cho nhiều vùng; Khánh Hòa là vùng thử nghiệm.

## Nội dung

| Thư mục | Nội dung | Trạng thái |
|---|---|---|
| [`docs/`](docs/README.md) | Nghiệp vụ, PRD, kiến trúc, roadmap, thiết kế | Có |
| [`data/`](data/README.md) | Dữ liệu Copernicus GLORYS12V1 vùng Khánh Hòa (NetCDF + CSV) | Có |
| [`scripts/`](scripts/) | Script nghiên cứu (NetCDF → CSV) | Có |
| Thuật toán, kết quả thực nghiệm | Bổ sung khi có lần chạy và số đo (theo [roadmap](docs/03-san-pham/roadmap.md)) | Chưa có |

Tài liệu nên đọc trước:

- [Tài liệu nghiệp vụ](docs/03-san-pham/nghiep-vu-phan-cum-bien-khanh-hoa.md) - 43 chức năng, quy trình, DFD, ERD, yêu cầu phi chức năng
- [Architecture](docs/02-ky-thuat/architecture.md) - kiến trúc đã chốt
- [Roadmap](docs/03-san-pham/roadmap.md) - các đợt phát triển Đ0-Đ13

## Repo mã nguồn

| Repo | Vai trò |
|---|---|
| [KhanhHoa-Marine-DBSCAN-Backend](https://github.com/leviha1702/KhanhHoa-Marine-DBSCAN-Backend) | Laravel 13 API, 3 thuật toán DBSCAN (PHP), worker, script Python tính chỉ số |
| [KhanhHoa-Marine-DBSCAN-Frontend](https://github.com/leviha1702/KhanhHoa-Marine-DBSCAN-Frontend) | React + Leaflet + Chart.js |
| [KhanhHoa-Marine-DBSCAN-INfra](https://github.com/leviha1702/KhanhHoa-Marine-DBSCAN-INfra) | Docker compose, Nginx, MinIO, sao lưu |

## Nguồn dữ liệu

E.U. Copernicus Marine Service Information, GLORYS12V1 (`GLOBAL_MULTIYEAR_PHY_001_030`), https://doi.org/10.48670/moi-00021.
