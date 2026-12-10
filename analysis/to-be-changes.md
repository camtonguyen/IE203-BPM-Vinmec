# Thay đổi as-is → to-be (T45)

- **Người phụ trách:** Nguyễn Thị Cẩm Tố (26410134)
- **Sơ đồ:** C1 as-is `bpmn/as-is/C1-kham-ngoai-tru.bpmn` → to-be `bpmn/to-be/C1-kham-ngoai-tru.bpmn`,
  ảnh `bpmn/png/C1-kham-ngoai-tru-to-be.png`; C3 as-is `bpmn/as-is/C3-thanh-toan-bao-hiem.bpmn` (T35) → to-be
  `bpmn/to-be/C3-thanh-toan-bao-hiem.bpmn`, ảnh `bpmn/png/C3-thanh-toan-bao-hiem-to-be.png`.
- **Trạng thái:** C1 và C3 đều đã có bản đề xuất (bảng C1 ở mục 2, bảng C3 ở mục 4).

## 1. Cơ sở và giới hạn

- Heuristic H1–H9 theo bài giảng IE203, chương 6 [1]; ký hiệu T (thời gian), C (chi phí), Q (chất lượng),
  F (linh hoạt): `+` tốt lên, `−` xấu đi.
- Lãng phí theo ba nhóm Move (di chuyển), Hold (chờ đợi), Overdo (làm thừa).
- Điểm đau lấy từ 3 phỏng vấn người bệnh thật BN-01, BN-02, BN-03 [2] và 11 phản hồi khảo sát thật [3]. Đây là lời
  kể nhớ lại và mẫu nhỏ, chỉ cho thấy có vấn đề, không đủ để kết luận mức độ phổ biến.
- **Không dùng** biên bản BN-04, khảo sát mô phỏng và `data/event_log.csv` (dữ liệu mô phỏng) làm bằng chứng.
- Cột "Chỉ số kỳ vọng" là **giả thuyết** để mô phỏng as-is và to-be kiểm tra (T49); chưa có con số cải thiện.
- Bảng C1 viết trước khi có phân tích VA/lãng phí (T42), xương cá (T43) và định lượng (T44); bảng C3 (mục 4) đối chiếu
  trực tiếp với Bảng 4 và Bảng 6 của T42 [6].

## 2. Bảng thay đổi C1

Bảng 1. Thay đổi giữa C1 as-is và to-be

| Mã | Bước as-is | Thay đổi trong to-be | Heuristic | Lãng phí | Lý do (bằng chứng) | Chỉ số kỳ vọng (giả thuyết) | Đánh đổi, giả định cần xác minh ⚠ |
|---|---|---|---|---|---|---|---|
| TB-01 | *Có đặt lịch trước?* → *Check-in theo lịch hẹn* / *Lấy số, đăng ký tại quầy* → *Khách mới hay khách cũ?* | Cổng *Đã khai hồ sơ trên app?*: **Có** → người bệnh *Quét mã QR check-in*; **Không** → đăng ký tại quầy (khách mới / cũ). Bỏ bước *Lấy số* riêng, số thứ tự do hệ thống gửi (TB-02) | H9 tự động hóa (T+, F−); H1 loại bỏ bước | Hold, Overdo | 3/11 người trả lời khảo sát chọn tiếp đón, check-in là bước tốn thời gian nhất [3]; BN-01 đặt lịch trên app, đến quầy chỉ cần xác nhận [2] | Thời gian từ lúc đến đến khi xong tiếp đón giảm ở nhánh đã khai hồ sơ | Người không dùng app vẫn đi nhánh quầy; định danh ≥ 2 thông tin giữ nguyên |
| TB-02 | Chờ đo sinh hiệu, chờ khám không được báo trước | Thêm *Gửi số thứ tự và giờ chờ dự kiến* sau tiếp đón | H8 tối ưu giao tiếp (T+, Q+, F−) | Hold | 6/11 chọn đo sinh hiệu, chờ vào phòng khám là bước tốn thời gian nhất [3]; BN-02 chờ gặp bác sĩ hơn 1 giờ và muốn được báo trước; BN-01 muốn biết phải chờ bao lâu [2] | Điểm câu "được báo rõ thời gian chờ" tăng; người bệnh chủ động được khung chờ | Chỉ báo tin thì chưa chắc rút ngắn thời gian chờ thật; cần dữ liệu hàng đợi để dự báo |
| TB-03 | *Đóng tạm ứng*; *Thanh toán chỉ định*, *Thanh toán viện phí* tại thu ngân | Ba khoản chuyển sang người bệnh trả **qua app hoặc QR** | H9 (T+, C+/−) | Move, Hold | BN-02 kể ba lần thanh toán (phí khám, chỉ định, đơn thuốc); BN-01 xếp hàng 5 phút, BN-03 khoảng 10 phút [2]; 2/11 chờ thanh toán trên 20 phút [3] | Giảm số lần đến quầy và thời gian chờ thanh toán | Vẫn cần quầy cho người trả tiền mặt; phí khám đóng trước đo sinh hiệu (BN-02) chưa mô hình hóa ở cả hai bản |
| TB-04 | *Người bệnh đồng ý thực hiện chỉ định?* ngay sau chỉ định | Thêm *Xác nhận chỉ định và chi phí dự kiến* trước cổng đồng ý | H8 (Q+) | Overdo (hỏi lại chi phí) | BN-01 muốn biết trước chi phí từng hạng mục [2] | Điểm câu "biết rõ chi phí trước khi thanh toán" tăng | Chi phí dự kiến có thể lệch chi phí thật; thêm một thao tác cho người bệnh |
| TB-05 | Chờ kết quả, quay lại phòng khám; *Đọc, giải thích kết quả* | Thêm *Báo có kết quả và giờ quay lại*; bác sĩ *Đọc kết quả, ưu tiên lượt quay lại* | H8; H7 tối ưu nguồn lực (T+, F+/−) | Hold | Chờ kết quả: BN-01 hơn 60 phút, BN-03 90 phút; BN-02 có kết quả nhưng trúng giờ nghỉ trưa, không ai báo [2]; 5/10 người có cận lâm sàng chờ kết quả từ 31 phút trở lên [3] | Giảm thời gian từ lúc có kết quả đến lúc bác sĩ đọc | Không rút ngắn thời gian xử lý mẫu; ưu tiên lượt quay lại có thể làm lượt khám mới chờ thêm |
| TB-06 | *Kê đơn thuốc* rồi sang thanh toán | Thêm *Xác nhận chi phí đơn thuốc* và vòng *Cần điều chỉnh đơn thuốc?* ngay khi kê | H4 sắp xếp lại (đưa thông tin chi phí lên sớm); H8 (Q+) | Overdo | BN-03 bị phần tự trả cao hơn dự tính, phải hỏi lại nhiều lần, đề xuất báo ngay khi kê toa [2] | Giảm hỏi lại tại quầy thu ngân và nhà thuốc | Tăng thời gian của bác sĩ khi phải sửa đơn |
| TB-07 | *Yêu cầu bảo lãnh viện phí* do thu ngân lập và gửi | *Gửi hồ sơ bảo lãnh tự động* khi kết luận xong; thu ngân chỉ *Xác nhận kết quả bảo lãnh* | H9 (T+) | Hold | BN-01 chờ thu ngân gửi hồ sơ qua bảo hiểm khoảng 25 phút [2] | Giảm thời gian từ kết luận đến khi có kết quả bảo lãnh | Công ty bảo hiểm phải nhận hồ sơ điện tử; lời kể không tách thời gian gửi và thời gian duyệt, phần công ty bảo hiểm duyệt (15–45 phút [4]) không đổi |
| TB-08 | Bảo lãnh → thanh toán → *Cấp phát thuốc theo đơn* (tuần tự) | Cổng song song: bảo lãnh ∥ *Soạn thuốc theo đơn* → gộp → thanh toán → *Phát thuốc đã soạn* | H5 song song (T+, C−) | Hold | Trong as-is, cấp phát chỉ bắt đầu sau bảo lãnh và thanh toán, trong khi bảo lãnh cần 15–45 phút [4]; BN-01 chờ phần thủ tục bảo hiểm khoảng 30 phút rồi mới lấy thuốc [2] | Giảm thời gian từ thanh toán đến nhận thuốc | Mô tả S1 hiện soạn thuốc **sau** khi xác nhận thanh toán, cần nhà thuốc đồng ý đổi; người bệnh không nhận thì phải hoàn kho |

**Giữ nguyên:** định danh người bệnh bằng ít nhất 2 thông tin (yêu cầu an toàn người bệnh [5]), khám, cận lâm sàng
song song, chỉ định bổ sung, hội chẩn, kết luận, nhập viện, chuyển viện, xử trí cấp cứu, hẹn tái khám và nhánh về chờ kết quả
chuyên sâu (theo phỏng vấn bác sĩ PV-BS-01, `interviews/notes/2026-12-03-bac-si-01.md`; TB-05 chỉ áp dụng cho ca
chờ kết quả tại viện). Chưa có điểm
đau đủ rõ để đổi các bước này.

## 3. Biến điều khiển cổng (cho triển khai Camunda 8)

Sơ đồ to-be đặt `isExecutable="true"`, người làm là *user task* (`candidateGroups` theo lane). Ba bước tự động
(gửi số thứ tự, báo kết quả, gửi hồ sơ bảo lãnh) là task trừu tượng nên chạy qua, chưa gọi hệ thống nào. Message flow
tới công ty bảo hiểm chỉ để mô tả. Form nhập biến làm ở T50; khi chạy thử truyền biến lúc khởi tạo.

**Đã chạy thử trên Camunda 8.9.30 local** (`infra/docker-compose.yml`, ngày 01/12/2026): deploy thành công; 8 lượt chạy
đi qua đủ 74/74 phần tử và đến cả 5 kết thúc, không có incident, kể cả lượt không truyền biến nào (đi theo nhánh mặc
định). User task được hoàn tất qua REST API; chưa thử form, giao diện Tasklist và phân quyền theo nhóm.

**Chạy lại sau khi thêm nhánh chờ kết quả chuyên sâu** (cùng phiên bản, ngày 08/12/2026): deploy thành công; 9 lượt
chạy đều hoàn tất, đến đủ 6 kết thúc, đi qua cả hai nhánh của cổng mới, không có incident. Lần này không đo lại độ phủ
toàn bộ phần tử.

Bảng 2. Biến dùng ở các cổng của C1 to-be

| Biến | Giá trị | Cổng | Nhánh mặc định |
|---|---|---|---|
| `daKhaiHoSo` | true / false | Đã khai hồ sơ trên app? | Không |
| `khachMoi` | true / false | Khách mới hay khách cũ? | Cũ |
| `hinhThucChiTra` | `bhyt`, `tu_nhan`, khác | Hình thức chi trả? | Tự chi trả |
| `coBaoLanh` | true / false | Có bảo lãnh trực tiếp? | Không |
| `capCuu` | true / false | Có dấu hiệu cấp cứu? | Không |
| `canCLS` | true / false | Cần cận lâm sàng? | Không |
| `dongYChiDinh` | true / false | Người bệnh đồng ý thực hiện chỉ định? | Đồng ý |
| `loaiCLS` | `xet_nghiem`, `cdha`, khác | Chỉ định loại nào? | Cả hai |
| `chuyenSau` | true / false | Cần chờ kết quả chuyên sâu? | Không |
| `chiDinhBoSung` | true / false | Cần chỉ định bổ sung? | Không |
| `canHoiChan` | true / false | Cần hội chẩn chuyên khoa? | Không |
| `ketLuan` | `chuyen_vien`, `nhap_vien`, khác | Kết luận là gì? | Ra về |
| `canKeDon` | true / false | Cần kê đơn thuốc? | Không |
| `doiThuoc` | true / false | Cần điều chỉnh đơn thuốc? | Không |
| `layThuoc` | true / false | Lĩnh thuốc tại bệnh viện?; Có thuốc đã soạn cần nhận? | Không |
| `dungBaoLanh` | true / false | Dùng bảo lãnh trực tiếp? | Không |
| `conKhoan` | true / false | Còn khoản chưa thanh toán? | Có |
| `taiKham` | true / false | Có hẹn tái khám? | Không |

## 4. Bảng thay đổi C3

C3 to-be dùng lại ba thay đổi đã có ở C1 to-be, áp vào phần thanh toán:

- **TB-03:** người bệnh tự *Đóng tạm ứng qua app hoặc QR*, *Đóng thêm tạm ứng qua app hoặc QR* (as-is: *Thu tạm ứng theo
  chi phí dự kiến*, *Thu thêm tạm ứng* tại thu ngân) và thanh toán qua app hoặc QR. Tạm ứng vẫn đóng ngay sau
  check-in như as-is (giả định T25-20 [8]).
- **TB-07:** hệ thống *Gửi hồ sơ bảo lãnh tự động* và nhận kết quả; thu ngân *Xác nhận kết quả bảo lãnh*. Vì vậy cổng
  *Kết quả bảo lãnh?* và task *Thông báo từ chối bảo lãnh* chuyển từ lane Quầy bảo hiểm sang Thu ngân, khớp giả định
  T25-19 (thu ngân gửi hồ sơ bảo lãnh) và T25-21 (thu ngân báo kết quả tại quầy) [8].
- **TB-08:** *Soạn thuốc theo đơn* song song với phần tính tiền, bảo lãnh; nhà thuốc *Phát thuốc đã soạn* sau khi thanh
  toán. Thứ tự "phát sau khi thanh toán" vẫn khớp giả định T25-22 [8].

Tên task và cổng dùng chung trùng với C1 to-be. Bốn thay đổi riêng của C3 ở Bảng 3.

Bảng 3. Thay đổi riêng của C3 giữa as-is và to-be

| Mã | Bước as-is | Thay đổi trong to-be | Heuristic | Lãng phí (T42 [6]) | Lý do (bằng chứng) | Chỉ số kỳ vọng (giả thuyết) | Đánh đổi, giả định cần xác minh ⚠ |
|---|---|---|---|---|---|---|---|
| TB-09 | Nhánh BHYT: *Thu toàn bộ viện phí* → *Kiểm tra giấy tờ BHYT* → cổng giờ khám BHYT, nơi đăng ký ban đầu, giấy chuyển tuyến → *Tính phần quỹ BHYT chi trả* → *Hoàn phần BHYT chi trả, thu phần ngoài phạm vi* (sau khám) | *Kiểm tra giấy tờ BHYT*, *Áp dụng mức hưởng khám không đúng tuyến* và ba cổng điều kiện chuyển lên **lúc đăng ký, trước khi khám**, do **quầy tiếp đón** làm (as-is: quầy bảo hiểm). Sau khám, quầy bảo hiểm *Tính phần quỹ BHYT chi trả* rồi người bệnh chỉ trả phần tự chịu. Bỏ *Thu toàn bộ viện phí* và *Hoàn phần BHYT chi trả, thu phần ngoài phạm vi* | H4 sắp xếp lại; H1 loại bỏ | Overdo (thu rồi trả lại); Move (thêm quầy bảo hiểm) | Bước 14 của mô tả C3 (nhận lại phần BHYT) là NVA, Bảng 4 [6]; BN-03 kể thủ tục mất khoảng 10 phút vì thu ngân tách khoản BHYT và khoản tự trả [2]; C1 to-be kiểm tra thẻ BHYT ở lane Lễ tân; giả định T25-06 và BN-03: bảo hiểm được khai và kiểm tra lúc check-in [8][2] | Bớt một lần thu và một lần trả lại cho mỗi lượt BHYT; thời gian thanh toán nhánh BHYT giảm | Hướng dẫn của Vinmec ghi trả toàn bộ rồi nhận lại phần BHYT [7], còn BN-03 kể thu ngân tách khoản ngay khi thu [2]: hai nguồn lệch nhau; giả định T25-11 giữ theo trang Vinmec, chưa xác minh được Central Park làm cách nào [8]. Central Park có khám BHYT hay không vẫn là giả định T25-09 |
| TB-10 | Bốn bước thu cuối lượt theo từng nhánh: *Thu viện phí các dịch vụ đã dùng* (tự chi trả), *Thu toàn bộ viện phí* (BHYT), *Thu phần chi phí còn thiếu* (bảo lãnh), phần thu của *Hoàn phần BHYT chi trả, thu phần ngoài phạm vi*; cổng *Tạm ứng đã đóng so với số phải trả?* chỉ ở nhánh bảo lãnh | Gộp thành **một** cổng *Số đã đóng so với số phải trả?* cho mọi hình thức và **một** task *Thanh toán viện phí qua app hoặc QR* do người bệnh làm | H2 kết hợp nhiệm vụ; H9 tự động hóa | Overdo (thu tiền nhiều lần); Hold (hàng đợi thu ngân) | Thu tiền nhiều lần, Bảng 6 [6]; BN-01 xếp hàng 5 phút, BN-03 khoảng 10 phút [2]; 2/11 chờ thanh toán trên 20 phút [3] | Mỗi lượt chỉ còn một lần thanh toán ở cuối C3; giảm thời gian xếp hàng ở thu ngân | Không bỏ *Thanh toán chỉ định qua app hoặc QR* của C1 to-be, vì C3 gộp phần khám thành một task như bản as-is. Người trả tiền mặt vẫn cần quầy |
| TB-11 | *Hoàn tạm ứng còn dư*: theo giả định T25-15, thu ngân tính lại cuối buổi và hoàn ngay tại quầy theo hình thức đã đóng [8] | Hệ thống *Hoàn tạm ứng tự động về tài khoản đã trả* | H9 tự động hóa | Overdo (thu rồi trả lại); Move | Bước 10 của mô tả C3 là NVA, Bảng 4 [6]; BN-01 kể tạm ứng được hoàn sau khi bảo hiểm đồng ý chi trả [2] | Khi đã thanh toán qua app (TB-10), người bệnh không cần ra quầy chỉ để nhận tiền dư | Vẫn còn việc thu rồi trả lại vì C1 to-be giữ tạm ứng. Chưa có lời kể nào về thời gian chờ hoàn tiền, nên lợi ích chưa đo được |
| TB-12 | *Lập bảng kê, biên lai viện phí* (2 bảng kê, 1 biên lai thu tiền) → người bệnh *Ký bảng kê, biên lai, nhận chứng từ* | *Lập bảng kê, biên lai điện tử* → người bệnh *Ký xác nhận chứng từ điện tử* trên app, ký một lần (kể cả bản thanh toán bảo hiểm nếu dùng bảo hiểm tư nhân). Hóa đơn điện tử đã có ở as-is theo giả định T25-16 [8], nên không tính là thay đổi | H9 tự động hóa (số hóa chứng từ) | Move (thao tác thừa: ký giấy nhiều bản) | Bảng 6 [6]; trang Vinmec yêu cầu ký 02 bảng kê + 01 biên lai thu tiền ở mỗi bước thanh toán (bước 2 và bước 4) [5] | Bớt thời gian ký và giữ giấy; chứng từ có sẵn trên app để người bệnh tự đòi bảo hiểm | Chưa xác minh được bảng kê thanh toán BHYT và hồ sơ bồi thường của công ty bảo hiểm có nhận chữ ký điện tử hay không. Chưa có lời kể nào phàn nàn về việc ký giấy |

**Giữ nguyên trong C3:** xuất trình giấy tờ, mở hồ sơ, phiếu đăng ký khách mới, kiểm tra bảo lãnh trực tiếp, đơn yêu
cầu bồi thường (cổng vẫn ở lane Thu ngân như as-is), cổng *Chi phí chỉ định vượt mức đã tạm ứng?* và bước đóng thêm tạm
ứng (chỉ đổi sang app hoặc QR theo TB-03), lựa chọn chờ hay không chờ bảo lãnh, ký thư bảo lãnh, xử lý khi bị từ chối, tự nộp hồ sơ bồi thường, cặp song song ký chứng từ ∥ nhận
thuốc. **Không áp dụng** việc xin bảo lãnh ngay trong lúc khám: hướng dẫn của Vinmec ghi chỉ gửi khi khám xong và đủ hồ
sơ [4], nên C3 to-be gửi tự động lúc khám xong như TB-07.

⚠ **Lệch nguồn cần T35 thống nhất:** C3 as-is ghi cổng *Chi phí chỉ định vượt mức đã tạm ứng?* → *Thu thêm tạm ứng*
theo giả định T25-14, nhưng T25-14 ở PV-TN-01 lại ghi người bệnh đóng phần thiếu ở lần thanh toán cuối, không đóng thêm
tạm ứng giữa chừng [8]. C3 to-be tạm giữ cổng này như as-is; nếu nhóm theo T25-14 thì bỏ cổng và bước đóng thêm tạm ứng,
phần thiếu đã có nhánh *Còn thiếu* ở cổng *Số đã đóng so với số phải trả?*.

**Kiểm tra sơ đồ C3 to-be** (`scripts/check_bpmn.py`, `scripts/lint_bpmn_ky_hieu.py`): 22 task, 29 cổng XOR (15 cổng
tách có câu hỏi), 2 cặp song song (soạn thuốc ∥ tính tiền, bảo lãnh; ký chứng từ ∥ nhận thuốc), 2 kết thúc, 6 lane
trong Vinmec + lane hệ thống, 4 message flow tới công ty bảo hiểm và cơ quan BHXH; không có cảnh báo. Sơ đồ đặt
`isExecutable="false"`: chỉ C1 to-be được triển khai trên Camunda (T50).

So với C3 as-is (23 task): bỏ 6 task (*Thu toàn bộ viện phí*, *Hoàn phần BHYT chi trả, thu phần ngoài phạm vi*, *Thu
viện phí các dịch vụ đã dùng*, *Thu phần chi phí còn thiếu*, *Cấp thuốc theo đơn*, *Gửi hồ sơ yêu cầu bảo lãnh*), thêm 5
task (*Thanh toán viện phí qua app hoặc QR*, *Gửi hồ sơ bảo lãnh tự động*, *Xác nhận kết quả bảo lãnh*, *Soạn thuốc theo
đơn*, *Phát thuốc đã soạn*), đổi cách làm 5 task (tạm ứng, đóng thêm tạm ứng, hoàn tạm ứng, lập và ký chứng từ). Cổng
tách từ 14 lên 15: thêm *Lĩnh thuốc tại bệnh viện?* và *Có thuốc đã soạn cần nhận?*, bỏ *Có đơn thuốc?*; cổng
*Tạm ứng đã đóng so với số phải trả?* thành *Số đã đóng so với số phải trả?*, dùng chung cho mọi hình thức.

## Tài liệu tham khảo

1. Bài giảng môn IE203 *Hệ thống quản trị quy trình nghiệp vụ*, chương 6 *Thiết kế lại quy trình*.
2. Biên bản phỏng vấn người bệnh của nhóm (T26): `interviews/notes/2026-11-27-nguoi-benh-01.md`,
   `interviews/notes/2026-11-28-nguoi-benh-02.md`, `interviews/notes/2026-11-28-nguoi-benh-03.md`.
3. Dữ liệu khảo sát thật của nhóm, 11 phản hồi, đọc ngày 01/12/2026: `interviews/survey/Data_real.md`.
4. Vinmec, *Thủ tục thanh toán bảo hiểm tại Vinmec*, truy cập 27/11/2026:
   https://www.vinmec.com/vie/bai-viet/huong-dan-thu-tuc-thanh-toan-bao-hiem-tai-vinmec-vi
5. Vinmec, *Quy trình khám chữa bệnh tại Vinmec*, truy cập 20/11/2026:
   https://www.vinmec.com/vie/bai-viet/quy-trinh-kham-chua-benh-tai-vinmec-vi
6. Phân tích VA/BVA/NVA và lãng phí C1, C3 của nhóm (T42): `analysis/qualitative.md`, Bảng 4 và Bảng 6.
7. Vinmec, *Hướng dẫn dành cho khách hàng có Bảo hiểm Y tế* (cập nhật 17/10/2025), truy cập 17/11/2026 (nguồn 2 của
   mô tả C3): https://www.vinmec.com/vie/bai-viet/huong-dan-danh-cho-khach-hang-thanh-toan-khi-co-bao-hiem-y-te-vi
8. Biên bản giả định thu ngân, bảo hiểm PV-TN-01 (T25, không phải phỏng vấn): `interviews/notes/2026-12-08-thu-ngan-bao-hiem-01.md`.
