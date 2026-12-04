# DESIGN.md - Hệ thống phân cụm vùng biển

> Cập nhật: 2026-12-03 · Xem nhanh: [design-preview.html](design-preview.html)
>
> Phong cách được **đo** (computed style) từ các trang của Copernicus Marine Service bằng Playwright (Chromium, desktop 1440×900 và mobile 390×844) vào 2026-12-02: trang chủ `marine.copernicus.eu`, trang danh sách dữ liệu `/products`, trang bản đồ `/viewer`, trang chi tiết sản phẩm `/product/GLOBAL_MULTIYEAR_PHY_001_030/description`. Chỉ lấy số đo style; không chép nội dung, logo hay hình ảnh.
>
> **Màu thương hiệu chính đã đổi** sang xanh biển riêng của đề tài (`#0E7490`), không dùng màu navy của Copernicus.

Ký hiệu nguồn của từng giá trị:

- **Đo** - lấy thẳng từ computed style hoặc biến CSS của site.
- **Suy ra** - từ số đo nhưng đã làm tròn về thang chung, hoặc đổi để đạt tương phản WCAG AA, hoặc theo màu chính mới.
- **Ước lượng** - site không có phần tử tương ứng để đo; giá trị do mình đề xuất cho khớp phong cách.

---

## 1. Tinh thần thiết kế

- Giao diện công cụ dữ liệu khoa học: nền trắng, chữ đen, ít trang trí, **không đổ bóng** cho nội dung thường; bóng chỉ dùng cho lớp nổi trên bản đồ.
- Hai bối cảnh: **trang dữ liệu sáng** (danh sách, chi tiết, quản trị) và **trang bản đồ toàn màn hình** (nền bản đồ tối, bảng điều khiển sáng nổi ở mép, chữ trắng có bóng mờ).
- Góc gần như vuông (0-4px), thẻ phẳng không viền, phân tầng bằng nền xám xanh nhạt `#E9EBF0` thay vì bóng.
- Một font sans duy nhất, cỡ chữ nội dung 16px, nhãn và thông tin phụ 12.8-14px.

---

## 2. Colors

### 2.1 Thương hiệu

| Token | HEX | Dùng cho | Nguồn |
|---|---|---|---|
| `color-primary` | `#0E7490` | Nút chính, liên kết, tab đang chọn, viền ô nhập khi focus | Suy ra (màu riêng, thay `#344796` đo được) |
| `color-primary-hover` | `#155E75` | Hover nút chính; nền thanh đầu trang | Suy ra (site: tối đi 1 bậc khi hover) |
| `color-primary-active` | `#164E63` | Nhấn giữ nút chính | Suy ra |
| `color-primary-subtle` | `#E6F6F9` | Nền mục đang chọn, nền nhãn thông tin | Suy ra |
| `color-primary-on-subtle` | `#155E75` | Chữ trên `primary-subtle` (6.55:1) | Suy ra |
| `color-focus-ring` | `#0891B2` | Viền focus 2px (3.68:1 so với trắng, đạt mức 3:1 cho thành phần không phải chữ) | Suy ra (site: `#4A60BD`) |
| `color-secondary` | `#E9EBF0` | Nền nút phụ, tab đang chọn, dải tiêu đề | Đo |
| `color-secondary-hover` | `#C5C9D4` | Hover nút phụ | Đo |
| `color-accent` | `#FFC800` | Điểm nhấn, đánh dấu, mục yêu thích (chữ trên nền này dùng `#111111`, 12.15:1) | Đo |
| `color-accent-cyan` | `#AFFAFF` | Nền đánh dấu mục được chọn trên bản đồ | Đo |
| `color-map-active` | `#0278FF` | Lớp dữ liệu đang bật trong bảng điều khiển bản đồ | Đo |

Màu gốc đo được của site (để tham chiếu, **không dùng** làm màu chính): thang primary `#EFF2FA #DCE0EE #B6BFE0 #8D9BD2 #6B7CC6 #5569BF #4A60BD #3C50A7 #344796 #2B408C`; màu thanh đầu trang `#22689B`.

### 2.2 Trạng thái

| Token | HEX | Chữ đi kèm | Nguồn |
|---|---|---|---|
| `color-success` | `#2F7D32` | trắng (5.12:1) | Suy ra (site `#51A351` chỉ đạt 3.13:1) |
| `color-success-subtle` | `#E8F5E9` | `#2F7D32` | Ước lượng |
| `color-warning` | `#F89406` | `#111111` (nền), dùng `#B45309` khi là chữ trên nền trắng | Đo (nền) / Suy ra (chữ) |
| `color-warning-subtle` | `#FFF4E0` | `#B45309` | Ước lượng |
| `color-danger` | `#BD362F` | trắng (5.63:1) | Đo |
| `color-danger-text` | `#B50500` | Lỗi của ô nhập (7.03:1) | Đo |
| `color-danger-subtle` | `#FDECEA` | `#B50500` | Ước lượng |
| `color-info` | `#0E7490` | trắng | Suy ra (= primary) |

### 2.3 Nền

| Token | HEX | Dùng cho | Nguồn |
|---|---|---|---|
| `color-canvas` | `#FFFFFF` | Nền trang | Đo |
| `color-surface` | `#FAFAFA` | Bảng điều khiển nổi trên bản đồ, khối phụ | Đo |
| `color-surface-muted` | `#F1F4FC` | Nền vùng lọc, hàng xen kẽ của bảng | Đo (neutral-0) |
| `color-surface-sunken` | `#E9EBF0` | Dải tiêu đề, tab đang chọn | Đo |
| `color-surface-hover` | `#F8F9FA` | Hover mục trong danh sách thả xuống | Đo |
| `color-overlay` | `rgba(17,17,17,0.5)` | Lớp phủ sau modal | Ước lượng (theo giá trị phổ biến trên site) |
| `color-scrim-tag` | `rgba(0,0,0,0.6)` | Nền nhãn đặt trên ảnh hoặc bản đồ | Đo |
| `color-map-bg` | `#13131F` | Nền vùng bản đồ tối, bảng điều khiển tối | Đo |
| `color-map-surface` | `#27273F` | Khối nổi trên nền tối | Đo |
| `color-map-card` | `#0B0B16` | Thẻ trên nền tối (chữ `#C7C7D8`, viền `#282834`) | Đo |

### 2.4 Chữ

| Token | HEX | Dùng cho | Nguồn |
|---|---|---|---|
| `color-text` | `#111111` | Chữ chính | Đo |
| `color-text-strong` | `#000000` | Tiêu đề trên nền trắng | Đo |
| `color-text-secondary` | `#333333` | Tiêu đề thẻ, chữ nút biểu tượng | Đo |
| `color-text-muted` | `#5D6885` | Thông tin phụ, mô tả ngắn (5.55:1) | Suy ra (site dùng `#999999`, chỉ 2.85:1) |
| `color-text-subtle` | `#8A92A8` | Placeholder, chữ bị vô hiệu (chỉ dùng cho chữ không bắt buộc đọc) | Suy ra (site `#AAAAAA`) |
| `color-text-inverse` | `#FFFFFF` | Chữ trên nền primary, trên bản đồ | Đo |
| `color-text-link` | `#0E7490` | Liên kết | Suy ra |

### 2.5 Viền

| Token | HEX | Dùng cho | Nguồn |
|---|---|---|---|
| `color-border` | `#CED4DA` | Viền ô nhập | Đo |
| `color-border-subtle` | `#E9EBF0` | Đường chia, viền tab chưa chọn | Đo |
| `color-border-strong` | `#999999` | Đường kẻ nhấn mạnh | Đo |
| `color-border-focus` | `#0E7490` | Viền ô nhập khi focus | Suy ra |

---

## 3. Typography

- **Font đo được:** `Lato, sans-serif` (trang dữ liệu và bản đồ); trang chủ dùng `Arial, Helvetica`.
- **Font đề xuất:** `"Be Vietnam Pro", Lato, "Segoe UI", Arial, sans-serif`. Lý do: giao diện đề tài là tiếng Việt (mục 10.5 tài liệu nghiệp vụ), bản Lato trên Google Fonts không có bộ ký tự tiếng Việt nên dấu sẽ rơi sang font khác. Be Vietnam Pro cùng dáng sans hình học, đủ dấu tiếng Việt.
- **Font code:** `"JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace` (Ước lượng; site không có phần tử code).
- Độ cao dòng đo được của site là 1.3 cho mọi cỡ chữ. Với đoạn văn tiếng Việt dài, dùng `text-body-long` (1.5) để dấu không chạm dòng trên.

| Token | Cỡ chữ | Độ cao dòng | Độ đậm | Khác | Nguồn |
|---|---|---|---|---|---|
| `text-h1` | 48px (mobile 34px) | 62px (mobile 44px) | 400 | | Đo 49px/63.7px, làm tròn |
| `text-h2` | 26px | 34px | 400 | | Đo |
| `text-h3` | 20px | 26px | 700 | | Đo |
| `text-h4` | 16px | 21px | 700 | Tiêu đề thẻ | Đo |
| `text-map-title` | 28.8px | 37px | 700 | trắng, `text-shadow: 0 0 5px rgba(0,0,0,.7)` | Đo |
| `text-body` | 16px | 21px (1.3) | 400 | Chữ giao diện | Đo |
| `text-body-long` | 16px | 24px (1.5) | 400 | Đoạn văn | Suy ra |
| `text-label` | 14px | 22px | 500 | Nhãn ô nhập | Đo |
| `text-button` | 14px | 14px | 600 | | Đo |
| `text-small` | 12.8px (0.8rem) | 16.6px | 400 | Thông tin phụ trên thẻ | Đo |
| `text-overline` | 14px | 18px | 700 | `uppercase`, `letter-spacing: 0.4px` | Đo |
| `text-caption` | 10px | 13px | 700 | `letter-spacing: 0.5px`, nhãn trên ảnh và thang màu | Đo |
| `text-code` | 13px | 20px | 400 | font code | Ước lượng |

---

## 4. Spacing

Site dùng lẫn hai hệ: bội của 5 (trang chủ: 5, 10, 20, 35, 45) và bội của 4/thang Mantine (trang dữ liệu: 4, 8, 10, 16, 20, 40). Gom về **thang bội của 4**:

| Token | Giá trị | Ví dụ dùng | Nguồn |
|---|---|---|---|
| `space-0.5` | 2px | Khoảng giữa icon và chữ rất sát | Đo |
| `space-1` | 4px | Đệm nhãn nhỏ | Đo |
| `space-2` | 8px | Khoảng cách giữa các thẻ (site: `--card-margin: 8px`) | Đo |
| `space-3` | 12px | Đệm ngang ô nhập | Đo |
| `space-4` | 16px | Đệm khối, khoảng cách chuẩn giữa phần tử | Đo |
| `space-5` | 20px | Đệm modal (site: `--modal-padding: 20px`), lề tiêu đề | Đo |
| `space-6` | 24px | Khoảng giữa nhóm | Suy ra |
| `space-8` | 32px | Lề trong bảng điều khiển bản đồ | Đo |
| `space-10` | 40px | Khoảng giữa các mục lớn | Đo |
| `space-12` | 48px | Khoảng giữa các phần trang | Suy ra |

---

## 5. Radius

| Token | Giá trị | Dùng cho | Nguồn |
|---|---|---|---|
| `radius-none` | 0 | Khung bố cục, ảnh thẻ, dải tiêu đề | Đo (`--border-radius: 0px`) |
| `radius-sm` | 4px | Nút, ô nhập, mục danh sách thả xuống | Đo |
| `radius-md` | 8px | Modal, thông báo | Ước lượng |
| `radius-lg` | 12px | Bảng điều khiển nổi trên bản đồ (bo 2 góc phía trong: `0 12px 12px 0`) | Đo |
| `radius-xl` | 16px | Nút tròn nhỏ trên bản đồ | Đo |
| `radius-full` | 9999px | Nhãn dạng viên thuốc, chấm trạng thái | Suy ra |

Ghi chú: nút chính trên trang dữ liệu của site có góc vuông (0px); nút phụ bo 4px. Đề tài dùng thống nhất `radius-sm` cho mọi nút.

---

## 6. Elevation

| Token | Giá trị | Dùng cho | Nguồn |
|---|---|---|---|
| `shadow-none` | none | Thẻ, nút, ô nhập (mặc định) | Đo |
| `shadow-sm` | `0 1px 3px rgba(0,0,0,0.12)` | Danh sách thả xuống, tooltip | Ước lượng |
| `shadow-md` | `0 10px 8px rgba(0,0,0,0.2)` | Khối nổi trên trang dữ liệu | Đo |
| `shadow-lg` | `10px 10px 15px rgba(0,0,0,0.2)` | Bảng điều khiển nổi trên bản đồ, modal | Đo |
| `shadow-text-map` | `0 0 5px rgba(0,0,0,0.7)` | Chữ trắng đặt trực tiếp trên bản đồ | Đo |

Thứ tự lớp (đo từ biến CSS của site): điều khiển bản đồ 10-35, lớp phủ modal 999, modal 1000, danh sách thả xuống trong modal 1001, modal lỗi 1002.

---

## 7. Components

Thời gian chuyển trạng thái: ô nhập `border-color 0.1s` (Đo); nút `150ms` (Ước lượng, site đặt `transition: all` nhưng không đo được thời lượng).

### 7.1 Nút

| Biến thể | Mặc định | Hover | Focus | Disabled | Nguồn |
|---|---|---|---|---|---|
| Primary | nền `primary`, chữ trắng, cao 36px, đệm `0 18px`, `text-button`, `radius-sm`, không viền | nền `primary-hover` | `outline: 2px solid focus-ring; outline-offset: 2px` | nền `primary` 40% độ mờ, `cursor: not-allowed` | Đo (kích thước, focus, hover tối 1 bậc) / Ước lượng (disabled) |
| Secondary | nền `secondary`, chữ `#000`, còn lại như Primary | nền `secondary-hover` | như Primary | chữ `text-subtle`, nền `surface-muted` | Đo / Ước lượng (disabled) |
| Ghost (liên kết dạng nút) | trong suốt, chữ `primary` | nền `primary-subtle` | như Primary | chữ `text-subtle` | Ước lượng |
| Danger | nền `danger`, chữ trắng | nền `#9F2C26` | như Primary | như Primary | Suy ra |
| Compact | cao 26px, đệm `6px 9px`, chữ 12.8px/400 | như biến thể gốc | như Primary | như biến thể gốc | Đo |
| Icon | 36×36px, đệm 10px | như biến thể gốc | như Primary | như biến thể gốc | Đo |

### 7.2 Ô nhập, ô chọn

- **Mặc định:** cao 36px, nền trắng, viền `1px solid border`, `radius-sm`, đệm `0 12px` (có icon trái: đệm trái 34px), chữ 14px, placeholder `text-subtle`. (Đo)
- **Nhãn:** `text-label` (14px/500), đặt trên ô, cách ô 4px. (Đo)
- **Hover:** không đổi. (Đo)
- **Focus:** viền đổi sang `border-focus`, không có vòng outline. (Đo, màu theo primary mới)
- **Lỗi:** viền và chữ thông báo `danger-text`, thông báo 12.8px dưới ô. (Ước lượng)
- **Disabled:** nền `surface-muted`, chữ `text-subtle`, `cursor: not-allowed`. (Ước lượng)
- **Danh sách thả xuống:** mục chữ 14px, đệm `6px 10px`, `radius-sm`; hover nền `surface-hover`; khung `shadow-sm`, `radius-sm`, nền trắng. (Đo mục; khung Ước lượng)

### 7.3 Thẻ (thẻ bộ dữ liệu, thẻ lần chạy)

- Phẳng: không viền, không bóng, nền trong suốt, rộng khoảng 260px trong lưới, cách nhau `space-2`. (Đo)
- Ảnh (hoặc bản đồ thu nhỏ) ở trên, 260×160px, `radius-none`. (Đo)
- Tiêu đề `text-h4` màu `text-secondary`; các dòng thông tin `text-small` màu `text-muted`; dòng mã định danh `text-small` màu `text-subtle`. (Đo cỡ chữ; màu Suy ra)
- **Hover:** chữ thông tin đổi từ `text-muted` sang `text-secondary`. (Đo)
- **Focus:** `outline: 2px solid focus-ring`. (Suy ra)
- Nhãn trên ảnh: nền `scrim-tag`, chữ trắng 12.8px, đặt ở góc trên. (Đo)

### 7.4 Nhãn (tag, badge)

- **Nhãn trên ảnh/bản đồ:** nền `scrim-tag`, chữ trắng 12.8px/400, đệm `2px 6px`, `radius-none`. (Đo)
- **Nhãn trạng thái** (Đang chạy, Hoàn thành, Lỗi, Đã công bố): nền `*-subtle`, chữ màu trạng thái, `text-caption` không viết hoa, đệm `2px 8px`, `radius-full`. (Ước lượng)
- **Overline mục:** `text-overline` (14px/700, viết hoa, giãn chữ 0.4px). (Đo)

### 7.5 Tab điều hướng

- Rộng cố định, đệm `8px 14px`, chữ 16px. (Đo)
- **Đang chọn:** nền `secondary`, không viền. (Đo)
- **Chưa chọn:** nền trắng, viền `1px solid border-subtle`; hover nền `secondary`. (Đo)

### 7.6 Bảng

Không trang nào trong 4 trang có bảng `<table>`, nên toàn bộ là **Ước lượng** theo token:

- Tiêu đề cột: nền `surface-sunken`, chữ 14px/700 màu `text`, đệm `8px 12px`, căn trái (số căn phải).
- Ô: chữ 14px/400, đệm `8px 12px`, đường chia dưới `1px solid border-subtle`.
- Hàng xen kẽ: nền `surface-muted`; hover hàng: nền `primary-subtle`.
- Giá trị tốt nhất (F5.2): chữ 700 màu `primary`.

### 7.7 Modal

Modal duy nhất đo được là hộp đồng ý cookie của bên thứ ba, nên đã loại khỏi bộ token. Các giá trị dưới là **Ước lượng** dựa trên biến CSS của site:

- Lớp phủ `overlay`, z-index 999; hộp z-index 1000, nền trắng, `radius-md`, `shadow-lg`, đệm 20px (`--modal-padding` của site), rộng tối đa 560px.
- Tiêu đề `text-h3`; nút đặt cuối, căn phải: Secondary (Hủy) bên trái, Primary bên phải.
- Đóng bằng nút X góc trên phải, phím Esc, bấm ra ngoài lớp phủ.

### 7.8 Thông báo (toast)

Màu lấy từ biến CSS của site, đã chỉnh tương phản: info nền trắng chữ `text`; success nền `success`; warning nền `warning` chữ `#111111`; error nền `danger`; chữ trắng cho các nền đậm. `radius-md`, `shadow-sm`, đệm `12px 16px`. (Đo màu / Ước lượng hình dáng)

### 7.9 Bảng điều khiển trên bản đồ

- Nổi ở mép trái, rộng 220px, nền `surface`, bo `0 12px 12px 0`, `shadow-lg`, đệm `8px 12px 8px 32px`; có tay nắm thu gọn 26×34px cùng nền và bo góc. (Đo)
- Mục: chữ 14px màu `text-muted`, đệm `3px 0`, icon bên phải; mục đang bật màu `map-active`. (Đo)
- Thang màu (chú giải) và nhãn trên bản đồ: chữ trắng `text-caption` có `shadow-text-map`. (Đo)

---

## 8. Breakpoints

| Token | Giá trị | Ghi chú | Nguồn |
|---|---|---|---|
| `bp-sm` | 576px | Điện thoại ngang | Đo (biến `--bs-breakpoint-sm`) |
| `bp-md` | 768px | Máy tính bảng | Đo (mốc `@media` dùng nhiều nhất) |
| `bp-lg` | 992px | Máy tính nhỏ | Đo |
| `bp-xl` | 1200px | Máy tính | Đo |
| `bp-2xl` | 1440px | Màn hình rộng | Đo |

Ở mobile (390px), site giữ cỡ chữ nội dung 16px, chỉ giảm H1 từ 49px xuống 34px. Giao diện đề tài ưu tiên màn hình từ 1280px; trang bản đồ công khai phải dùng được từ `bp-sm` trở lên (mục 10.5 tài liệu nghiệp vụ).

---

## 9. Biến CSS

```css
:root {
  /* Colors */
  --color-primary: #0E7490;
  --color-primary-hover: #155E75;
  --color-primary-active: #164E63;
  --color-primary-subtle: #E6F6F9;
  --color-primary-on-subtle: #155E75;
  --color-focus-ring: #0891B2;
  --color-secondary: #E9EBF0;
  --color-secondary-hover: #C5C9D4;
  --color-accent: #FFC800;
  --color-accent-cyan: #AFFAFF;
  --color-map-active: #0278FF;
  --color-success: #2F7D32;
  --color-success-subtle: #E8F5E9;
  --color-warning: #F89406;
  --color-warning-text: #B45309;
  --color-warning-subtle: #FFF4E0;
  --color-danger: #BD362F;
  --color-danger-hover: #9F2C26;
  --color-danger-text: #B50500;
  --color-danger-subtle: #FDECEA;
  --color-canvas: #FFFFFF;
  --color-surface: #FAFAFA;
  --color-surface-muted: #F1F4FC;
  --color-surface-sunken: #E9EBF0;
  --color-surface-hover: #F8F9FA;
  --color-overlay: rgba(17, 17, 17, 0.5);
  --color-scrim-tag: rgba(0, 0, 0, 0.6);
  --color-map-bg: #13131F;
  --color-map-surface: #27273F;
  --color-map-card: #0B0B16;
  --color-text: #111111;
  --color-text-strong: #000000;
  --color-text-secondary: #333333;
  --color-text-muted: #5D6885;
  --color-text-subtle: #8A92A8;
  --color-text-inverse: #FFFFFF;
  --color-text-link: #0E7490;
  --color-border: #CED4DA;
  --color-border-subtle: #E9EBF0;
  --color-border-strong: #999999;
  --color-border-focus: #0E7490;

  /* Typography */
  --font-sans: "Be Vietnam Pro", Lato, "Segoe UI", Arial, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace;

  /* Spacing */
  --space-0-5: 2px; --space-1: 4px; --space-2: 8px; --space-3: 12px; --space-4: 16px;
  --space-5: 20px; --space-6: 24px; --space-8: 32px; --space-10: 40px; --space-12: 48px;

  /* Radius */
  --radius-none: 0; --radius-sm: 4px; --radius-md: 8px; --radius-lg: 12px; --radius-xl: 16px; --radius-full: 9999px;

  /* Elevation */
  --shadow-sm: 0 1px 3px rgba(0, 0, 0, 0.12);
  --shadow-md: 0 10px 8px rgba(0, 0, 0, 0.2);
  --shadow-lg: 10px 10px 15px rgba(0, 0, 0, 0.2);
  --shadow-text-map: 0 0 5px rgba(0, 0, 0, 0.7);

  /* Motion */
  --duration-fast: 100ms; --duration-base: 150ms;

  /* Z-index */
  --z-map-control: 20; --z-modal-backdrop: 999; --z-modal: 1000; --z-modal-select: 1001; --z-toast: 1002;
}
```

Breakpoint dùng trong media query (CSS không cho dùng biến): `576px`, `768px`, `992px`, `1200px`, `1440px`.

---

## 10. Nên và không nên

- **Nên** dùng nền `surface-sunken` để phân tầng thay cho bóng; chỉ lớp nổi trên bản đồ và modal mới có bóng.
- **Nên** giữ chữ trên bản đồ màu trắng kèm `shadow-text-map` để đọc được trên mọi nền màu.
- **Nên** dùng `focus-ring` cho mọi phần tử bấm được; không tắt outline.
- **Không** dùng `#999999` hoặc `#AAAAAA` cho chữ cần đọc (không đạt AA); dùng `text-muted`.
- **Không** dùng màu primary cho dữ liệu trên bản đồ (thang màu nhiệt độ, độ mặn, màu cụm); bảng màu dữ liệu sẽ định nghĩa riêng khi làm F6.
- **Không** dùng logo, ảnh hay màu navy nhận diện của Copernicus.
