## 3.2. Quy trình tiếp đón và làm thủ tục khám (C1, đoạn đầu)

> Người viết: Nguyễn Thị Cẩm Tố (26410134). Số Bảng, Hình và số tài liệu tham khảo [n] sẽ được đánh lại khi ghép vào `report.docx`. Số phút và đồng lấy từ event log mô phỏng (30 lượt), không phải số đo tại Vinmec.

### 3.2.1. Mô tả quy trình

Phạm vi. Đoạn đầu của C1: từ lúc người bệnh đến khám (đã đặt lịch hoặc đến trực tiếp) đến khi điều dưỡng đo xong sinh hiệu. Đặt lịch (C4) kết thúc ở check-in. Xác minh hình thức chi trả và bảo lãnh thuộc C3, nên ở đây chỉ ghi nhận kết quả để biết nhánh thanh toán về sau [1].

Các bên tham gia.

**Bảng 3.x. Các bên tham gia quy trình tiếp đón và làm thủ tục khám**

| Bên tham gia | Vai trò trong đoạn này |
|---|---|
| Người bệnh, người giám hộ | Đến khám, xuất trình giấy tờ, ký phiếu đăng ký, đóng tạm ứng nếu có bảo lãnh [2] |
| Lễ tân (quầy tiếp đón) | Check-in hoặc lấy số, mở hoặc tra cứu hồ sơ, định danh, ghi nhận hình thức chi trả, kiểm tra thẻ BHYT hoặc bảo lãnh [2] |
| Điều dưỡng | Phân loại, đo sinh hiệu, nhận biết dấu hiệu cấp cứu, hướng dẫn đến phòng khám [3][4] |
| Thu ngân | Nhận tạm ứng khi có bảo lãnh trực tiếp (chi tiết ở C3) [5] |

Khách hàng và giá trị. Khách hàng chính là người bệnh ngoại trú (người lớn; trẻ em qua người giám hộ): giá trị họ
nhận ở đoạn này là được tiếp nhận đúng người, đúng hồ sơ và được đo sinh hiệu cho bác sĩ. Khách hàng nội bộ là bác sĩ
khám, cần hồ sơ và sinh hiệu chính xác trước khi khám [2].

Các bước (theo mô tả C1 và mô hình BPMN as-is; mã bước trong ngoặc là task trong mô hình [2][6]):

1. Người bệnh đến: đã đặt lịch thì *check-in theo lịch hẹn* (`T_CheckIn`), chưa đặt thì *lấy số, đăng ký tại quầy*
   (`T_LaySo`). Cổng *Có đặt lịch trước?*.
2. Khách mới được *mở hồ sơ* (`T_MoHoSo`) với phiếu đăng ký và giấy tờ tùy thân; khách cũ được *tra cứu hồ sơ có sẵn*
   (`T_TraHoSo`). Cổng *Khách mới hay khách cũ?*.
3. Lễ tân *định danh người bệnh* bằng ít nhất 2 thông tin (họ tên, ngày sinh) (`T_DinhDanh`) trước mọi lần thăm khám [2].
4. Theo cổng *Hình thức chi trả?*: *ghi nhận tự chi trả* (`T_GhiTuChiTra`), *kiểm tra thẻ BHYT* (`T_KiemTraBHYT`) hoặc
   *kiểm tra bảo lãnh trực tiếp* (`T_KiemTraBaoLanh`); có bảo lãnh thì người bệnh *đóng tạm ứng* (`T_TamUng`).
5. Người bệnh chờ, điều dưỡng *đo sinh hiệu* (`T_DoSinhHieu`). Cổng *Có dấu hiệu cấp cứu?*: có thì *chuyển xử trí cấp
   cứu* (`T_ChuyenCapCuu`) và rời luồng khám thường; không thì chờ vào phòng khám (Mục 3.3).

Ba chỗ chưa có nguồn công khai (giả định, chưa xác minh): đo sinh hiệu, dấu hiệu cấp cứu và thời điểm đóng tạm ứng (BN-01 và BN-03 đóng trước đo sinh hiệu, BN-02 đóng phí khám sau khi chờ) [2][7]. Nhóm chưa phỏng vấn được lễ tân nên thứ tự các bước tại quầy chưa xác nhận (giả định, chưa xác minh).

### 3.2.2. Phân tích quy trình

Đoạn này có 11 task và 5 cổng điều kiện (*Có đặt lịch trước?*, *Khách mới hay khách cũ?*, *Hình thức chi trả?*, *Có bảo
lãnh trực tiếp?*, *Có dấu hiệu cấp cứu?*) trong tổng 31 task và 17 cổng XOR tách của mô hình C1 as-is [6].

![Mô hình BPMN C1 as-is](../../bpmn/png/C1-kham-ngoai-tru.png)

Hình 3.6. Mô hình BPMN quy trình C1 as-is, phần tiếp đón nằm ở làn Lễ tân và Điều dưỡng

Nhận xét về cấu trúc:

- Có hai lần rẽ nhánh rồi gộp lại trước bước định danh: check-in hoặc lấy số, rồi mở hồ sơ hoặc tra cứu hồ sơ. Cả
  bốn task đều do lễ tân làm tại quầy, nên người đã đặt lịch vẫn phải đến quầy check-in.
- 9/11 task là BVA (thủ tục), chỉ 2 task tạo giá trị trực tiếp (đo sinh hiệu, chuyển cấp cứu) (Bảng 3.3).
- Hai khoảng chờ trong đoạn này (chờ đo sinh hiệu, chờ vào khám) không vẽ thành task nhưng có trong event log và lời
  kể người bệnh; đây là nơi lãng phí tập trung (Bảng 3.4).
- Thu tiền xuất hiện sớm (đóng tạm ứng) và quay lại ở cuối lượt, nên người bệnh đến quầy nhiều lần.

### 3.2.3. Phân tích định tính

#### 3.2.3.1. Phân tích giá trị gia tăng

Phân loại theo ba nhóm, nhìn từ phía người bệnh: VA (tạo giá trị cho người bệnh), BVA (cần cho bệnh viện: định
danh, pháp lý, thu tiền), NVA (không thuộc hai nhóm trên) [8].

**Bảng 3.3. Phân tích giá trị gia tăng tiếp đón và làm thủ tục khám**

| # | Công việc | Làn | Loại | Lý do | Hướng xử lý |
|---|---|---|---|---|---|
| 1 | Check-in theo lịch hẹn | Lễ tân | BVA | Cần để xếp lượt; người bệnh không nhận giá trị trực tiếp | Check-in bằng QR trên app |
| 2 | Lấy số, đăng ký tại quầy | Lễ tân | BVA | Đăng ký bắt buộc; phần lấy số chỉ để xếp hàng | Hệ thống gửi số thứ tự |
| 3 | Mở hồ sơ khách mới | Lễ tân | BVA | Hồ sơ bệnh án là yêu cầu pháp lý | Khai trước trên app |
| 4 | Tra cứu hồ sơ có sẵn | Lễ tân | BVA | Như trên | Giữ |
| 5 | Định danh người bệnh | Lễ tân | BVA | An toàn người bệnh (≥ 2 thông tin) | Giữ nguyên, không bỏ được |
| 6 | Ghi nhận tự chi trả | Lễ tân | BVA | Xác định cách thu tiền | Giữ |
| 7 | Kiểm tra thẻ BHYT | Lễ tân | BVA | Điều kiện để quỹ BHYT chi trả | Kiểm tra lúc đăng ký |
| 8 | Kiểm tra bảo lãnh trực tiếp | Lễ tân | BVA | Điều kiện để làm bảo lãnh | Giữ |
| 9 | Đóng tạm ứng | Người bệnh | BVA | Bảo đảm thu tiền; với người bệnh là thêm một lần đến quầy | Trả qua app hoặc QR |
| 10 | Đo sinh hiệu | Điều dưỡng | VA | Dữ liệu lâm sàng cho bác sĩ, phân loại | Giữ, rút ngắn thời gian chờ |
| 11 | Chuyển xử trí cấp cứu | Điều dưỡng | VA | Đưa người bệnh tới đúng nơi điều trị | Giữ |

Tóm tắt: VA 2/11, BVA 9/11, NVA 0 task. Phần NVA nằm ở các khoảng chờ không vẽ thành task (Bảng 3.4). Nguồn phân loại:
phân tích VA/BVA/NVA C1 của nhóm [8].

#### 3.2.3.2. Phân tích lãng phí

Lãng phí gồm ba nhóm: Move (di chuyển, thao tác thừa), Hold (chờ, tồn đọng), Overdo (làm lại, làm thừa) [9].

**Bảng 3.4. Phân tích lãng phí tiếp đón và làm thủ tục khám**

| Nhóm | Mô tả | Bằng chứng | Khắc phục đề xuất |
|---|---|---|---|
| Hold | Chờ đo sinh hiệu và chờ vào phòng khám, không được báo trước | 6/11 người trả lời khảo sát chọn đo sinh hiệu, chờ vào khám là bước tốn thời gian nhất [10]; BN-01 muốn biết phải chờ bao lâu, BN-02 chờ hơn 1 giờ [7]; điều dưỡng ước thường khoảng 10 người chờ, cao nhất 15–20 người lúc 8:00–10:00 [3] | Gửi số thứ tự và giờ chờ dự kiến (TB-02) |
| Hold | Chờ ở khâu đăng ký, check-in | 3/11 người chọn tiếp đón, check-in là bước tốn thời gian nhất [10]; Pareto thời gian chờ tối thiểu xếp "Đăng ký" thứ 3 (13,9%) [11] | Check-in bằng QR cho người đã khai hồ sơ (TB-01) |
| Move | Người bệnh đến quầy nhiều lần (đăng ký, tạm ứng, thu ngân) | BN-02 kể ba lần thanh toán trong một lượt [7] | Trả tiền qua app hoặc QR (TB-03) |
| Overdo | Người đã đặt lịch qua app vẫn phải qua quầy check-in, lấy số và tra cứu hồ sơ | Mô hình C1 as-is [6]; BN-01 đặt lịch trên app, đến quầy chỉ cần xác nhận [7] | Bỏ bước lấy số riêng, đăng ký trước trên app (TB-01) |

Định danh bằng ít nhất 2 thông tin có thể bị nhầm với "làm thừa". Nhóm xếp nó là BVA và không đề xuất bỏ vì là yêu cầu
an toàn người bệnh [2]. Chưa có số liệu về tỉ lệ nhập sai hồ sơ hay phải làm lại định danh (chưa xác minh).

### 3.2.4. Phân tích định lượng

Số liệu lấy từ event log mô phỏng 30 lượt, phân tích bằng PM4Py và bảng chi phí của nhóm [12][13]. **Event log là dữ
liệu mô phỏng**: nhóm chưa đo được thời gian thực tế của lượt khám nào tại Vinmec, nên các con số dưới đây chỉ minh họa
phương pháp, không chứng minh điểm nghẽn tại Vinmec.

#### 3.2.4.1. Thời gian

**Bảng 3.5. Thời gian các hoạt động tiếp đón và làm thủ tục khám (30 lượt, mô phỏng)**

| Hoạt động | Loại | Số lần | Trung bình (phút) | Nhỏ nhất – lớn nhất | Tổng (phút) |
|---|---|---|---|---|---|
| Tiếp đón, mở hồ sơ | BVA | 30 | 7,0 | 3 – 12 | 211 |
| Chờ đo sinh hiệu | NVA | 30 | 9,3 | 1 – 22 | 280 |
| Đo sinh hiệu | VA | 30 | 4,5 | 3 – 6 | 136 |
| **Cộng đoạn tiếp đón** | | | **20,9** | | **627** |

Đoạn tiếp đón chiếm 627/4.919 phút chu kỳ của 30 lượt, tức 12,7%. Trong đoạn này thời gian xử lý (BVA và VA) là 347 phút,
hiệu suất chu trình khoảng 55,3%; thời gian chờ chiếm 44,7%. Khoảng chờ đo sinh hiệu (trung bình 9,3 phút, có lượt tới
22 phút) lớn hơn thời gian đo thật (4,5 phút).

#### 3.2.4.2. Chi phí

Chi phí nhân công bằng số phút nhân viên làm việc với người bệnh nhân đơn giá giờ của vai trò [13]. Cách tính chưa gồm
bảo hiểm, thưởng, mặt bằng, thiết bị và vật tư, nên là cận dưới; đơn giá lấy từ tin tuyển dụng, không phải lương của
Vinmec [14].

**Bảng 3.6. Chi phí nhân công đoạn tiếp đón và làm thủ tục khám (30 lượt, thời gian mô phỏng)**

| Vai trò | Đơn giá (đồng/giờ) | Số phút | Tổng chi phí (đồng) | Mỗi lượt (đồng) |
|---|---|---|---|---|
| Lễ tân (tiếp đón, mở hồ sơ) | 36.100 | 211 | 126.952 | 4.232 |
| Điều dưỡng (đo sinh hiệu) | 79.300 | 136 | 179.747 | 5.992 |
| **Cộng** | | 347 | **306.699** | **10.223** |

Đoạn này chiếm khoảng 7,2% chi phí nhân công trung bình 141.429 đồng/lượt. Thời gian chờ không tính vào chi phí nhân
công vì không có nhân viên làm việc với người bệnh trong lúc đó; cái giá của nó là thời gian của người bệnh. Chưa có
chi phí cho thời gian nhân viên bảo lãnh, thu ngân ở đoạn này (thuộc C3), nên chưa có số liệu.

### Tài liệu tham khảo (Mục 3.2)

1. Nhóm đồ án. *Mô tả quy trình C1 Khám ngoại trú* `docs/processes/C1-kham-ngoai-tru.md`, phần Phạm vi và Liên kết với quy trình khác.
2. Vinmec. *Quy trình khám chữa bệnh tại Vinmec* (cập nhật 19/10/2026), truy cập 20/11/2026.
   https://www.vinmec.com/vie/bai-viet/quy-trinh-kham-chua-benh-tai-vinmec-vi
3. Nhóm đồ án. *Biên bản phỏng vấn điều dưỡng PV-ĐD-01* `interviews/notes/2026-12-03-dieu-duong-01.md`, 03/12/2026.
4. Nhóm đồ án. *Biên bản phỏng vấn bác sĩ PV-BS-01* `interviews/notes/2026-12-03-bac-si-01.md`, 03/12/2026.
5. Vinmec. *Hướng dẫn thủ tục thanh toán bảo hiểm tại Vinmec*, truy cập 27/11/2026.
   https://www.vinmec.com/vie/bai-viet/huong-dan-thu-tuc-thanh-toan-bao-hiem-tai-vinmec-vi
6. Nhóm đồ án. *Mô hình BPMN C1 as-is* `bpmn/as-is/C1-kham-ngoai-tru.bpmn`, `bpmn/png/C1-kham-ngoai-tru.png`.
7. Nhóm đồ án. *Biên bản phỏng vấn người bệnh BN-01, BN-02, BN-03* `interviews/notes/`, 27–28/11/2026.
8. Nhóm đồ án. *Phân tích VA/BVA/NVA và lãng phí C1, C3* `analysis/qualitative.md`.
9. M. Dumas, M. La Rosa, J. Mendling, H. A. Reijers, *Fundamentals of Business Process Management*, 2nd ed., Springer, 2018, chương 6 và 7.
10. Nhóm đồ án. *Dữ liệu khảo sát người bệnh (Google Form), 11 phản hồi*, đọc ngày 01/12/2026, `interviews/survey/Data_real.md`.
11. Nhóm đồ án. *Fishbone và Pareto cho C1* `analysis/fishbone-pareto.md`, 09/12/2026.
12. Nhóm đồ án. *Event log mô phỏng* `data/event_log.csv`; kết quả phân tích `analysis/output/t44-theo-hoat-dong.csv`.
13. Nhóm đồ án. *Định lượng chi phí nhân công mỗi lượt khám* `analysis/T48-chi-phi.md`, `analysis/output/t48-theo-vai-tro.csv`.
14. Nhóm đồ án. *Đơn giá nhân công từ tin tuyển dụng* `data/cost_rates.csv`, truy cập 04/12/2026.
