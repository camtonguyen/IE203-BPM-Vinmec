## 4.1. Điểm nghẽn và nguyên nhân gốc

Mục này xác định nguyên nhân khiến một lượt khám ngoại trú (C1) kéo dài và xếp thứ tự ưu tiên các khoảng chờ cần cải
tiến, bằng sơ đồ xương cá và biểu đồ Pareto. Cả hai công cụ chỉ dùng **dữ liệu thật**: phỏng vấn người bệnh BN-01,
BN-02, BN-03 [1], phỏng vấn bác sĩ và điều dưỡng [2], khảo sát 11 phản hồi [3] và mô hình BPMN C1. Event log mô phỏng
(T27) và biên bản mô phỏng BN-04 không được sử dụng. Do phỏng vấn và khảo sát dựa trên trí nhớ của một mẫu nhỏ, kết
quả chỉ cho biết hướng ưu tiên, chưa đủ để kết luận mức độ phổ biến.

### 4.1.1. Vấn đề cần giải thích

Vấn đề là **tổng thời gian một lượt khám ngoại trú quá dài**. Người bệnh tự ước tính khoảng 180 phút (BN-01), 255 phút
(BN-02) và 210 phút (BN-03) [1]. Trong khảo sát, 4/11 người trả lời có mặt tại bệnh viện từ 3 giờ trở lên [3].

### 4.1.2. Sơ đồ xương cá

Sơ đồ xương cá phân nguyên nhân theo sáu nhóm 6M: con người, phương pháp, hệ thống, cơ sở vật chất, môi trường và đo
lường (Hình 4.1). Mỗi nguyên nhân được ghi nguồn và nhóm lãng phí tương ứng (Hold: chờ đợi, Move: di chuyển, Overdo:
làm thừa).

![Sơ đồ xương cá C1](../../analysis/figures/fishbone-c1.png)

Hình 4.1. Sơ đồ xương cá nguyên nhân khiến một lượt khám ngoại trú quá dài

Nguồn: nhóm xây dựng từ phỏng vấn [1], [2], khảo sát [3] và mô hình BPMN C1.

Nhánh **phương pháp** có nhiều nguyên nhân nhất:

- Người bệnh đi tuần tự khám, cận lâm sàng, quay lại bác sĩ đọc kết quả; 5/10 người có cận lâm sàng chờ kết quả từ 31
  phút trở lên [3].
- Bảo lãnh viện phí chỉ bắt đầu sau khi khám xong, BN-01 chờ khoảng 25 phút để thu ngân gửi hồ sơ [1].
- Thu tiền nhiều lần (tạm ứng, chỉ định, viện phí, thuốc), mỗi lần ký 2 bảng kê và 1 biên lai; xếp hàng 5 đến 10 phút [1].
- Theo phỏng vấn, người bệnh không được báo thời gian chờ hay thứ tự, không được báo chi phí dự kiến khi kê toa [1].
  Khảo sát lại cho kết quả khác: điểm trung bình "được báo thời gian chờ" (C15.1) là 4,27/5 và "biết chi phí trước"
  (C15.5) là 4,36/5 [3]. Phỏng vấn (3 người bệnh) và khảo sát (11 người) nói khác nhau; mẫu nhỏ nên chưa kết luận
  được, cần hỏi thêm. Hai ý này được đánh dấu ⚠ ở Hình 4.1.
- Vòng chỉ định bổ sung quay lại thanh toán và cận lâm sàng.

Nhánh **con người** gồm: bác sĩ nghỉ trưa khi người bệnh đã có kết quả mà không ai báo (BN-02, 5/11 chọn "chờ bác sĩ
đọc kết quả" ở khảo sát [3]); điều dưỡng làm nhiều việc song song [2]; thu ngân phải tách phần BHYT và phần tự trả,
mất khoảng 10 phút (BN-03). Nhánh **môi trường** có buổi sáng 8:00 đến 10:00 đông, khoảng 15 đến 20 người chờ [2], và việc
trúng giờ nghỉ trưa làm BN-02 chờ thêm khoảng 90 phút. Nhánh **hệ thống** có kết quả lên ứng dụng sau vài tiếng và
không báo khi đã có (BN-01); nhánh **cơ sở vật chất** có nhiều điểm dịch vụ tách rời, người bệnh đi lại tới 9 lượt
theo mô hình C1.

Nhánh **đo lường** phản ánh một giới hạn của đề tài: bác sĩ và điều dưỡng đều cho biết các số thời gian họ nêu là ước
lượng từ trí nhớ, không phải số đo [2]. Do đó mọi số phút về thời gian chờ trong mục này đều do người trả lời nhớ lại.

### 4.1.3. Pareto theo tần suất nhắc đến

Câu hỏi C14 của khảo sát cho phép chọn nhiều điểm mà người bệnh phải chờ. 11 người cho 29 lượt chọn (Hình 4.2).

![Pareto theo tần suất](../../analysis/figures/pareto-diem-cho-c14.png)

Hình 4.2. Biểu đồ Pareto các điểm người bệnh phải chờ (khảo sát, n = 11, 29 lượt chọn)

Nguồn: khảo sát người bệnh [3], đọc ngày 01/12/2026.

"Đặt lịch / đăng ký" được nhắc nhiều nhất (7/29 lượt, 24,1%), tiếp theo là "chờ bác sĩ đọc kết quả" và "chờ vào phòng
khám" (cùng 5/29 lượt, 17,2%). Năm điểm đầu chiếm 82,8%. Do đơn vị là lượt chọn chứ không phải thời lượng chờ, biểu
đồ chỉ cho biết điểm nào được nhắc đến nhiều, chưa cho biết điểm nào chờ lâu nhất.

### 4.1.4. Pareto theo thời gian chờ

Để xếp hạng theo thời gian, nhóm cộng **cận dưới** của khoảng thời gian chờ mà mỗi người trả lời chọn cho từng bước
(câu C7 đến C11). Kết quả được trình bày ở Bảng 4.1 và Hình 4.3.

Bảng 4.1. Thời gian chờ tối thiểu theo bước (khảo sát, n = 11)

| Hạng | Bước (câu hỏi) | Số người trả lời | Tối thiểu (phút) | Tích lũy (phút) | Tỷ lệ | Tỷ lệ tích lũy |
|---|---|---|---|---|---|---|
| 1 | Chờ kết quả cận lâm sàng (C9) | 10 | 229 | 229 | 34,3% | 34,3% |
| 2 | Chờ vào khám (C8) | 11 | 177 | 406 | 26,5% | 60,9% |
| 3 | Đăng ký (C7) | 11 | 93 | 499 | 13,9% | 74,8% |
| 4 | Chờ nhận thuốc (C11) | 9 | 87 | 586 | 13,0% | 87,9% |
| 5 | Chờ thanh toán (C10) | 11 | 81 | 667 | 12,1% | 100,0% |
| | **Tổng** | | **667** | | **100,0%** | |

Nguồn: khảo sát người bệnh [3], đọc ngày 01/12/2026.

![Pareto theo thời gian](../../analysis/figures/pareto-thoi-gian-cho-c1.png)

Hình 4.3. Biểu đồ Pareto thời gian chờ tối thiểu theo bước (khảo sát, n = 11)

Nguồn: khảo sát người bệnh [3], đọc ngày 01/12/2026.

Chờ kết quả cận lâm sàng đứng đầu (229/667 phút, 34,3%), tiếp theo là chờ vào khám (26,5%); hai bước này chiếm 60,9%.
Thứ hạng không đổi khi tính theo cận trên của khoảng và khi bỏ phản hồi KS-07 (người chọn mức cao ở mọi bước, đóng
góp 255/667 phút).

Hai biểu đồ khác nhau ở bước đăng ký: bước này được nhắc nhiều nhất (7/29 lượt) nhưng thời gian chờ ngắn (chỉ 1/11 người
chờ từ 31 phút ở câu C7). Vì mục tiêu là rút ngắn tổng thời gian lượt khám, nhóm xếp ưu tiên theo thời gian chờ.

### 4.1.5. Nguyên nhân gốc và hướng ưu tiên

1. **Nguyên nhân gốc:** người bệnh đi tuần tự khám, cận lâm sàng, quay lại bác sĩ và không được báo tiến độ trong lúc
   chờ. Chờ kết quả cận lâm sàng là khoảng chờ lâu nhất (BN-01 hơn 60 phút, BN-03 khoảng 90 phút [1]).
2. Chờ vào khám đứng thứ hai. Nguyên nhân có thể liên quan là buổi sáng 8:00 đến 10:00 đông [2]. Hai người bệnh (BN-01,
   BN-02) cho biết không được báo thời gian chờ [1], nhưng khảo sát cho điểm cao ở ý này (C15.1: 4,27/5) [3], nên chưa
   khẳng định đây là nguyên nhân.
3. **Hướng cải tiến** (Mục 4.2 và 4.3): thông báo khi có kết quả và giờ quay lại qua ứng dụng hoặc tin nhắn; có thể
   thông báo số thứ tự và giờ chờ dự kiến (cần kiểm chứng thêm vì khảo sát và phỏng vấn chưa thống nhất); với người có bảo hiểm, gửi hồ sơ bảo lãnh tự động ngay khi bác sĩ kết luận và soạn
   thuốc song song với bảo lãnh.
4. **Giới hạn:** n = 11; số phút là cận dưới của khoảng chọn sẵn và do người trả lời nhớ lại. Kết quả chỉ cho thấy
   hướng ưu tiên; chưa có số đo thực tế tại bệnh viện.

## Tài liệu tham khảo (Mục 4.1)

Tiếng Việt

[1] Nhóm đồ án, "Biên bản phỏng vấn người bệnh BN-01, BN-02, BN-03," Đồ án IE203, Trường ĐH Công nghệ Thông tin, 27 và 28/11/2026.
[2] Nhóm đồ án, "Biên bản phỏng vấn bác sĩ PV-BS-01 và điều dưỡng PV-ĐD-01," Đồ án IE203, Trường ĐH Công nghệ Thông tin, 03/12/2026.
[3] Nhóm đồ án, "Dữ liệu khảo sát người bệnh (Google Form), 11 phản hồi," Đồ án IE203, Trường ĐH Công nghệ Thông tin, đọc ngày 01/12/2026.
