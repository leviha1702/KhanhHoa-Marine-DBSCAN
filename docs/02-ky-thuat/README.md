# 02 - Kỹ thuật

Công nghệ, kiến trúc, mô hình dữ liệu, API, kế hoạch build.

- [Architecture](architecture.md) (`docs/02-ky-thuat/architecture.md`) - Kiến trúc 27 mục: module, công nghệ, dữ liệu theo ERD, API, luồng, triển khai, khoảng trống G1-G7; đã chốt 2026-12-04, đồng bộ code Đợt 1 ngày 2026-12-07.
- [Công nghệ đã chốt](cong-nghe-da-chot.md) (`docs/02-ky-thuat/cong-nghe-da-chot.md`) - Bảng công nghệ kèm lý do, chia 3 repo, đối chiếu với các luồng quan trọng và mục tiêu hiệu năng 10.2, rủi ro.
- [Kế hoạch kỹ thuật](ke-hoach-ky-thuat.md) (`docs/02-ky-thuat/ke-hoach-ky-thuat.md`) - Kiến trúc tổng quan, cấu trúc thư mục, dịch vụ Docker, mô hình dữ liệu theo ERD và phần bổ sung, khóa Redis, MinIO, API dự kiến.
- [Kế hoạch build 7 tuần](ke-hoach-build.md) (`docs/02-ky-thuat/ke-hoach-build.md`) - Phase 0-5 theo tuần với task S/M/L, cổng nghiệm thu và handoff prompt.
- [Kiểm thử Đợt 1](kiem-thu-dot-1.md) (`docs/02-ky-thuat/kiem-thu-dot-1.md`) - Kết quả đạt/chưa đạt từng chức năng Đợt 1, 3 vòng test-sửa-test, hiệu năng, bảo mật, toàn vẹn dữ liệu và phục hồi.
- [Kiểm tra kết nối và tích hợp Đợt 1](kiem-tra-tich-hop-dot-1.md) (`docs/02-ky-thuat/kiem-tra-tich-hop-dot-1.md`) - Chuẩn bị DBeaver, Redis Insight, Swagger, Playwright; đối chiếu UI → API → MySQL/Redis/MinIO từng luồng, lỗi đã sửa và còn mở, ma trận luồng, kế hoạch 3 vòng kiểm thử tiếp.
- [Kiểm thử 7 tầng vòng 1](2026-12-18-kiem-thu-7-tang-vong-1.md) (`docs/02-ky-thuat/2026-12-18-kiem-thu-7-tang-vong-1.md`) - Bước 12 vòng 1: 5 agent song song + chạy riêng tải/ZAP/restore/chaos; 24 lỗi BUG-R1-xx, cổng đạt/không đạt, nghi vấn, chưa kiểm.
- [Kiểm thử 7 tầng vòng 2](2026-12-20-kiem-thu-7-tang-vong-2.md) (`docs/02-ky-thuat/2026-12-20-kiem-thu-7-tang-vong-2.md`) - Bước 12 vòng 2: kiểm lại 24 lỗi vòng 1 (20 hết, 4 một phần), 24 lỗi mới BUG-R2-xx (1 Cao), cổng, nghi vấn, việc cần chốt.
- [Kiểm thử 7 tầng vòng 3](2026-12-21-kiem-thu-7-tang-vong-3.md) (`docs/02-ky-thuat/2026-12-21-kiem-thu-7-tang-vong-3.md`) - Bước 12 vòng 3: kiểm lại lỗi vòng 2, 20 lỗi mới BUG-R3-xx (15 đã sửa), cổng đạt trừ Lighthouse mobile 2 trang và heap-10, kết luận và đề xuất.
- [DBSCAN từng bước](dbscan-minh-hoa.html) (`docs/02-ky-thuat/dbscan-minh-hoa.html`) - Trang HTML tương tác để học DBSCAN: lưới ô biển minh họa, chỉnh ε, MinPts, Δ, chạy từng bước 3 biến thể F4.3-F4.5, tô sáng dòng code tương ứng trong `DbscanService::cluster()`, đồ thị k-distance và 6 thí nghiệm dựng sẵn.
