# Dashboard KPI khám ngoại trú (wireframe, T46)

Wireframe một màn hình desktop (1440 px) cho Dashboard KPI khám ngoại trú tại Vinmec Central Park. Các KPI lấy từ
Bảng 1 của [M2](../../docs/processes/M2-danh-gia-kpi.md), bố cục theo yêu cầu của issue #46.

> **Số liệu trên hình là DỮ LIỆU MÔ PHỎNG.** Các số as-is tính từ `data/event_log.csv` (33 lượt; L01–L30 giả lập theo
> thông tin Vinmec công bố, L31–L33 dựng từ chứng từ ngoài Vinmec, xem [data/README.md](../../data/README.md)).
> **Tỉ lệ no-show là số GIẢ LẬP (3/18 lượt hẹn)** vì event log không có dữ liệu này; sẽ thay khi có số từ hệ thống đặt
> lịch (C4). Ô to-be để "xx" vì chưa có số (chỉ số kỳ vọng trong [to-be-changes.md](../../analysis/to-be-changes.md)
> mới là giả thuyết, số sẽ có sau mô phỏng T49).

## 1. File

Bảng 1. File của T46

| File | Nội dung |
|---|---|
| `dashboard-kpi.png` | Wireframe dashboard (xuất từ Figma) |
| Figma | [Khung "Tổng quan thị trường" trong UI KIT](https://www.figma.com/design/GgIBHCdUZGL1VBnzW2CVAC/UI-KIT--Copy-?node-id=6016-3562) (tên khung chưa đổi, nội dung là dashboard KPI) |

![Hình 1](dashboard-kpi.png)

Hình 1. Wireframe dashboard KPI khám ngoại trú (dữ liệu mô phỏng)

## 2. KPI, cách tính, nguồn dữ liệu và vị trí trên wireframe

Bảng 2. KPI trên dashboard

| KPI | Cách tính | Nguồn dữ liệu | Vị trí trên wireframe | Giá trị as-is (mô phỏng) |
|---|---|---|---|---|
| Tổng thời gian một lượt | `start_time` hoạt động đầu → `end_time` hoạt động cuối của lượt (M2) | `data/event_log.csv` | Thẻ KPI 1 | 163 phút (33 lượt) |
| Chờ khám TB | `end_time` của *Tiếp đón - mở hồ sơ* → `start_time` của *Khám lần 1*, gồm cả đo sinh hiệu (M2) | `data/event_log.csv` | Thẻ KPI 2 | 40 phút (32 lượt) |
| Chờ kết quả cận lâm sàng TB | Độ dài hoạt động *Chờ kết quả* (M2) | `data/event_log.csv`; LIS / RIS ⚠ | Thẻ KPI 3; dòng "Chờ kết quả" của biểu đồ | 60 phút (20 lượt) |
| Chờ duyệt bảo lãnh TB | Độ dài hoạt động *Chờ bảo lãnh*, từ gửi yêu cầu đến có phản hồi (M2) | `data/event_log.csv`; quầy bảo hiểm (C3) khi có số thật | Thẻ KPI 4; khối "Chi tiết duyệt bảo lãnh" | 26 phút; tối đa 37; 9 hồ sơ |
| Thời gian chờ theo bước | Trung bình độ dài các hoạt động *Chờ đo sinh hiệu*, *Chờ khám*, *Chờ kết quả*, *Chờ bảo lãnh* | `data/event_log.csv` | Biểu đồ cột ngang | 9, 25, 60, 26 phút (n = 30, 32, 20, 9) |
| Tỉ lệ no-show | Lượt hẹn không đến ÷ lượt hẹn (M2) | Hệ thống đặt lịch (C4), chưa có; event log chỉ ghi người đã đến khám | Khối "Tỉ lệ no-show" (donut) | **Giả lập:** 3/18 = 16,7% |
| Lượt khám gần đây | Mã lượt, hình thức đặt lịch, hình thức thanh toán, tổng thời gian, bước chờ lâu nhất | `data/event_log.csv` | Bảng cuối trang | L26–L30 (ngày 28/11) |

## 3. Điểm cần lưu ý

- **"Chờ khám TB" (40 phút) khác cột "Chờ khám" trong biểu đồ (25 phút):** thẻ KPI tính từ lúc tiếp đón xong đến khi
  vào khám, gồm cả đo sinh hiệu; cột biểu đồ chỉ tính riêng hoạt động *Chờ khám*.
- **No-show:** donut gồm 15 lượt có hẹn đã đến khám (đếm từ event log) và 3 lượt không đến (giả lập), tổng 18 lượt hẹn.
  Người đến trực tiếp (vãng lai) không tính vào mẫu số.
- **Hình thức đặt lịch** trong bảng chỉ có "Có hẹn" hoặc "Vãng lai", vì event log không ghi kênh đặt lịch (app, tổng đài).
- **Bảng lượt gần đây** lấy L26–L30 (cùng ngày 28/11, mô phỏng theo Vinmec), không lấy L31–L33 (dựng từ chứng từ ngoài Vinmec).
- Mã lượt ẩn danh (L01…), không hiển thị tên, chẩn đoán hay thông tin cá nhân người bệnh.
