# CHƯƠNG 4. ĐỀ XUẤT CẢI TIẾN QUY TRÌNH

## 4.4. So sánh as-is và to-be theo mô phỏng

### 4.4.1. So sánh thời gian as-is và to-be

Mô phỏng SimPy của nhóm [30] so sánh hai kịch bản của quy trình khám ngoại trú C1 trong 30 ngày mô phỏng. Cả hai kịch bản dùng cùng 6 bác sĩ, cùng tập 2.546 lượt đến và cùng cửa sổ quan sát hoàn tất 480 phút mỗi ngày. Mô hình kết hợp thông tin công khai với giả định của nhóm về năng lực phục vụ và thời lượng xử lý. Các chỉ số dưới đây là kết quả mô phỏng, chưa được xác nhận bằng số đo tại Vinmec [30].

**Bảng 4.3. So sánh kết quả mô phỏng C1 as-is và to-be với cùng 6 bác sĩ [30]**

| Chỉ số | As-is | To-be | Chênh lệch |
|---|---:|---:|---:|
| Thời gian chu kỳ trung bình | 205,47 phút | 178,05 phút | Giảm 27,42 phút (13,3%) |
| Tỉ lệ hoàn tất trong 480 phút | 60,02% | 67,40% | Tăng 7,38 điểm phần trăm |
| Thời gian trong hàng chờ khám lần đầu, trung bình | 35,97 phút | 53,37 phút | Tăng 17,40 phút (48,4%) |
| Thời gian chờ khám theo KPI M2, trung bình | 50,08 phút | 66,67 phút | Tăng 16,59 phút (33,1%) |

KPI M2 đo từ lúc kết thúc tiếp nhận đến lúc bắt đầu khám lần đầu, bao gồm thời gian chờ và đo sinh hiệu. Chỉ số chờ khám lần đầu chỉ tính từ lúc người bệnh vào hàng đợi bác sĩ đến lúc bắt đầu khám [30].

Chu kỳ trung bình giảm dù thời gian chờ khám lần đầu tăng. Mức giảm lớn nhất đến từ việc thông báo có kết quả và ưu tiên lượt quay lại để bác sĩ đọc kết quả theo TB-05. Thời gian chờ khám lần hai giảm từ **39,21 xuống 4,18 phút**. Với cùng số bác sĩ, tiếp nhận nhanh hơn đưa người bệnh vào hàng khám sớm hơn, trong khi lượt quay lại đọc kết quả được ưu tiên và bác sĩ dành thêm thời gian xác nhận chi phí đơn thuốc. Các thay đổi này góp phần làm tăng thời gian chờ khám lần đầu trong mô hình [30].

![Kết quả mô phỏng thời gian chu kỳ, chờ đọc kết quả và chờ khám lần đầu của C1](../../design/figures/c1-as-is-vs-to-be-ket-qua.png)

**Hình 4.2. Kết quả mô phỏng C1 as-is và to-be với cùng 6 bác sĩ.** Nguồn: [31], số liệu làm tròn từ [30].

### 4.4.2. So sánh chi phí as-is và to-be

Mô phỏng [30] chưa ước tính chi phí nhân công cho kịch bản to-be. Thời gian chu kỳ bao gồm cả thời gian người bệnh chờ. Mức giảm thời gian chu kỳ vì vậy chưa cung cấp căn cứ để xác định khoản tiết kiệm chi phí nhân công [30].

Dựa trên 30 lượt mô phỏng, phân tích chi phí của nhóm [32] ước tính gộp các lần thanh toán thành một lần mỗi lượt có thể giảm khoảng **3.900 đồng chi phí nhân công thu ngân mỗi lượt khám**. Đây là ước tính riêng của phân tích chi phí [32], không phải kết quả mô phỏng SimPy [30] hay số đo thực tế tại Vinmec.

## Tài liệu tham khảo

[30] Đ. H. Phát và N. T. C. Tố, “Mô phỏng SimPy quy trình khám ngoại trú C1: As-is và to-be,” T49, đồ án IE203, 2026. [Trực tuyến]. Địa chỉ: [Thiết lập và kết quả T49](../../simulation/README.md), [CSV tổng hợp](../../simulation/output/t49-tong-hop-as-is-vs-to-be.csv) và [mã mô phỏng](../../simulation/simulate_outpatient.py).

[31] Nhóm đồ án IE203, “Hình so sánh C1 as-is và to-be,” T52, 2026, Hình T52-2. [Trực tuyến]. Địa chỉ: [Tài liệu và nguồn số liệu của hình](../../design/figures/c1-as-is-vs-to-be.md).

[32] N. Q. Hòa, “Định lượng chi phí nhân công mỗi lượt khám,” đồ án IE203, 2026. [Trực tuyến]. Địa chỉ: [Phân tích chi phí](../../analysis/T48-chi-phi.md).
