# Định lượng thời gian và chất lượng C1 bằng PM4Py (T44)

- **Người thực hiện:** Nguyễn Quang Hòa (26410042). Ngày chạy: 06/12/2026.
- **Dữ liệu:** `data/event_log.csv` (T27), 30 lượt L01–L30, 317 dòng. Ba lượt ngoài Vinmec L31–L33 bị loại theo
  hướng dẫn trong `data/README.md`.
- **Công cụ:** [`analysis/t44_dinh_luong.py`](t44_dinh_luong.py) và notebook [`analysis/quantitative.ipynb`](quantitative.ipynb) (chạy lại script, hiện bảng và hình), PM4Py 2.7, pandas, matplotlib, Graphviz (vẽ DFG).
  Bảng số ở `analysis/output/t44-*.csv`, hình ở `analysis/figures/t44-*.png`.

> **Dữ liệu mô phỏng.** `event_log.csv` không phải số đo tại Vinmec (xem `data/README.md`). Các con số dưới đây chỉ
> cho thấy **cách** nhóm định lượng quy trình; không dùng để kết luận Vinmec chờ bao lâu. Khi có số đo thật, thay file
> log và chạy lại script, mọi bảng và hình được tạo lại.

## 1. Cách chạy

```bash
pip install -r requirements.txt     # cần thêm Graphviz (brew install graphviz / apt install graphviz) để vẽ DFG
python analysis/t44_dinh_luong.py
# hoặc mở analysis/quantitative.ipynb và chạy tất cả các ô
```

## 2. Định nghĩa chỉ số

**Bảng 1. Chỉ số định lượng**

| Chỉ số | Cách tính | Ghi chú |
|---|---|---|
| Thời gian chu kỳ | Từ `start_time` đầu tiên đến `end_time` cuối cùng của lượt | Không cộng dồn thời lượng các dòng vì có dòng chồng giờ (cận lâm sàng song song, quy tắc 5) |
| Chờ khám (KPI M2) | Hết *Tiếp đón - mở hồ sơ* → bắt đầu *Khám lần 1* | Theo định nghĩa KPI trong `data/HUONG-DAN-GHI-THOI-GIAN.md` |
| Hiệu suất dòng chảy | Số phút có hoạt động VA ÷ thời gian chu kỳ | Mỗi phút chỉ tính một lần, ưu tiên VA > BVA > NVA khi có dòng chồng giờ. Phân loại VA/BVA/NVA theo T42 (`analysis/T42-va-bva-nva-C1-C3.md`) |
| Tỉ lệ thời gian chờ | Số phút NVA (chờ, di chuyển) ÷ thời gian chu kỳ | |
| Số lần thanh toán | Số dòng *Thanh toán* trong lượt | Dùng làm chỉ số chất lượng: người bệnh phải quay lại quầy bao nhiêu lần |

Ghi chú kỹ thuật: hàm `pm4py.get_all_case_durations` của bản 2.7.x báo lỗi khi log có cột thời gian bắt đầu và trả danh
sách đã sắp xếp (mất mã lượt), nên script tính thời gian chu kỳ bằng pandas; PM4Py dùng để chuẩn hóa log, đếm biến thể
và vẽ DFG.

## 3. Kết quả tổng hợp

**Bảng 2. Chỉ số tổng hợp, 30 lượt (mô phỏng)**

| Chỉ số | Trung bình | Trung vị | P90 | Nhỏ nhất | Lớn nhất |
|---|---|---|---|---|---|
| Thời gian chu kỳ (phút) | 164,0 | 172,0 | 235,5 | 74 | 251 |
| Chờ khám theo KPI M2 (phút) | 41,1 | 42,5 | 56,2 | 18 | 66 |
| Hiệu suất dòng chảy (%) | 38,3 | 36,7 | 54,3 | 22,5 | 59,8 |
| Tỉ lệ thời gian chờ (%) | 49,8 | 50,4 | 66,7 | 21,6 | 72,2 |
| Số lần thanh toán | 1,8 | 2 | 3 | 1 | 3 |

**Bảng 3. Phân bổ tổng thời gian chu kỳ của 30 lượt theo loại hoạt động (mô phỏng)**

| Loại | Phút | Tỉ lệ |
|---|---|---|
| VA – tạo giá trị | 1.771 | 36,0% |
| BVA – cần cho bệnh viện | 544 | 11,1% |
| NVA – chờ, di chuyển | 2.604 | 52,9% |

Hơn một nửa thời gian người bệnh ở bệnh viện là chờ. Con số VA còn được ước lượng **cao** vì *Lĩnh thuốc* trong log gồm
cả thời gian chờ ở nhà thuốc nhưng được tính là VA (xem T42).

## 4. Theo hoạt động

**Bảng 4. Thời lượng từng hoạt động (phút, mô phỏng), sắp theo tổng thời gian**

| Hoạt động | Loại | Số lần | TB | Trung vị | P90 | Max | Tổng |
|---|---|---|---|---|---|---|---|
| Chờ kết quả | NVA | 18 | 58,7 | 51,0 | 108,4 | 120 | 1.056 |
| Khám lần 1 | VA | 30 | 29,5 | 29,5 | 35,2 | 40 | 885 |
| Chờ khám | NVA | 30 | 25,3 | 22,0 | 40,4 | 49 | 760 |
| Chờ cận lâm sàng | NVA | 24 | 15,2 | 15,5 | 26,4 | 28 | 366 |
| Thanh toán | BVA | 53 | 6,3 | 6,0 | 9,0 | 10 | 333 |
| Chờ đo sinh hiệu | NVA | 30 | 9,3 | 8,5 | 14,0 | 22 | 280 |
| Lĩnh thuốc | VA | 21 | 11,8 | 12,0 | 18,0 | 20 | 247 |
| Chẩn đoán hình ảnh | VA | 12 | 20,2 | 21,0 | 26,9 | 30 | 243 |
| Chờ bảo lãnh | NVA | 9 | 26,3 | 28,0 | 32,2 | 37 | 237 |
| Tiếp đón - mở hồ sơ | BVA | 30 | 7,0 | 7,0 | 10,0 | 12 | 211 |
| Khám lần 2 - đọc kết quả | VA | 18 | 10,1 | 10,0 | 13,0 | 14 | 181 |
| Đo sinh hiệu | VA | 30 | 4,5 | 4,0 | 6,0 | 6 | 136 |
| Xét nghiệm - lấy mẫu | VA | 12 | 6,6 | 6,0 | 9,8 | 10 | 79 |

![Tổng thời gian theo hoạt động](figures/t44-tong-thoi-gian-theo-hoat-dong.png)

Hình 1. Tổng thời gian theo hoạt động trên 30 lượt, tô màu theo VA/BVA/NVA (mô phỏng; cộng thô thời lượng các dòng,
nên có phần chồng giờ ở lượt làm cả xét nghiệm và CĐHA)

Ba điểm chờ lớn nhất là **chờ kết quả**, **chờ khám** và **chờ cận lâm sàng**; *Thanh toán* tuy mỗi lần ngắn nhưng
xảy ra 53 lần trên 30 lượt. Biểu đồ Pareto các nguyên nhân là việc của T43 (Vy); bảng này cung cấp số cho T43.

## 5. Theo nhóm lượt khám

**Bảng 5. Thời gian chu kỳ và chờ khám theo nhóm (phút, mô phỏng)**

| Thuộc tính | Nhóm | Số lượt | Chu kỳ TB | Chu kỳ max | Chờ khám TB | Hiệu suất dòng chảy TB |
|---|---|---|---|---|---|---|
| Cách đến | Có lịch hẹn | 13 | 146,9 | 226 | 38,3 | 40% |
| | Đến muộn so với hẹn | 2 | 191,0 | 240 | 57,5 | 24% |
| | Đến trực tiếp | 15 | 175,1 | 251 | 41,4 | 39% |
| Chi trả | Bảo hiểm tư nhân | 9 | 178,8 | 243 | 48,9 | 35% |
| | Tự chi trả | 21 | 157,6 | 251 | 37,8 | 40% |
| Cận lâm sàng | Không | 12 | 104,2 | 142 | 40,6 | 44% |
| | Chỉ xét nghiệm | 6 | 221,2 | 240 | 39,2 | 27% |
| | Chỉ CĐHA | 6 | 179,7 | 203 | 45,8 | 39% |
| | Cả hai | 6 | 210,7 | 251 | 39,5 | 37% |
| Đơn thuốc | Có | 21 | 177,1 | 251 | 40,1 | 38% |
| | Không | 9 | 133,3 | 209 | 43,6 | 39% |

![Phân bổ thời gian theo loại cận lâm sàng](figures/t44-phan-bo-thoi-gian-theo-cls.png)

Hình 2. Phút trung bình mỗi lượt theo VA/BVA/NVA, chia theo loại cận lâm sàng (mô phỏng)

![Thời gian chu kỳ theo loại cận lâm sàng](figures/t44-chu-ky-theo-cls.png)

Hình 3. Phân bố thời gian chu kỳ theo loại cận lâm sàng; đường đứt là ngưỡng 180 phút (mô phỏng)

Đọc kết quả (trong phạm vi dữ liệu mô phỏng):

- Có cận lâm sàng làm thời gian chu kỳ tăng gấp đôi (104 → 180–221 phút). Lượt chỉ xét nghiệm có hiệu suất dòng chảy
  thấp nhất (27%) vì phần lớn thời gian là *Chờ kết quả* 60–120 phút, phần này người bệnh không làm gì.
- Lượt bảo hiểm tư nhân dài hơn tự chi trả khoảng 21 phút trung bình, chủ yếu do *Chờ bảo lãnh* (15–37 phút) và
  thanh toán thêm lần tạm ứng.
- Đặt lịch hẹn rút ngắn thời gian chu kỳ khoảng 28 phút so với đến trực tiếp, nhưng chờ khám chỉ giảm khoảng 3 phút:
  phần rút ngắn chủ yếu nằm ở các bước sau khám, nên cần số đo thật để biết lịch hẹn có thực sự giảm chờ khám không.

## 6. Biến thể quy trình (PM4Py)

PM4Py tìm được **14 biến thể** trên 30 lượt. Bốn biến thể phổ biến nhất mỗi biến thể có 4 lượt:

**Bảng 6. Bốn biến thể phổ biến nhất (mô phỏng)**

| # | Biến thể | Số lượt |
|---|---|---|
| 1 | Tiếp đón → Chờ đo sinh hiệu → Đo sinh hiệu → Chờ khám → Khám lần 1 → Thanh toán → Lĩnh thuốc | 4 |
| 2 | … Khám lần 1 → Thanh toán → Chờ cận lâm sàng → Xét nghiệm → Chờ kết quả → Khám lần 2 → Thanh toán → Lĩnh thuốc | 4 |
| 3 | … Khám lần 1 → Thanh toán (không đơn thuốc) | 4 |
| 4 | Tiếp đón → **Thanh toán (tạm ứng bảo lãnh)** → Chờ đo sinh hiệu → … → Khám lần 1 → Chờ bảo lãnh → Thanh toán → Lĩnh thuốc | 3 |

Danh sách đủ ở `analysis/output/t44-bien-the.csv`.

![DFG tần suất](figures/t44-dfg-tan-suat.png)

Hình 4. Đồ thị trực tiếp theo sau (DFG) theo tần suất, khám phá bằng PM4Py từ event log mô phỏng

DFG khớp với BPMN C1 as-is ở các nhánh chính: tiếp đón → đo sinh hiệu → khám → (cận lâm sàng) → đọc kết quả → thanh
toán → lĩnh thuốc; nhánh bảo hiểm tư nhân có *Thanh toán* ngay sau tiếp đón (tạm ứng) và *Chờ bảo lãnh* trước lần thanh
toán cuối. Log chưa có các nhánh cấp cứu, hội chẩn, chỉ định bổ sung, chuyển viện, nhập viện, nên chưa kiểm được các
nhánh đó của BPMN.

## 7. Chỉ số chất lượng

**Bảng 7. Chỉ số chất lượng trên 30 lượt (mô phỏng)**

| Chỉ số | Kết quả |
|---|---|
| Lượt chờ khám (KPI M2) > 30 phút | 22/30 |
| Lượt có thời gian chu kỳ > 180 phút | 15/30 |
| Lượt phải thanh toán ≥ 3 lần | 5/30 |
| Lượt đến muộn so với giờ hẹn | 2/30 |
| Lượt có chỉ định bổ sung, khám lại (làm lại) | 0 – log chưa ghi hoạt động này |

Ngưỡng 30 phút và 180 phút là **giả định của nhóm** để đếm, không phải chuẩn của Vinmec hay Bộ Y tế ⚠. Event log không
có dữ liệu về sai sót (nhầm người bệnh, sai đơn thuốc) nên chất lượng ở đây chỉ đo bằng thời gian chờ và số lần quay lại
quầy.

## 8. Giới hạn và việc tiếp theo

- Toàn bộ số liệu là mô phỏng; khoảng thời gian do script `scripts/sinh_event_log_mau.py` sinh ra theo giả định. Kết quả
  phản ánh giả định đó nhiều hơn là thực tế.
- Log không có khoảng trống giữa các dòng (đi lại ≤ 3 phút không ghi), nên phần "di chuyển" bằng 0.
- *Lĩnh thuốc* gộp cả chờ, nên hiệu suất dòng chảy bị ước lượng cao.
- Số trong file này dùng cho: T43 (Pareto các điểm chờ), T48 (chi phí mỗi lượt khám: nhân thời lượng hoạt động với
  đơn giá trong `data/cost_rates.csv`), T49 (so sánh với mô phỏng SimPy), T51 (chương Phân tích).
