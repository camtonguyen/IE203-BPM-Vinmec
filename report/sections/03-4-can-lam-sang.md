## 3.4. Chỉ định và thực hiện cận lâm sàng (C2)

### 3.4.1. Mô tả quy trình

**Phạm vi.** C2 là đoạn của lượt khám từ lúc bác sĩ chỉ định cận lâm sàng đến lúc người bệnh nhận kết quả để bác sĩ
đọc, giải thích. *Lâm sàng* là phần bác sĩ trực tiếp làm với người bệnh (hỏi bệnh, quan sát, đo sinh hiệu);
*cận lâm sàng* là các kỹ thuật hỗ trợ chẩn đoán đi kèm, dùng để phát hiện, chẩn đoán, theo dõi bệnh khi triệu chứng chưa
rõ [1]. Loại cận lâm sàng do bác sĩ quyết định sau khám lâm sàng [1], [2]. Trong ngoại trú, cận lâm sàng gồm ba nhóm
(Bảng 3.1).

Bảng 3.1. Ba nhóm cận lâm sàng trong khám ngoại trú

| Nhóm | Nội dung |
|---|---|
| Xét nghiệm | Phân tích mẫu lấy từ cơ thể (máu, nước tiểu, dịch) |
| Chẩn đoán hình ảnh | Tạo hình ảnh bên trong cơ thể (X-quang, siêu âm, CT, MRI) |
| Thăm dò chức năng, nội soi | Đánh giá điện học (điện tim, điện cơ, điện não); quan sát hình thái bằng nội soi [1] |

Nguồn: [1].

C2 có hai trường hợp (case), khác nhau ở người quyết định cận lâm sàng và thứ tự các bước (Bảng 3.2). **Case 1** là
khám theo bác sĩ, gắn với C1; đây là trường hợp được mô hình hóa BPMN và phân tích định lượng. **Case 2** là khám sức
khỏe tổng quát theo gói, chỉ được mô tả bằng lời.

Bảng 3.2. So sánh hai case của C2

| | Case 1: Khám theo bác sĩ | Case 2: Khám sức khỏe tổng quát theo gói |
|---|---|---|
| Ai quyết định cận lâm sàng | Bác sĩ chỉ định sau khám lâm sàng | Theo gói khám đã chọn |
| Thứ tự | Khám lâm sàng, cận lâm sàng, đọc kết quả | Cận lâm sàng, khám lâm sàng, tư vấn kết quả, nghỉ ngơi |
| Số hạng mục | Ít, theo từng người bệnh | Nhiều, theo gói |
| Thời gian | Không có số công bố; đo được ở Mục 3.4.3 | Khoảng 4 đến 6 tiếng theo Vinmec [3] |
| Nguồn | [1], [2], [4] | [3] |

**Các bên tham gia.** Người bệnh và người nhà; bác sĩ (chỉ định, đọc và giải thích kết quả); điều dưỡng (phân loại,
hướng dẫn đến đúng khu vực, nhắc quay lại khi có kết quả [5]); kỹ thuật viên xét nghiệm (lấy và xử lý mẫu); kỹ thuật
viên chẩn đoán hình ảnh (chụp, siêu âm, đọc hình); thu ngân (thu phí hoặc xác nhận bảo hiểm cho chỉ định, giao với
C3). Công ty bảo hiểm là bên ngoài, xét duyệt bảo lãnh viện phí [6].

**Khách hàng và giá trị.** Người bệnh là khách hàng chính, nhận kết quả khách quan, lời giải thích và hướng xử trí tiếp
theo (ra về, tái khám, nhập viện). Bác sĩ khám là khách hàng nội bộ, dùng kết quả để chẩn đoán. Bệnh viện là khách hàng
tổ chức, thu viện phí hoặc thanh toán bảo hiểm và lưu hồ sơ đầy đủ.

**Các bước của Case 1** (theo sơ đồ khám chữa bệnh của Vinmec [4], đối chiếu với phỏng vấn người bệnh BN-01 đến BN-03
[7] và bác sĩ, điều dưỡng [5], [8]):

1. Bác sĩ khám lâm sàng. Nếu chỉ cần kê đơn thì bỏ qua cận lâm sàng; nếu cần thì sang bước 2 [4].
2. Bác sĩ ra chỉ định cận lâm sàng. Người bệnh ký phiếu đồng ý (xét nghiệm HIV, chẩn đoán nếu có) hoặc ký phiếu từ chối [4].
3. Thanh toán chỉ định: người bệnh ký chứng từ thanh toán (2 bảng kê, 1 biên lai thu tiền viện phí); người dùng bảo
   hiểm tư nhân ký thêm giấy thanh toán bảo hiểm [4]. Với bảo hiểm tư nhân có bảo lãnh, người bệnh đóng tạm ứng, phần
   bảo lãnh xử lý sau khi khám xong [6].
4. Thực hiện cận lâm sàng: lấy mẫu xét nghiệm, chụp hoặc siêu âm chẩn đoán hình ảnh, hoặc thăm dò chức năng. Người bệnh
   kể có xét nghiệm, chụp X-quang (BN-01) và lấy máu, đo điện tim (BN-03) [7].
5. Chờ và nhận kết quả. Với ca cơ bản, người bệnh chờ lấy kết quả rồi quay lại bác sĩ; với ca cần hội chẩn hoặc chẩn
   đoán chuyên sâu, người bệnh về trước và bác sĩ thông báo sau [8]. Kết quả được cập nhật trên hệ thống và điều dưỡng
   nhắc người bệnh quay lại [5].
6. Bác sĩ đọc, giải thích kết quả rồi kết luận: kê đơn, ra về, hẹn tái khám hoặc nhập viện [4]. Nếu cần, bác sĩ chỉ
   định thêm cận lâm sàng và quay lại bước 2.

Các bước còn lại của lượt khám (đăng ký, phân loại, thanh toán cuối lượt, nhận thuốc) thuộc C1 và C3. Mô tả đầy đủ của
C2 nằm trong `docs/processes/C2-can-lam-sang.md`.

**Các bước của Case 2** (theo hành trình khám sức khỏe tổng quát của Vinmec [3]): đăng ký gói và thanh toán; tiếp
đón, hướng dẫn; lấy mẫu xét nghiệm; chẩn đoán hình ảnh (gồm điện tim, chụp đáy mắt tùy gói); khám lâm sàng nội tổng quát
và các chuyên khoa trong gói; tư vấn kết quả; nghỉ ngơi và nhận kết quả. Hạng mục khám khác nhau theo gói (Tiêu chuẩn, Nâng cao,
Toàn diện); ví dụ CT phổi liều thấp chỉ có từ gói Nâng cao [3]. Nguồn công khai không nêu người thực hiện từng bước và
kênh nhận kết quả, nên nhóm không mô hình hóa chi tiết Case 2.

### 3.4.2. Phân tích quy trình

**Cổng điều kiện.** Đoạn cận lâm sàng của mô hình BPMN C1 as-is [9] có các cổng sau, trong đó có một cặp cổng song
song (Bảng 3.3).

Bảng 3.3. Các cổng điều kiện của đoạn cận lâm sàng trong mô hình C1 as-is

| STT | Cổng | Nhánh ra |
|---|---|---|
| 1 | Cần cận lâm sàng? | Có: chỉ định / Không: kê đơn hoặc kết luận |
| 2 | Người bệnh đồng ý thực hiện chỉ định? | Đồng ý: thanh toán chỉ định / Từ chối: ký phiếu từ chối, sang kết luận |
| 3 | Chỉ định loại nào? | Xét nghiệm / Chẩn đoán hình ảnh / Cả hai |
| 4 | Cổng song song tách thực hiện xét nghiệm và chẩn đoán hình ảnh, rồi gộp lại | Hai nhánh chạy song song, gộp lại trước khi chờ kết quả |
| 5 | Cần chờ kết quả chuyên sâu? | Có: cho người bệnh về, thông báo kết quả sau / Không: chờ rồi đọc kết quả |
| 6 | Cần chỉ định bổ sung? | Có: quay lại chỉ định / Không: kết luận |

Nguồn: mô hình BPMN C1 as-is `bpmn/as-is/C1-kham-ngoai-tru.bpmn` [9].

**Kết quả có thể.** Tích cực: có kết quả, bác sĩ kê đơn hoặc kết luận bình thường, người bệnh thanh toán rồi ra về, có
thể kèm hẹn tái khám [4]. Tiêu cực: người bệnh từ chối chỉ định và ký phiếu từ chối [4]; phải làm thêm cận lâm sàng,
thời gian khám kéo dài; nhập viện, quy trình ngoại trú dừng lại [4]; bảo hiểm duyệt một phần hoặc không duyệt bảo
lãnh, người bệnh tự trả phần còn lại [6].

### 3.4.3. Phân tích định tính

#### 3.4.3.1. Phân tích giá trị gia tăng

Cách phân loại theo [15] (kết quả phân loại C1 ở mục 4.2): **VA** tạo giá trị cho người bệnh, **BVA** cần cho bệnh viện (định danh, pháp lý,
thu tiền) và **NVA** không thuộc hai loại trên (chờ, di chuyển, làm lại). Bảng 3.4 phân loại các công việc cận lâm sàng
trong mô hình C1 as-is, thống nhất với bảng phân loại của C1 do Nguyễn Quang Hòa thực hiện.

Bảng 3.4. Phân loại giá trị gia tăng của đoạn cận lâm sàng

| Công việc | Loại | Ghi chú |
|---|---|---|
| Chỉ định cận lâm sàng | VA | Bác sĩ quyết định hạng mục cần thiết cho chẩn đoán |
| Thực hiện xét nghiệm (lấy mẫu) | VA | Tạo ra dữ liệu chẩn đoán |
| Thực hiện chẩn đoán hình ảnh | VA | Tạo ra dữ liệu chẩn đoán |
| Thông báo kết quả chuyên sâu | VA | Người bệnh nhận được kết quả |
| Đọc, giải thích kết quả | VA | Người bệnh biết tình trạng và hướng xử trí |
| Ký phiếu từ chối | BVA | Thủ tục pháp lý, không tạo giá trị trực tiếp |
| Thanh toán chỉ định | BVA | Thu tiền, ký bảng kê và biên lai |
| Cho người bệnh về chờ kết quả | BVA | Thủ tục hẹn báo kết quả |
| Chờ cận lâm sàng; chờ kết quả; đi lại giữa các khu vực | NVA | Không phải công việc riêng, nằm ở các khoảng chờ và di chuyển |

Nguồn: mô hình BPMN C1 as-is [9]; phân loại VA/BVA/NVA của nhóm [10].

#### 3.4.3.2. Phân tích lãng phí

Các lãng phí của C2 theo ba nhóm Move, Hold, Overdo [10] được tổng hợp ở Bảng 3.5.

Bảng 3.5. Lãng phí trong đoạn cận lâm sàng

| Nhóm | Mô tả | Bằng chứng |
|---|---|---|
| Hold | Chờ kết quả cận lâm sàng | BN-01 hơn 60 phút, BN-03 khoảng 90 phút [7]; điều dưỡng nêu là điểm nghẽn [5]; 5/10 người có cận lâm sàng chờ kết quả từ 31 phút trở lên [11] |
| Hold | Có kết quả nhưng bác sĩ nghỉ trưa, không ai báo | BN-02 [7]; 5/11 người chọn "chờ bác sĩ đọc kết quả" là điểm phải chờ [11] |
| Move | Người bệnh đi lại giữa phòng khám, thu ngân, khu cận lâm sàng và quay lại phòng khám | Mô hình C1 as-is [9]; BN-02 đến thu ngân ba lần [7] |
| Overdo | Ký bảng kê, biên lai ở mỗi lần thanh toán chỉ định | Mô tả C3; BN-02 [7] |
| Overdo | Vòng chỉ định bổ sung, quay lại thanh toán và làm cận lâm sàng | Có trong mô hình C1 [9]; chưa có số liệu tần suất, cần đo thực tế |

Nguyên nhân của lãng phí chờ đợi được phân tích ở Mục 4.1: người bệnh đi tuần tự và không được thông báo khi có kết quả.

### 3.4.4. Phân tích định lượng

#### 3.4.4.1. Thời gian

Phần này lấy số của phân tích định lượng thời gian [12]. Số liệu từ event log 30 lượt khám, là **dữ liệu mô phỏng**
(T27), không phải số đo thực tế tại Vinmec, nên chỉ minh họa phương pháp. Thời gian của khoảng chờ kết quả lấy theo
phân tích C1 [12].

Bảng 3.6. Thời gian các hoạt động cận lâm sàng trong 30 lượt (mô phỏng)

| Hoạt động | Loại | Số lần | Trung bình (phút) | Lớn nhất (phút) | Tổng (phút) |
|---|---|---|---|---|---|
| Chờ cận lâm sàng | NVA | 24 | 15,2 | 28 | 366 |
| Xét nghiệm, lấy mẫu | VA | 12 | 6,6 | 10 | 79 |
| Chẩn đoán hình ảnh | VA | 12 | 20,2 | 30 | 243 |
| Chờ kết quả | NVA | 18 | 58,7 | 120 | 1.056 |
| Khám lần 2, đọc kết quả | VA | 18 | 10,1 | 14 | 181 |

Nguồn: `analysis/output/t44-theo-hoat-dong.csv` [12], dữ liệu mô phỏng.

Chờ kết quả là hoạt động tốn nhiều thời gian nhất của cả lượt khám (1.056 phút trên 30 lượt, vượt cả chờ khám với 760
phút) và lớn hơn nhiều so với thời gian thực hiện cận lâm sàng (322 phút gộp xét nghiệm và chẩn đoán hình ảnh). Cận
lâm sàng cũng làm lượt khám dài hơn đáng kể (Bảng 3.7).

Bảng 3.7. Thời gian chu kỳ trung bình theo nhánh cận lâm sàng (mô phỏng)

| Nhánh | Số lượt | Chu kỳ trung bình (phút) |
|---|---|---|
| Không cận lâm sàng | 12 | 104,2 |
| Chỉ chẩn đoán hình ảnh | 6 | 179,7 |
| Cả hai | 6 | 210,7 |
| Chỉ xét nghiệm | 6 | 221,2 |

Nguồn: `analysis/output/t44-theo-nhom.csv` [12], dữ liệu mô phỏng. Tỉ lệ các nhánh là giả định của dữ liệu.

Lượt có cận lâm sàng dài hơn lượt không có khoảng 75 đến 117 phút (mô phỏng), phần lớn là thời gian chờ chứ không phải
thời gian thực hiện. Các nguồn khác cho số khác với mô phỏng: điều dưỡng ước kết quả xét nghiệm máu có sau vài giờ đến
khoảng 24 giờ, kết quả chẩn đoán hình ảnh trong ngày [5]; người bệnh kể chờ hơn 60 phút (BN-01) và khoảng 90 phút
(BN-03) [7]. Dữ liệu hiện có chưa đủ để xác định nguồn nào chính xác hơn, cần đo thực tế. Với Case 2, nhóm chỉ có mức
4 đến 6 tiếng cho cả hành trình do Vinmec công bố [3], không có số đo từng khoảng.

#### 3.4.4.2. Chi phí

Chi phí nhân công của một lượt khám bằng tổng số phút nhân viên làm việc với người bệnh nhân đơn giá giờ của vai trò [14].
Đơn giá lấy từ tin tuyển dụng công khai của cơ sở khác, không phải lương của Vinmec [13]; thời gian lấy từ event log
mô phỏng. Cách tính chưa gồm bảo hiểm xã hội, thưởng, mặt bằng, thiết bị và vật tư nên kết quả là **cận dưới**, chỉ dùng
để so sánh tương đối. Các khoảng chờ không có nhân viên làm việc với người bệnh nên không phát sinh chi phí nhân công;
tác động của chúng là thời gian của người bệnh (Mục 3.4.3).

Bảng 3.8 là chi phí của các hoạt động thuộc C2 và hoạt động đọc kết quả đi kèm.

Bảng 3.8. Chi phí nhân công của các hoạt động cận lâm sàng trong 30 lượt (mô phỏng)

| Hoạt động | Vai trò | Đơn giá (đồng/giờ) | Số lần | Tổng phút | Tổng chi phí (đồng) | Trung bình mỗi lần (đồng) |
|---|---|---|---|---|---|---|
| Xét nghiệm, lấy mẫu | Kỹ thuật viên xét nghiệm | 60.100 | 12 | 79 | 79.132 | 6.594 |
| Chẩn đoán hình ảnh | Kỹ thuật viên chẩn đoán hình ảnh | 57.700 | 12 | 243 | 233.685 | 19.474 |
| Khám lần 2, đọc kết quả | Bác sĩ | 168.300 | 18 | 181 | 507.705 | 28.206 |

Nguồn: `analysis/T48-chi-phi.md`, `analysis/output/t48-theo-hoat-dong.csv` [14]; đơn giá từ `data/cost_rates.csv` [13],
truy cập 04/12/2026. Đơn giá kỹ thuật viên xét nghiệm lấy từ vị trí điều dưỡng lấy mẫu, là đơn giá thay thế.

Chi phí cũng khác nhau theo nhánh cận lâm sàng (Bảng 3.9).

Bảng 3.9. Chi phí nhân công trung bình mỗi lượt theo nhánh cận lâm sàng (mô phỏng)

| Nhánh | Số lượt | Chi phí trung bình (đồng/lượt) | Phút nhân viên trung bình |
|---|---|---|---|
| Không cận lâm sàng | 12 | 118.849 | 64 |
| Chỉ xét nghiệm | 6 | 144.636 | 78 |
| Chỉ chẩn đoán hình ảnh | 6 | 163.446 | 94 |
| Cả hai | 6 | 161.366 | 101 |

Nguồn: `analysis/T48-chi-phi.md` [14], dữ liệu mô phỏng.

Chi phí nhân công trung bình của cả lượt khám là 141.429 đồng, trong đó thời gian bác sĩ chiếm 70,5% [14]. Lượt có cận
lâm sàng tốn thêm khoảng 26.000 đến 45.000 đồng nhân công so với lượt không có [14]. Chi phí thiết bị, vật tư và hóa
chất xét nghiệm không nằm trong cách tính, nên các số trên không phản ánh chi phí thực của xét nghiệm hay chẩn đoán
hình ảnh.

## Tài liệu tham khảo (Mục 3.4)

Tiếng Việt

[1] Vinmec, "Xét nghiệm cận lâm sàng là gì?," 2024. [Online]. Available: https://www.vinmec.com/vie/bai-viet/xet-nghiem-can-lam-sang-la-gi-vi. Truy cập: 18/11/2026.

[2] Vinmec, "Khám cận lâm sàng." [Online]. Available: https://www.vinmec.com/vie/chu-de/kham-can-lam-sang. Truy cập: 18/11/2026.

[3] Vinmec, "Chuyên khoa Sức khỏe tổng quát - Dịch vụ." [Online]. Available: https://www.vinmec.com/vie/chuyen-khoa-suc-khoe-tong-quat-vinmec/dich-vu. Truy cập: 18/11/2026.

[4] Vinmec, "Quy trình khám chữa bệnh tại Vinmec." [Online]. Available: https://www.vinmec.com/vie/bai-viet/quy-trinh-kham-chua-benh-tai-vinmec-vi. Truy cập: 18/11/2026.

[5] Nhóm đồ án, "Biên bản phỏng vấn điều dưỡng PV-ĐD-01," Đồ án IE203, Trường ĐH Công nghệ Thông tin, 03/12/2026.

[6] Vinmec, "Hướng dẫn thủ tục thanh toán bảo hiểm tại Vinmec." [Online]. Available: https://www.vinmec.com/vie/bai-viet/huong-dan-thu-tuc-thanh-toan-bao-hiem-tai-vinmec-vi. Truy cập: 18/11/2026.

[7] Nhóm đồ án, "Biên bản phỏng vấn người bệnh BN-01, BN-02, BN-03," Đồ án IE203, Trường ĐH Công nghệ Thông tin, 27 và 28/11/2026.

[8] Nhóm đồ án, "Biên bản phỏng vấn bác sĩ PV-BS-01," Đồ án IE203, Trường ĐH Công nghệ Thông tin, 03/12/2026.

[9] Nhóm đồ án, "Mô hình BPMN C1 Khám ngoại trú (as-is)," `bpmn/as-is/C1-kham-ngoai-tru.bpmn`, 2026.

[10] Nhóm đồ án, "Phân tích VA/BVA/NVA và lãng phí C1, C3," `analysis/qualitative.md`, 2026.

[11] Nhóm đồ án, "Dữ liệu khảo sát người bệnh (Google Form), 11 phản hồi," đọc ngày 01/12/2026.

[12] Nhóm đồ án, "Định lượng thời gian, chất lượng C1 (PM4Py)," `analysis/T44-dinh-luong.md`, `analysis/output/`, 2026.

[13] Nhóm đồ án, "Đơn giá nhân công từ tin tuyển dụng," `data/cost_rates.csv`, truy cập 04/12/2026.

[14] Nhóm đồ án, "Định lượng chi phí nhân công mỗi lượt khám," `analysis/T48-chi-phi.md`, 2026.

Tiếng Anh

[15] M. Dumas, M. La Rosa, J. Mendling, and H. A. Reijers, *Fundamentals of Business Process Management*, 2nd ed. Berlin, Germany: Springer, 2018, ch. 6 and 7.
