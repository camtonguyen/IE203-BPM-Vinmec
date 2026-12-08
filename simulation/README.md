# Mô phỏng SimPy quy trình khám ngoại trú C1: As-Is vs To-Be (T49)

- **Người thực hiện:** Đinh Hoàng Phát (MSSV: 26410086); hỗ trợ: Nguyễn Thị Cẩm Tố (26410134).
- **Mô hình đối chiếu:** C1 as-is ([C1-kham-ngoai-tru.bpmn](../bpmn/as-is/C1-kham-ngoai-tru.bpmn)), C1 to-be ([C1-kham-ngoai-tru.bpmn](../bpmn/to-be/C1-kham-ngoai-tru.bpmn)), bảng thay đổi TB-01–TB-08 ([to-be-changes.md](../analysis/to-be-changes.md)) và baseline định lượng PM4Py ([T44-dinh-luong.md](../analysis/T44-dinh-luong.md)).
- **Công cụ:** [`simulation/simulate_outpatient.py`](simulate_outpatient.py) (SimPy 4.1, Pandas, Numpy, Matplotlib). Bảng số tại `simulation/output/t49-*.csv`, biểu đồ tại `simulation/figures/t49-*.png`.

> **Dữ liệu mô phỏng.** Mô phỏng sử dụng các mốc thời gian công bố của Vinmec (nơi có nguồn công khai) kết hợp các giả định thời gian xử lý và năng lực nguồn lực của nhóm (xem mục 2 và [data/README.md](../data/README.md)). Kết quả dùng để **kiểm chứng định lượng các giả thuyết TB-01–TB-08** trong [to-be-changes.md](../analysis/to-be-changes.md), không phải số đo thực tế tại Bệnh viện Vinmec Central Park.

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

Mô phỏng sử dụng **Common Random Numbers (CRN)** trên **30 ngày làm việc độc lập** (mỗi ngày nhận bệnh trong cửa sổ 420 phút, tổng quan sát 480 phút/ngày, cùng tập 2.546 lượt bệnh nhân giữa As-Is và To-Be).

Bảng 1. Nguồn tham số đầu vào và cơ chế mô hình hóa TB-01–TB-08

| Thành phần | Giá trị trong mô phỏng | Nguồn / Giả định ⚠ |
|---|---|---|
| Tỉ lệ nhánh (hẹn, BHTN, CLS, đơn thuốc) | 50% đặt hẹn; 30% BHTN; 60% CLS (20% XN, 20% CĐHA, 20% cả hai); 70% đơn thuốc | Khớp `scripts/sinh_event_log_mau.py` (`L01–L30` trong `T44`) ⚠ |
| Khám lần 1 | `U(20, 40)` phút (+1–3 phút nếu kê đơn ở To-Be theo TB-06) | Vinmec công bố TB ~30 phút; phần cộng thêm là giả định TB-06 ⚠ |
| Trả kết quả xét nghiệm | `U(60, 120)` phút sau lấy mẫu | Vinmec công bố xét nghiệm đơn giản 1–2 giờ |
| Chờ bảo lãnh BHTN | As-Is: gửi `U(5, 10)` + duyệt `U(10, 35)` (15–45 phút); To-Be (TB-07): gửi = 0 | Vinmec công bố 15–45 phút; tách gửi/duyệt là giả định TB-07 ⚠ |
| Thời lượng thao tác & nguồn lực | Lễ tân (2), Điều dưỡng (2), Bác sĩ (6), KTV XN (2), KTV CĐHA (2), Thu ngân (3), Dược sĩ (2); tốc độ đến TB 5 phút/lượt | Thời lượng khớp [sinh_event_log_mau.py](../scripts/sinh_event_log_mau.py); năng lực quầy/phòng là giả định hiệu chỉnh khớp vùng `T44` ⚠ |
| TB-01 & TB-03 (App/QR) | 50% QR check-in (`U(1, 2)` phút, tải lễ tân 0,2); 60% trả App/QR (`U(1, 2)` phút, không xếp hàng thu ngân) | Giả định tỉ lệ chấp nhận App (kiểm tra độ nhạy 30%–70%) ⚠ |
| TB-04 & TB-05 | TB-04: +`U(0.5, 1.5)` phút xác nhận chi phí CLS; TB-05: `simpy.PriorityResource` ưu tiên Khám lần 2 (`priority=0`) | Kiểm chứng đánh đổi trong `analysis/to-be-changes.md` ⚠ |
| TB-08 (Song song nhà thuốc) | Dược sĩ soạn thuốc `U(3, 7)` phút song song với bảo lãnh/thanh toán; phát & tư vấn `U(2, 4.5)` phút | Giả định tách bước soạn/phát dựa trên TB-08 và TB-06 ⚠ |

---

## 3. So sánh tổng hợp As-Is vs To-Be (30 ngày mô phỏng)

Bảng 2. So sánh các chỉ số KPI chính giữa mô hình As-Is và To-Be (2.546 lượt/kịch bản; nguồn: [`t49-tong-hop-as-is-vs-to-be.csv`](output/t49-tong-hop-as-is-vs-to-be.csv))

| Chỉ số | As-Is | To-Be | Chênh lệch | Thay đổi (%) |
|---|---:|---:|---:|---:|
| Throughput TB (ca/ngày) | 84,87 | 84,87 | 0,00 | 0,0% |
| Thời gian chu kỳ TB (phút) | 202,75 | 172,47 | -30,28 | -14,9% |
| Thời gian chu kỳ Trung vị (phút) | 206,86 | 174,46 | -32,39 | -15,7% |
| Thời gian chu kỳ P90 (phút) | 317,94 | 263,15 | -54,79 | -17,2% |
| Chờ khám KPI M2 TB (phút) | 47,43 | 61,66 | +14,23 | +30,0% |
| Chờ khám lần 1 (phút) | 35,64 | 53,01 | +17,37 | +48,7% |
| Chờ khám lần 2 – đọc kết quả (phút) | 38,69 | 4,26 | -34,42 | -89,0% |
| Chờ tại quầy thu ngân (phút) | 1,02 | 0,02 | -1,00 | -98,3% |
| Chờ bảo lãnh BHTN (phút) | 30,40 | 22,61 | -7,79 | -25,6% |
| Chờ nhận thuốc (phút) | 6,63 | 2,59 | -4,04 | -60,9% |
| Tổng thời gian chờ NVA TB (phút) | 125,38 | 108,67 | -16,71 | -13,3% |
| Hiệu suất dòng chảy VA (%) | 34,29 | 36,31 | +2,02 | +5,9% |
| Số lần trả tiền tại quầy TB | 1,77 | 0,70 | -1,08 | -60,8% |

> **Đối chiếu baseline T44:** Mô hình SimPy As-Is vận hành sát vùng đặc trưng của `T44` ([T44-dinh-luong.md](../analysis/T44-dinh-luong.md)): Chờ khám KPI M2 `47,43` phút (T44: `41,1`), Chờ bảo lãnh `30,40` phút (T44: `26,3`), Hiệu suất dòng chảy VA `34,29%` (T44: `38,3%`), Số lần thanh toán tại quầy `1,77` (T44: `1,8`).

![So sánh chu trình và hiệu suất As-Is vs To-Be](figures/t49-so-sanh-as-is-to-be.png)

Hình 1. So sánh chỉ số chu trình, hiệu suất dòng chảy và phân bố thời gian chu kỳ giữa As-Is và To-Be (30 ngày mô phỏng, CRN)

---

## 4. Kết quả theo nhóm và hiệu suất sử dụng nguồn lực

Bảng 3. Thời gian chu kỳ và chờ khám theo nhóm cận lâm sàng và hình thức chi trả (nguồn: [`t49-theo-nhom.csv`](output/t49-theo-nhom.csv))

| Thuộc tính | Nhóm | Kịch bản | Số lượt | Chu kỳ TB (phút) | Chu kỳ P90 (phút) | Chờ khám M2 (phút) | Hiệu suất VA (%) |
|---|---|---|---:|---:|---:|---:|---:|
| Cận lâm sàng | Không | As-Is | 1.007 | 113,6 | 169,1 | 47,4 | 43,1% |
| | | To-Be | 1.007 | 110,3 | 175,0 | 61,7 | 42,1% |
| | Chỉ xét nghiệm | As-Is | 501 | 273,5 | 349,3 | 47,4 | 23,2% |
| | | To-Be | 501 | 225,7 | 293,6 | 61,0 | 25,8% |
| | Chỉ CĐHA | As-Is | 492 | 233,3 | 308,0 | 47,6 | 33,5% |
| | | To-Be | 492 | 183,1 | 243,1 | 61,9 | 39,5% |
| | Cả hai (song song) | As-Is | 546 | 274,7 | 350,0 | 47,3 | 29,0% |
| | | To-Be | 546 | 228,6 | 285,0 | 62,0 | 32,4% |
| Chi trả | Tự chi trả | As-Is | 1.802 | 189,9 | 306,4 | 44,6 | 37,0% |
| | | To-Be | 1.802 | 163,4 | 254,3 | 59,9 | 38,5% |
| | Bảo hiểm tư nhân | As-Is | 744 | 233,8 | 339,3 | 54,2 | 27,8% |
| | | To-Be | 744 | 194,3 | 282,1 | 65,8 | 30,9% |

Bảng 4. Mức sử dụng nguồn lực trung bình (nguồn: [`t49-su-dung-tai-nguyen.csv`](output/t49-su-dung-tai-nguyen.csv))

| Vai trò | As-Is (%) | To-Be (%) | Chênh lệch (%) |
|---|---:|---:|---:|
| Lễ tân | 40,0 | 18,2 | -21,8 |
| Điều dưỡng | 27,5 | 27,2 | -0,4 |
| Bác sĩ | 74,3 | 76,3 | +2,0 |
| KTV XN | 18,9 | 18,8 | -0,1 |
| KTV CĐHA | 50,8 | 49,6 | -1,2 |
| Thu ngân | 47,0 | 15,4 | -31,6 |
| Dược sĩ | 54,5 | 35,3 | -19,1 |

![Phân rã thời gian chờ và sử dụng nguồn lực](figures/t49-tai-nguyen-va-nut-co-chai.png)

Hình 2. Phân rã thời gian chờ theo công đoạn và mức sử dụng nguồn lực giữa As-Is và To-Be (mô phỏng)

---

## 5. Kiểm chứng giả thuyết, đánh đổi và phân tích độ nhạy

Bảng 5. Kết quả phân tích độ nhạy theo tỉ lệ dùng App, cơ chế ưu tiên TB-05, cao điểm cuối tuần và bổ sung Bác sĩ (nguồn: [`t49-phan-tich-do-nhay.csv`](output/t49-phan-tich-do-nhay.csv))

| Nhóm phân tích | Kịch bản | Chu kỳ TB (phút) | Chờ khám M2 (phút) | Chờ Khám 1 (phút) | Chờ Khám 2 (phút) | Tải Thu ngân (%) |
|---|---|---:|---:|---:|---:|---:|
| Tỉ lệ App (TB-01, TB-03) | App 30% | 174,96 | 61,48 | 52,53 | 4,49 | 27,5 |
| | App 50% | 172,84 | 61,67 | 52,88 | 4,14 | 19,5 |
| | App 70% | 171,01 | 61,75 | 53,16 | 4,04 | 11,7 |
| Đánh đổi TB-05 | To-Be (Không ưu tiên K2) | 192,85 | 53,99 | 45,34 | 49,20 | 15,8 |
| | To-Be (Có ưu tiên TB-05) | 172,47 | 61,66 | 53,01 | 4,26 | 15,4 |
| Cao điểm & Năng lực Bác sĩ | As-Is Thứ 7 (×1,5; 6 BS) | 344,78 | 64,52 | 47,46 | 49,54 | 76,6 |
| | To-Be Thứ 7 (×1,5; 6 BS) | 295,78 | 180,62 | 169,45 | 4,57 | 25,2 |
| | To-Be (+1 Bác sĩ, ngày thường) | **143,86** | **32,63** | **23,98** | **3,21** | 16,8 |
| | To-Be Thứ 7 (+1 Bác sĩ) | 242,16 | 126,35 | 115,18 | 3,87 | 28,5 |

![Phân tích độ nhạy và giải tỏa nút cổ chai](figures/t49-phan-tich-do-nhay.png)

Hình 3. Phân tích độ nhạy theo tỉ lệ dùng App (TB-01/TB-03), đánh đổi ưu tiên TB-05 và hiệu quả bổ sung +1 Bác sĩ (mô phỏng)

### Kết luận định lượng đối chiếu `analysis/to-be-changes.md`

1. **Nhóm giải pháp giảm thời gian rõ rệt:**
   - **TB-05 (Ưu tiên đọc kết quả)** giảm thời gian chờ Khám lần 2 từ `38,69 → 4,26` phút (**-89,0%**), kéo chu kỳ TB nhóm có CLS giảm ~46–50 phút (`Chỉ XN`: `273,5 → 225,7` phút; `Chỉ CĐHA`: `233,3 → 183,1` phút).
   - **TB-07 + TB-08 (Tự động gửi bảo lãnh ∥ Soạn thuốc)** giảm chờ bảo lãnh `30,40 → 22,61` phút (**-25,6%**) và chờ nhận thuốc `6,63 → 2,59` phút (**-60,9%**), giúp nhóm BHTN giảm chu kỳ TB `233,8 → 194,3` phút (-39,5 phút).
   - **TB-01 + TB-03 (App/QR)** giảm số lần trả tiền tại quầy từ `1,77 → 0,70` (**-60,8%**), giảm tải Lễ tân (`40,0% → 18,2%`) và Thu ngân (`47,0% → 15,4%`).
2. **Kiểm chứng điểm nghẽn dịch chuyển & đánh đổi của TB-05/TB-06 (khớp cảnh báo trong [to-be-changes.md](../analysis/to-be-changes.md)):**
   - Khi giữ nguyên 6 bác sĩ, *Chờ khám lần 1* tăng từ `35,64 → 53,01` phút (`KPI M2` tăng `47,43 → 61,66` phút) do: (i) TB-01 đẩy dòng khách qua tiếp đón nhanh hơn về phòng khám, (ii) TB-06 tăng thời gian tư vấn đơn thuốc (+1–3 phút), và (iii) TB-05 nhường ưu tiên cho lượt quay lại (`45,34 → 53,01` phút ở Khám 1 để đổi lấy `49,20 → 4,26` phút ở Khám 2).
   - Hiện tượng này đặc biệt rõ vào cao điểm Thứ 7 (`Chờ khám M2 = 180,62` phút nếu chỉ có 6 bác sĩ).
3. **Khuyến nghị triển khai kèm tái phân bổ nguồn lực:** Khi bổ sung **+1 bác sĩ** (từ 6 lên 7 bác sĩ, trong khi Lễ tân và Thu ngân đã giảm hơn một nửa tải nhờ số hóa), mô hình To-Be đạt cải thiện toàn diện: chu kỳ TB giảm xuống **`143,86` phút (-29,0%)** và Chờ khám KPI M2 giảm xuống **`32,63` phút (-31,2%)**.

---

## 6. Giới hạn mô phỏng

- Toàn bộ đầu vào về năng lực quầy/phòng, tỉ lệ sử dụng App và cường độ dòng bệnh nhân đến là giả định của nhóm (`⚠`), chưa hiệu chỉnh bằng số đo quan sát thực địa tại Vinmec Central Park.
- Khi có số liệu đo thời gian thực tế, chỉ cần cập nhật tham số trong [`simulation/simulate_outpatient.py`](simulate_outpatient.py) và chạy lại để tái xuất toàn bộ bảng và hình.

