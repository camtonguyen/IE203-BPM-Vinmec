## 3.7. Thời gian theo từng sự kiện kết thúc

> Người viết: Nguyễn Quang Hòa (26410042). Số Bảng, Hình và số tài liệu tham khảo [n] sẽ được đánh lại khi ghép vào báo cáo.

Các mục trên tính thời gian cho từng đoạn. Mục này ước lượng thời gian cho mọi công việc trên mô hình C1 và C3, rồi tính riêng tổng thời gian đi từ sự kiện bắt đầu đến từng sự kiện kết thúc. Số phút lấy từ event log mô phỏng 30 lượt và giả định của nhóm, không phải số đo tại Vinmec, nên chỉ minh họa phương pháp.

### 3.7.1. Cách tính

- Ghi số phút cho mọi công việc và mọi khoảng chờ trên mô hình (Hình 3.70, Hình 3.71).
- Từ sự kiện bắt đầu, đi theo mô hình đến từng sự kiện kết thúc.
- Các bước nối tiếp thì cộng. Cổng XOR thì nhân thời gian từng nhánh với tỉ lệ của nhánh rồi cộng. Cổng AND thì lấy nhánh dài nhất.

![Thời gian từng công việc C1](../../analysis/figures/t44-thoi-gian-tung-task-c1.png)

Hình 3.70. Thời gian từng công việc trên mô hình C1 as-is (phút, mô phỏng và giả định)

![Thời gian từng công việc C3](../../analysis/figures/t44-thoi-gian-tung-task-c3.png)

Hình 3.71. Thời gian từng công việc trên mô hình C3 as-is (phút, mô phỏng và giả định)

Màu nhãn: xanh lá là trung bình 30 lượt mô phỏng, xanh dương là tách từ hoạt động gộp trong event log, nâu là nhóm giả định, xanh ngọc là lời kể BN-03, đỏ là thời gian chờ, xanh đậm là tổng thời gian đến sự kiện kết thúc.

### 3.7.2. Thời gian từng công việc

Bảng 3.70 và Bảng 3.71 ghi thời gian của 31 công việc trong C1 và 23 công việc trong C3. "Event log" là trung bình 30 lượt mô phỏng. "Tách từ event log" là hoạt động gộp trong event log do nhóm tự chia, tổng giữ nguyên. "BN-03" là lời kể thủ tục BHYT khoảng 10 phút, nhóm chia ra ba công việc. "Giả định" là nhóm tự ước lượng, chưa có nguồn, cần kiểm chứng.

**Bảng 3.70. Thời gian 31 công việc của C1 (phút)**

| STT | Công việc | Phút | Nguồn |
|---|---|---|---|
| 1 | Check-in theo lịch hẹn | 1 | Tách từ event log |
| 2 | Lấy số, đăng ký tại quầy | 2 | Tách từ event log |
| 3 | Mở hồ sơ khách mới | 4 | Tách từ event log |
| 4 | Tra cứu hồ sơ có sẵn | 1 | Tách từ event log |
| 5 | Định danh người bệnh | 2 | Tách từ event log |
| 6 | Ghi nhận tự chi trả | 1 | Tách từ event log |
| 7 | Kiểm tra thẻ BHYT | 2 | Giả định |
| 8 | Kiểm tra bảo lãnh trực tiếp | 2 | Tách từ event log |
| 9 | Đóng tạm ứng | 6,3 | Event log |
| 10 | Đo sinh hiệu | 4,5 | Event log |
| 11 | Chuyển xử trí cấp cứu | 5 | Giả định |
| 12 | Khám, tư vấn lần 1 | 26 | Tách từ event log |
| 13 | Chỉ định cận lâm sàng | 3 | Tách từ event log |
| 14 | Ký phiếu từ chối | 2 | Giả định |
| 15 | Thanh toán chỉ định | 6,3 | Event log |
| 16 | Thực hiện xét nghiệm | 6,6 | Event log |
| 17 | Thực hiện xét nghiệm (nhánh song song) | 6,6 | Event log |
| 18 | Thực hiện chẩn đoán hình ảnh | 20,2 | Event log |
| 19 | Thực hiện chẩn đoán hình ảnh (nhánh song song) | 20,2 | Event log |
| 20 | Cho người bệnh về chờ kết quả | 3 | Giả định |
| 21 | Thông báo kết quả chuyên sâu | 5 | Giả định |
| 22 | Đọc, giải thích kết quả | 5,7 | Tách từ event log |
| 23 | Hội chẩn chuyên khoa | 20 | Giả định |
| 24 | Kết luận lượt khám | 3 | Tách từ event log |
| 25 | Lập giấy chuyển viện | 10 | Giả định |
| 26 | Lập chỉ định nhập viện | 10 | Giả định |
| 27 | Kê đơn thuốc | 2 | Tách từ event log |
| 28 | Yêu cầu bảo lãnh viện phí | 3 | Tách từ event log |
| 29 | Thanh toán viện phí | 6,3 | Event log |
| 30 | Cấp phát thuốc theo đơn | 11,8 | Event log |
| 31 | Hẹn lịch tái khám | 2 | Giả định |

Khoảng chờ trong C1 (event log mô phỏng): chờ đo sinh hiệu 9,3; chờ khám 25,3; chờ lấy mẫu 12,3; chờ kết quả xét nghiệm 95,2; chờ chụp, siêu âm 18,2; chờ kết quả hình ảnh 28; chờ duyệt bảo lãnh 23,3 phút [1].

**Bảng 3.71. Thời gian 23 công việc của C3 (phút)**

| STT | Công việc | Phút | Nguồn |
|---|---|---|---|
| 1 | Xuất trình giấy tờ tùy thân, thẻ bảo hiểm | 1 | Giả định |
| 2 | Sao chụp giấy tờ, mở hồ sơ | 3 | Giả định |
| 3 | Điền phiếu đăng ký khám | 3 | Giả định |
| 4 | Thu tạm ứng theo chi phí dự kiến | 6,3 | Event log |
| 5 | Ký đơn yêu cầu bồi thường theo mẫu | 3 | Giả định |
| 6 | Khám, chỉ định dịch vụ | 29,5 | Event log |
| 7 | Thu viện phí các dịch vụ đã dùng | 6,3 | Event log |
| 8 | Thu toàn bộ viện phí | 6,3 | Event log |
| 9 | Thu thêm tạm ứng | 6,3 | Event log |
| 10 | Gửi hồ sơ yêu cầu bảo lãnh | 3 | Tách từ event log |
| 11 | Ký xác nhận thư bảo lãnh | 2 | Giả định |
| 12 | Thông báo từ chối bảo lãnh | 2 | Giả định |
| 13 | Tính chi phí người bệnh phải trả | 2 | Giả định |
| 14 | Hoàn tạm ứng còn dư | 4 | Giả định |
| 15 | Thu phần chi phí còn thiếu | 6,3 | Event log |
| 16 | Kiểm tra giấy tờ BHYT | 2 | BN-03 |
| 17 | Áp dụng mức hưởng khám không đúng tuyến | 1 | Giả định |
| 18 | Tính phần quỹ BHYT chi trả | 3 | BN-03 |
| 19 | Hoàn phần BHYT chi trả, thu phần ngoài phạm vi | 5 | BN-03 |
| 20 | Lập bảng kê, biên lai viện phí | 2 | Giả định |
| 21 | Ký bảng kê, biên lai, nhận chứng từ | 2 | Giả định |
| 22 | Cấp thuốc theo đơn | 11,8 | Event log |
| 23 | Tự nộp hồ sơ bồi thường | 10 | Giả định |

Khoảng chờ trong C3: chờ duyệt bảo lãnh 23,3 phút. Bảng chưa gồm thời gian xếp hàng ở quầy thu ngân (BN-01 kể khoảng 5 phút, BN-03 khoảng 10 phút).

### 3.7.3. Tổng thời gian đến từng sự kiện kết thúc

**Bảng 3.72. Thời gian từ lúc người bệnh đến tới từng sự kiện kết thúc (phút)**

| Quy trình | Sự kiện kết thúc | Trung bình | Ngắn nhất | Dài nhất |
|---|---|---|---|---|
| C1 | Đã chuyển cấp cứu | 27,7 | 23,8 | 35,1 |
| C1 | Đã thông báo kết quả sau | 123,2 | 106,3 | 137,1 |
| C1 | Đã chuyển viện | 154,9 | 83,1 | 243,5 |
| C1 | Chuyển nội trú | 154,9 | 83,1 | 243,5 |
| C1 | Ra về, có hẹn tái khám | 170,0 | 81,4 | 281,9 |
| C1 | Ra về, điều trị ngoại trú | 168,0 | 79,4 | 279,9 |
| C3 | Đã hoàn tất thanh toán | 65,2 | 43,8 | 99,5 |
| C3 | Đã nộp hồ sơ bồi thường | 69,5 | 53,8 | 109,5 |

Sự kiện "Đã thông báo kết quả sau" chưa tính thời gian người bệnh chờ ở nhà. C3 gồm cả 29,5 phút khám; trừ phần khám, hai số là 35,7 và 40,0 phút. Giá trị dài nhất của C1 chưa tính vòng chỉ định bổ sung, mỗi vòng thêm khoảng 113,2 phút.

Bảng 3.73 trình bày phép tính cho sự kiện "Ra về, điều trị ngoại trú".

**Bảng 3.73. Cách tính thời gian đến sự kiện "Ra về, điều trị ngoại trú"**

| Đoạn | Phép tính | Phút |
|---|---|---|
| Tiếp đón | 1,5 (check-in hoặc lấy số) + 2,2 (hồ sơ) + 2 (định danh) + 1,3 (chi trả) | 7,0 |
| Tạm ứng | 0,3 × 6,3 | 1,9 |
| Sinh hiệu | chờ 9,3 + đo 4,5 | 13,8 |
| Khám lần 1 | chờ 25,3 + khám 26 | 51,3 |
| Cận lâm sàng | 0,6 × (3 + 6,3 + 98,2 + 5,7) | 67,9 |
| Kết luận, kê đơn | 3 + 0,7 × 2 | 4,4 |
| Bảo lãnh | 0,3 × (3 + 23,3) | 7,9 |
| Thanh toán viện phí | 0,874 × 6,3 | 5,5 |
| Cấp thuốc | 0,7 × 11,8 | 8,3 |
| Tổng |  | 168,0 |

Trong đó 98,2 là trung bình của ba nhánh cận lâm sàng, mỗi nhánh 1/3: chỉ xét nghiệm 12,3 + 6,6 + 95,2 = 114,1; chỉ chẩn đoán hình ảnh 18,2 + 20,2 + 28 = 66,4; làm cả hai song song thì lấy nhánh dài nhất, 114,1. Hệ số 0,874 là tỉ lệ lượt còn phải trả tiền sau khám: trừ lượt tự chi trả đã trả tiền cận lâm sàng và không có thuốc (0,6 × 0,7 × 0,3 = 0,126).

Các sự kiện kết thúc còn lại của C1 tính tương tự (22,7 là tổng tiếp đón, tạm ứng và sinh hiệu):

- Đã chuyển cấp cứu: 22,7 + 5 = 27,7 phút.
- Đã thông báo kết quả sau: 22,7 + 51,3 + (3 + 6,3) + 31,9 + (3 + 5) = 123,2 phút, trong đó 31,9 là thời gian làm cận lâm sàng, chưa gồm chờ kết quả.
- Đã chuyển viện: 22,7 + 51,3 + 67,9 + 3 + 10 = 154,9 phút.
- Chuyển nội trú: 22,7 + 51,3 + 67,9 + 3 + 10 = 154,9 phút. Hai số bằng nhau vì nhóm giả định lập giấy chuyển viện và lập chỉ định nhập viện cùng mất 10 phút.
- Ra về, có hẹn tái khám: 168,0 + 2 = 170,0 phút.

Thời gian phụ thuộc nhiều vào cận lâm sàng ở C1 (Bảng 3.74) và hình thức chi trả ở C3 (Bảng 3.75).

**Bảng 3.74. Thời gian đến từng sự kiện kết thúc của C1 theo nhánh cận lâm sàng (phút)**

| Sự kiện kết thúc | Không làm | Chỉ xét nghiệm | Chỉ hình ảnh | Cả hai |
|---|---|---|---|---|
| Đã chuyển cấp cứu | 27,7 | – | – | – |
| Đã thông báo kết quả sau | – | 110,2 | 129,7 | 129,7 |
| Đã chuyển viện | 87,0 | 216,1 | 168,4 | 216,1 |
| Chuyển nội trú | 87,0 | 216,1 | 168,4 | 216,1 |
| Ra về, có hẹn tái khám | 102,8 | 230,6 | 182,9 | 230,6 |
| Ra về, điều trị ngoại trú | 100,8 | 228,6 | 180,9 | 228,6 |

**Bảng 3.75. Thời gian đến từng sự kiện kết thúc của C3 theo hình thức chi trả (phút, gồm khám)**

| Sự kiện kết thúc | Hình thức chi trả | Trung bình |
|---|---|---|
| Đã hoàn tất thanh toán | Tự chi trả | 50,7 |
| Đã hoàn tất thanh toán | BHYT | 62,1 |
| Đã hoàn tất thanh toán | Bảo lãnh được duyệt | 89,0 |
| Đã nộp hồ sơ bồi thường | Trả trước rồi xin hoàn | 60,7 |
| Đã nộp hồ sơ bồi thường | Bảo lãnh bị từ chối | 99,0 |

### 3.7.4. Nhận xét và giới hạn

- Số 168,0 phút khác thời gian chu kỳ 164,0 phút vì hai cách tính khác nhau: 164,0 là trung bình trực tiếp của 30 lượt mô phỏng, 168,0 là cộng thời gian trung bình từng bước theo mô hình. Chênh lệch 2,4%, chủ yếu ở nhánh làm cả hai loại cận lâm sàng: công thức được 114,1 phút, còn 6 lượt mô phỏng trung bình 98,7 phút.
- Các nhánh cấp cứu, chuyển viện, nhập viện, hội chẩn và chờ kết quả chuyên sâu không có trong 30 lượt mô phỏng, nên thời gian riêng của chúng là giả định.
- Tỉ lệ khách mới (40%) và phần lớn tỉ lệ nhánh của C3 là giả định. Nhóm chưa có tỉ lệ lượt khám đi đến từng sự kiện kết thúc, nên không gộp các tổng của C1 thành một số chung.

Bảng tính có công thức của mục này nằm ở `analysis/thoi-gian-su-kien-ket-thuc.xlsx` [2].

## Tài liệu tham khảo

1. Nhóm đồ án. *Định lượng thời gian bằng PM4Py* `analysis/T44-dinh-luong.md`, `analysis/output/t44-*.csv`.
2. Nhóm đồ án. *Thời gian theo từng sự kiện kết thúc* `analysis/thoi-gian-su-kien-ket-thuc.xlsx`, 21/12/2026.
