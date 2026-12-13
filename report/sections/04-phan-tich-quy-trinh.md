# CHƯƠNG 4. PHÂN TÍCH QUY TRÌNH

> Người viết: Nguyễn Thị Cẩm Tố (26410134). **Bản ngày 10/12/2026**, tổng hợp từ phân tích VA/lãng phí và định lượng
> (Nguyễn Quang Hòa), xương cá và Pareto (Nguyễn Thị Tường Vy, Qua Tú Phương), mô phỏng (Đinh Hoàng Phát) và dữ liệu
> của nhóm. Chỗ đánh ⚠ là giả định hoặc chưa xác minh được. Số thứ tự tài liệu tham khảo [n] ở cuối chương, khi ghép
> vào `report.docx` sẽ đánh lại theo danh mục chung.

Chương này phân tích hai quy trình trọng tâm: C1 Khám ngoại trú và C3 Thanh toán, bảo lãnh bảo hiểm, gồm phân tích định
tính (giá trị gia tăng, lãng phí, nguyên nhân) và định lượng (thời gian, chất lượng, chi phí).

## 4.1. Dữ liệu và giới hạn

**Bảng 4.1. Nguồn dữ liệu dùng trong chương**

| Nguồn | Nội dung | Độ tin cậy |
|---|---|---|
| Mô hình BPMN C1, C3 (as-is, to-be) và mô tả quy trình C1, C3 | Danh sách bước, cổng điều kiện | Dựng từ thông tin công khai, chưa được bệnh viện xác nhận |
| Biên bản giả định thu ngân, bảo hiểm PV-TN-01 [9] | Giả định cho bước thanh toán, bảo lãnh | **Giả định của nhóm**, không phải phỏng vấn: Vinmec Central Park từ chối cung cấp thông tin |
| Phỏng vấn 3 người bệnh (BN-01 đến BN-03) [2] | Điểm đau, thời gian ước lượng | Thấp đến trung bình (nhớ lại) |
| Phỏng vấn 1 bác sĩ, 1 điều dưỡng [3] | Cách làm việc, số liệu ước lượng | Thấp đến trung bình (nhớ lại, mỗi vai trò một người) |
| Khảo sát người bệnh, 11 phản hồi [4] | Thời gian chờ theo khoảng, mức hài lòng | Mẫu nhỏ, chưa đạt mục tiêu 30 phản hồi |
| Event log 30 lượt khám [5] | Thời gian từng hoạt động | **Dữ liệu mô phỏng**, không phải số đo |
| Mô phỏng SimPy as-is và to-be, 30 ngày [12] | So sánh C1 as-is với to-be | **Dữ liệu mô phỏng**, tham số phần lớn là giả định |
| Đơn giá nhân công [6] và bảng chi phí [11] | Chi phí nhân công mỗi lượt | Không phải lương của Vinmec; thời gian lấy từ event log mô phỏng |

> **Về event log:** nhóm chưa đo được thời gian thực tế của lượt khám nào tại Vinmec. Ngày 08/12/2026, nhóm hỏi qua mạng xã hội về 3 lượt khám tại Vinmec, nhưng người được hỏi không đồng ý đưa thông tin vào đề tài, nên nhóm không sử dụng.
> Event log là **dữ liệu mô phỏng**: L01–L30 dựng từ thông tin Vinmec công bố và giả định của nhóm; L31–L33 dựng từ một
> số mốc giờ trên chứng từ của 3 lượt khám **ngoài Vinmec** (người đứng tên đã đồng ý), các giờ còn lại là giả định, và
> ba lượt này không được đưa vào các bảng của chương. Phỏng vấn người bệnh chỉ dùng để đối chiếu. Mọi con số tính từ file
> này **chỉ minh họa phương pháp**, không chứng minh điểm nghẽn tại Vinmec; trong các bảng được ghi là "mô phỏng".

## 4.2. Phân tích giá trị gia tăng

Mỗi bước được xếp vào một trong ba loại, nhìn từ phía người bệnh [1]: **VA** (tạo giá trị cho người bệnh), **BVA** (cần
cho bệnh viện: định danh, pháp lý, thu tiền) và **NVA** (không thuộc hai loại trên: chờ, di chuyển, làm lại).

### 4.2.1. C1 Khám ngoại trú

**Bảng 4.2. Phân loại 31 công việc của mô hình C1 as-is**

| Loại | Số công việc | Công việc | Hướng xử lý |
|---|---|---|---|
| VA | 17 | Đo sinh hiệu; chuyển xử trí cấp cứu; khám, tư vấn lần 1; chỉ định cận lâm sàng; thực hiện xét nghiệm, chẩn đoán hình ảnh (4 công việc theo nhánh); đọc, giải thích kết quả; hội chẩn; kết luận; lập giấy chuyển viện; lập chỉ định nhập viện; kê đơn; cấp phát thuốc; hẹn tái khám; thông báo kết quả chuyên sâu | Giữ, rút ngắn thời gian chờ trước mỗi bước |
| BVA | 14 | Check-in; lấy số, đăng ký; mở hồ sơ; tra cứu hồ sơ; định danh; ghi nhận tự chi trả; kiểm tra thẻ BHYT; kiểm tra bảo lãnh; đóng tạm ứng; ký phiếu từ chối; thanh toán chỉ định; yêu cầu bảo lãnh; thanh toán viện phí; cho người bệnh về chờ kết quả | Gộp, tự động hóa, đưa lên ứng dụng |
| NVA | 0 | Không có công việc riêng; nằm ở các khoảng chờ, đi lại và vòng chỉ định bổ sung | Loại bỏ hoặc rút ngắn |

Có 12/14 công việc BVA tập trung ở tiếp đón và thanh toán. Định danh người bệnh bằng ít nhất 2 thông tin được xếp BVA và
giữ nguyên vì là yêu cầu an toàn người bệnh. Hai công việc của nhánh chờ kết quả chuyên sâu được thêm vào mô hình sau
khi có bảng phân loại của nhóm [13], nên chương này tự xếp theo cùng tiêu chí: *thông báo kết quả chuyên sâu* là VA
(người bệnh nhận được kết quả), *cho người bệnh về chờ kết quả* là BVA (thủ tục hẹn báo kết quả, không tự tạo giá trị).

Xét theo thời gian (mô phỏng), tỉ trọng khác hẳn so với số công việc: VA chiếm 36,0% (1.771 phút), BVA 11,1% (544 phút),
NVA 52,9% (2.604 phút) trên tổng 4.919 phút chu kỳ của 30 lượt. Tỉ trọng VA còn bị ước lượng cao vì thời gian chờ ở nhà
thuốc nằm chung trong hoạt động lĩnh thuốc.

### 4.2.2. C3 Thanh toán, bảo lãnh bảo hiểm

C3 được phân loại theo 17 bước trong mô tả quy trình và đã đối chiếu với mô hình BPMN C3 (23 task, 26 cổng điều kiện). Cả 17 bước đều có task hoặc cổng tương ứng, phân loại không đổi. Các bước thanh toán, bảo lãnh không có nguồn công khai là giả định của nhóm [9] ⚠.

**Bảng 4.3. Phân loại 17 bước của quy trình C3**

| Loại | Số bước | Bước | Hướng xử lý |
|---|---|---|---|
| VA | 1 | Nhận chứng từ, hóa đơn | Giữ, cấp bản điện tử |
| BVA | 12 | Xuất trình giấy tờ, xác định hình thức chi trả, tạm ứng, ký đơn bồi thường, tự nộp hồ sơ, nhận kết quả bảo lãnh, ký thư bảo lãnh, điền phiếu BHYT, thanh toán, xuất trình giấy tờ BHYT, ký bảng kê và biên lai | Gộp, số hóa chứng từ |
| NVA | 2 | Hoàn lại tạm ứng; trả lại phần BHYT sau khi đã thu toàn bộ | Loại bỏ |
| Hỗn hợp | 2 | Khám và thu thêm tạm ứng (VA và NVA); gửi hồ sơ bảo lãnh và chờ 15–45 phút (BVA và NVA) | Chạy song song, báo trước thời gian chờ |

Hai bước NVA đều có dạng "thu rồi trả lại". Thời gian xử lý bảo lãnh 15–45 phút là con số Vinmec công bố và phụ thuộc
công ty bảo hiểm [7].

Mô hình BPMN tách thêm 5 task mà mô tả gộp trong một bước (thông báo từ chối bảo lãnh, tính lại, thu phần còn thiếu, tính phần BHYT, áp mức hưởng khám không đúng tuyến), đều là BVA; ngoài ra có task *Cấp thuốc theo đơn* (VA, thuộc S1) trong nhánh song song cuối lượt. Cặp song song là giả định ⚠ [9]; chờ bảo lãnh được vẽ là sự kiện chờ, không phải task.

## 4.3. Phân tích lãng phí

Lãng phí được gom thành ba nhóm: Move (di chuyển, thao tác thừa), Hold (chờ, tồn đọng) và Overdo (làm lại, làm thừa) [1].

**Bảng 4.4. Lãng phí trong C1 và C3**

| Nhóm | Mô tả | Bằng chứng | Khắc phục đề xuất |
|---|---|---|---|
| Move | Người bệnh đi lại nhiều lần giữa tiếp đón, thu ngân, phòng khám, cận lâm sàng, nhà thuốc | Mô hình C1 as-is; BN-02 đến thu ngân ba lần [2] | Thanh toán qua ứng dụng hoặc QR |
| Move | Ký bảng kê, biên lai ở mỗi lần thanh toán | Mô tả C3 | Chứng từ điện tử, ký một lần |
| Hold | Chờ kết quả cận lâm sàng | BN-01 hơn 60 phút, BN-03 khoảng 90 phút [2]; 5/10 người có cận lâm sàng chờ kết quả từ 31 phút trở lên [4]; điều dưỡng nêu là điểm nghẽn [3] | Báo khi có kết quả, ưu tiên lượt quay lại |
| Hold | Chờ vào phòng khám, nhất là buổi sáng | BN-02 chờ hơn 1 giờ, sau đó có kết quả nhưng trúng giờ bác sĩ nghỉ trưa và không được báo trước [2]; 6/11 chọn đo sinh hiệu và chờ vào khám là bước tốn thời gian nhất [4]; điều dưỡng ước thường khoảng 10 người chờ, cao nhất 15–20 người lúc 8:00–10:00 [3] | Báo số thứ tự và giờ chờ dự kiến; đặt lịch theo khung giờ |
| Hold | Chờ bảo lãnh trước khi lĩnh thuốc | Vinmec công bố 15–45 phút [7]; BN-01 khoảng 25 phút [2] | Gửi hồ sơ sớm, soạn thuốc song song |
| Hold | Xếp hàng ở quầy thu ngân | BN-01 khoảng 5 phút, BN-03 khoảng 10 phút [2]; 2/11 người chờ trên 20 phút [4] | Thanh toán không qua quầy |
| Overdo | Thu tiền nhiều lần trong một lượt | BN-02 ba lần [2]; 5/30 lượt thanh toán 3 lần (mô phỏng) [5] | Gộp thanh toán cuối lượt |
| Overdo | Thu rồi trả lại (tạm ứng; BHYT) | Mô tả C3; BN-01 [2] | Trừ phần bảo hiểm ngay khi thu |
| Overdo | Hỏi lại vì không biết trước phần tự trả | BN-03 [2] | Báo chi phí dự kiến khi chỉ định và kê đơn |
| Overdo | Vòng chỉ định bổ sung, quay lại thanh toán và làm cận lâm sàng | Có trong mô hình C1; ⚠ chưa có số liệu tần suất | Cần đo thực tế |

Có một điểm bằng chứng chưa thống nhất, cần giữ khi kết luận:

- Khảo sát cho điểm hài lòng về thời gian chờ trung bình 4,2/5 và điểm "được báo thời gian chờ" 4,3/5 [4], tức người trả
  lời nhìn chung không đánh giá thấp, dù chờ vào khám và chờ cận lâm sàng được chọn là tốn thời gian nhất.

## 4.4. Phân tích nguyên nhân

Vấn đề cần giải thích là **tổng thời gian một lượt khám quá dài**: người bệnh kể khoảng 180 đến 255 phút (BN-01, BN-02,
BN-03) [2], và 4/11 người trả lời khảo sát có mặt từ 2 giờ trở lên [4]. Sơ đồ xương cá (Hình 4.1) chỉ dùng nguyên nhân có
nguồn thật (phỏng vấn, khảo sát, mô hình C1), không dùng dữ liệu mô phỏng [10].

![Sơ đồ xương cá C1](../../analysis/figures/fishbone-c1.png)

Hình 4.1. Sơ đồ xương cá nguyên nhân khiến một lượt khám ngoại trú quá dài [10]

Các nhánh có nhiều nguyên nhân nhất là **Phương pháp** (đi tuần tự khám, cận lâm sàng, quay lại bác sĩ; thu tiền nhiều
lần; bảo lãnh chỉ bắt đầu sau khi khám xong; không báo thời gian chờ và chi phí dự kiến) và **Con người** (bác sĩ nghỉ
trưa khi đã có kết quả mà không ai báo người bệnh; thu ngân tách khoản BHYT khoảng 10 phút). Nhánh **Đo lường** cho thấy
một giới hạn của chính đề tài: thời gian chờ chưa được đo, mọi số phút trong phỏng vấn đều do người được hỏi nhớ lại.

Để xếp thứ tự ưu tiên, nhóm cộng **cận dưới** của khoảng thời gian chờ mà người trả lời khảo sát chọn cho từng bước
(Bảng 4.5, Hình 4.2).

**Bảng 4.5. Pareto thời gian chờ tối thiểu theo bước (khảo sát, n = 11)**

| Hạng | Bước | Số người trả lời | Tối thiểu (phút) | Tỷ lệ | Tỷ lệ tích lũy |
|---|---|---|---|---|---|
| 1 | Chờ kết quả cận lâm sàng | 10 | 229 | 34,3% | 34,3% |
| 2 | Chờ vào khám | 11 | 177 | 26,5% | 60,9% |
| 3 | Đăng ký | 11 | 93 | 13,9% | 74,8% |
| 4 | Chờ nhận thuốc | 9 | 87 | 13,0% | 87,9% |
| 5 | Chờ thanh toán | 11 | 81 | 12,1% | 100,0% |
| | **Tổng** | | **667** | **100,0%** | |

![Pareto thời gian chờ](../../analysis/figures/pareto-thoi-gian-cho-c1.png)

Hình 4.2. Pareto thời gian chờ tối thiểu theo bước (khảo sát, n = 11) [10]

Hai bước đầu chiếm 60,9% tổng thời gian chờ tối thiểu, khớp với hai khoảng chờ được nhiều nguồn cùng nêu ở Bảng 4.4.
Thứ hạng không đổi khi tính theo cận trên của khoảng và khi bỏ phản hồi KS-07 (người chọn mức cao ở mọi bước) [10].
Nếu đếm theo số lượt được nhắc đến (câu C14), "Đặt lịch / đăng ký" đứng đầu (7/29 lượt chọn), nhưng chờ ở bước này
ngắn (chỉ 1/11 người chờ từ 31 phút), nên nhóm ưu tiên theo thời gian [10]. Mẫu 11 phản hồi chỉ cho thấy hướng ưu tiên,
chưa đủ để kết luận mức độ phổ biến.

## 4.5. Phân tích định lượng thời gian

### 4.5.1. Thời gian chu kỳ và hiệu suất của C1

Thời gian chu kỳ tính từ lúc bắt đầu hoạt động đầu tiên đến khi kết thúc hoạt động cuối của lượt. Dữ liệu gồm 30 lượt,
phân tích bằng PM4Py.

**Bảng 4.6. Chỉ số thời gian của C1, 30 lượt (mô phỏng)**

| Chỉ số | Trung bình | Trung vị | P90 | Nhỏ nhất | Lớn nhất |
|---|---|---|---|---|---|
| Thời gian chu kỳ (phút) | 164,0 | 172,0 | 235,5 | 74 | 251 |
| Chờ khám, từ hết tiếp đón đến bắt đầu khám (phút) | 41,1 | 42,5 | 56,2 | 18 | 66 |
| Tỉ lệ thời gian VA trên chu kỳ (%) | 38,3 | 36,7 | 54,3 | 22,5 | 59,8 |
| Tỉ lệ thời gian chờ trên chu kỳ (%) | 49,8 | 50,4 | 66,7 | 21,6 | 72,2 |

Tính gộp cả 30 lượt, thời gian xử lý (VA và BVA) là 2.315 phút trên 4.919 phút, tức hiệu suất chu trình khoảng 47,1%;
nếu chỉ tính VA thì còn 36,0%.

![Tổng thời gian theo hoạt động](../../analysis/figures/t44-tong-thoi-gian-theo-hoat-dong.png)

Hình 4.3. Mười hoạt động có tổng thời gian lớn nhất trên 30 lượt (mô phỏng)

Ba khoảng chờ lớn nhất là chờ kết quả (1.056 phút), chờ khám (760 phút) và chờ cận lâm sàng (366 phút).

### 4.5.2. Thời gian theo nhánh của cổng điều kiện

**Bảng 4.7. Thời gian chu kỳ theo nhánh cận lâm sàng (mô phỏng)**

| Nhánh | Số lượt | Tỉ lệ | Chu kỳ trung bình (phút) |
|---|---|---|---|
| Không cận lâm sàng | 12 | 40% | 104,2 |
| Chỉ xét nghiệm | 6 | 20% | 221,2 |
| Chỉ chẩn đoán hình ảnh | 6 | 20% | 179,7 |
| Cả hai | 6 | 20% | 210,7 |
| **Kỳ vọng theo tỉ lệ nhánh** | 30 | 100% | **164,0** |

![Chu kỳ theo loại cận lâm sàng](../../analysis/figures/t44-chu-ky-theo-cls.png)

Hình 4.4. Phân bố thời gian chu kỳ theo loại cận lâm sàng, đường đứt là mốc 180 phút (mô phỏng)

Tỉ lệ nhánh ở Bảng 4.7 là giả định của dữ liệu mô phỏng, chưa phải tỉ lệ thực tế.

### 4.5.3. Đối chiếu với thông tin thu thập được

**Bảng 4.8. So sánh dữ liệu mô phỏng với nguồn khác**

| Chỉ tiêu | Mô phỏng [5] | Nguồn khác |
|---|---|---|
| Thời gian khám lần 1 | Trung bình 29,5 phút (20–40) | Vinmec công bố khoảng 30 phút [8]; bác sĩ ước 15–20 phút cho ca cơ bản [3] |
| Chờ kết quả cận lâm sàng | Trung bình 58,7 phút, lớn nhất 120 | BN-01 hơn 60, BN-03 khoảng 90 phút [2]; điều dưỡng ước xét nghiệm máu từ vài giờ đến khoảng 24 giờ [3] |
| Tổng thời gian một lượt | Trung bình 164 phút | BN-01 khoảng 180, BN-03 khoảng 210 phút [2]; khảo sát: 4/11 dưới 1 giờ, 4/11 từ 3 giờ trở lên [4] |

Hai chênh lệch đáng chú ý là thời gian khám (bác sĩ ước thấp hơn) và thời gian trả xét nghiệm (điều dưỡng ước dài hơn
nhiều). Nhóm chưa đủ dữ liệu để chọn nguồn nào đúng; cần đo thực tế.

### 4.5.4. Thời gian của C3

**Bảng 4.9. Hoạt động thuộc C3 trong 30 lượt (mô phỏng)**

| Chỉ số | Giá trị |
|---|---|
| Số lần thanh toán | 53 lần, trung bình 1,8 lần/lượt |
| Thời gian thanh toán | 333 phút, trung bình 6,3 phút/lần |
| Chờ bảo lãnh (9 lượt bảo hiểm tư nhân) | 237 phút, trung bình 26,3 phút/lượt |
| Tổng thời gian của hai hoạt động trên | 570 phút, khoảng 12% tổng thời gian chu kỳ |
| Chu kỳ trung bình: bảo hiểm tư nhân / tự chi trả | 178,8 / 157,6 phút |

Dữ liệu không có lượt BHYT nên chưa định lượng được nhánh BHYT.

## 4.6. Phân tích chất lượng

**Bảng 4.10. Chỉ số chất lượng**

| Chỉ số | Giá trị | Nguồn |
|---|---|---|
| Lượt chờ khám trên 30 phút | 22/30 | Mô phỏng [5] |
| Lượt có chu kỳ trên 180 phút | 15/30 | Mô phỏng [5] |
| Lượt phải thanh toán 3 lần | 5/30 | Mô phỏng [5] |
| Tỉ lệ đặt lịch nhưng không đến | 5–10% | Điều dưỡng ước lượng, độ tin cậy thấp [3] |
| Phản hồi, khiếu nại mỗi tháng | 10–20, chủ yếu về chờ và thanh toán | Điều dưỡng ước lượng, độ tin cậy thấp [3] |
| Tỉ lệ bảo lãnh bị từ chối hoặc phải bổ sung hồ sơ | ⚠ Không thu thập được | Vinmec Central Park từ chối phỏng vấn bộ phận bảo hiểm (T25) |

Mốc 30 phút và 180 phút do nhóm chọn để đếm, không phải chuẩn của Vinmec hay Bộ Y tế.

## 4.7. Phân tích chi phí

Chi phí nhân công mỗi lượt bằng tổng số phút nhân viên làm việc với người bệnh nhân đơn giá của vai trò [6], tính trên
30 lượt của event log [11]. Cách tính chưa gồm bảo hiểm, thưởng, mặt bằng, thiết bị và vật tư, nên là cận dưới.

**Bảng 4.11. Chi phí nhân công mỗi lượt khám (thời gian mô phỏng)**

| Chỉ số | Giá trị (đồng/lượt) |
|---|---|
| Trung bình | 141.429 |
| Trung vị | 140.026 |
| Thấp nhất – cao nhất | 85.835 – 185.643 |
| Trong đó bác sĩ | 99.671 (70,5%) |
| Trong đó thu ngân và nhân viên bảo lãnh (phần C3) | khoảng 11.500 |

Phần nhân viên bảo lãnh dựa trên giả định 10 phút mỗi lượt bảo hiểm tư nhân ⚠, vì event log chỉ ghi thời gian người bệnh
chờ bảo lãnh, không ghi thời gian nhân viên làm hồ sơ [11]. Bỏ giả định này thì chi phí trung bình còn 138.784 đồng/lượt.

Thời gian bác sĩ chiếm phần lớn chi phí, trong khi các bước hành chính rẻ về nhân công nhưng người bệnh phải đến quầy
nhiều lần. Ước tính gộp các lần thanh toán còn một lần mỗi lượt giảm thời gian thu ngân từ 333 xuống khoảng 189 phút
trên 30 lượt, tức chỉ tiết kiệm khoảng 3.900 đồng nhân công mỗi lượt [11]; lợi ích chính của thay đổi này nằm ở thời gian
của người bệnh.

## 4.8. So sánh as-is và to-be

Mô hình to-be và lý do từng thay đổi trình bày ở chương 5 [14]. Phần này so sánh các chỉ số. C1 to-be được mô phỏng bằng
SimPy trên 30 ngày làm việc, cùng một tập 2.546 lượt đến cho cả hai phương án và cùng 6 bác sĩ [12]. Tham số đầu vào của
mô phỏng phần lớn là giả định của nhóm ⚠, nên kết quả chỉ dùng để so sánh tương đối hai phương án, không phải dự báo
cho Vinmec.

**Bảng 4.12. So sánh C1 as-is và to-be**

| Chỉ số | As-is | To-be | Thay đổi |
|---|---|---|---|
| Số công việc trong mô hình | 31 | 36 | +5 |
| Số cổng XOR tách / số cặp cổng song song | 17 / 1 | 19 / 2 | +2 / +1 |
| Thời gian chu kỳ trung bình (phút, mô phỏng) | 205,47 | 178,05 | −13,3% |
| Thời gian chu kỳ P90 (phút, mô phỏng) | 321,15 | 270,28 | −15,8% |
| Chờ khám lần 1 (phút, mô phỏng) | 35,97 | 53,37 | +48,4% |
| Chờ khám lần 2, đọc kết quả (phút, mô phỏng) | 39,21 | 4,18 | −89,4% |
| Chờ bảo lãnh, bảo hiểm tư nhân (phút, mô phỏng) | 30,40 | 22,67 | −25,4% |
| Chờ nhận thuốc (phút, mô phỏng) | 6,43 | 2,64 | −58,9% |
| Tổng thời gian chờ (phút, mô phỏng) | 128,11 | 113,60 | −11,3% |
| Hiệu suất dòng chảy VA (%, mô phỏng) | 33,66 | 34,75 | +1,09 điểm |
| Số lần trả tiền tại quầy mỗi lượt (mô phỏng) | 1,77 | 0,70 | −60,8% |
| Lượt hoàn tất trong 480 phút (%, mô phỏng) | 60,02 | 67,40 | +7,38 điểm |
| Chi phí nhân công (đồng/lượt) | 141.429 (event log) | Chưa tính | |

Ba điểm cần lưu ý khi đọc Bảng 4.12:

- **Hai bộ số as-is khác nhau.** Chu kỳ as-is trong mô phỏng SimPy là 205,47 phút, cao hơn 164,0 phút tính từ event log
  ở Bảng 4.6 khoảng 25%, vì event log lấy mẫu từng lượt độc lập, còn SimPy mô phỏng các lượt cùng chờ chung một số nhân
  viên [12]. Chỉ so sánh as-is và
  to-be **trong cùng một nguồn**; không lấy 164,0 phút làm mốc cho to-be.
- **Đóng góp của từng thay đổi** (tắt lần lượt từng thay đổi khỏi to-be) [12]: báo có kết quả và ưu tiên lượt quay lại
  (TB-05) giảm chu kỳ nhiều nhất, 22,26 phút (200,31 → 178,05); gửi hồ sơ bảo lãnh tự động (TB-07) giảm chờ bảo lãnh
  7,52 phút (30,19 → 22,67); soạn thuốc song song (TB-08) giảm chờ nhận thuốc 1,64 phút (4,28 → 2,64).
- **Điểm nghẽn dịch chuyển sang chờ khám lần 1.** Với 6 bác sĩ, chờ khám lần 1 tăng 17,40 phút vì tiếp đón nhanh hơn
  đẩy người bệnh lên phòng khám sớm hơn, lượt quay lại được ưu tiên và bác sĩ mất thêm 1–3 phút xác nhận chi phí đơn
  thuốc. So cùng 7 bác sĩ, to-be vẫn giảm chu kỳ 13,2% (172,13 → 149,49 phút) nhưng chờ khám lần 1 vẫn cao hơn as-is
  (14,59 → 24,54 phút) [12]. Chờ khám lần 1 vẫn phụ thuộc chủ yếu vào số bác sĩ.

Chi phí nhân công của to-be chưa tính được, vì kết quả mô phỏng không ghi số phút làm việc của từng vai trò. Theo Mục 4.7,
khác biệt về chi phí nhân công dự kiến nhỏ, nên lợi ích chính của to-be là thời gian của người bệnh. Mô phỏng cho thấy
tải của thu ngân giảm từ 46,9% xuống 18,0% và của lễ tân từ 39,8% xuống 18,0%, trong khi tải bác sĩ gần như không đổi
(74,0% → 75,6%) [12].

**Bảng 4.13. So sánh C3 as-is và to-be**

| Chỉ số | As-is | To-be | Thay đổi |
|---|---|---|---|
| Số công việc trong mô hình | 23 | 22 | −6 bỏ, +5 thêm, 5 đổi cách làm |
| Số cổng XOR tách / số cặp cổng song song | 14 / 1 | 15 / 2 | +1 / +1 |
| Bước "thu rồi trả lại" | 2 (hoàn tạm ứng; hoàn phần BHYT) | 1 (hoàn tạm ứng, tự động) | −1 |
| Số bước thu tiền cuối lượt | 4 (tách theo hình thức chi trả) | 1 (thanh toán qua app hoặc QR) | −3 |
| Chờ bảo lãnh, bảo hiểm tư nhân (phút, mô phỏng C1) | 30,40 | 22,67 | −25,4% |

C3 không được mô phỏng riêng. Hai thay đổi dùng chung với C1 (TB-07, TB-08) đã có số ở Bảng 4.12; bốn thay đổi riêng của
C3 (TB-09 đến TB-12: kiểm tra BHYT lúc đăng ký, gộp thu tiền cuối lượt, hoàn tạm ứng tự động, chứng từ điện tử) mới là
giả thuyết, cần Vinmec xác nhận cách thu phần BHYT và việc dùng chữ ký điện tử trên bảng kê [14] ⚠. Cổng *Chi phí chỉ
định vượt mức đã tạm ứng?* của C3 as-is đang lệch với giả định T25-14 ở PV-TN-01 [9] ⚠; C3 to-be tạm giữ như as-is.

## 4.9. Kết luận chương

- Về số bước, C1 có nhiều công việc tạo giá trị; về thời gian (mô phỏng), hơn một nửa lượt khám là chờ.
- Chờ kết quả cận lâm sàng và chờ vào khám được nhiều nguồn cùng nêu (phỏng vấn người bệnh, điều dưỡng, khảo sát) và
  chiếm 60,9% thời gian chờ tối thiểu trong Pareto; nguyên nhân gốc là đi tuần tự và không được báo tiến độ.
- C3 có hai bước "thu rồi trả lại" và bốn bước thu tiền tách theo hình thức chi trả; to-be bỏ một bước thu rồi trả lại
  và gộp thu tiền còn một lần.
- Trong mô phỏng, to-be giảm chu kỳ C1 khoảng 13% (chủ yếu nhờ báo có kết quả và ưu tiên lượt quay lại) nhưng làm chờ
  khám lần 1 tăng; chờ khám lần 1 phụ thuộc chủ yếu vào số bác sĩ, các thay đổi quy trình không giải quyết được.
- Mức độ của từng điểm nghẽn và mức cải thiện chỉ khẳng định được khi có số đo thực tế.

## Tài liệu tham khảo (Chương 4)

1. M. Dumas, M. La Rosa, J. Mendling, H. A. Reijers, *Fundamentals of Business Process Management*, 2nd ed., Springer,
   2018, chương 6 và 7.
2. Nhóm đồ án. *Biên bản phỏng vấn người bệnh BN-01, BN-02, BN-03*, 27–28/11/2026.
3. Nhóm đồ án. *Biên bản phỏng vấn bác sĩ PV-BS-01 và điều dưỡng PV-ĐD-01*, 03/12/2026.
4. Nhóm đồ án. *Dữ liệu khảo sát người bệnh (Google Form), 11 phản hồi*, đọc ngày 01/12/2026.
5. Nhóm đồ án. *Event log mô phỏng* `data/event_log.csv`; kết quả phân tích `analysis/output/`.
6. Nhóm đồ án. *Đơn giá nhân công từ tin tuyển dụng* `data/cost_rates.csv`, truy cập 04/12/2026.
7. Vinmec. *Hướng dẫn thủ tục thanh toán bảo hiểm tại Vinmec*, truy cập 08/12/2026.
   https://www.vinmec.com/vie/bai-viet/huong-dan-thu-tuc-thanh-toan-bao-hiem-tai-vinmec-vi
8. Vinmec. *Hướng dẫn đặt lịch khám tại Vinmec*, truy cập 08/12/2026.
   https://www.vinmec.com/vie/bai-viet/huong-dan-dat-lich-kham-tai-vinmec-vi
9. Nhóm đồ án. *Biên bản giả định thu ngân, bộ phận bảo hiểm PV-TN-01* `interviews/notes/2026-12-08-thu-ngan-bao-hiem-01.md`, 08/12/2026 (không phải phỏng vấn).
10. Nhóm đồ án. *Fishbone và Pareto cho C1* `analysis/fishbone-pareto.md`, hình trong `analysis/figures/`, 09/12/2026.
11. Nhóm đồ án. *Định lượng chi phí nhân công mỗi lượt khám* `analysis/T48-chi-phi.md`, `analysis/output/t48-*.csv`, 06/12/2026.
12. Nhóm đồ án. *Mô phỏng SimPy C1 as-is và to-be* `simulation/README.md`, `simulation/output/t49-*.csv`, 10/12/2026.
13. Nhóm đồ án. *Phân tích VA/BVA/NVA và lãng phí C1, C3* `analysis/qualitative.md`, 08/12/2026.
14. Nhóm đồ án. *Thay đổi as-is → to-be C1, C3* `analysis/to-be-changes.md`, 10/12/2026.
