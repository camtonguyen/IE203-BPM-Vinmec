# Định lượng chi phí mỗi lượt khám (T48)

- **Người thực hiện:** Nguyễn Quang Hòa (26410042). Ngày: 06/12/2026.
- **Dữ liệu:** thời gian từ `data/event_log.csv` (T27, 30 lượt L01–L30, loại 3 lượt ngoài Vinmec); đơn giá nhân công từ
  `data/cost_rates.csv` (T31).
- **Công cụ:** [`analysis/t48_chi_phi.py`](t48_chi_phi.py) tạo [`analysis/cost.xlsx`](cost.xlsx) và
  `analysis/output/t48-*.csv`.

> **Dữ liệu mô phỏng.** Thời gian trong `event_log.csv` không phải số đo tại Vinmec; đơn giá lấy từ tin tuyển dụng của
> cơ sở khác, không phải lương Vinmec. Các con số dưới đây chỉ minh họa cách tính chi phí. Khi có số đo thật, thay log
> và chạy lại script; hoặc sửa đơn giá ngay trong `cost.xlsx`.

## 1. Cách tính

**Chi phí nhân công của một lượt khám = Σ (số phút nhân viên làm việc với người bệnh × đơn giá giờ của vai trò ÷ 60)
× hệ số gián tiếp.**

- Chỉ tính các dòng log có cột `resource` (nhân viên làm việc). Các dòng *Chờ …* không có nhân viên nên không tốn chi phí
  nhân công; đó là chi phí thời gian của người bệnh, đã định lượng ở T44.
- Đơn giá giờ = trung bình lương tháng min–max ÷ 208 giờ (cách tính trong `data/README.md`). **Chưa gồm** bảo hiểm
  xã hội, thưởng, chi phí gián tiếp (mặt bằng, thiết bị, vật tư, hóa chất xét nghiệm), nên đây là **cận dưới** của chi
  phí thật. Hệ số gián tiếp để mặc định 1,0; có thể đổi trong sheet `Don_gia` để thử độ nhạy.
- **Giả định ⚠:** mỗi lượt bảo hiểm tư nhân tốn 10 phút của nhân viên bảo lãnh viện phí. Log chỉ ghi người bệnh chờ
  bảo lãnh, không ghi thời gian nhân viên làm hồ sơ. Bỏ giả định này thì chi phí trung bình giảm khoảng 2.600 đồng/lượt.
- *Lĩnh thuốc* trong log gồm cả thời gian chờ ở nhà thuốc, nên chi phí dược sĩ bị ước lượng cao.

**Cấu trúc `analysis/cost.xlsx`:**

**Bảng 1. Các sheet trong cost.xlsx**

| Sheet | Nội dung |
|---|---|
| `Tong_hop` | Chi phí trung bình, trung vị, min, max; trung bình theo nhóm; tổng theo vai trò (đều là công thức) |
| `Huong_dan` | Cách tính, nguồn, giả định |
| `Don_gia` | Đơn giá 8 vai trò kèm link tin tuyển dụng; hệ số gián tiếp; số phút bảo lãnh giả định (ô nền vàng sửa được); giá dịch vụ người bệnh trả để tham khảo |
| `Theo_luot` | 30 lượt: số phút từng vai trò và công thức chi phí |

Công thức trong file đã được tính lại độc lập (thư viện `formulas`) và khớp với số của script.

## 2. Kết quả

**Bảng 2. Chi phí nhân công mỗi lượt khám, 30 lượt (mô phỏng)**

| Chỉ số | Giá trị |
|---|---|
| Trung bình | **141.429 đồng/lượt** |
| Trung vị | 140.026 đồng |
| Thấp nhất – cao nhất | 85.835 – 185.643 đồng |
| Số phút nhân viên trung bình / lượt | 80,2 phút |
| Trung bình nếu bỏ giả định bảo lãnh | 138.784 đồng |

**Bảng 3. Chi phí theo vai trò (tổng 30 lượt, mô phỏng)**

| Vai trò | Đơn giá (đồng/giờ) | Tổng phút | Tổng chi phí (đồng) | Tỉ trọng | TB mỗi lượt (đồng) |
|---|---|---|---|---|---|
| Bác sĩ | 168.300 | 1.066 | 2.990.130 | 70,5% | 99.671 |
| Dược sĩ | 69.700 | 247 | 286.932 | 6,8% | 9.564 |
| Thu ngân | 48.100 | 333 | 266.955 | 6,3% | 8.898 |
| Kỹ thuật viên CĐHA | 57.700 | 243 | 233.685 | 5,5% | 7.790 |
| Điều dưỡng | 79.300 | 136 | 179.747 | 4,2% | 5.992 |
| Lễ tân | 36.100 | 211 | 126.952 | 3,0% | 4.232 |
| Nhân viên bảo lãnh viện phí ⚠ | 52.900 | 90 | 79.350 | 1,9% | 2.645 |
| Kỹ thuật viên XN | 60.100 | 79 | 79.132 | 1,9% | 2.638 |

**Bảng 4. Chi phí theo hoạt động (mô phỏng)**

| Hoạt động | Vai trò | Số lần | Tổng phút | Tổng chi phí (đồng) | TB mỗi lần (đồng) |
|---|---|---|---|---|---|
| Khám lần 1 | Bác sĩ | 30 | 885 | 2.482.425 | 82.748 |
| Khám lần 2 - đọc kết quả | Bác sĩ | 18 | 181 | 507.705 | 28.206 |
| Lĩnh thuốc | Dược sĩ | 21 | 247 | 286.932 | 13.663 |
| Thanh toán | Thu ngân | 53 | 333 | 266.955 | 5.037 |
| Chẩn đoán hình ảnh | KTV CĐHA | 12 | 243 | 233.685 | 19.474 |
| Đo sinh hiệu | Điều dưỡng | 30 | 136 | 179.747 | 5.992 |
| Tiếp đón - mở hồ sơ | Lễ tân | 30 | 211 | 126.952 | 4.232 |
| Xét nghiệm - lấy mẫu | KTV XN | 12 | 79 | 79.132 | 6.594 |

**Bảng 5. Chi phí trung bình mỗi lượt theo nhóm (đồng, mô phỏng)**

| Thuộc tính | Nhóm | Số lượt | TB | Min | Max | Phút nhân viên TB |
|---|---|---|---|---|---|---|
| Cách đến | Có lịch hẹn (gồm 2 lượt đến muộn) | 15 | 134.304 | 108.113 | 180.158 | 75 |
| | Đến trực tiếp | 15 | 148.555 | 85.835 | 185.643 | 85 |
| Chi trả | Bảo hiểm tư nhân | 9 | 153.652 | 116.095 | 182.803 | 95 |
| | Tự chi trả | 21 | 136.191 | 85.835 | 185.643 | 74 |
| Cận lâm sàng | Không | 12 | 118.849 | 85.835 | 140.925 | 64 |
| | Chỉ xét nghiệm | 6 | 144.636 | 116.527 | 180.158 | 78 |
| | Chỉ CĐHA | 6 | 163.446 | 149.388 | 177.718 | 94 |
| | Cả hai | 6 | 161.366 | 135.842 | 185.643 | 101 |
| Đơn thuốc | Có | 21 | 147.597 | 108.113 | 185.643 | 87 |
| | Không | 9 | 127.038 | 85.835 | 164.178 | 65 |

## 3. Nhận xét (trong phạm vi dữ liệu mô phỏng)

- **Thời gian bác sĩ chiếm khoảng 70% chi phí nhân công.** Muốn giảm chi phí mỗi lượt thì phải dùng thời gian bác sĩ
  hiệu quả hơn (ví dụ to-be TB-05 gom lượt đọc kết quả), không phải cắt bớt các bước hành chính.
- **Bước hành chính (tiếp đón, thanh toán, bảo lãnh) rẻ về nhân công**, chỉ khoảng 11% chi phí, nhưng theo T44 lại là
  nơi người bệnh chờ nhiều. Ví dụ: gộp các lần thanh toán còn một lần mỗi lượt (đề xuất C3-03 ở T42, TB-03 ở C1 to-be)
  giảm thời gian thu ngân từ 333 xuống khoảng 189 phút trên 30 lượt, tức chỉ tiết kiệm khoảng **3.900 đồng/lượt**. Lợi
  ích chính của các thay đổi to-be này là **thời gian của người bệnh**, không phải chi phí nhân công. Báo cáo nên nói rõ
  điểm này khi so sánh as-is và to-be.
- Lượt có cận lâm sàng tốn thêm 26.000–45.000 đồng nhân công so với lượt không có; lượt bảo hiểm tư nhân tốn thêm khoảng
  17.000 đồng (thu ngân thu tạm ứng và nhân viên bảo lãnh).
- Để tham khảo: giá khám nội đa khoa người bệnh trả là 345.000 đồng (có hẹn) hoặc 550.000 đồng (không hẹn) theo bảng giá
  Vinmec Central Park (sheet `Don_gia`). Giá người bệnh trả gồm cả chi phí gián tiếp và lợi nhuận, nên **không** dùng
  để tính lãi lỗ từ bảng này.

## 4. Giới hạn và việc tiếp theo

- Thời gian mô phỏng, đơn giá từ cơ sở khác, chưa có chi phí gián tiếp và vật tư: kết quả là cận dưới, chỉ dùng để minh
  họa phương pháp và so sánh tương đối giữa các nhóm.
- T49 (mô phỏng SimPy as-is / to-be) có thể dùng cùng đơn giá trong `cost.xlsx` để so chi phí nhân công hai phương án.
- T51 (chương Phân tích) lấy Bảng 2–5; trích số từ `analysis/output/t48-*.csv`, không gõ tay.
