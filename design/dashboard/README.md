# Dashboard KPI khám ngoại trú (T46)

Wireframe một màn hình desktop cho dashboard KPI của khu khám ngoại trú, làm đầu vào cho T53 (React).
KPI lấy từ bảng 1 của [M2](../../docs/processes/M2-danh-gia-kpi.md); số liệu lấy từ `data/event_log.csv`.

> **Số liệu trên hình là DỮ LIỆU MÔ PHỎNG.** `data/event_log.csv` (T27, 33 lượt) là bản mô phỏng, không phải số đo thật
> tại Vinmec. Tiêu đề màn hình có nhãn "DỮ LIỆU MÔ PHỎNG". Khi T27 có số đo thật thì thay lại số.

## 1. File

| File | Nội dung |
|---|---|
| `dashboard-kpi-wireframe.png` | Wireframe dashboard KPI |

Link Figma (dashboard): https://www.figma.com/design/AWLErvDGhcEL2txWJAW66C/Design-Dashboard-Vinmec?node-id=4031-7043
Công thức chi tiết từng ô và giá trị mong đợi để kiểm thử nằm trong khung "Spec cho dev – cách tính dashboard" của file Figma (xem mục 3).

![Dashboard KPI khám ngoại trú](dashboard-kpi-wireframe.png)

Hình 1. Wireframe dashboard KPI khám ngoại trú (dữ liệu mô phỏng)

## 2. Bố cục và bộ lọc

Bảng 1. Các khối trên màn hình (từ trên xuống)

| Khối | Nội dung |
|---|---|
| Tiêu đề | Tên dashboard, nhãn "DỮ LIỆU MÔ PHỎNG · 33 lượt khám, 16/11–28/11/2026 (event log T27)", 4 bộ lọc |
| 5 thẻ KPI | Tổng thời gian một lượt, chờ khám TB, chờ kết quả cận lâm sàng, chờ duyệt bảo lãnh, tỉ lệ thời gian chờ |
| Chờ theo bước | Biểu đồ thanh 5 bước theo thứ tự quy trình, bước lâu nhất tô đậm |
| So sánh nhóm | Có hẹn / đến trực tiếp, có / không cận lâm sàng, tự chi trả / bảo hiểm tư nhân |
| Chi tiết bảo lãnh | Số hồ sơ, trung bình, tối đa, 5 hồ sơ chờ lâu nhất |
| Tỉ lệ no-show | Ô "Chưa có dữ liệu" |
| Lượt khám gần đây | 5 lượt cuối ngày 28/11: đặt lịch, thanh toán, cận lâm sàng, tổng thời gian, bước chờ lâu nhất, cảnh báo ">3 giờ" |

Bộ lọc (suy ra từ cột `note` và tên hoạt động): khoảng thời gian, hình thức đặt lịch (có hẹn / đến trực tiếp), bảo lãnh (có / không), cận lâm sàng (có / không).
Mọi khối tính lại trên tập lượt đã lọc và luôn ghi n.

## 3. KPI, cách tính, nguồn dữ liệu và vị trí trên wireframe

Bảng 2. KPI trên wireframe

| KPI | Cách tính | Nguồn dữ liệu | Vị trí trên wireframe | Giá trị mô phỏng |
|---|---|---|---|---|
| Tổng thời gian một lượt | `start_time` hoạt động đầu đến `end_time` hoạt động cuối của lượt (phút) | `data/event_log.csv` | Thẻ 1 | TB 163 (n = 33) |
| Chờ khám TB (theo M2) | `end_time` của *Tiếp đón - mở hồ sơ* đến `start_time` của *Khám lần 1* | `data/event_log.csv` | Thẻ 2 | TB 40,2 (n = 32) |
| Chờ kết quả cận lâm sàng | Độ dài hoạt động *Chờ kết quả* | `data/event_log.csv` | Thẻ 3; thanh "Chờ kết quả" | TB 60,2 (n = 20) |
| Chờ duyệt bảo lãnh | Độ dài hoạt động *Chờ bảo lãnh* (gửi yêu cầu đến có phản hồi) | `data/event_log.csv` (C3) | Thẻ 4; bảng bảo lãnh | TB 26,3, tối đa 37 (n = 9) |
| Tỉ lệ thời gian chờ | Tổng thời gian các hoạt động *Chờ* (đã gộp chồng giờ) ÷ tổng thời gian lượt | `data/event_log.csv` | Thẻ 5 | 55% |
| Chờ trung bình theo bước | Độ dài từng hoạt động *Chờ*, trung bình theo bước, xếp theo thứ tự quy trình | `data/event_log.csv` | Biểu đồ thanh | 9,3 · 25,4 · 16,2 · 60,2 · 26,3 phút |
| So sánh tổng thời gian theo nhóm | Tổng thời gian TB theo đặt lịch, có/không cận lâm sàng, hình thức thanh toán (nhãn trong cột `note`) | `data/event_log.csv` | Khối so sánh nhóm | Có hẹn 153 · trực tiếp 175 · có CLS 203 · không CLS 102 · tự chi trả 158 · BH tư nhân 179 |
| Tỉ lệ no-show | Lượt hẹn không đến ÷ lượt hẹn | Hệ thống đặt lịch C4 (`QN05`); **chưa có dữ liệu** | Ô "Tỉ lệ no-show" | Chưa có dữ liệu |

Công thức chi tiết từng ô, cách gộp chồng giờ và giá trị mong đợi để kiểm thử nằm trong khung "Spec cho dev" của file Figma.

## 4. Quy tắc dữ liệu

- Mã lượt ẩn danh (L01…), không hiển thị tên hay chẩn đoán người bệnh.
- **No-show không tính được từ event log** (log chỉ ghi người đã đến khám). Ô no-show ghi "Chưa có dữ liệu", không dùng số giả lập.
- Các ô "to-be" ghi "—" cho đến khi có số của phương án cải tiến.

## 5. Điểm cần lưu ý

- **Chờ khám có hai nghĩa:** thẻ 2 tính theo M2 (40,2 phút, gồm cả đo sinh hiệu); biểu đồ thanh chỉ tính riêng hoạt động *Chờ khám* (25,4 phút).
- **Mẫu nhỏ:** nhóm bảo hiểm tư nhân chỉ 9 lượt, nhóm có hẹn và đến trực tiếp mỗi nhóm 15 lượt. Mỗi con số có ghi n.
- **L31–L33** dựng từ chứng từ ngoài Vinmec, không gồm trong so sánh theo đặt lịch và thanh toán.
- **Số liệu đã đối chiếu:** các số trong Bảng 2 và trên PNG đã được tính lại từ `data/event_log.csv` và khớp (rà ngày 05/12/2026). Nhóm so sánh theo đặt lịch và thanh toán bỏ L31–L33; nhóm có / không cận lâm sàng gồm cả 33 lượt. Trong 5 hồ sơ bảo lãnh chờ lâu nhất, hồ sơ thứ 5 hòa 28 phút giữa L05 và L22; wireframe chọn L05.

## 6. Phạm vi và đối chiếu tiêu chí duyệt

Ngoài phạm vi T46: code React (T53), kịch bản demo (T57), form task demo cho lễ tân, bác sĩ, thu ngân.

Bảng 3. Đối chiếu tiêu chí duyệt của issue #46

| Tiêu chí | Trạng thái |
|---|---|
| Có PNG và link Figma mở được | Có PNG; link Figma cần để chế độ xem công khai |
| KPI khớp bảng M2 | Khớp: 3 KPI bắt buộc (chờ theo bước, no-show, duyệt bảo lãnh) và thêm tổng thời gian, chờ kết quả cận lâm sàng |
| Mọi con số có nhãn "DỮ LIỆU MÔ PHỎNG" hoặc ghi nguồn | Có nhãn ở tiêu đề và ghi nguồn ở chân màn hình |
| Có nguồn dữ liệu cho từng KPI, kể cả no-show | Có, xem bảng 2; no-show ghi nguồn C4, chưa có dữ liệu |
| Không có dữ liệu cá nhân | Chỉ hiển thị mã lượt ẩn danh |
