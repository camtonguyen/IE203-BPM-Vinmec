# T52 – Hình so sánh C1 as-is và to-be

![Hình T52-1. So sánh từng bước của quy trình khám ngoại trú C1 as-is và to-be](c1-as-is-vs-to-be.png)

Hình T52-1. So sánh từng bước của quy trình khám ngoại trú C1 as-is và to-be, kèm thời gian mô phỏng.

![Hình T52-2. Kết quả mô phỏng C1 as-is và to-be](c1-as-is-vs-to-be-ket-qua.png)

Hình T52-2. Kết quả mô phỏng C1 as-is và to-be: thời gian, lý do chờ khám lần đầu tăng và ba bước tự động.

![Hình T52-3. Tổng quan C1 as-is và to-be theo bố cục slide của nhóm](c1-as-is-vs-to-be-tong-quan.png)

Hình T52-3. Tổng quan C1 as-is và to-be theo bố cục slide của nhóm.

(Số hình là số tạm theo T52; T54 đánh lại khi ghép báo cáo. Khổ 1920 × 1080, dùng cho slide và báo cáo.)

## Nguồn

Bảng T52-1. Nguồn số liệu trong hình

| Nội dung | Nguồn |
|---|---|
| Sáu giai đoạn as-is | `bpmn/as-is/C1-kham-ngoai-tru.bpmn` (gộp theo giai đoạn người bệnh đi qua) |
| Sáu giai đoạn to-be | `bpmn/to-be/C1-kham-ngoai-tru.bpmn`, thay đổi TB-01 đến TB-08 trong `analysis/to-be-changes.md` |
| Thời gian chu kỳ trung bình 205,47 → 178,05 phút (−13,3%) | `simulation/output/t49-tong-hop-as-is-vs-to-be.csv` |
| Hiệu suất dòng chảy (VA) 33,66% → 34,75% | như trên |
| Chờ khám trung bình (KPI M2) 50,08 → 66,67 phút (+33,1%) | như trên |

## Bước tự động trong to-be

Chỉ ba bước do hệ thống My Vinmec / HIS làm (`analysis/to-be-changes.md`, mục 3):

- Gửi số thứ tự và giờ chờ dự kiến (TB-02).
- Báo có kết quả và giờ quay lại (TB-05).
- Gửi hồ sơ bảo lãnh tự động (TB-07). Thu ngân vẫn xác nhận kết quả; thời gian công ty bảo hiểm duyệt không đổi.

Quét QR, thanh toán qua app hoặc QR là người bệnh tự làm; soạn thuốc song song vẫn do nhà thuốc làm. Khi chạy thử trên Camunda, ba bước tự động chưa gọi hệ thống thật nào.

## Thời gian từng bước (phút, mô phỏng T49)

Bảng T52-2. Thời gian từng bước trên hình

| Bước | As-is | To-be | Loại số |
|---|---|---|---|
| 1. Tiếp đón | 3–10 | QR 1–2; tại quầy 3–8 | Giả định đầu vào |
| 2. Chờ khám lần 1 | 36,0 | 53,4 | Trung bình mô phỏng |
| 3. Khám lần 1 | 20–40 | 20–40; thêm 1–3 nếu kê đơn | Giả định đầu vào |
| 4. Chờ đọc kết quả (khám lần 2) | 39,2 | 4,2 | Trung bình mô phỏng |
| 5. Thanh toán | Tại quầy 3–10 | Qua app 1–2 | Giả định đầu vào |
| 5. Chờ bảo lãnh (bảo hiểm tư nhân) | 30,4 | 22,7 | Trung bình mô phỏng |
| 6. Chờ nhận thuốc | 6,4 | 2,6 | Trung bình mô phỏng |

Nguồn: `simulation/README.md` (Bảng 1: giả định đầu vào) và `simulation/output/t49-tong-hop-as-is-vs-to-be.csv`. To-be còn 40% lượt trả tiền tại quầy (3–10 phút) và thêm 0,5–1,5 phút xác nhận chỉ định khi có cận lâm sàng.

## Chi tiết giúp người bệnh chủ động thời gian

Đây là lợi ích kỳ vọng của thiết kế, chưa đo ở người bệnh thật.

Bảng T52-3. Chi tiết giúp người bệnh chủ động thời gian

| Bước | Chi tiết | Người bệnh được gì | Thay đổi |
|---|---|---|---|
| 1 | Khai hồ sơ trên app, đến nơi quét QR | Làm thủ tục trước, đến quầy ít hơn | TB-01 |
| 2 | Nhận số thứ tự và giờ chờ dự kiến | Biết phải chờ bao lâu. Chỉ báo tin thì chưa chắc rút ngắn thời gian chờ | TB-02 |
| 4 | Được báo khi có kết quả và giờ quay lại | Không phải ngồi chờ hoặc tự đi hỏi | TB-05 |
| 5 | Trả tiền qua app hoặc QR | Bớt xếp hàng ở thu ngân | TB-03 |

## Lời thuyết trình gợi ý

1. Hàng trên là quy trình hiện tại: người bệnh làm thủ tục tại quầy, chờ khám, chờ kết quả và trả tiền nhiều lần.
2. Hàng dưới là đề xuất. Cột cuối cho thấy người bệnh được gì: làm thủ tục trước, biết giờ chờ, biết giờ quay lại, bớt xếp hàng trả tiền.
3. Theo mô phỏng, chờ đọc kết quả giảm từ 39,2 còn 4,2 phút; cả lượt khám giảm từ 205,5 còn 178,1 phút.
4. Đánh đổi: chờ khám lần đầu tăng từ 36,0 lên 53,4 phút, vì vẫn 6 bác sĩ mà người quay lại được ưu tiên, người mới đến phòng khám sớm hơn và bác sĩ thêm bước xác nhận chi phí đơn thuốc.

## Giới hạn

- Cả ba chỉ số là số **mô phỏng** SimPy (T49; 30 ngày, 6 bác sĩ), không phải số đo tại bệnh viện. Nhiều tham số đầu vào là giả định của nhóm (`simulation/README.md`, Bảng 1).
- Chu kỳ as-is của mô phỏng (205,47 phút) khác con số 164,0 phút tính từ event log (T44); `simulation/README.md` mục 3 giải thích độ lệch. Không trộn hai bộ số khi so sánh.
- Chờ khám tăng khi giữ nguyên số bác sĩ: tiếp đón nhanh hơn đưa người bệnh lên phòng khám sớm, thêm bước xác nhận chi phí đơn thuốc, và ưu tiên lượt quay lại đọc kết quả.
- Hình chỉ nói về C1.

File gốc chỉnh sửa được: Figma, file "UI KIT (Copy)", frame "T52 · GV 1 · So sánh từng bước" (node `6126:563`) và "T52 · GV 2 · Kết quả và đánh đổi" (node `6126:638`); Hình T52-3 là frame "T52 · Slide so sánh AS-IS và TO-BE" (node `6126:478`). File riêng tư, cần chia sẻ quyền xem cho nhóm.
