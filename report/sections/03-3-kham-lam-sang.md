## 3.3. Quy trình khám lâm sàng (C1, đoạn khám và kết luận)

> Người viết: Nguyễn Thị Cẩm Tố (26410134). Số Bảng, Hình và số tài liệu tham khảo [n] sẽ được đánh lại khi ghép vào `report.docx`. Số phút và đồng lấy từ event log mô phỏng (30 lượt), không phải số đo tại Vinmec.

### 3.3.1. Mô tả quy trình

Phạm vi. Phần bác sĩ làm trực tiếp với người bệnh trong C1: từ lúc chờ vào phòng khám, qua khám và tư vấn lần đầu, đến khi bác sĩ kết luận (kê đơn, ra về, nhập viện hoặc chuyển viện). Cận lâm sàng và đọc kết quả ở Mục 3.4 (C2), thanh toán và bảo lãnh thuộc C3, nhận thuốc và hẹn tái khám ở Mục 3.6 [1].

Các bên tham gia.

**Bảng 3.x. Các bên tham gia quy trình khám lâm sàng**

| Bên tham gia | Vai trò trong đoạn này |
|---|---|
| Người bệnh, người giám hộ | Kể bệnh, được khám và tư vấn, nghe kết luận, nhận đơn thuốc hoặc chỉ định tiếp theo [2] |
| Bác sĩ | Xem hồ sơ tiền sử, khám lâm sàng, quyết định cận lâm sàng, kê đơn, kết luận, chỉ định nhập viện hoặc chuyển viện [2][3] |
| Điều dưỡng | Hướng dẫn người bệnh vào đúng phòng, chuẩn bị hồ sơ chuyển viện [4] |
| Khoa chuyên khoa khác, bệnh viện tuyến trên *(bên ngoài)* | Nhận người bệnh hội chẩn hoặc chuyển viện (cách liên hệ nơi nhận chưa có nguồn) [1][3] |

Khách hàng và giá trị. Khách hàng chính là người bệnh: giá trị là được khám, hiểu tình trạng của mình và biết
hướng xử trí tiếp theo. Khách hàng nội bộ là nhà thuốc, thu ngân và khoa cận lâm sàng, nhận đơn thuốc, chỉ định và dữ
liệu từ lượt khám [1].

Các bước (mã task trong ngoặc là task trong mô hình BPMN as-is [5]):

1. Người bệnh *chờ khám*. Bác sĩ *khám, tư vấn lần 1* (`T_Kham1`): xem hồ sơ tiền sử, khám lâm sàng. Bác sĩ ước ca cơ
   bản khoảng 15–20 phút; buổi sáng đông nên có lúc phải chờ đến lượt [3][4].
2. Cổng *Cần cận lâm sàng?*: không cần thì sang bước kết luận; cần thì chuyển sang C2 (Mục 3.4).
3. Sau khi có kết quả, cổng *Cần hội chẩn chuyên khoa?*: có thì *hội chẩn chuyên khoa* (`T_HoiChan`) do bác sĩ điều trị
   hoặc trưởng khoa đề xuất, họp trực tiếp hoặc trực tuyến [3].
4. Bác sĩ *kết luận lượt khám* (`T_KetLuan`). Cổng *Kết luận là gì?*: *lập giấy chuyển viện* (`T_ChuyenVien`), *lập chỉ
   định nhập viện* (`T_NhapVien`), hoặc ra về.
5. Với ca ra về, cổng *Cần kê đơn thuốc?*: có thì *kê đơn thuốc* (`T_KeDon`), rồi sang thanh toán (C3) và nhận thuốc
   (S1).

Trang hướng dẫn của Vinmec chỉ có bước khám, tư vấn và kết luận ra về hoặc nhập viện [2]. Hội chẩn, chuyển viện và vòng chỉ định bổ sung lấy từ phỏng vấn một bác sĩ và một điều dưỡng, nên cần xác minh thêm [3][4].

### 3.3.2. Phân tích quy trình

Đoạn này có 6 task và 4 cổng điều kiện (*Cần cận lâm sàng?*, *Cần hội chẩn chuyên khoa?*, *Kết luận là gì?*, *Cần kê đơn
thuốc?*), nằm ở làn Bác sĩ của mô hình BPMN C1 as-is (xem Hình 3.6 ở Mục 3.2.2) [5].

Nhận xét về cấu trúc:

- Cả 6 task đều là VA (Bảng 3.7): đây là phần tạo giá trị chính của C1. Việc cần làm là giảm thời gian chờ trước
  bước khám, không phải bớt bước.
- Cổng *Kết luận là gì?* có 3 nhánh (chuyển viện, nhập viện, tiếp tục ra về), tạo ra các kết thúc khác nhau của C1.
- Vòng *chỉ định bổ sung* (sau khi đọc kết quả, quay lại chỉ định) là chỗ làm lại duy nhất ở đoạn này; mô hình vẽ nhưng
  chưa có số liệu tần suất (chưa xác minh).
- Bước khám không có khoảng chờ vẽ thành task; thời gian chờ vào khám có trong event log và lời kể người bệnh.

### 3.3.3. Phân tích định tính

#### 3.3.3.1. Phân tích giá trị gia tăng

**Bảng 3.7. Phân tích giá trị gia tăng khám lâm sàng**

| # | Công việc | Làn | Loại | Lý do | Hướng xử lý |
|---|---|---|---|---|---|
| 1 | Khám, tư vấn lần 1 | Bác sĩ | VA | Lý do người bệnh đến viện | Giữ, rút ngắn thời gian chờ trước bước khám |
| 2 | Hội chẩn chuyên khoa | Bác sĩ | VA | Nâng chất lượng chẩn đoán | Giữ |
| 3 | Kết luận lượt khám | Bác sĩ | VA | Đầu ra chính của C1 | Giữ |
| 4 | Lập giấy chuyển viện | Bác sĩ | VA | Đưa người bệnh tới nơi điều trị phù hợp; giấy tờ bắt buộc cho BHYT | Giữ |
| 5 | Lập chỉ định nhập viện | Bác sĩ | VA | Như trên | Giữ |
| 6 | Kê đơn thuốc | Bác sĩ | VA | Điều trị | Giữ; báo chi phí đơn thuốc ngay khi kê |

Tóm tắt: VA 6/6. Phần NVA của đoạn này là khoảng *chờ khám* không vẽ thành task (Bảng 3.8). Nguồn phân loại: phân tích
VA/BVA/NVA C1 của nhóm [6].

#### 3.3.3.2. Phân tích lãng phí

**Bảng 3.8. Phân tích lãng phí khám lâm sàng**

| Nhóm | Mô tả | Bằng chứng | Khắc phục đề xuất |
|---|---|---|---|
| Hold | Chờ vào phòng khám, nhất là buổi sáng | BN-02 chờ hơn 1 giờ [7]; 6/11 người trả lời khảo sát chọn đo sinh hiệu, chờ vào khám là bước tốn thời gian nhất [8]; điều dưỡng ước thường khoảng 10 người chờ, cao nhất 15–20 người lúc 8:00–10:00 [4]; Pareto thời gian chờ tối thiểu xếp "Chờ vào khám" thứ 2 (26,5%) [9] | Báo số thứ tự và giờ chờ dự kiến (TB-02); đặt lịch theo khung giờ |
| Overdo | Người bệnh hỏi lại phần tự trả vì không biết chi phí đơn thuốc khi bác sĩ kê | BN-03 bị phần tự trả cao hơn dự tính, phải hỏi lại nhiều lần, đề xuất báo ngay khi kê toa [7] | Xác nhận chi phí đơn thuốc ngay khi kê (TB-06) |
| Overdo | Vòng chỉ định bổ sung rồi quay lại thanh toán và làm cận lâm sàng | Có trong mô hình C1; chưa có số liệu tần suất (chưa xác minh) [5] | Cần đo thực tế |

Bằng chứng chưa thống nhất: khảo sát cho điểm hài lòng về thời gian chờ trung bình 4,2/5 và điểm "được báo thời gian chờ" 4,3/5 [8], dù chờ vào khám được chọn là bước tốn thời gian nhất. Mẫu chỉ có 11 phản hồi nên chỉ cho thấy hướng ưu tiên.

### 3.3.4. Phân tích định lượng

Số liệu lấy từ event log mô phỏng 30 lượt, phân tích bằng PM4Py và bảng chi phí của nhóm [10][11]. **Event log là dữ
liệu mô phỏng**: nhóm chưa đo được thời gian thực tế của lượt khám nào tại Vinmec, nên các con số dưới đây chỉ minh họa
phương pháp, không chứng minh điểm nghẽn tại Vinmec.

#### 3.3.4.1. Thời gian

**Bảng 3.9. Thời gian chờ khám và khám lần 1 (30 lượt, mô phỏng)**

| Hoạt động | Loại | Số lần | Trung bình (phút) | Nhỏ nhất – lớn nhất | Tổng (phút) |
|---|---|---|---|---|---|
| Chờ khám | NVA | 30 | 25,3 | 8 – 49 | 760 |
| Khám lần 1 | VA | 30 | 29,5 | 20 – 40 | 885 |
| **Cộng** | | | **54,8** | | **1.645** |

Hai hoạt động này chiếm 1.645/4.919 phút chu kỳ của 30 lượt, tức 33,4%. Thời gian khám (VA) là 885 phút, hiệu suất chu
trình của đoạn khoảng 53,8%; thời gian chờ chiếm 46,2%. *Chờ khám* là khoảng chờ lớn thứ hai của cả lượt, sau chờ kết quả
(1.056 phút) [10].

Hội chẩn, kết luận và kê đơn không có dòng riêng trong event log nên chưa tính được thời gian của các việc này. Mục 3.7 ước lượng các việc này theo giả định của nhóm.

**Bảng 3.10. Thời gian khám lần 1 trong event log so với nguồn khác**

| Nguồn | Giá trị |
|---|---|
| Event log mô phỏng [10] | Trung bình 29,5 phút (20–40) |
| Vinmec công bố [12] | Khoảng 30 phút |
| Bác sĩ PV-BS-01 ước [3] | 15–20 phút cho ca cơ bản |

Thời gian trong event log khớp con số Vinmec công bố, nhưng cao hơn ước lượng của bác sĩ; nhóm chưa đủ dữ liệu để chọn
nguồn nào đúng, cần đo thực tế.

#### 3.3.4.2. Chi phí

Chi phí nhân công bằng số phút bác sĩ làm việc với người bệnh nhân đơn giá giờ của vai trò [11]. Đơn giá lấy từ tin
tuyển dụng, không phải lương của Vinmec; cách tính chưa gồm bảo hiểm, thưởng, mặt bằng, thiết bị và vật tư, nên là cận dưới [13].

**Bảng 3.11. Chi phí nhân công bác sĩ khám lần 1 (30 lượt, thời gian mô phỏng)**

| Vai trò | Đơn giá (đồng/giờ) | Số phút | Tổng chi phí (đồng) | Mỗi lượt (đồng) |
|---|---|---|---|---|
| Bác sĩ (khám lần 1) | 168.300 | 885 | 2.482.425 | 82.748 |

Khám lần 1 chiếm khoảng 58,5% chi phí nhân công trung bình 141.429 đồng/lượt; cùng với lần khám đọc kết quả (Mục 3.4),
thời gian bác sĩ chiếm 70,5% [11]. Thời gian *chờ khám* không tính vào chi phí nhân công vì không có nhân viên làm việc
với người bệnh trong lúc đó. Chi phí của đoạn này chủ yếu là thời gian bác sĩ, nên rút ngắn chờ không làm giảm nhiều chi
phí nhân công; lợi ích nằm ở thời gian của người bệnh.

### Tài liệu tham khảo (Mục 3.3)

1. Nhóm đồ án. *Mô tả quy trình C1 Khám ngoại trú* `docs/processes/C1-kham-ngoai-tru.md`.
2. Vinmec. *Quy trình khám chữa bệnh tại Vinmec* (cập nhật 19/10/2026), truy cập 20/11/2026.
   https://www.vinmec.com/vie/bai-viet/quy-trinh-kham-chua-benh-tai-vinmec-vi
3. Nhóm đồ án. *Biên bản phỏng vấn bác sĩ PV-BS-01* `interviews/notes/2026-12-03-bac-si-01.md`, 03/12/2026.
4. Nhóm đồ án. *Biên bản phỏng vấn điều dưỡng PV-ĐD-01* `interviews/notes/2026-12-03-dieu-duong-01.md`, 03/12/2026.
5. Nhóm đồ án. *Mô hình BPMN C1 as-is* `bpmn/as-is/C1-kham-ngoai-tru.bpmn`, `bpmn/png/C1-kham-ngoai-tru.png`.
6. Nhóm đồ án. *Phân tích VA/BVA/NVA và lãng phí C1, C3* `analysis/qualitative.md`.
7. Nhóm đồ án. *Biên bản phỏng vấn người bệnh BN-01, BN-02, BN-03* `interviews/notes/`, 27–28/11/2026.
8. Nhóm đồ án. *Dữ liệu khảo sát người bệnh (Google Form), 11 phản hồi*, đọc ngày 01/12/2026, `interviews/survey/Data_real.md`.
9. Nhóm đồ án. *Fishbone và Pareto cho C1* `analysis/fishbone-pareto.md`, 09/12/2026.
10. Nhóm đồ án. *Event log mô phỏng* `data/event_log.csv`; kết quả phân tích `analysis/output/t44-theo-hoat-dong.csv`.
11. Nhóm đồ án. *Định lượng chi phí nhân công mỗi lượt khám* `analysis/T48-chi-phi.md`, `analysis/output/t48-theo-vai-tro.csv`, `t48-theo-hoat-dong.csv`.
12. Vinmec. *Hướng dẫn đặt lịch khám tại Vinmec*, truy cập 08/12/2026.
    https://www.vinmec.com/vie/bai-viet/huong-dan-dat-lich-kham-tai-vinmec-vi
13. Nhóm đồ án. *Đơn giá nhân công từ tin tuyển dụng* `data/cost_rates.csv`, truy cập 04/12/2026.
