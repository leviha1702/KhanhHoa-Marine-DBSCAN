# Dữ liệu

## copernicus/

Dữ liệu tái phân tích **GLORYS12V1** (sản phẩm `GLOBAL_MULTIYEAR_PHY_001_030`, dataset `cmems_mod_glo_phy_my_0.083deg_P1M-m`) của Copernicus Marine Service, trung bình tháng, tầng mặt (0,49 m), vùng 10,5-13,5°N, 108,83-111,5°E, 01/2020-12/2024.

| Tệp | Nội dung |
|---|---|
| `cmems_mod_glo_phy_my_0.083deg_P1M-m_thetao-so-uo-vo_108.83E-111.50E_10.50N-13.50N_0.49m_2020-01-01-2024-12-01.nc` | NetCDF gốc tải từ Copernicus: `thetao` (°C), `so` (PSU), `uo`, `vo` (m/s) |
| `khanh_hoa_2020_2024.csv` | Bản CSV sinh từ tệp NetCDF bằng [`scripts/to_csv.py`](../scripts/to_csv.py): bỏ ô đất liền/thiếu giá trị, làm tròn 4 chữ số |

CSV có các cột `time,row,col,latitude,longitude,thetao,so,uo,vo` (`time` dạng `YYYY-MM`; `row`, `col` là chỉ số hàng, cột trên lưới 37 × 33). Kết quả: **1.076 ô biển × 60 tháng = 64.560 dòng**.

Tái tạo CSV: đặt tệp `.nc` trong thư mục `data_full/` cạnh script rồi chạy `python to_csv.py` (cần `xarray`, `netCDF4`, `numpy`, `pandas`).

**Nguồn và giấy phép:** E.U. Copernicus Marine Service Information; https://doi.org/10.48670/moi-00021. Dữ liệu dùng theo điều khoản của Copernicus Marine Service, ghi nguồn khi sử dụng lại.
