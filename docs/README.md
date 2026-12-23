# Tài liệu dự án KhanhHoa-Marine-DBSCAN

Index gốc của `docs/`. Chỉ liệt kê các nhóm đang có tài liệu; nhóm mới được thêm khi có tài liệu đầu tiên (theo `.claude/rules/docs-placement.md`).

## Nhóm tài liệu

- [02 - Kỹ thuật](02-ky-thuat/README.md) (`docs/02-ky-thuat/`) - Công nghệ, kiến trúc, mô hình dữ liệu, API, kế hoạch build.
  - [Architecture](02-ky-thuat/architecture.md) (`docs/02-ky-thuat/architecture.md`) - Kiến trúc mục tiêu, đã chốt 2026-12-04.
  - [Công nghệ đã chốt](02-ky-thuat/cong-nghe-da-chot.md) (`docs/02-ky-thuat/cong-nghe-da-chot.md`) - Công nghệ kèm lý do, đối chiếu luồng và hiệu năng.
  - [Kế hoạch kỹ thuật](02-ky-thuat/ke-hoach-ky-thuat.md) (`docs/02-ky-thuat/ke-hoach-ky-thuat.md`) - Kiến trúc, dữ liệu, API dự kiến.
  - [Kế hoạch build 7 tuần](02-ky-thuat/ke-hoach-build.md) (`docs/02-ky-thuat/ke-hoach-build.md`) - Các phase build và handoff prompt.
- [03 - Sản phẩm](03-san-pham/README.md) (`docs/03-san-pham/`) - Nghiệp vụ, đặc tả chức năng, yêu cầu.
  - [Roadmap](03-san-pham/roadmap.md) (`docs/03-san-pham/roadmap.md`) - Các đợt phát triển và tiến độ.
  - [Đối chiếu chức năng](03-san-pham/doi-chieu-chuc-nang.md) (`docs/03-san-pham/doi-chieu-chuc-nang.md`) - Chức năng → màn hình → API → đợt.
  - [PRD](03-san-pham/prd.md) (`docs/03-san-pham/prd.md`) - Yêu cầu sản phẩm, ưu tiên, màn hình, tiêu chí nghiệm thu.
  - [Phân tích chức năng: Hệ thống phân cụm vùng biển bằng DBSCAN cải tiến – thử nghiệm tại Khánh Hòa](03-san-pham/nghiep-vu-phan-cum-bien-khanh-hoa.md) (`docs/03-san-pham/nghiep-vu-phan-cum-bien-khanh-hoa.md`) - Tài liệu nghiệp vụ: mở đầu (mục tiêu, phạm vi, ứng dụng), 5 tác nhân, 43 chức năng (F1-F6), quy trình, phân quyền, DFD và yêu cầu phi chức năng.
- [04 - Vận hành](04-van-hanh/README.md) (`docs/04-van-hanh/`) - Triển khai, sao lưu, khôi phục, theo dõi.
  - [Triển khai và sao lưu](04-van-hanh/trien-khai-va-sao-luu.md) (`docs/04-van-hanh/trien-khai-va-sao-luu.md`) - Bản Prod bằng docker compose, quản trị viên đầu tiên, sao lưu hằng ngày, khôi phục, theo dõi hàng đợi.
  - [Kịch bản demo](04-van-hanh/kich-ban-demo.md) (`docs/04-van-hanh/kich-ban-demo.md`) - Demo 15 phút trên Prod: chuẩn bị, số liệu, từng bước cho 3 vai, hỏi đáp, sự cố.
- [06 - Design](06-design/README.md) (`docs/06-design/`) - Design token, thành phần giao diện, sơ đồ.
  - [DESIGN.md](06-design/DESIGN.md) (`docs/06-design/DESIGN.md`) - Bộ design token đo từ Copernicus Marine Service, màu chính riêng `#0E7490`.
  - [Design preview](06-design/design-preview.html) (`docs/06-design/design-preview.html`) - Trang HTML xem nhanh các token và thành phần.
- [99 - Ghi chú](99-ghi-chu/README.md) (`docs/99-ghi-chu/`) - Ghi chú nhanh, theo dõi tiến độ.
  - [Tiến độ dự án](99-ghi-chu/tien-do-project.md) (`docs/99-ghi-chu/tien-do-project.md`) - Trạng thái 20 bước của quy trình.
