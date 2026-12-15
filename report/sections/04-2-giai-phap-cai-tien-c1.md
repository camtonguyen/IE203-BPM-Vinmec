## 4.2. Đề xuất giải pháp cải tiến (C1 Khám ngoại trú)

> Người viết: Nguyễn Thị Cẩm Tố (26410134). Mục này nêu giải pháp của C1; giải pháp riêng của C3 (TB-09 đến TB-12) do Huỳnh Duy Phúc viết. Số Bảng và số tài liệu tham khảo [n] sẽ được đánh lại khi ghép.

Giải pháp được chọn theo heuristic thiết kế lại quy trình (H1 loại bỏ, H4 sắp xếp lại, H5 song song hóa, H7 tối ưu
nguồn lực, H8 tối ưu giao tiếp, H9 tự động hóa) [1], và mỗi giải pháp đi kèm lãng phí hoặc điểm đau mà nó xử lý,
lấy từ phân tích ở Mục 3.2, 3.3 và 4.1. Mức cải thiện nêu ở đây là giả thuyết cho đến khi mô phỏng kiểm tra (Mục 4.4).

**Bảng 4.2. Danh mục giải pháp cải tiến đề xuất cho C1**

| Mã | Giải pháp | Nhóm | Heuristic | Lãng phí xử lý | Bằng chứng | Đánh đổi cần xác minh |
|---|---|---|---|---|---|---|
| TB-01 | Check-in bằng QR cho người đã khai hồ sơ trên app; bỏ bước lấy số riêng | Công nghệ | H9, H1 | Hold, Overdo | 3/11 người chọn tiếp đón, check-in là bước tốn thời gian nhất [2]; BN-01 đặt lịch trên app nhưng vẫn qua quầy [3] | Người không dùng app vẫn đi nhánh quầy; định danh ≥ 2 thông tin giữ nguyên |
| TB-02 | Gửi số thứ tự và giờ chờ dự kiến sau tiếp đón | Công nghệ | H8 | Hold | 6/11 chọn đo sinh hiệu, chờ vào khám là bước tốn thời gian nhất [2]; BN-02 chờ hơn 1 giờ [3] | Chỉ báo tin chưa chắc rút ngắn thời gian chờ thật; cần dữ liệu hàng đợi để dự báo |
| TB-03 | Đóng tạm ứng và thanh toán qua app hoặc QR | Công nghệ | H9 | Move, Hold | BN-02 kể ba lần thanh toán; BN-01 xếp hàng 5 phút, BN-03 khoảng 10 phút [3] | Vẫn cần quầy cho người trả tiền mặt |
| TB-04 | Xác nhận chỉ định và chi phí dự kiến trước khi người bệnh đồng ý | Quy trình | H8 | Overdo | BN-01 muốn biết trước chi phí từng hạng mục [3] | Chi phí dự kiến có thể lệch chi phí thật; thêm một thao tác |
| TB-05 | Báo người bệnh khi có kết quả và giờ quay lại; bác sĩ ưu tiên lượt quay lại | Quy trình, nguồn lực | H8, H7 | Hold | Chờ kết quả: BN-01 hơn 60 phút, BN-03 90 phút; BN-02 có kết quả nhưng trúng giờ nghỉ trưa, không ai báo [3]; 5/10 người có cận lâm sàng chờ từ 31 phút [2] | Không rút ngắn thời gian xử lý mẫu; ưu tiên lượt quay lại làm lượt khám mới chờ thêm |
| TB-06 | Xác nhận chi phí đơn thuốc ngay khi bác sĩ kê | Quy trình | H4, H8 | Overdo | BN-03 bị phần tự trả cao hơn dự tính, phải hỏi lại nhiều lần [3] | Bác sĩ mất thêm thời gian khi phải sửa đơn |
| TB-07 | Gửi hồ sơ bảo lãnh tự động khi kết luận xong; thu ngân chỉ xác nhận kết quả | Công nghệ | H9 | Hold | BN-01 chờ thu ngân gửi hồ sơ khoảng 25 phút [3] | Công ty bảo hiểm phải nhận hồ sơ điện tử; phần bảo hiểm duyệt 15–45 phút [4] không đổi |
| TB-08 | Soạn thuốc song song với bảo lãnh, thanh toán xong thì phát | Quy trình | H5 | Hold | As-is chỉ cấp phát sau bảo lãnh và thanh toán, trong khi bảo lãnh cần 15–45 phút [4]; BN-01 chờ thủ tục bảo hiểm khoảng 30 phút [3] | Nhà thuốc phải đồng ý soạn trước; người bệnh không nhận thì phải hoàn kho |

Nguồn: bảng thay đổi as-is, to-be của nhóm [5].

### 4.2.1. Giải pháp về quy trình

Bốn thay đổi cách làm việc, không cần hệ thống mới: *xác nhận chỉ định và chi phí dự kiến* (TB-04), *xác nhận chi phí đơn
thuốc* khi kê (TB-06), *báo có kết quả và ưu tiên lượt quay lại* (TB-05, phần quy trình) và *soạn thuốc song song với bảo
lãnh* (TB-08). Chúng xử lý hai nhóm lãng phí: Overdo (người bệnh hỏi lại chi phí) và Hold (chờ nối tiếp mà đáng ra làm
song song). TB-08 là thay đổi duy nhất đổi thứ tự bước; mô tả S1 hiện soạn thuốc sau khi xác nhận thanh toán nên cần
nhà thuốc đồng ý (giả định, chưa xác minh) [5].

### 4.2.2. Giải pháp về công nghệ

Bốn thay đổi dựa trên ứng dụng và tự động hóa: *check-in QR* (TB-01), *gửi số thứ tự và giờ chờ dự kiến* (TB-02),
*thanh toán qua app hoặc QR* (TB-03) và *gửi hồ sơ bảo lãnh tự động* (TB-07). Vinmec đã có ứng dụng My Vinmec cho đặt
lịch; việc ứng dụng đủ khả năng check-in, trả tiền và gửi hồ sơ bảo lãnh chưa được xác nhận (chưa xác minh) [5]. Các bước này vẫn giữ
đường đi qua quầy cho người không dùng ứng dụng, và định danh bằng ít nhất 2 thông tin được giữ nguyên vì là yêu cầu an
toàn người bệnh [6].

### 4.2.3. Giải pháp về nguồn lực

Hai điểm liên quan đến nhân sự:

- Ưu tiên lượt quay lại của bác sĩ (TB-05): bác sĩ đọc ngay kết quả của người đã làm cận lâm sàng trước khi nhận
  người bệnh mới. Trong mô phỏng, đây là thay đổi giảm chu kỳ nhiều nhất (22,26 phút, từ 200,31 xuống 178,05 phút) [7].
- Số bác sĩ trực: mô phỏng với 6 bác sĩ cho thấy chờ khám lần 1 *tăng* 17,40 phút ở to-be (35,97 lên 53,37 phút) vì
  tiếp đón nhanh hơn đẩy người bệnh lên phòng khám sớm; khi tăng lên 7 bác sĩ, chờ khám lần 1 còn 24,54 phút (to-be) và
  14,59 phút (as-is) [7]. Quy trình mới không tự giải quyết được điểm nghẽn này, nên đề xuất xem lại phân bổ bác sĩ
  theo khung giờ cao điểm 8:00–10:00 [8]. Chi phí thêm bác sĩ chưa tính (chưa xác minh), và tham số mô phỏng phần lớn là giả định
  của nhóm nên đây chỉ là hướng đề xuất.

### Tài liệu tham khảo (Mục 4.2)

1. M. Dumas, M. La Rosa, J. Mendling, H. A. Reijers, *Fundamentals of Business Process Management*, 2nd ed., Springer, 2018, chương 7.
2. Nhóm đồ án. *Dữ liệu khảo sát người bệnh (Google Form), 11 phản hồi*, đọc ngày 01/12/2026, `interviews/survey/Data_real.md`.
3. Nhóm đồ án. *Biên bản phỏng vấn người bệnh BN-01, BN-02, BN-03* `interviews/notes/`, 27–28/11/2026.
4. Vinmec. *Hướng dẫn thủ tục thanh toán bảo hiểm tại Vinmec*, truy cập 08/12/2026.
   https://www.vinmec.com/vie/bai-viet/huong-dan-thu-tuc-thanh-toan-bao-hiem-tai-vinmec-vi
5. Nhóm đồ án. *Thay đổi as-is → to-be C1, C3* `analysis/to-be-changes.md`, 10/12/2026.
6. Vinmec. *Quy trình khám chữa bệnh tại Vinmec* (cập nhật 19/10/2026), truy cập 20/11/2026.
   https://www.vinmec.com/vie/bai-viet/quy-trinh-kham-chua-benh-tai-vinmec-vi
7. Nhóm đồ án. *Mô phỏng SimPy C1 as-is và to-be* `simulation/README.md`, `simulation/output/t49-*.csv`, 10/12/2026.
8. Nhóm đồ án. *Biên bản phỏng vấn điều dưỡng PV-ĐD-01* `interviews/notes/2026-12-03-dieu-duong-01.md`, 03/12/2026.
