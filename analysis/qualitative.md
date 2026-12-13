# Phân tích giá trị gia tăng (VA/BVA/NVA) và lãng phí cho C1, C3 (T42)

- **Người thực hiện:** Nguyễn Quang Hòa (26410042); hỗ trợ: Nguyễn Thị Cẩm Tố. Ngày: 06/12/2026.
- **Đầu vào:**
  - C1: BPMN as-is `bpmn/as-is/C1-kham-ngoai-tru.bpmn` (31 task, gồm 2 task thêm ở PR #106) và mô tả `docs/processes/C1-kham-ngoai-tru.md`.
  - C3: mô tả `docs/processes/C3-thanh-toan-bao-hiem.md` (17 bước), đối chiếu với BPMN C3 as-is
    `bpmn/as-is/C3-thanh-toan-bao-hiem.bpmn` (23 task, PR #109 đã merge; tên task không đổi so với lúc đối chiếu).
  - Bằng chứng điểm đau: phỏng vấn người bệnh thật BN-01, BN-02, BN-03 [2] và 11 phản hồi khảo sát thật [3]
    (lời kể nhớ lại, mẫu nhỏ: cho thấy có vấn đề, không đủ kết luận mức độ phổ biến).
  - Tỉ trọng thời gian: kết quả T44 trên `data/event_log.csv` **mô phỏng** [4], chỉ để minh họa.

## 1. Phương pháp

Theo Dumas và cộng sự [1, chương 6], mỗi bước được xếp vào một trong ba loại, nhìn từ phía **người bệnh**:

**Bảng 1. Tiêu chí phân loại bước**

| Loại | Câu hỏi kiểm tra | Ví dụ trong khám ngoại trú |
|---|---|---|
| **VA** – tạo giá trị cho khách hàng | Người bệnh có sẵn lòng trả tiền cho bước này không? Bước có đưa người bệnh tới kết quả họ cần (chẩn đoán, điều trị, thuốc) không? | Khám, cận lâm sàng, đọc kết quả, kê đơn |
| **BVA** – cần cho bệnh viện | Bỏ bước này thì bệnh viện có mất doanh thu, vi phạm quy định, tăng rủi ro không? | Định danh, thu tiền, kiểm tra thẻ bảo hiểm, ký phiếu |
| **NVA** – không tạo giá trị | Không thuộc hai loại trên: chờ, chuyển giao, làm lại, kiểm tra thừa | Chờ khám, chờ kết quả, hoàn tiền tạm ứng |

Lãng phí phân theo 7 loại, gom thành 3 nhóm [1, chương 6]:

- **Move** (di chuyển): vận chuyển (transportation), thao tác thừa (motion).
- **Hold** (tồn đọng): tồn kho/hàng đợi (inventory), chờ đợi (waiting).
- **Overdo** (làm thừa): lỗi và làm lại (defects), xử lý thừa (overprocessing), làm thừa so với nhu cầu (overproduction).

## 2. VA/BVA/NVA cho C1 – Khám ngoại trú

**Bảng 2. Phân loại 31 task của BPMN C1 as-is**

| # | Task (mã BPMN) | Lane | Loại | Lý do |
|---|---|---|---|---|
| 1 | Check-in theo lịch hẹn (`T_CheckIn`) | Lễ tân | BVA | Cần để xếp lượt, ghi nhận lượt khám; người bệnh không nhận giá trị trực tiếp |
| 2 | Lấy số, đăng ký tại quầy (`T_LaySo`) | Lễ tân | BVA | Đăng ký là thủ tục bắt buộc; phần *lấy số* chỉ để xếp hàng (lãng phí Hold, mục 4) |
| 3 | Mở hồ sơ khách mới (`T_MoHoSo`) | Lễ tân | BVA | Hồ sơ bệnh án là yêu cầu pháp lý |
| 4 | Tra cứu hồ sơ có sẵn (`T_TraHoSo`) | Lễ tân | BVA | Như trên |
| 5 | Định danh người bệnh (`T_DinhDanh`) | Lễ tân | BVA | Kiểm soát an toàn người bệnh (định danh ≥ 2 thông tin); không bỏ được |
| 6 | Ghi nhận tự chi trả (`T_GhiTuChiTra`) | Lễ tân | BVA | Xác định cách thu tiền |
| 7 | Kiểm tra thẻ BHYT (`T_KiemTraBHYT`) | Lễ tân | BVA | Điều kiện để quỹ BHYT chi trả |
| 8 | Kiểm tra bảo lãnh trực tiếp (`T_KiemTraBaoLanh`) | Lễ tân | BVA | Điều kiện để làm bảo lãnh |
| 9 | Đóng tạm ứng (`T_TamUng`) | Người bệnh | BVA | Bảo đảm thu tiền cho bệnh viện; với người bệnh là thêm một lần đến quầy |
| 10 | Đo sinh hiệu (`T_DoSinhHieu`) | Điều dưỡng | VA | Dữ liệu lâm sàng cho bác sĩ, phân loại người bệnh |
| 11 | Chuyển xử trí cấp cứu (`T_ChuyenCapCuu`) | Điều dưỡng | VA | Đưa người bệnh tới đúng nơi điều trị |
| 12 | Khám, tư vấn lần 1 (`T_Kham1`) | Bác sĩ | VA | Lý do người bệnh đến viện |
| 13 | Chỉ định cận lâm sàng (`T_ChiDinh`) | Bác sĩ | VA | Phần của chẩn đoán |
| 14 | Ký phiếu từ chối (`T_KyTuChoi`) | Người bệnh | BVA | Yêu cầu pháp lý khi người bệnh từ chối |
| 15 | Thanh toán chỉ định (`T_TTChiDinh`) | Thu ngân | BVA | Thu tiền trước khi làm dịch vụ |
| 16–19 | Thực hiện xét nghiệm, chẩn đoán hình ảnh (`T_XetNghiem`, `T_XetNghiemRieng`, `T_CDHA`, `T_CDHARieng`) | KTV cận lâm sàng | VA | Tạo ra kết quả chẩn đoán |
| 20 | Đọc, giải thích kết quả (`T_DocKQ`) | Bác sĩ | VA | Người bệnh hiểu bệnh của mình |
| 21 | Hội chẩn chuyên khoa (`T_HoiChan`) | Bác sĩ | VA | Nâng chất lượng chẩn đoán |
| 22 | Kết luận lượt khám (`T_KetLuan`) | Bác sĩ | VA | Đầu ra chính của C1 |
| 23 | Lập giấy chuyển viện (`T_ChuyenVien`) | Bác sĩ | VA | Đưa người bệnh tới nơi điều trị phù hợp (cũng là giấy tờ bắt buộc cho BHYT) |
| 24 | Lập chỉ định nhập viện (`T_NhapVien`) | Bác sĩ | VA | Như trên |
| 25 | Kê đơn thuốc (`T_KeDon`) | Bác sĩ | VA | Điều trị |
| 26 | Yêu cầu bảo lãnh viện phí (`T_YeuCauBaoLanh`) | Thu ngân | BVA | Thu tiền từ công ty bảo hiểm |
| 27 | Thanh toán viện phí (`T_TTVienPhi`) | Thu ngân | BVA | Thu tiền |
| 28 | Cấp phát thuốc theo đơn (`T_CapThuoc`) | Nhà thuốc | VA | Người bệnh nhận thuốc điều trị |
| 29 | Hẹn lịch tái khám (`T_HenTaiKham`) | Lễ tân | VA | Bảo đảm theo dõi điều trị |
| 30 | Cho người bệnh về chờ kết quả (`T_VeChoKQ`) | Bác sĩ | BVA | Thủ tục hẹn báo kết quả khi cần chờ kết quả chuyên sâu; tự nó không tạo giá trị, nhưng thay cho việc người bệnh ngồi chờ ở viện |
| 31 | Thông báo kết quả chuyên sâu (`T_BaoKQ`) | Bác sĩ | VA | Người bệnh nhận được kết quả chẩn đoán |

**Các bước NVA không vẽ thành task trong BPMN** nhưng có trong event log và lời kể: *Chờ đo sinh hiệu*, *Chờ khám*,
*Chờ cận lâm sàng*, *Chờ kết quả*, *Chờ thanh toán*, *Chờ bảo lãnh*, *Di chuyển* giữa các quầy và phòng; vòng
*Cần chỉ định bổ sung? → Có* quay lại chỉ định và thanh toán (làm lại).

**Bảng 3. Tóm tắt C1**

| Loại | Số task | Tỉ lệ thời gian chu kỳ (T44, mô phỏng) [4] |
|---|---|---|
| VA | 17/31 | 36,0% |
| BVA | 14/31 | 11,1% |
| NVA | 0 task (nằm ở các bước chờ, đi lại, làm lại) | 52,9% |

Nhận xét: về **số bước**, C1 có nhiều bước VA; nhưng về **thời gian**, hơn một nửa lượt khám là chờ. 12/14 bước BVA
tập trung ở tiếp đón và thanh toán, tức hai chỗ người bệnh phải đến quầy nhiều lần. Hướng cải tiến vì vậy là giảm NVA
(chờ) và gộp BVA (thủ tục, thanh toán), không phải bớt bước VA.

## 3. VA/BVA/NVA cho C3 – Thanh toán, bảo lãnh bảo hiểm

**Bảng 4. Phân loại 17 bước của mô tả C3, đối chiếu task BPMN C3**

| Bước | Nội dung | Task BPMN C3 | Nhánh | Loại | Lý do |
|---|---|---|---|---|---|
| 1 | Xuất trình giấy tờ, thẻ bảo hiểm; quầy sao chụp | `T_XuatTrinh`, `T_MoHoSo` | Chung | BVA | Hồ sơ bảo hiểm và pháp lý yêu cầu |
| 2 | Xác định hình thức chi trả; kiểm tra công ty có ký bảo lãnh với Vinmec | Không có task (cổng `G1_HinhThuc`, `G2_BaoLanh`) | Chung | BVA | Quyết định nhánh thanh toán |
| 3 | Đóng tạm ứng theo chỉ định ban đầu | `T_TamUng` | Tư nhân | BVA | Bảo đảm thu tiền khi chờ bảo lãnh |
| 4 | Ký đơn yêu cầu bồi thường theo mẫu công ty bảo hiểm | `T_KyDon` | Tư nhân | BVA | Công ty bảo hiểm yêu cầu |
| 5 | Khám, cận lâm sàng (C1, C2); thu thêm tạm ứng khi có chỉ định mới ⚠ | `T_Kham` (VA), `T_ThuThem` (NVA) | Tư nhân | VA (khám) / NVA (thu thêm) | Phần khám thuộc C1; *thu thêm tạm ứng* là lần thu lặp do tạm ứng ban đầu không đủ |
| 6 | Vinmec liên hệ công ty bảo hiểm xin bảo lãnh; chờ 15–45 phút | `T_GuiBL` (BVA); chờ là catch event `E_NhanKQ` (NVA) | Tư nhân | BVA (gửi hồ sơ) / NVA (chờ) | Gửi hồ sơ là cần thiết; người bệnh ngồi chờ không nhận giá trị |
| 7 | Người bệnh không chờ: trả toàn bộ, tự nộp hồ sơ bồi thường | Nhánh *Không chờ* của `G5_ChoBL`; `T_TuNop` | Tư nhân | BVA | Việc giấy tờ chuyển sang người bệnh |
| 8 | Nhận kết quả bảo lãnh (toàn bộ / một phần / từ chối) | Catch event `E_NhanKQ`, cổng `G6_KetQuaBL`; `T_BaoTuChoi` | Tư nhân | BVA | |
| 9 | Ký thư bảo lãnh, trả phần ngoài phạm vi | `T_KyThu`; `T_TinhLai`, `T_ThuThieu` | Tư nhân | BVA | |
| 10 | Hoàn lại tạm ứng | `T_HoanTamUng` | Tư nhân | **NVA** | Thu rồi trả lại: bước sửa cho bước 3, không tạo giá trị (BN-01 kể tạm ứng được hoàn sau khi bảo hiểm đồng ý [2]) |
| 11 | Khách mới điền phiếu đăng ký BHYT | `T_DienPhieu` | BHYT | BVA | |
| 12 | Thanh toán **toàn bộ** viện phí tại thu ngân | `T_ThuToanBo` | BHYT | BVA | |
| 13 | Xuất trình giấy tờ để thanh toán BHYT (thẻ, giấy chuyển tuyến…) | `T_KiemTraBHYT`, `T_KhongDungTuyen` | BHYT | BVA | Thông tư 01/2025/TT-BYT |
| 14 | Quầy bảo hiểm **trả lại** phần BHYT, thu phần ngoài phạm vi | `T_TinhBHYT` (BVA), `T_HoanBHYT` (NVA) | BHYT | **NVA** | Trả đủ ở bước 12 rồi nhận lại ở quầy khác: xử lý hai lần cùng một khoản; BN-03 kể thủ tục mất khoảng 10 phút vì tách khoản BHYT và tự trả [2] |
| 15 | Thanh toán theo dịch vụ đã dùng | `T_ThuVienPhi` | Tự chi trả | BVA | |
| 16 | Ký 2 bảng kê + 1 biên lai (+ bản thanh toán bảo hiểm) | `T_LapChungTu`, `T_KyChungTu` | Chung | BVA | Chứng từ kế toán; ký giấy nhiều bản ở mỗi lần thanh toán là xử lý thừa (mục 4) |
| 17 | Nhận chứng từ, hóa đơn | `T_KyChungTu` (gộp với bước 16) | Chung | VA | Người bệnh cần chứng từ để tự đòi bảo hiểm, quyết toán |

**Đối chiếu với BPMN C3.** Cả 17 bước đều có task hoặc cổng tương ứng; phân loại không đổi. BPMN tách thêm 5 task mà
mô tả gộp trong một bước: `T_BaoTuChoi`, `T_TinhLai`, `T_ThuThieu`, `T_TinhBHYT`, `T_KhongDungTuyen` (đều BVA: tính
tiền, thông báo, áp mức hưởng). Ngoài ra có `T_CapThuoc` (lane Nhà thuốc, VA, thuộc S1) nằm trong nhánh song song cuối
lượt. Bước 16 và 17 được vẽ chung một task *Ký bảng kê, biên lai, nhận chứng từ* (`T_KyChungTu`), tính là BVA; phần
*nhận chứng từ* có giá trị với người bệnh. Chờ bảo lãnh được vẽ đúng là catch event, không phải task.

Chờ trong C3 (không phải bước trong mô tả nhưng có trong log và lời kể): *Chờ thanh toán* (xếp hàng ở quầy: BN-01
khoảng 5 phút, BN-03 khoảng 10 phút [2]; 2/11 người trả lời khảo sát chờ thanh toán trên 20 phút [3]),
*Chờ bảo lãnh* (BN-01 khoảng 25 phút chờ thu ngân gửi hồ sơ qua bảo hiểm [2]).

**Bảng 5. Tóm tắt C3**

| Loại | Số bước mô tả (17) | Số task BPMN (23) | Nhận xét |
|---|---|---|---|
| VA | 1 (bước 17), cộng phần khám ở bước 5 thuộc C1 | 2 (`T_Kham` thuộc C1, `T_CapThuoc` thuộc S1) | Đúng bản chất: thanh toán gần như không tạo giá trị cho người bệnh |
| BVA | 13 | 18 | Cần giữ nhưng nên làm nhanh, gộp, tự động |
| NVA | 2 bước (10, 14) + phần chờ ở bước 5, 6 + xếp hàng | 3 (`T_ThuThem`, `T_HoanTamUng`, `T_HoanBHYT`) + catch event chờ bảo lãnh | Ứng viên loại bỏ đầu tiên |

T44 cho thấy các hoạt động thuộc C3 (*Thanh toán*, *Chờ bảo lãnh*) chiếm 570/4.919 phút, khoảng 12% tổng thời gian chu
kỳ của 30 lượt mô phỏng [4]; lượt bảo hiểm tư nhân dài hơn tự chi trả khoảng 21 phút trung bình.

## 4. Phân tích lãng phí

**Bảng 6. Lãng phí trong C1 và C3**

| Nhóm | Loại | Biểu hiện | Quy trình, bước | Bằng chứng | Hướng xử lý (đối chiếu to-be) |
|---|---|---|---|---|---|
| Move | Vận chuyển | Người bệnh có thể phải đến 6 điểm khác nhau, tổng cộng tới 9 lượt: quầy tiếp đón → quầy thu ngân (tạm ứng) → bốt điều dưỡng → phòng khám → thu ngân → phòng cận lâm sàng → phòng khám → thu ngân → nhà thuốc; nhánh BHYT thêm quầy bảo hiểm | C1 toàn lượt; C3 bước 12–14 | Sơ đồ C1 as-is; BN-02 ba lần đến thu ngân [2] | TB-03 trả qua app/QR (C1 to-be) |
| Move | Thao tác thừa | Ký 2 bảng kê + 1 biên lai ở **mỗi** lần thanh toán; sao chụp lại giấy tờ dù khách cũ đã có hồ sơ ⚠ | C3 bước 1, 16 | Trang Vinmec liệt kê chứng từ từng bước [C1 nguồn 1]; phần sao chụp lặp là suy luận ⚠ | Chứng từ điện tử, ký một lần cuối lượt (gợi ý cho C3 to-be, T45) |
| Hold | Chờ đợi | **Chờ kết quả** cận lâm sàng | C1 sau `T_XetNghiem`/`T_CDHA` | BN-01 > 60 phút, BN-03 90 phút [2]; 5/10 người có cận lâm sàng chờ kết quả ≥ 31 phút [3]; lớn nhất trong T44 (1.056 phút) [4] | TB-05 báo có kết quả |
| Hold | Chờ đợi | **Chờ khám**, chờ đo sinh hiệu | C1 trước `T_DoSinhHieu`, `T_Kham1` | BN-02 chờ gặp bác sĩ hơn 1 giờ [2]; 6/11 chọn bước này tốn thời gian nhất [3]; 22/30 lượt mô phỏng chờ khám > 30 phút [4] | TB-02 báo số thứ tự và giờ chờ |
| Hold | Chờ đợi | **Chờ bảo lãnh** 15–45 phút, tuần tự trước lĩnh thuốc | C3 bước 6; C1 `T_YeuCauBaoLanh` | Vinmec công bố 15–45 phút [5]; BN-01 khoảng 25 phút [2] | TB-07 gửi hồ sơ tự động, TB-08 song song với soạn thuốc |
| Hold | Tồn đọng | Kết quả đã có nhưng không ai đọc vì trúng giờ nghỉ trưa; người bệnh không được báo | C1 giữa *Chờ kết quả* và `T_DocKQ` | BN-02 chờ khoảng 90 phút qua giờ nghỉ trưa [2] | TB-05 ưu tiên lượt quay lại |
| Hold | Tồn đọng | Hàng đợi ở quầy thu ngân (cùng một quầy cho tạm ứng, chỉ định, viện phí, tiền thuốc) | C1 `T_TamUng`, `T_TTChiDinh`, `T_TTVienPhi` | BN-01 xếp hàng 5 phút, BN-03 khoảng 10 phút [2] | TB-03 |
| Overdo | Lỗi, làm lại | Vòng *Cần chỉ định bổ sung?* quay lại chỉ định → thanh toán → cận lâm sàng | C1 cổng sau `T_DocKQ` | Có trong BPMN; tần suất chưa có số (log không ghi) ⚠ | Cần số đo thật |
| Overdo | Lỗi, làm lại | Người bệnh hỏi lại chi phí nhiều lần vì không biết trước phần tự trả | C1 sau `T_KeDon`; C3 bước 14 | BN-03 [2] | TB-04, TB-06 báo chi phí sớm |
| Overdo | Xử lý thừa | **Thu tiền nhiều lần**: phí khám / tạm ứng, chỉ định, viện phí, tiền thuốc | C1, C3 bước 3, 5, 9, 12, 15 | BN-02 ba lần thanh toán [2]; 5/30 lượt mô phỏng thanh toán ≥ 3 lần [4] | Gộp thanh toán cuối lượt (gợi ý cho C3 to-be, T45) |
| Overdo | Xử lý thừa | **Thu rồi trả lại**: tạm ứng rồi hoàn tạm ứng; BHYT trả đủ rồi nhận lại phần BHYT | C3 bước 3 → 10; 12 → 14 | Mô tả C3 [C3 nguồn 1, 2]; BN-01, BN-03 [2] | Trừ phần bảo hiểm ngay khi thu (gợi ý cho C3 to-be, T45) |
| Overdo | Làm thừa | Kết quả cận lâm sàng trả cả giấy lẫn hệ thống ⚠ | C1, C2 | Mô tả C1 bước 12 ghi "hệ thống, giấy hoặc cả hai" ⚠, chưa xác minh | Hỏi lại ở phỏng vấn nhân viên |

## 5. Giới hạn

- Tỉ trọng thời gian lấy từ event log mô phỏng, chỉ minh họa; lời kể người bệnh là nhớ lại, độ tin cậy thấp đến trung bình.
- Phân loại VA/BVA dựa trên góc nhìn người bệnh; một số bước (giấy chuyển viện, hẹn tái khám, nhận chứng từ) có thể xếp
  khác nếu nhìn từ bệnh viện. Lý do từng bước ghi ở Bảng 2 và 4 để nhóm thống nhất trước khi đưa vào chương Phân tích (T51).

## Tài liệu tham khảo

1. M. Dumas, M. La Rosa, J. Mendling, H. A. Reijers, *Fundamentals of Business Process Management*, 2nd ed.,
   Springer, 2018, chương 6 *Qualitative Process Analysis* (value-added analysis, waste analysis).
2. Biên bản phỏng vấn người bệnh của nhóm (T26): `interviews/notes/2026-11-27-nguoi-benh-01.md`,
   `interviews/notes/2026-11-28-nguoi-benh-02.md`, `interviews/notes/2026-11-28-nguoi-benh-03.md`.
3. Dữ liệu khảo sát thật của nhóm, 11 phản hồi: `interviews/survey/Data_real.md` (số liệu đã được tổng hợp trong
   `analysis/to-be-changes.md`, đọc ngày 01/12/2026).
4. Kết quả T44 trên dữ liệu mô phỏng: `analysis/T44-dinh-luong.md`, `analysis/output/t44-*.csv`.
5. Vinmec, *Hướng dẫn thủ tục thanh toán bảo hiểm tại Vinmec* (cập nhật 09/05/2026), truy cập 27/11/2026:
   https://www.vinmec.com/vie/bai-viet/huong-dan-thu-tuc-thanh-toan-bao-hiem-tai-vinmec-vi
