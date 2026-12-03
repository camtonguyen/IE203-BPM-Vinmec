# C2 – Cận lâm sàng (khám ngoại trú)

- **Loại:** Cốt lõi
- **Người phụ trách viết:** Qua Tú Phương (26410095)
- **Phạm vi:** gồm 2 case. **Case 1 (khám theo bác sĩ):** mô tả cả lượt khám từ đăng ký đến thanh toán, nhận thuốc và ra về;
  phần cận lâm sàng là bước 5–8 (chỉ định → đọc, giải thích kết quả), các bước còn lại giao với C1 và C3. **Case 2 (khám sức khỏe
  tổng quát theo gói):** từ đăng ký gói đến nghỉ ngơi, nhận kết quả. Giao với C3 ở bước thanh toán chỉ định.

- **Nguồn bằng chứng** (truy cập 18/11/2026; riêng nguồn [7] truy cập 01/12/2026; link đã kiểm tra mở được):
  1. Vinmec – *Xét nghiệm cận lâm sàng là gì?* (2024): https://www.vinmec.com/vie/bai-viet/xet-nghiem-can-lam-sang-la-gi-vi
  2. Vinmec – *Khám cận lâm sàng*: https://www.vinmec.com/vie/chu-de/kham-can-lam-sang
  3. Vinmec – *Quy trình khám chữa bệnh tại Vinmec*: https://www.vinmec.com/vie/bai-viet/quy-trinh-kham-chua-benh-tai-vinmec-vi
  4. Vinmec – *Thủ tục thanh toán bảo hiểm tại Vinmec*: https://www.vinmec.com/vie/bai-viet/huong-dan-thu-tuc-thanh-toan-bao-hiem-tai-vinmec-vi
  5. Vinmec – *Chuyên khoa Sức khỏe tổng quát – Dịch vụ*: https://www.vinmec.com/vie/chuyen-khoa-suc-khoe-tong-quat-vinmec/dich-vu
  6. Phỏng vấn người bệnh BN-01, BN-02, BN-03 (27–28/11/2026), biên bản trong `interviews/notes/`. BN-04 là **dữ liệu mô phỏng**,
     không phải người bệnh thật, chỉ dẫn khi ghi rõ "(mô phỏng)". Phỏng vấn bác sĩ, điều dưỡng, kỹ thuật viên (T24–T26) – *chưa thực hiện*.
  7. Vinmec – *Hướng dẫn thanh toán khi có bảo hiểm y tế*: https://www.vinmec.com/vie/bai-viet/huong-dan-danh-cho-khach-hang-thanh-toan-khi-co-bao-hiem-y-te-vi

> Các nguồn 1–5 và 7 là hướng dẫn chung của hệ thống Vinmec, không riêng Vinmec Central Park.
> Mục đánh dấu **⚠** là suy luận hoặc nguồn chưa nói rõ, cần xác minh qua phỏng vấn.

## Giải thích thuật ngữ

- **Lâm sàng:** phần bác sĩ trực tiếp làm với người bệnh: hỏi bệnh sử, quan sát, nghe, sờ, đo sinh hiệu để đưa ra nhận định ban đầu.
- **Cận lâm sàng:** các kỹ thuật hỗ trợ chẩn đoán đi kèm phần lâm sàng ("cận" nghĩa là gần, bên cạnh). Dùng để phát hiện,
  chẩn đoán, theo dõi bệnh và đánh giá đáp ứng điều trị, đặc biệt khi triệu chứng chưa rõ hoặc không đặc hiệu [1].
  Loại cận lâm sàng do bác sĩ quyết định dựa trên khám lâm sàng [1][2]. Mọi chỉ định đều cần bác sĩ vì có rủi ro
  (đau khi lấy máu, phơi nhiễm phóng xạ khi chụp X-quang hoặc CT, chi phí) [1].

Trong ngoại trú, cận lâm sàng gồm 3 nhóm, tương ứng 3 hoạt động trong danh mục ghi thời gian của nhóm:

Bảng 1. Ba nhóm cận lâm sàng trong ngoại trú

| Nhóm | Mô tả |
|---|---|
| Xét nghiệm | Phân tích mẫu lấy từ cơ thể (máu, nước tiểu, dịch...) |
| Chẩn đoán hình ảnh | Tạo hình ảnh bên trong cơ thể (X-quang, siêu âm, CT, MRI) |
| Thăm dò chức năng, nội soi | Đánh giá điện học (điện tim, điện cơ, điện não); quan sát hình thái bằng nội soi (hô hấp, tiêu hóa) [1] |

Hai hoạt động chờ đi kèm là **Chờ cận lâm sàng** và **Chờ kết quả**.

## Actor

| Actor | Vai trò |
|---|---|
| Người bệnh (và người nhà) | Nhận chỉ định, ký phiếu, đi làm cận lâm sàng, nhận kết quả |
| Bác sĩ | Chỉ định cận lâm sàng; đọc và giải thích kết quả |
| Lễ tân | Tiếp đón, mở hồ sơ, sao chụp giấy tờ, xác nhận bảo hiểm khi đăng ký (Case 1, bước 1–2) |
| Điều dưỡng | Phân loại người bệnh, hướng dẫn đến đúng khu vực |
| Kỹ thuật viên xét nghiệm | Lấy mẫu và xử lý mẫu |
| Kỹ thuật viên chẩn đoán hình ảnh | Chụp, siêu âm, đọc hình |
| Thu ngân | Thu viện phí hoặc xác nhận bảo hiểm cho chỉ định (giao với C3) |
| Nhà thuốc / dược sĩ | Cấp thuốc theo đơn (Case 1, bước 11) |
| Công ty bảo hiểm *(bên ngoài)* | Xét duyệt bảo lãnh viện phí (Case 1, bước 10) [4] |

## Khách hàng của quy trình

| Khách hàng | Loại |
|---|---|
| Người bệnh (và người nhà) | Khách hàng chính, người nhận kết quả cận lâm sàng |
| Bác sĩ khám | Khách hàng nội bộ, dùng kết quả để chẩn đoán và quyết định điều trị |
| Bệnh viện | Khách hàng tổ chức, được hưởng giá trị từ dịch vụ cận lâm sàng cung cấp cho người bệnh |

## Giá trị quy trình mang lại cho khách hàng

| Khách hàng | Giá trị nhận được |
|---|---|
| Người bệnh | Biết chính xác tình trạng bệnh qua kết quả khách quan; được giải thích kết quả; biết hướng xử trí tiếp theo (ra về, tái khám, nhập viện); ít phải chờ và đi lại |
| Bác sĩ khám | Có dữ liệu khách quan, đầy đủ và kịp thời để chẩn đoán đúng và chọn phương án điều trị phù hợp |
| Bệnh viện | Thu viện phí hoặc thanh toán bảo hiểm, hồ sơ bệnh án và phiếu đồng ý đầy đủ, dùng thiết bị và nhân lực hiệu quả, người bệnh hài lòng và quay lại |

## Các bước (mô tả bằng lời)

C2 diễn ra theo 2 case, khác nhau ở thứ tự giữa khám lâm sàng và cận lâm sàng.

**Case 1: Khám theo bác sĩ**

Thứ tự tóm tắt: Đăng ký khám, mở hồ sơ → Tạm ứng / xác nhận bảo hiểm → Phân loại người bệnh → Khám và tư vấn → Chỉ định cận lâm sàng → Thanh toán chỉ định → Thực hiện cận lâm sàng → Đọc kết quả → Kết luận (kê đơn / bình thường / tái khám / nhập viện) → Thanh toán → Nhận thuốc → Ra về

Các bước theo sơ đồ quy trình khám chữa bệnh của Vinmec [3]:

1. **Đăng ký khám, mở hồ sơ bệnh án** (Bước 1 của Vinmec): Người bệnh đặt hẹn qua tổng đài hoặc đến trực tiếp ⚠ ([3] không nêu việc đặt hẹn; xem C4). Tại quầy, người bệnh điền phiếu đăng ký, nhân viên sao chụp giấy tờ tùy thân và thẻ bảo hiểm [3].
2. **Tạm ứng hoặc xác nhận thanh toán bằng bảo hiểm** (tùy hình thức thanh toán):
   - Bảo hiểm tư nhân: người bệnh đóng tạm ứng, hoàn lại sau khi bảo hiểm đồng ý chi trả (BN-01).
   - BHYT ⚠: xác nhận BHYT và tạm ứng (BN-03); [7] không nhắc tạm ứng.
   - Tự chi trả: không có tạm ứng mà đăng ký, chờ khám rồi mới thanh toán phí khám (BN-02).
   - Bảo hiểm quốc tế đã có giấy bảo lãnh gửi trước ⚠: các mục ghi trong giấy bảo lãnh không phải thanh toán trước. Thông tin này do nhân viên tổng đài Vinmec Central Park cho biết khi nhóm gọi hỏi ngày 26/11/2026 (xem `design/journey-map/README.md`, mục 4). Khác với trường hợp bảo lãnh xử lý sau khi khám xong (bước 10), nơi người bệnh đóng tạm ứng ở bước này [4] và được hoàn lại sau khi bảo lãnh được duyệt (BN-01). Chưa có nguồn công khai, cần xác nhận.
3. **Phân loại người bệnh:** Điều dưỡng tại bốt điều dưỡng phân loại người bệnh và hướng dẫn đến đúng phòng khám [3]. Thực tế người bệnh được đo sinh hiệu ở bước này (BN-01 đến BN-03); [3] không nhắc đo sinh hiệu.
4. **Khám và tư vấn:** Bác sĩ khám lâm sàng. Nếu chỉ cần kê đơn, chuyển sang bước 9. Nếu cần cận lâm sàng, chuyển sang bước 5 [3].
5. **Chỉ định cận lâm sàng:** Bác sĩ ra chỉ định. Người bệnh ký phiếu đồng ý xét nghiệm HIV và phiếu đồng ý thực hiện chẩn đoán (nếu có), hoặc ký phiếu từ chối [3].
6. **Thanh toán chỉ định** (Bước 4 của Vinmec): Người bệnh ký chứng từ thanh toán (2 bảng kê, 1 biên lai thu tiền viện phí). Người dùng bảo hiểm tư nhân ký thêm giấy thanh toán bảo hiểm [3]. Nếu bảo hiểm tư nhân có bảo lãnh, người bệnh đóng tạm ứng theo chỉ định ban đầu, còn bảo lãnh được xử lý sau khi khám xong [4].
7. **Thực hiện cận lâm sàng** ⚠: Lấy mẫu xét nghiệm, chụp chẩn đoán hình ảnh hoặc thăm dò chức năng. Sơ đồ [3] không có bước này; theo người bệnh có xét nghiệm, chụp X-quang (BN-01); lấy máu, đo điện tim (BN-03).
8. **Đọc và giải thích kết quả:** Người bệnh quay lại gặp bác sĩ. ⚠ Sơ đồ [3] không nêu nơi thực hiện, thời gian chờ và cách nhận kết quả; theo người bệnh, chờ kết quả hơn 60 phút (BN-01) và 90 phút (BN-03).
9. **Kết luận của bác sĩ** (một hoặc nhiều nhánh):
   - 9a. Kê đơn thuốc → sang bước 10, rồi bước 11.
   - 9b. Kết quả bình thường, không cần thuốc → sang bước 10 (nếu còn phí phải trả), rồi ra về ⚠ ([3] không nói rõ).
   - 9c. Hẹn tái khám: Bác sĩ lên lịch hẹn cho lần khám sau. Nhánh này đi kèm 9a hoặc 9b.
   - 9d. Nhập viện: Người bệnh làm thủ tục nhập viện, sau đó đóng tạm ứng nhập viện (Bước 7 trong sơ đồ [3]). Nhánh này kết thúc quy trình ngoại trú.
10. **Thanh toán tại quầy thu ngân** (tiền thuốc và phần viện phí còn lại, theo hình thức thanh toán):
    - Tự chi trả: Người bệnh trả toàn bộ bằng chuyển khoản QR (BN-02), tiền mặt hoặc thẻ ⚠.
    - Bảo hiểm tư nhân có bảo lãnh: Thu ngân gửi hồ sơ sang công ty bảo hiểm (BN-01) → chờ bảo hiểm duyệt bảo lãnh viện phí (khoảng 15–45 phút) [4] → người bệnh ký xác nhận trên thư bảo lãnh và thanh toán phần chi phí ngoài phạm vi bảo lãnh [4], bằng thẻ (BN-01) → bệnh viện hoàn tạm ứng sau khi trừ phần không được duyệt [4].
    - BHYT ⚠: Theo hướng dẫn công khai của Vinmec [7], người bệnh trả toàn bộ rồi nhận lại phần BHYT chi trả tại quầy bảo hiểm. Phần BHYT không chi trả, như thuốc ngoài danh mục BHYT hay tiền chênh lệch giá, người bệnh tự trả. BN-03 kể thu ngân tách phần BHYT trả và phần tự trả ngay tại quầy, khác với [7]. C3 ghi chưa rõ Vinmec Central Park có khám BHYT hay không.
11. **Nhận thuốc và ra về:** Người bệnh có đơn thuốc nhận thuốc tại nhà thuốc bệnh viện (BN-01 đến BN-03), rồi ra về. ⚠ Việc mang biên lai đến nhà thuốc chưa có nguồn.

**Case 2: Khám sức khỏe tổng quát theo gói**

Thứ tự tóm tắt theo hành trình khám của Vinmec [5]: Đăng ký gói và thanh toán → Tiếp đón, hướng dẫn → Lấy mẫu xét nghiệm → Chẩn đoán hình ảnh → Khám lâm sàng → Tư vấn kết quả → Nghỉ ngơi và nhận kết quả. Người bệnh làm theo danh mục của gói đã chọn, không cần bác sĩ chỉ định từng hạng mục. Tổng thời gian khoảng 4–6 tiếng [5].

1. **Đăng ký gói và thanh toán:** Người bệnh chọn gói và lịch khám qua hotline, website hoặc app MyVinmec ⚠ (kênh đăng ký cần đối chiếu [5]). Có thể thanh toán gói trực tuyến ⚠. Gói công ty: doanh nghiệp đặt lịch và chi trả theo hợp đồng ⚠ (chưa có nguồn).
2. **Tiếp đón và hướng dẫn** [5]. ⚠ [5] không nêu người thực hiện (lễ tân) và việc mở hồ sơ.
3. **Thực hiện danh mục cận lâm sàng** [5]:
   - Lấy mẫu xét nghiệm: huyết học, sinh hóa máu, tổng phân tích nước tiểu. HPV có từ gói Tiêu chuẩn; tế bào học Liqui-Prep từ gói Nâng cao, có cả ở gói Toàn diện. PSA cho nam.
   - Chẩn đoán hình ảnh (theo [5] gồm cả điện tim và chụp đáy mắt): siêu âm (ổ bụng, tuyến giáp, vú, phụ khoa hoặc tiết niệu, tiền liệt tuyến tùy giới tính); chụp ngực (gói Tiêu chuẩn có X-quang ngực thẳng; CT phổi liều thấp và CT lồng ngực có từ gói Nâng cao, gói Toàn diện có đủ các loại [5]). X-quang tuyến vú có ở gói Tiêu chuẩn cho nữ trên 40 tuổi. Điện tim có từ gói Tiêu chuẩn; chụp đáy mắt [5].
4. **Khám lâm sàng:** Kiểm tra huyết áp, cân nặng [5] ⚠ ([5] không nêu người thực hiện). Bác sĩ khám nội tổng quát và các chuyên khoa trong gói (ngoại khoa, mắt, tai mũi họng, răng hàm mặt, da liễu; với nữ có thêm khám phụ khoa, vú) [5].
5. **Tư vấn kết quả:** Bác sĩ giải thích kết quả, tư vấn tình trạng sức khỏe và hướng xử lý tiếp theo [5].
6. **Nghỉ ngơi và nhận kết quả:** Người bệnh nghỉ ngơi, nhận kết quả và hướng dẫn tiếp theo [5]. ⚠ Bữa phụ tại phòng chờ, kênh nhận báo cáo và thời điểm nhận cần xác nhận lại.

**So sánh 2 case**

Bảng 2. So sánh hai case của C2

| | Case 1: Khám theo bác sĩ | Case 2: Khám sức khỏe tổng quát |
|---|---|---|
| Ai quyết định cận lâm sàng | Bác sĩ chỉ định sau khám lâm sàng | Theo gói khám đã chọn |
| Thứ tự | Khám lâm sàng, cận lâm sàng, đọc kết quả | Cận lâm sàng, khám lâm sàng, đọc kết quả và tư vấn, nghỉ ngơi |
| Số hạng mục | Ít, theo từng người bệnh | Nhiều, theo gói |
| Thời gian | Chưa có nguồn | Dự kiến 4–6 tiếng |
| Nguồn | [1], [2], [3] | [5] |

## Các kết quả có thể

Bảng 3. Kết quả tích cực của C2

| Mã | Kết quả |
|---|---|
| 1a | Khám xong, chỉ cần kê đơn → thanh toán → nhận thuốc → ra về [3] |
| 1b | Khám xong, không cần thuốc và cận lâm sàng → ra về ⚠ (chưa có nguồn) |
| 1c | Có kết quả cận lâm sàng → kê đơn → thanh toán → nhận thuốc → ra về [3] |
| 1d | Kết quả bình thường → thanh toán → ra về ⚠ ([3] không nói rõ) |
| 1e | Hẹn tái khám theo kế hoạch (đi kèm 1c hoặc 1d) [3] |

Bảng 4. Kết quả tiêu cực của C2

| Mã | Kết quả |
|---|---|
| 1f | Người bệnh từ chối chỉ định cận lâm sàng, ký phiếu từ chối, sang kết luận [3] |
| 1g | Phải làm thêm cận lâm sàng, quay lại bước 5, thời gian khám kéo dài |
| 1h | Phải chuyển chuyên khoa khác hoặc hội chẩn, có thể phải hẹn lại hôm khác (cần xác nhận) |
| 1i | Chuyển viện, không hoàn tất điều trị tại Vinmec (cần xác nhận) |
| 1j | Nhập viện, quy trình ngoại trú dừng lại [3] |
| 1k | Bảo hiểm không duyệt hoặc chỉ duyệt một phần bảo lãnh, người bệnh phải tự trả phần còn lại [4] |
| 1l | Chưa có kết quả trong ngày, hẹn trả sau ⚠ |


## Cổng điều kiện dự kiến (nếu mô hình hóa)

Dùng cho BPMN C2. Mục tiêu rubric: > 7 cổng điều kiện và có cặp split/join song song.

Bảng 5. Cổng điều kiện dự kiến của C2

| STT | Cổng điều kiện | Nhánh ra |
|---|---|---|
| 1 | Người bệnh khám theo bác sĩ hay khám sức khỏe tổng quát? | Khám theo bác sĩ: Case 1 / Khám sức khỏe tổng quát: Case 2 |
| 2 | Người bệnh thanh toán bằng hình thức nào? [3][4] | Tự chi trả: thanh toán phí khám (BN-02) / Bảo hiểm tư nhân có bảo lãnh: xác nhận bảo hiểm, đóng tạm ứng theo chỉ định / BHYT: kiểm tra thẻ BHYT / Công ty chi trả (Case 2): ghi nhận theo hợp đồng ⚠ |
| 3 | Bác sĩ có chỉ định cận lâm sàng không? | Có: sang chỉ định / Không: kê đơn thuốc hoặc ra về |
| 4 | Người bệnh đồng ý thực hiện chẩn đoán không? | Đồng ý: ký phiếu đồng ý, sang thanh toán chỉ định / Từ chối: ký phiếu từ chối, bỏ cận lâm sàng, sang kết luận (kết quả 1f) [3] |
| 5 | Chỉ định đã được thanh toán (hoặc đóng tạm ứng, nếu dùng bảo hiểm tư nhân) chưa? [3][4] | Rồi: thực hiện / Chưa: quay lại thanh toán |
| 6 | Loại chỉ định là xét nghiệm, chẩn đoán hình ảnh hay thăm dò chức năng? | Xét nghiệm / Chẩn đoán hình ảnh / Thăm dò chức năng (một hoặc nhiều, tùy chỉ định) |
| 7 | Cần chuẩn bị trước (nhịn ăn, uống nước, nhịn tiểu) không, và đã đạt chưa? ⚠ | Không cần hoặc đã đạt: thực hiện / Chưa đạt: chờ chuẩn bị lại hoặc hẹn lại |
| 8 | Có đủ kết quả trong ngày không? ⚠ | Đủ: đọc kết quả / Chưa: hẹn trả sau (kết quả 1l) |
| 9 | Bác sĩ cần chỉ định thêm cận lâm sàng không? | Có: quay lại chỉ định / Không: kết luận |
| 10 | Hướng xử trí sau đọc kết quả là gì? | Ra về / Kê đơn thuốc / Tái khám / Nhập viện nội khoa / Nhập viện phẫu thuật / Chuyển viện hoặc chuyển chuyên khoa |
| 11 | Có đơn thuốc hoặc phí phải trả không? | Có: thanh toán, rồi nhận thuốc / Không: ra về |
| 12 | Bảo hiểm tư nhân có duyệt bảo lãnh không? (chỉ khi dùng bảo hiểm) [4] | Duyệt toàn bộ: ký thư bảo lãnh, hoàn tạm ứng, ra về / Duyệt một phần hoặc từ chối: hoàn tạm ứng sau khi trừ phần không được duyệt, tự trả phần còn lại [4] |
| 13 | Kết luận sau tư vấn gói khám là gì? (Case 2) ⚠ | Bình thường hoặc có yếu tố nguy cơ: nhận báo cáo, kết thúc / Cần thêm cận lâm sàng hoặc điều trị: chuyển sang Case 1 / Nhập viện: kết thúc ngoại trú ⚠ |


**Song song (split/join):** khi bác sĩ chỉ định nhiều loại cận lâm sàng, *lấy mẫu xét nghiệm* ∥ *chụp chẩn đoán hình ảnh* ∥
*thăm dò chức năng* có thể thực hiện song song, sau đó gộp lại ở bước đọc kết quả ⚠. Trong khám sức khỏe tổng quát [5],
các hạng mục này cũng nằm trong cùng một gói.

## Phân tích lãng phí dự kiến (VA / BVA / NVA)

Bảng dưới là dự kiến, sẽ đối chiếu lại bằng event log.

Bảng 6. Phân tích lãng phí dự kiến của C2 (VA / BVA / NVA)

| Hoạt động | Phân loại dự kiến | Loại lãng phí dự kiến |
|---|---|---|
| Lấy mẫu xét nghiệm, chụp chẩn đoán hình ảnh, thăm dò chức năng | VA | Không |
| Ký phiếu đồng ý, ký chứng từ thanh toán | BVA | Giấy tờ |
| Chờ cận lâm sàng | NVA | Chờ đợi |
| Chờ kết quả | NVA | Chờ đợi |
| Di chuyển giữa khu vực, quay lại thanh toán | NVA | Di chuyển |

Nguyên nhân dự kiến của lãng phí chờ đợi: khu cận lâm sàng quá tải, thiết bị và nhân lực dùng chưa hiệu quả, làm chất lượng dịch vụ giảm ⚠.

## Liên kết với quy trình khác

- **C1 Khám ngoại trú:** Case 1 bước 1–4 (đăng ký, tạm ứng, phân loại, khám) trùng với C1. C1 bước 8–13 giao sang C2 khi bác sĩ chỉ định và nhận lại khi bác sĩ đọc kết quả (Case 1 bước 5–8).
- **C3 Thanh toán, bảo lãnh:** bước thanh toán chỉ định (bước 6 của Case 1) và cổng "đã thanh toán hoặc đóng tạm ứng chưa".
- **M2 Đánh giá KPI:** thời gian chờ cận lâm sàng và chờ kết quả, tỉ lệ làm lại.
