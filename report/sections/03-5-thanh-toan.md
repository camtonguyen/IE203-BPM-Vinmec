## 3.5. Quy trình thanh toán viện phí và bảo lãnh bảo hiểm (C3)

> Người viết: Huỳnh Duy Phúc (26410092). Số Bảng, Hình và số tài liệu tham khảo [n] sẽ được đánh lại khi ghép vào
> `report.docx`. Số phút và đồng lấy từ event log mô phỏng (30 lượt), không phải số đo tại Vinmec.

### 3.5.1. Mô tả quy trình

Phạm vi. Từ lúc người bệnh khai báo hình thức chi trả khi đăng ký khám đến khi hoàn tất thanh toán và nhận chứng từ,
cho ba hình thức: tự chi trả, bảo hiểm y tế (BHYT), bảo hiểm tư nhân có hoặc không bảo lãnh trực tiếp. Không gồm thanh
toán nội trú [1].

Các bên tham gia.

**Bảng 3.15. Các bên tham gia quy trình thanh toán, bảo lãnh bảo hiểm**

| Bên tham gia | Vai trò trong quy trình |
|---|---|
| Người bệnh, người nhà | Xuất trình giấy tờ, đóng tạm ứng hoặc thanh toán, ký chứng từ, nhận hoàn tiền [1] |
| Quầy tiếp đón | Nhận và sao chụp giấy tờ tùy thân, thẻ bảo hiểm khi mở hồ sơ [5] |
| Bác sĩ | Chỉ định dịch vụ, là căn cứ dự trù chi phí để thu tạm ứng [2] |
| Thu ngân | Thu tạm ứng, viện phí; lập bảng kê và biên lai [2][3][5] |
| Quầy bảo hiểm | Liên hệ công ty bảo hiểm xin bảo lãnh (nguồn chỉ ghi "Vinmec" liên hệ); kiểm tra giấy tờ BHYT và chi trả phần BHYT [3] |
| Nhà thuốc | Cấp thuốc theo đơn [3] |
| Công ty bảo hiểm tư nhân, cơ quan BHXH *(bên ngoài)* | Xét duyệt bảo lãnh hoặc hồ sơ bồi thường [2]; thanh toán phần thuộc quỹ BHYT (chưa có nguồn) |

Khách hàng và giá trị. Khách hàng chính là người bệnh: giá trị là biết rõ số tiền phải trả, được hưởng đúng quyền lợi
bảo hiểm và có chứng từ để tự đòi bảo hiểm khi cần. Bên liên quan là công ty bảo hiểm, cơ quan BHXH và bộ phận tài
chính của bệnh viện [1].

Các bước (theo mô tả C3 [1]; mã trong ngoặc là task trong mô hình BPMN as-is [6]):

1. **Khai báo hình thức chi trả** khi đăng ký: xuất trình giấy tờ, thẻ bảo hiểm (`T_XuatTrinh`); quầy sao chụp, mở hồ sơ
   (`T_MoHoSo`). Cổng *Người bệnh chi trả bằng hình thức nào?* rẽ ba nhánh [2][5].
2. **Bảo hiểm tư nhân có bảo lãnh trực tiếp**: đóng tạm ứng theo chi phí dự kiến của chỉ định ban đầu (`T_TamUng`) [2];
   ký đơn yêu cầu bồi thường nếu công ty bảo hiểm yêu cầu (`T_KyDon`) [2]; có chỉ định mới vượt mức đã tạm ứng thì đóng
   thêm (`T_ThuThem`, giả định của nhóm); khám xong, Vinmec gửi hồ sơ cho công ty bảo hiểm, xử lý dự kiến **15–45 phút** (`T_GuiBL`) [2].
   Người bệnh chọn chờ hoặc không chờ kết quả; không chờ thì trả toàn bộ và tự nộp hồ sơ bồi thường (`T_TuNop`) [2]. Kết
   quả chấp thuận toàn bộ, một phần hoặc từ chối; người bệnh ký thư bảo lãnh, trả phần ngoài phạm vi, được hoàn tạm ứng
   còn dư (`T_KyThu`, `T_ThuThieu`, `T_HoanTamUng`) [2].
3. **BHYT**: khách mới điền phiếu đăng ký (`T_DienPhieu`); thanh toán **toàn bộ** viện phí ở thu ngân (`T_ThuToanBo`);
   xuất trình giấy tờ BHYT, xét giờ khám BHYT, nơi đăng ký ban đầu, giấy chuyển tuyến (`T_KiemTraBHYT`,
   `T_KhongDungTuyen`); rồi ở quầy bảo hiểm **nhận lại** phần BHYT chi trả và trả phần ngoài phạm vi (`T_TinhBHYT`,
   `T_HoanBHYT`) [3][4].
4. **Tự chi trả**: thanh toán theo dịch vụ đã dùng (`T_ThuVienPhi`); nguồn không mô tả riêng nhánh này.
5. **Hoàn tất**: thu ngân lập chứng từ; người bệnh ký 2 bảng kê và 1 biên lai, dùng bảo hiểm tư nhân thì ký thêm bản
   thanh toán bảo hiểm, rồi nhận chứng từ (`T_LapChungTu`, `T_KyChungTu`) [5]; song song là nhận thuốc nếu có đơn.

Vinmec Central Park từ chối trả lời các câu hỏi về thu ngân và bảo hiểm. Các bước ghi "chưa có nguồn" hay "giả định" dùng giả định thống nhất của
nhóm (T25-09 đến T25-23 ở biên bản PV-TN-01 [7]), không phải lời của nhân viên Vinmec. Riêng bước đóng thêm tạm ứng
theo giả định T25-14; trang Vinmec không nói, chỉ có lời kể BN-02 về một lần thanh toán riêng cho chỉ định [8].

### 3.5.2. Phân tích quy trình

![Mô hình BPMN C3 as-is](../../bpmn/png/C3-thanh-toan-bao-hiem.png)

Hình 3.17. Mô hình BPMN quy trình thanh toán viện phí và bảo lãnh bảo hiểm (C3 as-is)

Mô hình có 23 task, 26 cổng XOR (14 cổng tách có câu hỏi), 1 cặp cổng song song, 2 kết thúc, 6 làn trong bệnh viện và
2 pool bên ngoài (công ty bảo hiểm tư nhân, cơ quan BHXH) nối bằng 4 luồng thông điệp [6].

Nhận xét về cấu trúc:

- **Ba nhánh chi trả gần như không dùng chung bước nào** cho tới phần lập chứng từ: mỗi nhánh có một bước thu tiền
  riêng ở cuối lượt (`T_ThuVienPhi`, `T_ThuToanBo`, `T_ThuThieu`, phần thu trong `T_HoanBHYT`).
- **Hai chỗ thu rồi trả lại**: tạm ứng rồi hoàn tạm ứng (bảo hiểm tư nhân), trả toàn bộ rồi nhận lại phần BHYT (BHYT).
- **Bảo lãnh chỉ bắt đầu sau khi khám xong** và người bệnh chờ kết quả rồi mới tới bước lấy thuốc, theo hướng dẫn của
  Vinmec và lời kể BN-01 [2][8].
- **Người bệnh đến nhiều quầy**: quầy tiếp đón, thu ngân (tạm ứng, chỉ định, viện phí), quầy bảo hiểm (nhánh BHYT), nhà
  thuốc.

### 3.5.3. Phân tích định tính

#### 3.5.3.1. Phân tích giá trị gia tăng

Phân loại lấy từ phân tích VA/BVA/NVA C3 của nhóm (T42), đối chiếu 17 bước mô tả với 23 task BPMN [9].

**Bảng 3.16. Phân tích giá trị gia tăng thanh toán viện phí và bảo lãnh bảo hiểm**

| Loại | Số task BPMN (23) | Công việc | Hướng xử lý |
|---|---|---|---|
| VA | 2 | Khám (`T_Kham`, thuộc C1); cấp thuốc theo đơn (`T_CapThuoc`, thuộc S1) | Giữ |
| BVA | 18 | Xuất trình giấy tờ, mở hồ sơ, tạm ứng, ký đơn bồi thường, gửi hồ sơ bảo lãnh, ký thư bảo lãnh, tính lại, thu phần thiếu, báo từ chối, điền phiếu BHYT, thu toàn bộ, kiểm tra giấy tờ BHYT, áp mức hưởng không đúng tuyến, tính phần BHYT, thu viện phí, lập chứng từ, ký và nhận chứng từ, tự nộp hồ sơ bồi thường | Gộp, số hóa, tự động |
| NVA | 3 | Thu thêm tạm ứng (`T_ThuThem`), hoàn tạm ứng (`T_HoanTamUng`), hoàn phần BHYT (`T_HoanBHYT`); cộng phần chờ bảo lãnh (sự kiện chờ, không phải task) | Loại bỏ đầu tiên |

Thanh toán gần như không tạo giá trị trực tiếp cho người bệnh: hai task VA trong sơ đồ thuộc quy trình khác. Phần có
giá trị với người bệnh là nhận chứng từ để tự đòi bảo hiểm, được tính chung trong task ký chứng từ (BVA) [9].

#### 3.5.3.2. Phân tích lãng phí

**Bảng 3.17. Phân tích lãng phí thanh toán viện phí và bảo lãnh bảo hiểm**

| Nhóm | Mô tả | Bằng chứng | Khắc phục đề xuất |
|---|---|---|---|
| Overdo | Thu rồi trả lại: tạm ứng rồi hoàn tạm ứng; BHYT trả đủ rồi nhận lại phần BHYT | Mô tả C3 bước 3 → 10, 12 → 14 [1]; BN-01 kể tạm ứng được hoàn sau khi bảo hiểm đồng ý; BN-03 kể thủ tục mất khoảng 10 phút vì tách khoản BHYT [8] | Kiểm tra BHYT lúc đăng ký (TB-09); hoàn tạm ứng tự động (TB-11) |
| Overdo | Thu tiền nhiều lần trong một lượt | BN-02 kể ba lần thanh toán (phí khám, chỉ định, đơn thuốc) [8]; 5/30 lượt mô phỏng thanh toán từ 3 lần [10] | Gộp thu cuối lượt (TB-10) |
| Hold | Chờ bảo lãnh 15–45 phút, xong mới lấy thuốc | Vinmec công bố 15–45 phút [2]; BN-01 chờ khoảng 25 phút [8] | Gửi hồ sơ tự động (TB-07), soạn thuốc song song (TB-08) |
| Hold | Xếp hàng ở quầy thu ngân | BN-01 khoảng 5 phút, BN-03 khoảng 10 phút [8]; 2/11 người trả lời khảo sát chờ thanh toán trên 20 phút (câu C10) [11] | Thanh toán qua app hoặc QR (TB-03, TB-10) |
| Move | Ký 2 bảng kê và 1 biên lai ở mỗi lần thanh toán | Trang Vinmec liệt kê chứng từ ở từng bước thanh toán [5] | Chứng từ điện tử, ký một lần (TB-12) |
| Move | Nhánh BHYT thêm một quầy (quầy bảo hiểm) sau quầy thu ngân | Hướng dẫn BHYT của Vinmec [3] | TB-09 |

### 3.5.4. Phân tích định lượng

Số liệu lấy từ event log mô phỏng 30 lượt (9 lượt bảo hiểm tư nhân, 21 lượt tự chi trả; không có lượt BHYT), phân tích
bằng PM4Py và bảng chi phí của nhóm [10][12]. **Event log là dữ liệu mô phỏng**, nên các con số chỉ minh họa phương pháp.

#### 3.5.4.1. Thời gian

**Bảng 3.18. Thời gian các hoạt động thuộc C3 (30 lượt, mô phỏng)**

| Hoạt động | Loại | Số lần | Trung bình (phút) | Nhỏ nhất – lớn nhất | Tổng (phút) |
|---|---|---|---|---|---|
| Thanh toán (tạm ứng, chỉ định, viện phí, tiền thuốc) | BVA | 53 | 6,3 | 3 – 10 | 333 |
| Chờ bảo lãnh | NVA | 9 | 26,3 | 15 – 37 | 237 |
| **Cộng** | | | | | **570** |

Nguồn: `analysis/output/t44-theo-hoat-dong.csv` [10].

- Các hoạt động thuộc C3 chiếm 570/4.919 phút chu kỳ của 30 lượt, khoảng 11,6% [9][10].
- Mỗi lượt thanh toán trung bình 1,8 lần, nhiều nhất 3 lần; 5/30 lượt phải thanh toán từ 3 lần [10].
- Lượt bảo hiểm tư nhân dài hơn lượt tự chi trả khoảng 21 phút (178,8 so với 157,6 phút trung bình), chủ yếu do chờ
  bảo lãnh [10].
- Mỗi lần thanh toán ngắn (6,3 phút), nhưng chờ bảo lãnh dài gấp khoảng 4 lần một lần thanh toán.

#### 3.5.4.2. Chi phí

Chi phí nhân công bằng số phút nhân viên làm việc với người bệnh nhân đơn giá giờ của vai trò; đơn giá lấy từ tin tuyển
dụng, không phải lương của Vinmec, và chưa gồm bảo hiểm, thưởng, mặt bằng, thiết bị, nên là cận dưới [12][13].

**Bảng 3.19. Chi phí nhân công thuộc C3 (30 lượt, thời gian mô phỏng)**

| Vai trò | Đơn giá (đồng/giờ) | Số phút | Tổng chi phí (đồng) | Mỗi lượt (đồng) |
|---|---|---|---|---|
| Thu ngân (thanh toán) | 48.100 | 333 | 266.955 | 8.898 |
| Nhân viên bảo lãnh viện phí (giả định) | 52.900 | 90 | 79.350 | 2.645 |
| **Cộng** | | 423 | **346.305** | **11.544** |

Nguồn: `analysis/output/t48-theo-vai-tro.csv` [12]. Dòng nhân viên bảo lãnh dựa trên giả định của nhóm: mỗi lượt bảo
hiểm tư nhân tốn 10 phút làm hồ sơ (9 lượt × 10 phút), vì event log chỉ ghi thời gian người bệnh chờ, không ghi thời gian
nhân viên làm [12].

C3 chiếm khoảng 8,2% chi phí nhân công trung bình 141.429 đồng/lượt. Lượt bảo hiểm tư nhân tốn thêm khoảng 17.000 đồng
nhân công so với lượt tự chi trả [12]. Gộp các lần thanh toán còn một lần mỗi lượt chỉ giảm thời gian thu ngân từ 333
xuống khoảng 189 phút trên 30 lượt, tức khoảng 3.900 đồng/lượt [12]: lợi ích chính của việc sửa C3 là thời gian và số
lần đến quầy của người bệnh, không phải chi phí nhân công.

### Tài liệu tham khảo (Mục 3.5)

1. Nhóm đồ án. *Mô tả quy trình C3 Thanh toán, bảo lãnh bảo hiểm* `docs/processes/C3-thanh-toan-bao-hiem.md`.
2. Vinmec. *Hướng dẫn thủ tục thanh toán bảo hiểm tại Vinmec* (cập nhật 09/05/2026), truy cập 17/11/2026.
   https://www.vinmec.com/vie/bai-viet/huong-dan-thu-tuc-thanh-toan-bao-hiem-tai-vinmec-vi
3. Vinmec. *Hướng dẫn dành cho khách hàng có Bảo hiểm Y tế* (cập nhật 17/10/2025), truy cập 17/11/2026.
   https://www.vinmec.com/vie/bai-viet/huong-dan-danh-cho-khach-hang-thanh-toan-khi-co-bao-hiem-y-te-vi
4. Vinmec. *Các câu hỏi thường gặp về quyền lợi Bảo hiểm y tế tại Vinmec* (cập nhật 28/01/2026), truy cập 17/11/2026.
   https://www.vinmec.com/vi/huong-dan-khach-hang/bao-hiem/cac-cau-hoi-thuong-gap-ve-quyen-loi-bao-hiem-y-te-tai-vinmec
5. Vinmec. *Quy trình khám chữa bệnh tại Vinmec* (cập nhật 19/10/2026), truy cập 17/11/2026.
   https://www.vinmec.com/huong-dan-khach-hang/quy-trinh-kham-chua-benh-tai-vinmec/
6. Nhóm đồ án. *Mô hình BPMN C3 as-is* `bpmn/as-is/C3-thanh-toan-bao-hiem.bpmn`, `bpmn/png/C3-thanh-toan-bao-hiem.png`;
   kiểm tra bằng `scripts/check_bpmn.py`.
7. Nhóm đồ án. *Biên bản giả định thu ngân, bảo hiểm, tổng đài PV-TN-01* (không phải phỏng vấn)
   `interviews/notes/2026-12-08-thu-ngan-bao-hiem-01.md`, 08/12/2026.
8. Nhóm đồ án. *Biên bản phỏng vấn người bệnh BN-01, BN-02, BN-03* `interviews/notes/`, 27–28/11/2026.
9. Nhóm đồ án. *Phân tích VA/BVA/NVA và lãng phí C1, C3* `analysis/qualitative.md`, Bảng 4–6.
10. Nhóm đồ án. *Định lượng thời gian bằng PM4Py* `analysis/T44-dinh-luong.md`, `analysis/output/t44-*.csv`.
11. Nhóm đồ án. *Dữ liệu khảo sát người bệnh (Google Form), 11 phản hồi*, đọc ngày 01/12/2026, `interviews/survey/Data_real.md`.
12. Nhóm đồ án. *Định lượng chi phí nhân công mỗi lượt khám* `analysis/T48-chi-phi.md`, `analysis/output/t48-*.csv`.
13. Nhóm đồ án. *Đơn giá nhân công từ tin tuyển dụng* `data/cost_rates.csv`, truy cập 04/12/2026.
