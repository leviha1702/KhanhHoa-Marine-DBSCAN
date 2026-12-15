# Triển khai và sao lưu

> Cập nhật: 2026-12-15 · Áp dụng cho repo INfra `docker-compose.prod.yml` (Đ13). Đã chạy thử trên máy dev ở cổng 8090; chưa có VPS và tên miền.

Mọi lệnh chạy trong thư mục `KhanhHoa-Marine-DBSCAN-INfra`. Ba repo Backend, Frontend, INfra phải nằm cạnh nhau vì image được dựng từ mã nguồn của hai repo kia.

## 1. Thành phần của bản Prod

| Service | Việc | Ghi chú |
|---|---|---|
| `nginx` | Phục vụ giao diện đã dựng, chuyển `/api/v1` và `/sanctum` tới PHP | Cổng `HTTP_PORT`. Nén brotli/gzip, `/assets/` cache 1 năm (N3) |
| `app` | Laravel PHP-FPM | Image Backend stage `prod`: opcache không kiểm lại tệp, cache cấu hình/route/event khi khởi động (N4) |
| `worker` | Hàng `default` (lần chạy lẻ), `maintenance` (nhập dữ liệu, dựng mạng lưới) | Tự khởi động lại sau 1 giờ (`--max-time`) để giải phóng bộ nhớ |
| `worker-batch` | Hàng `batch` (chạy hàng loạt) | Số bản `BATCH_WORKERS` |
| `scheduler` | Dọn job lỗi quá 30 ngày, token hết hạn (2:30, 2:40 hằng ngày) | `php artisan schedule:work` |
| `mysql`, `redis`, `minio` | Dữ liệu | Không mở cổng ra ngoài; dữ liệu ở `KHDB_DATA_DIR/{mysql,redis,minio}` |

Redis giữ dữ liệu quan trọng ngoài cache (tham số lần chạy, tiến độ lô, báo cáo, phản hồi, cờ bắt đổi mật khẩu; G1-G13 trong tài liệu kiến trúc). Vì vậy Redis bật AOF và chỉ xóa khóa có hạn khi đầy bộ nhớ (`maxmemory` + `volatile-lru`, N5); sao lưu luôn gồm Redis.

## 2. Triển khai lần đầu

1. Cài Docker Engine + Docker Compose v2.17 trở lên (cần `additional_contexts`).
2. Đặt ba repo cạnh nhau, `cd KhanhHoa-Marine-DBSCAN-INfra`.
3. `make prod-init`: tạo `.env.prod` với mật khẩu MySQL, Redis, MinIO và `APP_KEY` ngẫu nhiên, quyền 600. Không đưa tệp này lên Git.
4. Sửa `.env.prod`:
   - `HTTP_PORT=80`, `PUBLIC_HOST=<tên miền hoặc IP>`, `PUBLIC_SCHEME=https` khi đã có TLS.
   - `KHDB_DATA_DIR`, `BACKUP_DIR`: thư mục trên ổ dữ liệu của máy chủ.
   - `REDIS_MAXMEMORY`: khoảng 1/4 RAM còn trống.
5. `make prod-up`: dựng image, chạy, migrate, gọi `/api/v1/health`.
6. `make prod-admin EMAIL=<email>`: tạo quản trị viên đầu tiên. Mật khẩu tạm chỉ in một lần; đăng nhập rồi đổi ngay.
7. Quản trị viên khai báo vùng, nhập CSV hoặc tệp `.nc` ở trang Vùng (F2.1-F2.4), dựng mạng lưới (F3), rồi nhà nghiên cứu chạy và quản trị viên công bố.

Chưa làm (cần VPS, tên miền): TLS ở Nginx (Let's Encrypt), HSTS, `SESSION_SECURE_COOKIE=true`. Khi bật TLS phải đổi `PUBLIC_SCHEME=https` để cookie phiên và Sanctum đúng.

## 3. Cập nhật phiên bản

```bash
git -C ../KhanhHoa-Marine-DBSCAN-Backend pull && git -C ../KhanhHoa-Marine-DBSCAN-Frontend pull && git pull
make prod-backup          # sao lưu trước khi cập nhật
make prod-up              # dựng lại image, chạy lại, migrate
```

Image Prod đóng gói mã nguồn: sửa mã mà không dựng lại image thì không có tác dụng (opcache không kiểm lại tệp).

## 4. Sao lưu

`make prod-backup` (dev: `make backup`) tạo `BACKUP_DIR/<YYYY-MM-DD-HHMMSS>-prod/`:

| Tệp | Nội dung | Cách lấy |
|---|---|---|
| `mysql.sql.gz` | Toàn bộ CSDL `khdb` | `mysqldump --single-transaction`, không khóa bảng; kiểm dòng `Dump completed` |
| `redis.rdb` | Mọi db của Redis (db0 hàng đợi, phiên; db1 cache và dữ liệu G) | `redis-cli --rdb`, không dừng Redis |
| `minio/` | Toàn bộ bucket: CSV/NetCDF gốc, báo cáo, ảnh phản hồi | `mc mirror` |
| `manifest.txt` | Thời điểm, dung lượng, số dòng ước lượng từng bảng, số khóa Redis, số tệp MinIO | |

Bản cũ hơn `BACKUP_KEEP_DAYS` ngày (mặc định 7) bị xóa sau mỗi lần sao lưu. Đặt cron trên máy chủ:

```cron
15 2 * * * cd /srv/khdb/KhanhHoa-Marine-DBSCAN-INfra && make prod-backup >> /var/log/khdb-backup.log 2>&1
```

Nên chép thêm `BACKUP_DIR` sang máy khác (rsync, ổ ngoài) vì bản sao lưu nằm cùng máy với dữ liệu.

## 5. Khôi phục

```bash
make prod-restore FROM=backups/2026-12-15-021500-prod   # hỏi xác nhận, gõ "khoi phuc"
make prod-migrate                                        # nếu bản sao lưu cũ hơn mã hiện tại
```

Các bước script thực hiện: dừng `nginx`, `app`, các worker, `scheduler` → nạp MySQL → Redis: nạp RDB trên một tiến trình tạm khi AOF tắt rồi bật AOF để Redis ghi lại AOF (Redis đang bật AOF thì bỏ qua RDB) → MinIO: đồng bộ bucket theo bản sao lưu, xóa tệp thừa → chạy lại các service.

Đã thử (2026-12-15): sao lưu Dev (7 giây; MySQL 1,7 MB nén, Redis 341 khóa, MinIO 27 tệp 8,3 MB) rồi khôi phục vào Prod chạy thử (18 giây). Số dòng và `CHECKSUM TABLE` của `observations`, `cluster_labels`, `clustering_runs`, `users` khớp Dev; Redis còn đủ khóa sau khi khởi động lại; 50/52 kịch bản E2E đạt trên Prod (2 kịch bản hỏng do chính test, cũng hỏng trên Dev).

## 6. Theo dõi

| Cần xem | Ở đâu |
|---|---|
| Hệ thống còn sống | `GET /api/v1/health` (MySQL, Redis, MinIO) |
| Hàng đợi, job lỗi (N6) | Trang Quản trị → Hàng đợi (`/app/quan-tri/hang-doi`): số job chờ, đang chạy, chờ lâu nhất, chờ TB/p95, 20 job lỗi gần nhất; cảnh báo khi có job chờ quá 5 phút |
| Log | `make prod-logs` (Laravel ghi ra stderr, Nginx ghi ra stdout/stderr của container) |
| Trạng thái container | `make prod-ps` |

Job chờ lâu ở hàng `batch` thường do lô dài đang chạy: tăng `BATCH_WORKERS` lên 2 nếu máy đủ CPU. Job chờ lâu ở `default` mà không có job nào đang chạy: kiểm tra `worker` (`make prod-ps`, `make prod-logs`).

## 7. Kết quả đo khi chạy thử (2026-12-15, máy dev)

400 yêu cầu, 10 đồng thời, có `Accept-Encoding: br`:

| API | Dev p95 | Prod p95 | Dev → Prod dung lượng trả về |
|---|---|---|---|
| `/public/regions/36/grid` | 45 ms | 26 ms | 30,2 KB → 6,4 KB |
| `/public/regions/36/values?month=2024-07` | 37 ms | 21 ms | 29,9 KB → 9,1 KB |
| `/public/regions` | 61 ms | 18 ms | 438 B → 220 B |

Dev chậm hơn một phần vì mã nguồn gắn qua bind mount của Docker Desktop, nên số trên là mức cải thiện tổng của bản Prod (N3 + N4 + đóng gói mã), không tách riêng từng biện pháp. Tệp JS chính: 252 KB → 68 KB (brotli). Đo tải đầy đủ (lô 180 lần, trang công khai song song) thuộc Bước 14 kiểm thử.
