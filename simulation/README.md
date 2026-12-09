# Mô phỏng SimPy quy trình khám ngoại trú C1: As-Is vs To-Be (T49)

- **Người thực hiện:** Đinh Hoàng Phát (MSSV: 26410086); hỗ trợ: Nguyễn Thị Cẩm Tố (26410134).
- **Mô hình đối chiếu:** C1 as-is ([C1-kham-ngoai-tru.bpmn](../bpmn/as-is/C1-kham-ngoai-tru.bpmn)), C1 to-be ([C1-kham-ngoai-tru.bpmn](../bpmn/to-be/C1-kham-ngoai-tru.bpmn)), bảng thay đổi TB-01–TB-08 ([to-be-changes.md](../analysis/to-be-changes.md)) và baseline định lượng PM4Py ([T44-dinh-luong.md](../analysis/T44-dinh-luong.md)).
- **Công cụ:** [`simulation/simulate_outpatient.py`](simulate_outpatient.py) (SimPy 4.1, Pandas, Numpy, Matplotlib). Bảng số tại `simulation/output/t49-*.csv`, biểu đồ tại `simulation/figures/t49-*.png`.

> **Dữ liệu mô phỏng.** Mô phỏng sử dụng các mốc thời gian công bố của Vinmec (nơi có nguồn công khai) kết hợp các giả định thời gian xử lý và năng lực nguồn lực của nhóm (xem Bảng 1 và [data/README.md](../data/README.md)). Kết quả dùng để **kiểm chứng định lượng các giả thuyết TB-01–TB-08** trong [to-be-changes.md](../analysis/to-be-changes.md), không phải số đo thực tế tại Bệnh viện Vinmec Central Park.

---

## 1. Cách chạy tái lập kết quả

```bash
pip install -r requirements.txt
python simulation/simulate_outpatient.py
# Tùy chọn số ngày lặp và seed:
python simulation/simulate_outpatient.py --replications 30 --seed 20261208
```

---

## 2. Thiết lập mô hình và phân biệt nguồn tham số

Mô phỏng sử dụng **Common Random Numbers (CRN)** trên **30 ngày làm việc độc lập** (mỗi ngày nhận bệnh trong cửa sổ 420 phút, cửa sổ quan sát hoàn tất ca 480 phút/ngày, cùng tập 2.546 lượt bệnh nhân giữa As-Is và To-Be).

Bảng 1. Nguồn tham số đầu vào và các giả định giữa As-Is và To-Be

| Thành phần | As-Is | To-Be | Nguồn / Giả định ⚠ |
|---|---|---|---|
| Tỉ lệ nhánh (hẹn, BHTN, CLS, thuốc) | 50% đặt hẹn (2/15 đến muộn); 30% BHTN; 60% CLS; 70% đơn thuốc | Giữ y nguyên | Khớp `scripts/sinh_event_log_mau.py` (`L01–L30`); không giả định TB-02 giảm tỉ lệ đến muộn ⚠ |
| Chờ thêm do đến trực tiếp / muộn | `U(5, 20)` phút | `U(5, 20)` phút | Khớp `sinh_event_log_mau.py`; khớp ghi chú TB-02 ("chỉ báo tin chưa chắc rút ngắn chờ thật") ⚠ |
| Tiếp đón tại quầy & QR check-in (TB-01) | 100% quầy `U(3, 10)` phút | 50% QR `U(1, 2)` phút (tải lễ tân 0,2); 50% quầy `U(3, 8)` phút | `U(3, 10)` khớp `sinh_event_log_mau.py`; tỉ lệ 50%, QR `U(1, 2)` và quầy `U(3, 8)` (bỏ lấy số) là giả định TB-01 ⚠ |
| Khám lần 1 (TB-06) | `U(20, 40)` phút | `U(20, 40)` + `U(1, 3)` phút nếu kê đơn | Vinmec công bố TB ~30 phút; cộng `U(1, 3)` phút xác nhận chi phí đơn thuốc là giả định TB-06 ⚠ |
| Xác nhận CLS (TB-04) | Không có | `+U(0.5, 1.5)` phút trước thanh toán CLS | Giả định thao tác xác nhận chỉ định & chi phí dự kiến theo TB-04 ⚠ |
| Trả kết quả CLS & Khám lần 2 (TB-05) | XN `U(60, 120)`p, CĐHA `U(15, 45)`p; `+U(2, 5)`p trễ nhận biết KQ; Khám 2 `priority=1` | Không cộng `U(2, 5)`p; Khám 2 ưu tiên (`priority=0`) | XN 1–2 giờ theo Vinmec công bố; CĐHA theo `sinh_event_log_mau.py`; bỏ trễ `U(2, 5)`p và ưu tiên là giả định TB-05 ⚠ |
| Bảo lãnh BHTN (TB-07) | Gửi `U(5, 10)` + duyệt `U(10, 35)` (15–45 phút) | Gửi = 0; duyệt `U(10, 35)` | Vinmec công bố 15–45 phút; tách phần gửi và duyệt là giả định TB-07 ⚠ |
| Thanh toán tại quầy & App/QR (TB-03) | 100% quầy `U(3, 10)` phút | 60% App/QR `U(1, 2)`p; 40% quầy `U(3, 10)`p | Quầy `U(3, 10)` khớp `sinh_event_log_mau.py`; tỉ lệ 60% và App `U(1, 2)`p là giả định TB-03 ⚠ |
| Nhà thuốc (TB-06 & TB-08) | Tuần tự `U(5, 20)` phút | Soạn song song `U(3, 7)`p + phát `U(2, 4.5)`p | As-Is khớp `sinh_event_log_mau.py`; tách soạn/phát rút gọn do giảm hỏi lại là giả định TB-06 + TB-08 ⚠ |
| Nguồn lực & tốc độ đến | Lễ tân (2), Điều dưỡng (2), Bác sĩ (6), KTV XN (2), KTV CĐHA (2), Thu ngân (3), Dược sĩ (2); đến TB 5 phút/lượt | Giữ y nguyên (kiểm tra thêm mức 7 BS cho cả 2 bản) | Giả định năng lực phòng khám và dòng bệnh nhân đến ⚠ |
| Cao điểm Thứ 7 (`peak_factor = 1,5`) | Nhân `1,5` cả cường độ đến (`mean_interarrival / 1,5`) lẫn thời gian phục vụ Lễ tân, Thu ngân quầy và chờ đến trực tiếp/muộn | Nhân `1,5` tương tự As-Is | Mở rộng từ `PEAK_FACTOR = 1,5` trong `data/README.md` và `sinh_event_log_mau.py` ⚠ |

---

## 3. So sánh tổng hợp As-Is vs To-Be (30 ngày mô phỏng, cùng 6 Bác sĩ)

Bảng 2. So sánh các chỉ số KPI chính giữa mô hình As-Is và To-Be (2.546 lượt đến/kịch bản; nguồn: [`t49-tong-hop-as-is-vs-to-be.csv`](output/t49-tong-hop-as-is-vs-to-be.csv))

| Chỉ số | As-Is | To-Be | Chênh lệch | Thay đổi (%) |
|---|---:|---:|---:|---:|
| Số lượt đến TB (ca/ngày) | 84,87 | 84,87 | 0,00 | 0,0% |
| Số ca hoàn tất trong 480 phút (ca/ngày) | 50,93 | 57,20 | +6,27 | +12,3% |
| Tỉ lệ hoàn tất trong 480 phút (%) | 60,02 | 67,40 | +7,38 | +12,3% |
| Thời gian chu kỳ TB (phút) | 205,47 | 178,05 | -27,42 | -13,3% |
| Thời gian chu kỳ Trung vị (phút) | 208,64 | 180,91 | -27,74 | -13,3% |
| Thời gian chu kỳ P90 (phút) | 321,15 | 270,28 | -50,87 | -15,8% |
| Chờ khám KPI M2 TB (phút) | 50,08 | 66,67 | +16,59 | +33,1% |
| Chờ khám lần 1 (phút) | 35,97 | 53,37 | +17,40 | +48,4% |
| Chờ khám lần 2 – đọc kết quả (phút) | 39,21 | 4,18 | -35,04 | -89,4% |
| Chờ tại quầy thu ngân (phút) | 0,95 | 0,02 | -0,93 | -97,7% |
| Chờ bảo lãnh BHTN (phút) | 30,40 | 22,67 | -7,73 | -25,4% |
| Chờ nhận thuốc (phút) | 6,43 | 2,64 | -3,78 | -58,9% |
| Tổng thời gian chờ NVA TB (phút) | 128,11 | 113,60 | -14,51 | -11,3% |
| Hiệu suất dòng chảy VA (%) | 33,66 | 34,75 | +1,09 | +3,3% |
| Số lần trả tiền tại quầy TB | 1,77 | 0,70 | -1,08 | -60,8% |

> **Đối chiếu baseline T44 và độ lệch:** Trong [T44-dinh-luong.md](../analysis/T44-dinh-luong.md) (`data/event_log.csv`), chu kỳ TB là `164,0` phút (chờ khám M2 `41,1` phút, hiệu suất VA `38,3%`, số lần thanh toán `1,8`). Mô hình As-Is SimPy có chu kỳ TB **`205,47` phút (cao hơn T44 khoảng +25,3%)** và chỉ **60,0%** lượt As-Is hoàn tất trong cửa sổ 480 phút quan sát. Độ lệch này xuất phát từ việc `scripts/sinh_event_log_mau.py` lấy mẫu độc lập từng lượt và chọn lại buổi/thời lượng nếu tràn giờ đóng cửa, còn SimPy mô phỏng hàng đợi cạnh tranh nguồn lực liên lượt (với 6 bác sĩ).

![So sánh chu trình và hiệu suất As-Is vs To-Be](figures/t49-so-sanh-as-is-to-be.png)

Hình 1. So sánh chỉ số chu trình, hiệu suất dòng chảy và phân bố thời gian chu kỳ giữa As-Is và To-Be (30 ngày mô phỏng, CRN)

---

## 4. Kết quả theo nhóm và hiệu suất sử dụng nguồn lực

Bảng 3. Thời gian chu kỳ và chờ khám theo nhóm cận lâm sàng và hình thức chi trả (nguồn: [`t49-theo-nhom.csv`](output/t49-theo-nhom.csv))

| Thuộc tính | Nhóm | Kịch bản | Số lượt | Chu kỳ TB (phút) | Chu kỳ P90 (phút) | Chờ khám M2 (phút) | Hiệu suất VA (%) |
|---|---|---|---:|---:|---:|---:|---:|
| Cận lâm sàng | Không | As-Is | 1.007 | 116,2 | 172,4 | 50,2 | 42,0% |
| | | To-Be | 1.007 | 116,3 | 180,3 | 67,2 | 39,4% |
| | Chỉ xét nghiệm | As-Is | 501 | 276,4 | 353,6 | 50,2 | 22,9% |
| | | To-Be | 501 | 230,6 | 295,6 | 65,6 | 25,3% |
| | Chỉ CĐHA | As-Is | 492 | 236,0 | 308,2 | 49,9 | 33,2% |
| | | To-Be | 492 | 189,1 | 255,5 | 66,7 | 38,2% |
| | Cả hai (song song) | As-Is | 546 | 277,5 | 354,3 | 50,0 | 28,6% |
| | | To-Be | 546 | 233,8 | 293,8 | 66,7 | 31,8% |
| Chi trả | Tự chi trả | As-Is | 1.802 | 192,6 | 308,9 | 47,3 | 36,2% |
| | | To-Be | 1.802 | 168,9 | 262,0 | 64,8 | 36,8% |
| | Bảo hiểm tư nhân | As-Is | 744 | 236,6 | 343,8 | 56,8 | 27,4% |
| | | To-Be | 744 | 200,3 | 284,9 | 71,1 | 29,7% |

Bảng 4. Mức sử dụng nguồn lực trung bình (nguồn: [`t49-su-dung-tai-nguyen.csv`](output/t49-su-dung-tai-nguyen.csv))

| Vai trò | As-Is (%) | To-Be (%) | Chênh lệch (%) |
|---|---:|---:|---:|
| Lễ tân | 39,8 | 18,0 | -21,8 |
| Điều dưỡng | 27,4 | 26,9 | -0,5 |
| Bác sĩ | 74,0 | 75,6 | +1,5 |
| KTV XN | 18,9 | 18,6 | -0,2 |
| KTV CĐHA | 50,5 | 49,3 | -1,2 |
| Thu ngân | 46,9 | 18,0 | -28,9 |
| Dược sĩ | 54,3 | 35,1 | -19,2 |

![Phân rã thời gian chờ và sử dụng nguồn lực](figures/t49-tai-nguyen-va-nut-co-chai.png)

Hình 2. Phân rã thời gian chờ theo công đoạn và mức sử dụng nguồn lực giữa As-Is và To-Be (mô phỏng)

---

## 5. Tách tác động từng cải tiến (Ablation) và Phân tích độ nhạy

Để tránh quy nhầm tác động giữa các giải pháp (ví dụ phần lớn mức giảm của nhóm BHTN thực chất đến từ TB-05 cho các ca có CLS), Bảng 5 đo mức thay đổi khi tắt lần lượt từng cờ `TB-05`, `TB-07`, `TB-08` từ cấu hình To-Be đầy đủ.

Bảng 5. Tách đóng góp riêng lẻ của TB-05, TB-07, TB-08 (nguồn: [`t49-tach-tac-dong-tb.csv`](output/t49-tach-tac-dong-tb.csv))

| Kịch bản | Chu kỳ TB (phút) | Chu kỳ nhóm có CLS (phút) | Chu kỳ nhóm BHTN (phút) | Chờ Khám 1 (phút) | Chờ Khám 2 (phút) | Chờ bảo lãnh BHTN (phút) | Chờ thuốc (phút) |
|---|---:|---:|---:|---:|---:|---:|---:|
| To-Be (Đầy đủ TB-01..TB-08) | 178,05 | 218,47 | 200,31 | 53,37 | 4,18 | 22,67 | 2,64 |
| To-Be (Tắt TB-05) | 200,31 | 260,83 | 220,74 | 45,37 | 49,32 | 22,36 | 3,58 |
| To-Be (Tắt TB-07) | 180,24 | 220,59 | 207,87 | 53,37 | 4,17 | 30,19 | 2,66 |
| To-Be (Tắt TB-08) | 185,79 | 226,20 | 209,20 | 53,37 | 4,18 | 22,67 | 4,28 |

Bảng 6. Phân tích độ nhạy theo tỉ lệ dùng App, ưu tiên TB-05 và đối chiếu cùng số Bác sĩ (6 BS vs 7 BS, ngày thường & Thứ 7; nguồn: [`t49-phan-tich-do-nhay.csv`](output/t49-phan-tich-do-nhay.csv))

| Nhóm phân tích | Kịch bản | Chu kỳ TB (phút) | Chờ khám M2 (phút) | Chờ Khám 1 (phút) | Chờ Khám 2 (phút) | Hoàn tất trong 480p (%) |
|---|---|---:|---:|---:|---:|---:|
| Tỉ lệ App (TB-01, TB-03) | App 30% | 180,79 | 66,42 | 52,70 | 4,18 | 66,3 |
| | App 50% | 178,77 | 66,70 | 53,21 | 4,10 | 67,4 |
| | App 70% | 176,50 | 66,47 | 53,25 | 4,40 | 67,4 |
| Đánh đổi TB-05 | To-Be (Không ưu tiên K2) | 200,31 | 58,67 | 45,37 | 49,32 | 60,4 |
| | To-Be (Có ưu tiên TB-05) | 178,05 | 66,67 | 53,37 | 4,18 | 67,4 |
| Ngày thường (cùng số BS) | As-Is (6 BS) | 205,47 | 50,08 | 35,97 | 39,21 | 60,0 |
| | To-Be (6 BS) | 178,05 | 66,67 | 53,37 | 4,18 | 67,4 |
| | As-Is (+1 BS, 7 BS) | 172,13 | 28,80 | 14,59 | 15,33 | 70,5 |
| | To-Be (+1 BS, 7 BS) | 149,49 | 37,84 | 24,54 | 3,07 | 76,2 |
| Cao điểm Thứ 7 (×1,5) | As-Is Thứ 7 (6 BS) | 348,15 | 68,46 | 48,00 | 50,07 | 39,2 |
| | To-Be Thứ 7 (6 BS) | 302,39 | 186,41 | 168,28 | 4,35 | 45,8 |
| | As-Is Thứ 7 (+1 BS, 7 BS) | 315,82 | 35,41 | 11,49 | 11,11 | 43,2 |
| | To-Be Thứ 7 (+1 BS, 7 BS) | 249,77 | 132,62 | 114,50 | 4,19 | 53,2 |

![Phân tích độ nhạy và đối chiếu cùng số bác sĩ](figures/t49-phan-tich-do-nhay.png)

Hình 3. Phân tích độ nhạy theo tỉ lệ dùng App, đánh đổi ưu tiên TB-05 và đối chiếu As-Is vs To-Be ở cùng số Bác sĩ (6 BS và 7 BS)

### Kết luận định lượng đối chiếu `analysis/to-be-changes.md`

1. **Đóng góp tách riêng của từng cải tiến (theo Bảng 5 – tắt từng cờ):**
   - **TB-05 (Báo có KQ & ưu tiên đọc kết quả)** tạo mức giảm lớn nhất: làm chu kỳ toàn hệ thống giảm **`22,26` phút** (`200,31 → 178,05`), nhóm có CLS giảm **`42,36` phút** (`260,83 → 218,47`), chờ Khám 2 giảm **`45,14` phút** (`49,32 → 4,18`). Phần lớn mức giảm của nhóm BHTN (`220,74 → 200,31`, giảm **`20,43` phút**) cũng đến từ TB-05 (do nhiều ca BHTN có làm CLS).
   - **TB-07 (Gửi hồ sơ bảo lãnh tự động)** giảm chờ bảo lãnh BHTN **`7,52` phút** (`30,19 → 22,67`) và giảm chu kỳ riêng nhóm BHTN **`7,56` phút** (`207,87 → 200,31`).
   - **TB-08 (Soạn thuốc song song chờ bảo lãnh/thanh toán)** giảm chờ nhận thuốc từ **`4,28` → `2,64` phút** (giảm **`1,64` phút** so với To-Be tắt TB-08; phần giảm từ `6,43` phút ở As-Is xuống `4,28` phút khi tắt TB-08 do dòng thanh toán App không còn dồn cục tại quầy thu ngân/nhà thuốc), đồng thời giảm chu kỳ nhóm BHTN **`8,89` phút** (`209,20 → 200,31`) và toàn hệ thống **`7,74` phút**.
   - **TB-01 + TB-03 (App/QR)** giảm số lần trả tiền tại quầy **`1,77 → 0,70`** (`-60,8%`), giảm tải Lễ tân (`39,8% → 18,0%`) và Thu ngân (`46,9% → 18,0%`).
2. **Kiểm chứng điểm nghẽn dịch chuyển & đánh đổi của TB-05/TB-06 (khớp cảnh báo trong [to-be-changes.md](../analysis/to-be-changes.md)):**
   - Khi giữ nguyên 6 bác sĩ, *Chờ khám lần 1* tăng `35,97 → 53,37` phút (`KPI M2` tăng `50,08 → 66,67` phút, `+33,1%`) do tiếp đón nhanh đẩy khách sớm lên phòng khám, TB-06 cộng `1–3` phút khi kê đơn và TB-05 ưu tiên Khám 2 (`+8,00` phút cho Khám 1 trong Bảng 5).
3. **So sánh đúng cùng số Bác sĩ (6 BS vs 7 BS):**
   - **Không** gộp tác động tăng +1 bác sĩ vào To-Be: tự việc tăng từ 6 lên 7 bác sĩ trong As-Is đã giảm chu kỳ từ `205,47 → 172,13` phút và chờ khám M2 từ `50,08 → 28,80` phút.
   - Khi so **cùng 7 bác sĩ** (`To-Be 7 BS` vs `As-Is 7 BS`): To-Be giảm thêm chu kỳ **`13,2%`** (`172,13 → 149,49` phút) và tăng tỉ lệ xong trong 480 phút (`70,5% → 76,2%`), nhưng **chờ khám M2 vẫn cao hơn `+31,4%`** (`28,80 → 37,84` phút). Tương tự vào cao điểm Thứ 7 cùng 7 bác sĩ, To-Be giảm chu kỳ **`20,9%`** (`315,82 → 249,77` phút) nhưng chờ khám M2 vẫn cao (`35,41 → 132,62` phút). Vì vậy, muốn giữ `KPI M2` không tăng khi triển khai TB-05/TB-06, cần điều tiết riêng tỉ lệ ưu tiên lượt quay lại hoặc bổ sung bác sĩ trực ca cao điểm song hành với tái phân bổ nhân sự quầy lễ tân/thu ngân.

---

## 6. Giới hạn mô phỏng

- Toàn bộ đầu vào về năng lực quầy/phòng, tỉ lệ sử dụng App, các tham số đánh dấu `⚠` ở Bảng 1 và mức nhân cao điểm Thứ 7 (`1,5`) là giả định của nhóm, chưa hiệu chỉnh bằng số đo quan sát thực địa tại Vinmec Central Park.
- Khi có số liệu đo thời gian thực tế, chỉ cần cập nhật tham số trong [`simulation/simulate_outpatient.py`](simulate_outpatient.py) và chạy lại để tái xuất toàn bộ bảng và hình.
