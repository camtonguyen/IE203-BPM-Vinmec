**Biên bản PV-TN-01 (giả định): thu ngân, bộ phận bảo hiểm và tổng đài đặt lịch**

IE203 – Phân tích quy trình khám ngoại trú tại Bệnh viện Vinmec

> **GIẢ ĐỊNH CỦA NHÓM, KHÔNG PHẢI PHỎNG VẤN.** Nhóm gửi email xin phỏng vấn thu ngân, bộ phận bảo hiểm và tổng đài của
> Vinmec Central Park. Bệnh viện trả lời qua email rằng **chưa thể cung cấp** các nội dung này vì *thuộc phạm vi quy định bảo
> mật và vận hành nội bộ*, và hướng dẫn liên hệ hotline 028 3622 1166. Vì vậy biên bản này **không có câu trả lời của nhân
> viên Vinmec**. Mỗi câu hỏi đã chuẩn bị được ghi một **giả định** để các task sau (C3, C4, BPMN T35, event log, to-be)
> dùng thống nhất, kèm căn cứ và mức độ:
>
> - **Nguồn**: trang chính thức của Vinmec nói đúng ý đó (trích [n] ở mục 6).
> - **Lời kể**: suy từ biên bản người bệnh, nhân viên y tế hoặc khảo sát trong repo (một vài người, nhớ lại, độ tin cậy thấp).
> - **⚠**: giả định của nhóm, chưa có nguồn nào nói. Khi dùng trong báo cáo phải ghi là giả định.
>
> Biên bản PV-BN-04 là dữ liệu mô phỏng nên chỉ nhắc để đối chiếu, không dùng làm căn cứ.

### **1. Thông tin chung**

**Bảng 3.1. Thông tin chung biên bản giả định thu ngân, bảo hiểm**

| Mục | Nội dung |
| :---- | :---- |
| Mã biên bản | PV-TN-01 (giả định, thay cho 3 buổi PV-LT-01, PV-LT-02, PV-BH-01 dự kiến) |
| Đề tài | IE203 – Phân tích quy trình khám ngoại trú tại Bệnh viện Vinmec |
| Đơn vị liên hệ | Vinmec Central Park, qua email; trả lời: từ chối cung cấp thông tin |
| Thời gian | Gửi email ngày 03/12/2026 lúc 09:21 (hình 3.1); gửi email nhắc lại ngày 07/12/2026 lúc 16:24. Bệnh viện trả lời ngày 08/12/2026 lúc 11:12 (hình 3.2). Ảnh chụp: `evidence/t25-email-vinmec/` |
| Người liên hệ / người lập | Huỳnh Duy Phúc |
| Ngày lập | 08/12/2026 |
| Căn cứ trong repo | PV-BN-01, PV-BN-02, PV-BN-03 (người bệnh, T26); PV-ĐD-01, PV-BS-01 (T24); khảo sát thật 11 phản hồi (`interviews/survey/Data_real.md`, ký hiệu KS); giả định của event log (`data/README.md`) |
| Câu hỏi | T25-01 đến T25-23 (câu bổ sung của T25) và QN04, QN05, QN07, QL04, QL09, QLHC09, QNHC05 trong `interviews/questions.md`. Không ghi giả định cho QL10 (ý kiến cá nhân của người được hỏi). Nội dung đã gửi bệnh viện: mục 7. |

### **2. Giả định theo câu hỏi**

#### 2.1. Đặt lịch, tổng đài (dùng cho C4)

**Bảng 3.2. Giả định về đặt lịch, tổng đài**

| Câu | Giả định | Căn cứ | Mức |
| :---- | :---- | :---- | :---- |
| T25-01. Kênh đặt lịch dùng nhiều nhất; khách không hẹn | Ứng dụng / website là kênh dùng nhiều nhất. Bệnh viện có nhận khách đến thẳng không hẹn; khách có hẹn vào theo giờ hẹn, khách không hẹn xếp theo thứ tự đến vào các khung còn trống. | 3 kênh tổng đài, website, ứng dụng [1][2][4]. KS: 7/11 đặt qua ứng dụng / website, 2/11 qua tổng đài; 5/11 không hẹn trước. Cách xếp lượt: ⚠ | Lời kể; xếp lượt ⚠ |
| T25-02. Tạo tài khoản MyVinmec | Đăng ký tài khoản trong ứng dụng bằng email hoặc số điện thoại, điền thông tin theo mẫu rồi nhấp *Đăng kí*. Khách đã từng khám kết nối hồ sơ bằng mã y tế (PID). Có gửi mã xác thực hay không: chưa rõ. | Các bước đăng ký, kết nối hồ sơ [10]; tài khoản MyVinmec riêng với các hệ thống khác, lần đầu phải tạo mới [10]. Trang [4] không có các bước này. Mã xác thực: ⚠ | Nguồn; mã xác thực ⚠ |
| T25-03. Gọi lại sau form tư vấn | Tổng đài / CSKH gọi lại trong vòng 1 ngày làm việc và đặt lịch luôn trong cuộc gọi. | [1][5] chỉ ghi "trong thời gian sớm nhất" | ⚠ |
| T25-04. Kín lịch | Tổng đài gợi ý khung giờ khác hoặc bác sĩ khác cùng chuyên khoa. | Website chỉ hiện lịch còn trống [2] | ⚠ (kênh website: Nguồn) |
| T25-05. Xác nhận đặt lịch | Khách nhận xác nhận qua tin nhắn và thông báo trên ứng dụng. Lịch hẹn nằm sẵn trên hệ thống bệnh viện, quầy tiếp đón và khoa thấy được, không cần người báo. | Có "thông báo đặt lịch thành công" [2], ứng dụng nhắc lịch hẹn [4], thông tin đặt online lưu trên hệ thống [3]; kênh gửi: ⚠ | Lịch trên hệ thống: Nguồn; kênh: ⚠ |
| T25-06. Hỏi bảo hiểm lúc đặt lịch | Tổng đài không hỏi loại bảo hiểm khi đặt lịch; bảo hiểm được khai và kiểm tra lúc check-in. | Mang thẻ BHYT / thẻ bảo hiểm tư nhân khi đến khám [5][6]; BN-03 xác nhận BHYT ở bước check-in | Lời kể |
| T25-07. Đến muộn, không đến | Lịch được giữ 15 phút sau giờ hẹn; quá 15 phút thì xếp như khách không hẹn. Khách không đến, không báo thì lịch tự hủy cuối buổi, không có ai gọi lại. | Đến muộn có thể phải chờ sắp xếp, không đến thì báo tổng đài [1]; số phút và việc hủy: ⚠ | ⚠ |
| T25-08. Thông tin không khớp | Lễ tân đối chiếu giấy tờ tùy thân, sửa hồ sơ theo giấy tờ rồi mới check-in. | Định danh bằng ít nhất 2 thông số họ tên, ngày sinh [5] | ⚠ |

#### 2.2. Thanh toán, tạm ứng, BHYT (dùng cho C3)

**Bảng 3.3. Giả định về thanh toán, tạm ứng, BHYT**

| Câu | Giả định | Căn cứ | Mức |
| :---- | :---- | :---- | :---- |
| T25-09. Central Park khám BHYT | Có nhận khám BHYT ngoại trú, chỉ trong giờ làm việc thứ Hai – thứ Sáu; thứ Bảy người bệnh tự chi trả. | Bệnh viện Vinmec thường khám BHYT 8h–17h thứ Hai – thứ Sáu [8]; Central Park làm việc cả thứ Bảy [9]; BN-03 và 2/11 KS dùng BHYT (không rõ cơ sở) | ⚠ |
| T25-10. Không có giấy chuyển tuyến | Khám không đúng tuyến thì mức hưởng tùy cấp và loại cơ sở, có thể không được BHYT chi trả (người bệnh tự trả). Cấp của Central Park: chưa rõ ⚠. | [8] chỉ nêu mức hưởng ngoại trú (50% hoặc 100%) cho một số loại cơ sở cấp cơ bản, chuyên sâu; không nói các loại còn lại, cũng không nói Central Park thuộc loại nào | ⚠ |
| T25-11. Trừ BHYT ở đâu | Theo trang [7]: người bệnh trả toàn bộ viện phí ở quầy thu ngân, sau đó nhận lại phần BHYT chi trả ở quầy bảo hiểm. | [7] bước 2, 4. BN-03 lại kể thu ngân tách khoản BHYT ngay khi thanh toán; nhóm giữ theo nguồn chính thức, chưa xác minh được cách làm hiện nay ⚠ | Nguồn (BN-03 kể khác) |
| T25-12. Số lần thanh toán (tự chi trả) | 3 lần: phí khám, chỉ định cận lâm sàng, đơn thuốc. Sau khi bác sĩ đọc kết quả chỉ thanh toán thêm nếu có chỉ định mới. | BN-02 kể 3 lần; 2 bảng kê, 1 biên lai [5]; phát sinh thêm: ⚠ | Lời kể |
| T25-13. Tạm ứng | Bảo lãnh: đóng tạm ứng ngay sau check-in, mức theo chi phí dự kiến của chỉ định ban đầu. BHYT: đóng tạm ứng lúc check-in, mức ⚠. Tự chi trả: không tạm ứng, trả theo từng lần. | Bảo lãnh: [6] bước 2 và BN-01; BHYT: BN-03; tự chi trả: BN-02 | Nguồn + Lời kể |
| T25-14. Chi phí vượt tạm ứng | Bác sĩ chỉ định thêm làm chi phí vượt số đã tạm ứng thì người bệnh đóng thêm tạm ứng ngay lúc thanh toán chỉ định, trước khi làm cận lâm sàng; phần chênh còn lại tính ở lần thanh toán cuối (T25-15). | Không có nguồn nói về tạm ứng; thanh toán chỉ định riêng giữa lượt có trong lời kể BN-02 (tự chi trả) và trong mô hình C1 as-is (*Thanh toán chỉ định*). Thống nhất với cổng *Chi phí chỉ định vượt mức đã tạm ứng?* của C3 as-is (T35) và C3 to-be (T45) | ⚠ |
| T25-15. Dư / thiếu cuối buổi | Thu ngân tính lại cuối buổi: thiếu thì thu thêm, dư thì hoàn ngay tại quầy theo hình thức đã đóng (tiền mặt hoặc hoàn vào thẻ). | Hoàn tạm ứng sau khi trừ phần công ty bảo hiểm không chấp thuận [6]; quầy, hình thức, thời gian: ⚠ | ⚠ |
| T25-16. Hóa đơn | Người bệnh nhận hóa đơn điện tử qua email hoặc tra cứu trực tuyến. | [5] chỉ nêu 2 bảng kê và 1 biên lai | ⚠ |
| T25-17. Thời gian một lần thanh toán, giờ cao điểm | Thao tác 3–10 phút, xếp hàng 5–10 phút; cao điểm ở quầy thu ngân 8:00–10:00 ⚠. Xem mục 3. | BN-01 (xếp hàng 5 phút, quẹt thẻ 2–3 phút), BN-03 (xếp hàng 10, thủ tục 10); KS: 2/11 chờ thanh toán trên 20 phút; event log đang giả định *Thanh toán* 3–10 phút. ĐD-01 nói 8:00–10:00 là khung đông người **chờ khám**, không nói quầy thu ngân, nên giờ cao điểm ở quầy là giả định ⚠ | Lời kể; cao điểm ⚠ |
| T25-18. Tỉ lệ hình thức chi trả | Trong 10 lượt: 4 tự chi trả, 3 bảo lãnh trực tiếp, 1 bảo hiểm tư nhân trả trước rồi xin hoàn, 2 BHYT. | KS: 4 tự trả, 3 trả trước rồi xin hoàn, 2 bảo lãnh trực tiếp, 2 BHYT (11 phản hồi); event log giả định 9/30 lượt bảo lãnh. Nhóm giữ 3/10 bảo lãnh để khớp event log ⚠ | Lời kể + ⚠ |
| QLHC09. Thanh toán khi chuyển nhập viện / chuyển viện | Thu ngân chốt chi phí lượt ngoại trú trước, sau đó mới làm tạm ứng nhập viện. | [5] chỉ liệt kê chứng từ phải ký | ⚠ |

#### 2.3. Bảo lãnh viện phí (dùng cho C3)

**Bảng 3.4. Giả định về bảo lãnh viện phí**

| Câu | Giả định | Căn cứ | Mức |
| :---- | :---- | :---- | :---- |
| T25-19. Ai liên hệ công ty bảo hiểm, qua kênh nào | Thu ngân gửi hồ sơ cho công ty bảo hiểm qua cổng điện tử hoặc email của công ty bảo hiểm. | Vinmec liên hệ công ty bảo hiểm sau khi khám xong [6]; BN-01 kể "chờ thu ngân gửi hồ sơ qua bảo hiểm"; kênh: ⚠ | Lời kể (bộ phận); kênh: ⚠ |
| T25-20. Thời điểm tạm ứng, ngoại lệ | Đóng ngay sau check-in. Không phải tạm ứng khi công ty bảo hiểm đã gửi thư bảo lãnh trước. | [6] bước 2; BN-01; ngoại lệ chỉ có trong PV-BN-04 (mô phỏng) | Nguồn + Lời kể; ngoại lệ: ⚠ |
| QL04. Bảo lãnh bị từ chối | Người bệnh thanh toán đủ (trừ vào tạm ứng), nhận chứng từ để tự nộp hồ sơ bồi thường. | Cách làm khi khách không chờ bảo lãnh [6] (chú thích \*\*); trường hợp bị từ chối: ⚠ | ⚠ |
| T25-21. Chấp thuận một phần | Phần không được chấp thuận trừ vào tạm ứng; thu ngân báo tại quầy kèm bảng kê. | Trừ vào tạm ứng [6] (chú thích \*\*\*); cách báo: ⚠ | Nguồn; cách báo: ⚠ |
| T25-22. Lĩnh thuốc khi chờ bảo lãnh | Người bệnh chờ xong bảo lãnh, trả phần không được bảo lãnh rồi mới lấy thuốc (làm tuần tự). | BN-01: bảo lãnh → trả phần không bảo lãnh → lấy thuốc | Lời kể |
| QN04. Thời gian chờ duyệt bảo lãnh | 15–45 phút, thường gặp 30 phút. Xem mục 3. | Dự kiến 15–45 phút, tùy công ty bảo hiểm [6]; BN-01 kể 25 phút | Nguồn + Lời kể |
| T25-23. Tỉ lệ kết quả bảo lãnh | Trong 10 ca: 7 chấp thuận toàn bộ, 2 chấp thuận một phần, 1 từ chối. | Không có số liệu công khai | ⚠ |
| QL09. Nguyên nhân chậm, tranh chấp | Chậm do công ty bảo hiểm phản hồi chậm hoặc hồ sơ thiếu kết quả; tranh chấp về chi phí ngoài phạm vi chi trả. | Thời gian xử lý phụ thuộc công ty bảo hiểm [6]; BN-03 không biết trước phần tự trả; phần còn lại ⚠ | Nguồn + ⚠ |
| QNHC05. Thời gian thanh toán khi chuyển nhập viện / chuyển viện | 30–60 phút. | Không có | ⚠ |

### **3. Số liệu định lượng giả định**

Dùng làm đầu vào thống nhất cho event log, mô phỏng (T49) và chi phí (T48). Không có số nào do nhân viên Vinmec cung cấp.

**Bảng 3.5. Số liệu định lượng giả định**

| Mã câu | Chỉ tiêu | Nhỏ nhất | Thường gặp | Lớn nhất | Căn cứ | Độ tin cậy |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| QN04 | Thời gian chờ duyệt bảo lãnh (phút) | 15 | 30 | 45 | [6]; BN-01 | Trung bình |
| QN05 | Tỉ lệ khách đặt lịch nhưng không đến (%) | 5 | 5–10 | 10 | ĐD-01 (nhớ) | Thấp |
| QN07 | Số phản hồi, khiếu nại mỗi tháng | 5 | 10–20 | 30 | ĐD-01 (nhớ) | Thấp |
| T25-03 | Thời gian từ lúc gửi form tư vấn đến lúc được gọi lại (giờ) | 1 | 4 | 24 | ⚠ | Thấp |
| T25-07 | Thời gian giữ lịch khi khách đến muộn (phút) | 15 | 15 | 15 | ⚠ | Thấp |
| T25-17 | Thời gian một lần thanh toán tại quầy, không tính xếp hàng (phút) | 3 | 5 | 10 | BN-01, BN-03; khớp event log | Thấp |
| T25-17 | Thời gian xếp hàng ở quầy thu ngân (phút) | 5 | 10 | 20 | BN-01, BN-03; KS 2/11 chờ trên 20 phút | Thấp |
| T25-18 | Tỉ lệ lượt khám theo hình thức chi trả (tự trả / bảo lãnh / trả trước rồi xin hoàn / BHYT) | – | 4 / 3 / 1 / 2 trên 10 | – | KS 11 phản hồi; event log 9/30 | Thấp |
| T25-23 | Tỉ lệ kết quả bảo lãnh (toàn bộ / một phần / từ chối) | – | 7 / 2 / 1 trên 10 | – | ⚠ | Thấp |
| QNHC05 | Thời gian hoàn tất thanh toán, bảo hiểm khi chuyển nhập viện / chuyển viện (phút) | 30 | 45 | 60 | ⚠ | Thấp |

### **4. Quy trình As-Is giả định ở quầy thu ngân (bảo lãnh trực tiếp)**

**Bảng 3.6. Quy trình As-Is giả định ở quầy thu ngân (bảo lãnh trực tiếp)**

| Thứ tự | Bước | Người làm | Căn cứ |
| :---- | :---- | :---- | :---- |
| 1 | Check-in, xuất trình giấy tờ tùy thân và thẻ bảo hiểm | Người bệnh, lễ tân | [5][6] |
| 2 | Đóng tạm ứng theo chi phí dự kiến của chỉ định ban đầu (bỏ qua nếu đã có thư bảo lãnh gửi trước ⚠) | Người bệnh, thu ngân | [6]; BN-01 |
| 3 | Khám, cận lâm sàng, kết luận, kê đơn | Bác sĩ | C1 |
| 4 | Gửi hồ sơ bảo lãnh cho công ty bảo hiểm, chờ kết quả (15–45 phút) | Thu ngân | [6]; BN-01 |
| 5 | Tính lại: trừ phần được bảo lãnh, thu phần không được chấp thuận và chi phí ngoài phạm vi, hoàn tạm ứng còn dư | Thu ngân | [6]; cách hoàn ⚠ |
| 6 | Lấy thuốc rồi ra về | Người bệnh, dược sĩ | BN-01 |

### **5. Ảnh hưởng đến các task khác**

- **C3, C4:** các mục ⚠ vẫn giữ ⚠, vì giả định không thay được nguồn; khi cần chọn một nhánh để mô hình hóa thì theo
  bảng ở mục 2.
- **BPMN C3 (T35):** theo T25-22, lĩnh thuốc diễn ra **sau** bảo lãnh, nên cặp split/join *gửi hồ sơ bảo lãnh* ‖
  *lĩnh thuốc* dự kiến trong mô tả C3 không còn khớp; cần chọn cặp song song khác hoặc ghi rõ là giả định.
- **Event log, mô phỏng (T27, T49) và chi phí (T48):** dùng số ở mục 3; *Chờ bảo lãnh* 15–45 phút và *Thanh toán* 3–10
  phút trùng với giả định hiện có trong `data/README.md`.

### **6. Tài liệu tham khảo**

Các trang dưới đây là hướng dẫn chung của hệ thống Vinmec, truy cập ngày 01/12/2026.

\[1\] Bệnh viện Đa khoa Quốc tế Vinmec, “Hướng dẫn đặt lịch khám tại Vinmec,” cập nhật 17/08/2026. \[Trực tuyến\]. Có tại: https://www.vinmec.com/vie/bai-viet/huong-dan-dat-lich-kham-tai-vinmec-vi

\[2\] Bệnh viện Đa khoa Quốc tế Vinmec, “Hướng dẫn đặt lịch khám Vinmec trên website Online Vinmec,” cập nhật 28/10/2026. \[Trực tuyến\]. Có tại: https://www.vinmec.com/vie/bai-viet/huong-dan-dat-lich-kham-vinmec-tren-website-online-vinmec

\[3\] Bệnh viện Đa khoa Quốc tế Vinmec, “Hướng dẫn sử dụng dịch vụ Vinmec sau khi đăng ký online,” cập nhật 28/10/2026. \[Trực tuyến\]. Có tại: https://www.vinmec.com/vie/bai-viet/huong-dan-su-dung-dich-vu-vinmec-sau-khi-dang-ky-online

\[4\] Bệnh viện Đa khoa Quốc tế Vinmec, “MyVinmec: Ứng dụng điện thoại giúp quản lý trọn vẹn sức khỏe cá nhân và gia đình,” cập nhật 22/07/2024. \[Trực tuyến\]. Có tại: https://www.vinmec.com/vie/bai-viet/my-vinmec-ung-dung-dien-thoai-giup-quan-ly-tron-ven-suc-khoe-ca-nhan-va-gia-dinh-vi

\[5\] Bệnh viện Đa khoa Quốc tế Vinmec, “Quy trình khám chữa bệnh tại Vinmec,” cập nhật 19/10/2026. \[Trực tuyến\]. Có tại: https://www.vinmec.com/vie/bai-viet/quy-trinh-kham-chua-benh-tai-vinmec-vi

\[6\] Bệnh viện Đa khoa Quốc tế Vinmec, “Thủ tục thanh toán bảo hiểm tại Vinmec,” cập nhật 09/05/2026. \[Trực tuyến\]. Có tại: https://www.vinmec.com/vie/bai-viet/huong-dan-thu-tuc-thanh-toan-bao-hiem-tai-vinmec-vi

\[7\] Bệnh viện Đa khoa Quốc tế Vinmec, “Hướng dẫn dành cho khách hàng có Bảo hiểm Y tế,” cập nhật 17/10/2025. \[Trực tuyến\]. Có tại: https://www.vinmec.com/vie/bai-viet/huong-dan-danh-cho-khach-hang-thanh-toan-khi-co-bao-hiem-y-te-vi

\[8\] Bệnh viện Đa khoa Quốc tế Vinmec, “Các câu hỏi thường gặp về quyền lợi Bảo hiểm y tế tại Vinmec,” cập nhật 28/01/2026. \[Trực tuyến\]. Có tại: https://www.vinmec.com/vi/huong-dan-khach-hang/bao-hiem/cac-cau-hoi-thuong-gap-ve-quyen-loi-bao-hiem-y-te-tai-vinmec

\[9\] Bệnh viện Đa khoa Quốc tế Vinmec, “Giờ làm việc tại các Bệnh viện Đa khoa Quốc tế Vinmec,” cập nhật 19/10/2026. \[Trực tuyến\]. Có tại: https://www.vinmec.com/vie/bai-viet/gio-lam-viec-tai-cac-benh-vien-da-khoa-quoc-te-vinmec-vi

\[10\] Bệnh viện Đa khoa Quốc tế Vinmec, “Hướng dẫn theo dõi kết quả Khám sức khỏe tổng quát tại ứng dụng MyVinmec,” cập nhật 02/11/2026, truy cập 08/12/2026. \[Trực tuyến\]. Có tại: https://www.vinmec.com/vie/bai-viet/huong-dan-theo-doi-ket-qua-kham-suc-khoe-tong-quat-tai-ung-dung-myvinmec-vi

### **7. Câu hỏi đã gửi bệnh viện**

Email gửi Vinmec Central Park (info.cp@vinmec.com) ngày 03/12/2026 gồm 31 câu, chia 4 nhóm: A. Đặt lịch khám (câu 1–10); B. Thanh
toán, tạm ứng và bảo hiểm y tế (câu 11–20); C. Bảo lãnh viện phí (câu 21–28); D. Câu hỏi chung (câu 29–31). Nội dung
chép nguyên văn; dấu (\*) là câu nhờ bệnh viện ưu tiên trả lời. Cột *Mã câu* đối chiếu với mã dùng ở mục 2, 3.

**Bảng 3.7. Câu hỏi đã gửi bệnh viện qua email**

| STT trong email | Mã câu | Nội dung đã gửi |
| :---- | :---- | :---- |
| 1 | T25-01 | (\*) Ngoài tổng đài, website online.vinmec.com và ứng dụng MyVinmec, khách thường đặt lịch qua kênh nào nhiều nhất? Khách đến thẳng bệnh viện, không hẹn trước, có được khám trong ngày không, và được xếp lượt thế nào? |
| 2 | T25-02 | Khách đặt lịch lần đầu trên ứng dụng MyVinmec thì tạo tài khoản bằng gì (số điện thoại, mã khách hàng Vinmec…)? |
| 3 | T25-03 | Trang Vinmec ghi sẽ liên hệ "trong thời gian sớm nhất" sau khi khách gửi form tư vấn. Thực tế sau bao lâu thì có người gọi lại, bộ phận nào gọi, và cuộc gọi đó có đặt lịch luôn cho khách không? |
| 4 | T25-04 | Khách gọi tổng đài mà khung giờ hoặc bác sĩ mong muốn đã kín thì tổng đài xử lý thế nào (gợi ý giờ khác, bác sĩ khác, ghi tên chờ)? |
| 5 | T25-05 | (\*) Đặt lịch xong (qua tổng đài hoặc website), khách nhận xác nhận bằng hình thức nào: tin nhắn, cuộc gọi, email hay thông báo trên ứng dụng? Mã đăng ký dùng khi check-in được gửi qua đâu? Lịch hẹn tự hiện ở khoa khám bệnh hay có người báo? |
| 6 | T25-06 | (\*) Lúc khách gọi đặt lịch, tổng đài có hỏi khách dùng BHYT, bảo hiểm tư nhân hay tự chi trả không? Nếu khách có bảo hiểm tư nhân, tổng đài có kiểm tra giúp công ty đó có bảo lãnh trực tiếp với Vinmec không? |
| 7 | T25-07 | (\*) Trang Vinmec ghi khách đến muộn có thể phải chờ để được sắp xếp lại, không đến được thì báo tổng đài. Thực tế lịch hẹn được giữ bao nhiêu phút sau giờ hẹn? Khách không đến, cũng không báo, thì lịch có tự hủy không, có ai gọi lại khách không? |
| 8 | QN05 | (\*) Tỉ lệ khách đặt lịch nhưng không đến khoảng bao nhiêu (dưới 5%, 5–10%, 10–20% hay trên 20%)? |
| 9 | T25-08 | Khi check-in, nếu họ tên hoặc ngày sinh khách đưa không khớp với lịch hẹn thì quầy tiếp đón xử lý thế nào? |
| 10 | QN07 | Mỗi tháng có khoảng bao nhiêu phản hồi, khiếu nại và chủ yếu về vấn đề gì? |
| 11 | T25-09 | (\*) Central Park có nhận khám BHYT ngoại trú không? Nếu có thì trong khung giờ nào, thứ Bảy có nhận không, chuyên khoa nào nhận? (Em thấy trang hỏi đáp BHYT ghi các bệnh viện Vinmec thường khám 8h–17h từ thứ Hai đến thứ Sáu; trang Giờ làm việc ghi Central Park làm 07:30–16:30 cả thứ Bảy; còn trang Liên hệ ghi buổi chiều đến 17:00 và thứ Bảy chỉ làm buổi sáng.) |
| 12 | T25-10 | (\*) Central Park được xếp là cơ sở cấp cơ bản hay cấp chuyên sâu (để biết tỉ lệ hưởng khi khám không đúng tuyến)? Người bệnh không có giấy chuyển tuyến thì vẫn được hưởng BHYT theo tỉ lệ không đúng tuyến, hay phải tự chi trả toàn bộ? |
| 13 | T25-11 | (\*) Trang hướng dẫn BHYT ghi người bệnh trả toàn bộ viện phí ở quầy thu ngân, sau đó nhận lại phần BHYT chi trả ở quầy bảo hiểm. Ở Central Park hiện nay có đúng vậy không, hay thu ngân trừ phần BHYT ngay khi thanh toán? |
| 14 | T25-12 | (\*) Người bệnh tự chi trả thường thanh toán mấy lần trong một lượt khám? Có phải trả riêng phí khám, tiền chỉ định cận lâm sàng và tiền thuốc không? Sau khi bác sĩ đọc kết quả có phát sinh lần thanh toán nào nữa không? |
| 15 | T25-13 | (\*) Khách tự chi trả và khách dùng BHYT có phải đóng tạm ứng không? Nếu có thì đóng lúc check-in hay sau khi bác sĩ chỉ định, và mức tạm ứng tính thế nào? |
| 16 | T25-14 | Nếu bác sĩ chỉ định thêm làm chi phí vượt số đã tạm ứng thì người bệnh có phải đóng thêm không? |
| 17 | T25-15 | (\*) Cuối buổi, số đã đóng dư hoặc thiếu so với số phải trả thì xử lý thế nào? Tiền tạm ứng được hoàn ở quầy nào, bằng hình thức gì (tiền mặt, chuyển khoản, hoàn vào thẻ) và sau bao lâu? |
| 18 | T25-16 | Ngoài 2 bảng kê và biên lai thu tiền, người bệnh có nhận hóa đơn không? Hóa đơn điện tử hay giấy, nhận qua đâu? |
| 19 | T25-17 | Một lần thanh toán tại quầy thường mất bao nhiêu phút? Giờ cao điểm là khoảng mấy giờ, lúc đó quầy thu ngân thường có bao nhiêu người chờ? |
| 20 | T25-18 | Trong khoảng 10 lượt khám thì có bao nhiêu lượt tự chi trả, bao nhiêu lượt dùng BHYT, bao nhiêu lượt dùng bảo hiểm tư nhân? |
| 21 | T25-19 | (\*) Trang Vinmec ghi sau khi khám xong thì "Vinmec sẽ liên hệ với Công ty bảo hiểm". Cụ thể bộ phận nào làm việc này (quầy bảo hiểm, thu ngân hay bộ phận khác), và liên hệ qua kênh nào (cổng điện tử, email, điện thoại)? |
| 22 | T25-20 | (\*) Trang Vinmec ghi khách bảo lãnh đóng tạm ứng ở bước 2, mức theo chỉ định ban đầu của bác sĩ. Thực tế khách đóng ngay lúc check-in hay sau khi bác sĩ chỉ định? Có trường hợp nào không phải tạm ứng không, ví dụ công ty bảo hiểm đã gửi thư bảo lãnh trước? |
| 23 | QL04 | (\*) Khi bảo hiểm tư nhân từ chối bảo lãnh, bộ phận xử lý thế nào (thu tiền và hướng dẫn khách tự nộp hồ sơ bồi thường, chờ bổ sung hồ sơ, hay cách khác)? |
| 24 | T25-21 | Khi bảo lãnh chỉ được chấp thuận một phần, phần không được chấp thuận được trừ vào tiền tạm ứng, đúng không ạ? Khách được báo phần không được chấp thuận như thế nào (tại quầy, bằng văn bản)? |
| 25 | QN04 | (\*) Thời gian chờ duyệt bảo lãnh thường là bao lâu (dưới 15, 15–30, 30–60 hay trên 60 phút)? |
| 26 | QL09 | Tình huống nào khiến bảo lãnh bị chậm hoặc phát sinh tranh chấp? |
| 27 | T25-22 | (\*) Trong lúc chờ bảo lãnh, người bệnh có được đi lĩnh thuốc trước không, hay phải chờ xong bảo lãnh? |
| 28 | T25-23 | Trong khoảng 10 ca bảo lãnh thì có bao nhiêu ca được chấp thuận toàn bộ, bao nhiêu ca chấp thuận một phần, bao nhiêu ca bị từ chối? |
| 29 | QLHC09 | Với ca chuyển nhập viện hoặc chuyển viện, phần thanh toán và bảo hiểm của lượt khám ngoại trú được xử lý thế nào, có khác ca bình thường không? |
| 30 | QNHC05 | Với các ca này, việc duyệt bảo hiểm hoặc hoàn tất thanh toán mất bao lâu (dưới 15, 15–30, 30–60 hay trên 60 phút)? |
| 31 | QL10 | Theo anh/chị, nếu được thay đổi một điều trong quy trình đặt lịch, thanh toán hoặc bảo lãnh hiện nay thì nên thay đổi gì? |

![Email nhóm gửi bệnh viện](../../evidence/t25-email-vinmec/email-gui-2026-12-03.png)

**Hình 3.1. Email nhóm gửi bệnh viện ngày 03/12/2026 (phần đầu, câu 1–5)**

![Email bệnh viện trả lời](../../evidence/t25-email-vinmec/email-tra-loi-2026-12-08.png)

**Hình 3.2. Email bệnh viện trả lời ngày 08/12/2026**
