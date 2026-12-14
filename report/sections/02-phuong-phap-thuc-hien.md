# CHƯƠNG 2\. HỆ THỐNG QUY TRÌNH NGHIỆP VỤ

> Người viết mục 2.2: Nguyễn Thị Tường Vy (26410158), task T55. **Bản chỉnh sửa ngày 14/12/2026**, căn cứ khung báo cáo tại PR \#117 và phân công tại issue \#54. Phần này chỉ bao gồm mục 2.2; mục 2.1 do T17 phụ trách. Số thứ tự tài liệu tham khảo \[n\] sẽ được đánh lại khi ghép báo cáo chung.

## 2.2. Phạm vi khảo sát và phương pháp thu thập dữ liệu

Phần này trình bày phạm vi khảo sát thực tế của đề tài và các phương pháp thu thập, chuẩn hóa dữ liệu phục vụ phân tích quy trình khám ngoại trú. Nội dung chỉ tập trung vào công việc khảo sát thuộc T55; kiến trúc quy trình được trình bày tại mục 2.1, còn mô hình hóa BPMN, phân tích quy trình và mô phỏng được trình bày ở các chương tương ứng theo khung báo cáo.

### 2.2.1. Phạm vi khảo sát

Phạm vi khảo sát cụ thể hóa phạm vi đề tài ở mục 1.5 thành những gì nhóm thực sự đi thu thập dữ liệu, gồm bốn điểm.

**Địa điểm và loại hình.** Khu khám ngoại trú của Bệnh viện Đa khoa Quốc tế Vinmec Central Park, TP. Hồ Chí Minh. Câu hỏi bám theo lượt khám ngoại trú từ đặt lịch đến nhận thuốc (quy trình C1) và phần thanh toán, bảo lãnh bảo hiểm (C3); các câu về hội chẩn và chuyển viện chỉ hỏi nhân viên y tế ở mức mô tả cách làm chung. Nhóm không khảo sát nội trú, cấp cứu, phẫu thuật, tiêm chủng hay các cơ sở khác của hệ thống; thông tin chung của hệ thống chỉ dùng làm tài liệu tham khảo.

**Đối tượng.** Người bệnh và người nhà đi cùng đã khám ngoại trú tại Vinmec (phỏng vấn và khảo sát), cùng nhân viên y tế của khu khám (bác sĩ, điều dưỡng). Bộ câu hỏi còn có phần cho nhân viên tiếp đón, thu ngân, bảo hiểm, kỹ thuật viên, dược sĩ và quản lý, nhưng các nhóm này chưa phỏng vấn được (Bảng 2.1). Nhóm không chọn mẫu ngẫu nhiên: người tham gia là những người nhóm tiếp cận được, nên kết quả chỉ mô tả trải nghiệm của họ, không đại diện cho toàn bộ người bệnh của Vinmec.

**Thời gian.** Bộ câu hỏi và phiếu khảo sát hoàn thành đến 22/11/2026. Các buổi phỏng vấn diễn ra từ 27/11 đến 03/12/2026; 11 phản hồi khảo sát đều được gửi ngày 30/11/2026 và được đọc ngày 01/12/2026; biên bản giả định về thu ngân, bảo hiểm lập ngày 08/12/2026 sau khi bệnh viện từ chối phỏng vấn.

**Quy mô và điều kiện tham gia.** Bảng 2.1 so sánh kế hoạch với thực tế. Số buổi thực tế thấp hơn kế hoạch và chưa đủ để kết luận đã bão hòa thông tin; phần thanh toán, bảo lãnh chưa có người trong cuộc nào trả lời, nên nhận định về C3 chủ yếu dựa vào lời kể của người bệnh và giả định của nhóm. Người tham gia được hỏi chấp thuận trước khi hỏi; khảo sát chỉ đề nghị điền sau khi người bệnh khám xong; nhóm không thu tên, số điện thoại, mã bệnh nhân hay thông tin bệnh án (mục 2.2.2.7).

**Bảng 2.1. Phạm vi và quy mô thu thập: kế hoạch và thực tế**

| Đối tượng | Hình thức | Kế hoạch | Thực tế | Ghi chú |
| :---- | :---- | :---- | :---- | :---- |
| Người bệnh, người nhà | Phỏng vấn | 15–20 | 3 | PV-BN-01 đến PV-BN-03; không tính PV-BN-04 (mô phỏng) |
| Người bệnh, người nhà | Khảo sát Google Form | tối thiểu 30 | 11 | 4 người bệnh, 7 người nhà; dữ liệu đọc ngày 01/12/2026 |
| Bác sĩ | Phỏng vấn | 2–3 | 1 | PV-BS-01 |
| Điều dưỡng | Phỏng vấn | 3–4 | 1 | PV-ĐD-01 |
| Tiếp đón, thu ngân | Phỏng vấn | 3–4 | 0 | Bệnh viện từ chối qua email |
| Bảo hiểm | Phỏng vấn | 1–2 | 0 | Bệnh viện từ chối; PV-TN-01 chỉ là giả định của nhóm |
| Kỹ thuật viên xét nghiệm, chẩn đoán hình ảnh | Phỏng vấn | 2–3 | 0 | Chưa có buổi nào |
| Dược sĩ | Phỏng vấn | 2 | 0 | Chưa có buổi nào |
| Quản lý | Phỏng vấn | 2–3 | 0 | Chưa có buổi nào |

*Nguồn: interviews/summary.md (Bảng 2\) và interviews/survey/Data\_real.md.*

### 2.2.2. Phương pháp thu thập dữ liệu

![Quy trình thu thập và chuẩn hóa dữ liệu](../assets/hinh-2-1-quy-trinh-thuc-hien.png)![][image1]  
Hình 2.1. Quy trình thu thập và chuẩn hóa dữ liệu

*Nguồn: nhóm xây dựng.*

#### 2.2.2.1. Tổng quan các nguồn dữ liệu

Do không có quyền truy cập hệ thống thông tin của bệnh viện (HIS) và hồ sơ bệnh án, nhóm kết hợp nhiều nguồn ngoài và đối chiếu chúng với nhau. Bảng 2.2 liệt kê từng nguồn, quy mô thực hiện được và độ tin cậy.

**Bảng 2.2. Các nguồn dữ liệu của đề tài**

| Nguồn | Mục đích | Quy mô thực hiện | Tính chất, độ tin cậy |
| :---- | :---- | :---- | :---- |
| Bằng chứng công khai (trang của Vinmec, văn bản pháp luật, bảng giá, sơ đồ tổ chức) | Dựng mô tả, BPMN as-is; lấy tham số cho mô phỏng | Mỗi nguồn ghi URL, ngày cập nhật, ngày truy cập | Dữ liệu thật. Cao với trang chính thức; thấp với bài của bên thứ ba |
| Phỏng vấn người bệnh (BN-01 đến BN-03) | Thứ tự các bước, điểm đau, thời gian ước lượng | 3 buổi, qua điện thoại, 20 đến 30 phút | Dữ liệu thật. Thấp đến trung bình (nhớ lại) |
| Phỏng vấn nhân viên y tế (BS-01, ĐD-01) | Cách làm việc, số liệu ước lượng | 2 buổi ngày 03/12/2026: 1 bác sĩ, 1 điều dưỡng | Dữ liệu thật. Thấp đến trung bình (mỗi vai trò một người) |
| Biên bản thu ngân, bảo hiểm, tổng đài (PV-TN-01) | Giả định thống nhất cho C3 | Không phỏng vấn được; bệnh viện từ chối | Giả định của nhóm, không phải lời của nhân viên Vinmec |
| Khảo sát người bệnh (Google Form) | Thời gian chờ theo khoảng, mức hài lòng, điểm đau | 11 phản hồi tính đến 01/12/2026 (mục tiêu: 30\) | Dữ liệu thật. Mẫu nhỏ, không ngẫu nhiên |
| Dữ liệu dựng thử: 30 dòng khảo sát (MP-01 đến MP-30), biên bản BN-04 | Thử cách tổng hợp, vẽ journey map | 30 dòng và 1 biên bản | Mô phỏng, không dùng làm bằng chứng |
| Event log thời gian khám | Tính thời gian chu kỳ, tỉ lệ chờ, chi phí | 33 lượt (L01 đến L33), 338 dòng; phân tích 30 lượt Vinmec | Mô phỏng, chỉ minh họa phương pháp |
| Đơn giá nhân công và giá dịch vụ | Tính chi phí nhân công mỗi lượt | 8 vai trò nhân công, 8 dịch vụ | Lấy từ tin tuyển dụng và bảng giá niêm yết, không phải lương, chi phí của Vinmec |

*Nguồn: nhóm tổng hợp từ thư mục interviews/, data/ và evidence/ của kho mã nguồn.*

#### 2.2.2.2. Bằng chứng công khai

Nhóm thu thập thông tin công khai về quy trình khám, đặt lịch qua tổng đài, website và ứng dụng MyVinmec, thủ tục bảo hiểm, giờ làm việc, bảng giá dịch vụ và sơ đồ tổ chức. Nguồn chính thức của Vinmec được ưu tiên; bài viết của bên thứ ba chỉ dùng khi không có nguồn chính thức và được đánh dấu là nguồn yếu. Nhóm cũng tham khảo các văn bản của Bộ Y tế, gồm hướng dẫn quy trình khám bệnh \[8\] và Bộ tiêu chí chất lượng bệnh viện \[9\], để xác định bối cảnh và đối chiếu thông tin công khai; các văn bản này không thay thế bằng chứng về quy trình nội bộ thực tế của Vinmec. Khi hai nguồn mâu thuẫn, nhóm chốt theo nguồn chính thức mới nhất và ghi lại lý do (ví dụ giờ khám ngoại trú theo trang giờ làm việc của Vinmec cập nhật 19/10/2026 thay vì bảng giờ trên trang trung gian).

#### 2.2.2.3. Phỏng vấn

**Thiết kế bộ câu hỏi (T18).** Bộ câu hỏi gồm 42 câu: 10 câu định tính (QL01–QL10) và 10 câu định lượng (QN01–QN10), mỗi loại gồm 5 câu có cấu trúc (đáp án chọn sẵn) và 5 câu không cấu trúc (trả lời mở); 2 câu dự phòng (DP01–DP02); và 20 câu về hội chẩn, chuyển viện (QLHC01–QLHC10, QNHC01–QNHC10) cũng chia theo cùng cách. Mỗi câu gắn thẻ đối tượng phù hợp trong 8 nhóm: người bệnh, nhân viên tiếp đón và thu ngân, nhân viên bảo hiểm, điều dưỡng, bác sĩ, kỹ thuật viên cận lâm sàng, dược sĩ và quản lý. Câu hỏi bám theo quy trình tham chiếu tám bước từ đặt lịch đến nhận thuốc, dựng từ hướng dẫn quy trình khám bệnh của Bộ Y tế \[8\] và trang quy trình của Vinmec \[11\]; bảng này được ghi rõ là giả định, cần xác nhận khi phỏng vấn.

**Kịch bản và nguyên tắc hỏi.** Mỗi buổi chọn 8 đến 12 câu phù hợp với đối tượng, riêng người bệnh chỉ hỏi 5 đến 7 câu. Buổi phỏng vấn đi theo trình tự: mở đầu và xin chấp thuận, khởi động, mô tả quy trình bằng câu định tính, thu số liệu bằng câu định lượng, đào sâu bằng câu hỏi dò, tổng kết để xác nhận lại. Nhóm hỏi câu mở trước, câu đóng sau; không gợi ý đáp án, không phê bình cách làm hiện tại; yêu cầu người trả lời kể một lần khám gần nhất cụ thể thay vì nói chung chung \[2\]. Với câu định lượng, nếu người trả lời không nhớ chính xác thì ghi khoảng giá trị (thấp nhất, thường gặp, cao nhất) và đánh dấu là ước lượng. Kế hoạch là mỗi buổi có một người hỏi và một người ghi biên bản; thực tế mỗi buổi do một thành viên vừa hỏi vừa ghi.

**Ghi biên bản (T29).** Biên bản theo mẫu thống nhất, đặt mã buổi theo cú pháp PV-\[đối tượng\]-\[số thứ tự\] (ví dụ PV-BN-01), ghi mã câu hỏi, trả lời tóm tắt, ví dụ cụ thể và phát hiện ban đầu; hoàn thiện trong 24 giờ. Biên bản chỉ ghi vai trò của người được hỏi, không ghi tên. Việc chuẩn hóa và tổng hợp các biên bản được nêu ở mục 2.2.2.7. Chỉ ghi âm khi người được hỏi đồng ý, và tệp ghi âm không được đưa vào kho mã nguồn.

**Thực tế thực hiện (T24, T25, T26).** Kế hoạch ban đầu gợi ý 15 đến 20 người bệnh và nhiều nhân viên thuộc từng bộ phận. Thực tế nhóm phỏng vấn được 5 buổi với người thật, đều qua điện thoại: 3 người bệnh ngày 27 và 28/11/2026, 1 bác sĩ và 1 điều dưỡng ngày 03/12/2026 (Bảng 2.3). Nhóm gửi email xin phỏng vấn thu ngân, bộ phận bảo hiểm và tổng đài của Vinmec Central Park; bệnh viện trả lời chưa thể cung cấp vì thuộc phạm vi bảo mật và vận hành nội bộ. Vì vậy nhóm lập biên bản PV-TN-01 gồm các giả định, mỗi giả định ghi mức căn cứ: **nguồn** (trang chính thức của Vinmec nói đúng ý đó), **lời kể** (suy từ phỏng vấn hoặc khảo sát, độ tin cậy thấp) hoặc **giả định của nhóm** (chưa có nguồn nào nói). Biên bản này dùng để thống nhất tham số giữa các sơ đồ, không phải bằng chứng thực nghiệm.

**Bảng 2.3. Các buổi phỏng vấn và biên bản**

| Mã | Đối tượng | Ngày | Hình thức, thời lượng | Người hỏi | Tính chất |
| :---- | :---- | :---- | :---- | :---- | :---- |
| BN-01 | Người bệnh | 27/11/2026 | Điện thoại, 26 phút | Tú Phương | Thật |
| BN-02 | Người bệnh | 28/11/2026 | Điện thoại, 30 phút | Tú Phương | Thật |
| BN-03 | Người bệnh, có người nhà trả lời cùng | 28/11/2026 | Điện thoại, 20 phút | Tú Phương | Thật |
| BN-04 | Người bệnh nước ngoài (tình huống dựng) | – | Không có buổi phỏng vấn | Tú Phương | Mô phỏng |
| BS-01 | Bác sĩ khám ngoại trú | 03/12/2026 | Điện thoại, 10 phút | Tường Vy | Thật |
| ĐD-01 | Điều dưỡng khoa khám bệnh | 03/12/2026 | Điện thoại, 35 phút | Tường Vy | Thật |
| TN-01 | Thu ngân, bảo hiểm, tổng đài | 08/12/2026 | Không thực hiện được | Duy Phúc | Giả định |

*Nguồn: interviews/notes/ của kho mã nguồn. Tên người hỏi viết tắt theo tên thành viên nhóm. Mã đầy đủ của biên bản có tiền tố PV- (ví dụ PV-BN-01).*

#### 2.2.2.4. Khảo sát người bệnh

Nhóm dựng phiếu khảo sát trên Google Form (T19), ẩn danh, thời gian trả lời khoảng 8 phút, chỉ đề nghị điền sau khi người bệnh hoàn tất khám để không ảnh hưởng việc khám chữa bệnh. Phiếu có câu chấp thuận tham gia và 21 câu chia thành bốn phần (Bảng 2.4). Câu hỏi về mức đồng ý và mức hài lòng dùng thang 5 mức kèm lựa chọn "Không áp dụng"; thời gian chờ từng bước dùng các khoảng chọn sẵn để người trả lời không phải nhớ chính xác từng phút; câu 20 hỏi khả năng giới thiệu theo thang 0 đến 10 theo tinh thần chỉ số NPS \[6\]. Phiếu tham khảo hướng dẫn khảo sát hài lòng người bệnh của Bộ Y tế \[10\] và thang đo chất lượng dịch vụ SERVQUAL \[5\], và được đối chiếu với các câu phỏng vấn nhóm người bệnh (ví dụ câu 3–4 với QL01, câu 12–13 với QN10, câu 17–18 với QL07).

**Bảng 2.4. Cấu trúc phiếu khảo sát người bệnh**

| Phần | Câu | Nội dung | Thang đo |
| :---- | :---- | :---- | :---- |
| 1\. Thông tin chung | 1–6 | Vai trò, số lần khám, hình thức đến, kênh đặt lịch, hình thức thanh toán, dịch vụ đã dùng | Lựa chọn một hoặc nhiều đáp án |
| 2\. Thời gian chờ | 7–14 | Thời gian chờ từng bước, tổng thời gian có mặt, số lần xếp hàng, các điểm phải chờ | Khoảng thời gian chọn sẵn |
| 3\. Trải nghiệm và thông tin | 15–16 | Mức đồng ý với 6 nhận định; mức hài lòng với 6 nội dung | Thang 5 mức, có "Không áp dụng" |
| 4\. Ý kiến | 17–21 | Bước tốn thời gian nhất (chọn tối đa 2), khó khăn, điều muốn thay đổi, khả năng giới thiệu, khả năng quay lại | Lựa chọn, câu mở, thang 0–10 |

*Nguồn: interviews/survey/questions.md.*

Mục tiêu của nhóm là tối thiểu 30 phản hồi (T26). Tại thời điểm đọc dữ liệu ngày 01/12/2026 mới có 11 phản hồi, gồm 4 người bệnh và 7 người nhà đi cùng, tất cả được gửi trong ngày 30/11/2026, thu qua mạng, không chọn ngẫu nhiên và được gán mã KS-01 đến KS-11. Phiếu không hỏi cơ sở khám, nên không loại trừ được phản hồi về cơ sở khác của hệ thống Vinmec. Nhóm cũng dựng thử 30 dòng khảo sát mô phỏng (tiền tố MP-) để kiểm tra cách tổng hợp và vẽ journey map khi chưa có đủ phản hồi thật. Hai bộ dữ liệu được lưu ở hai tệp riêng và không bao giờ gộp với nhau; chỉ dữ liệu thật được dùng làm bằng chứng.

#### 2.2.2.5. Ghi nhận thời gian và event log

Để đo thời gian từng bước, nhóm thiết kế event log theo định dạng quen thuộc trong khai phá quy trình: mỗi dòng là một hoạt động của một lượt khám, gồm mã lượt ẩn danh (L01, L02, ...), tên hoạt động lấy từ một danh mục thống nhất, thời điểm bắt đầu và kết thúc chính xác đến phút, vai trò thực hiện và ghi chú bối cảnh. Hướng dẫn ghi có các quy tắc chính: ghi theo giờ đồng hồ tại chỗ; ghi thời gian chờ thành hoạt động riêng vì đây là dữ liệu quan trọng nhất để tìm lãng phí; ghi hai dòng cho hoạt động lặp lại như hai lần thanh toán; ghi các hoạt động song song bằng các dòng chồng giờ; không ghi tên người, hồ sơ hay chẩn đoán.

Kế hoạch yêu cầu quan sát và ghi ít nhất ba lượt khám thực tế, nhưng **mục tiêu này chưa đạt**: nhóm không quan sát trực tiếp được lượt khám nào tại Vinmec. Ngày 08/12/2026, nhóm hỏi qua mạng xã hội để xin ghi thời gian ba lượt khám tại Vinmec, nhưng người được hỏi không đồng ý đưa thông tin vào đề tài nên nhóm không sử dụng. Do đó event\_log.csv là **dữ liệu mô phỏng** gồm hai phần:

- **L01–L30:** giả lập theo các thông tin Vinmec công bố (giờ khám 07:30–12:00 và 13:00–16:30; mỗi lượt khám trung bình khoảng 30 phút; xét nghiệm đơn giản chờ 1 đến 2 giờ; bảo lãnh bảo hiểm 15 đến 45 phút), các khoảng thời gian còn lại là giả định của nhóm; tệp được sinh bằng một script có thể chạy lại.  
    
- **L31–L33:** dựng từ vài mốc giờ in trên chứng từ của ba lượt khám ngoài Vinmec (hai bệnh viện công, một phòng khám tư) với sự đồng ý của người đứng tên; chỉ giờ trong ngày là lấy từ chứng từ, thứ tự các bước và các giờ còn lại là giả định. Nhóm không lưu ảnh chứng từ, tên, tên cơ sở, chẩn đoán hay hình thức chi trả. Khi phân tích Vinmec, ba lượt này bị loại, chỉ còn 30 lượt.

Hệ quả là kết quả tính từ event log chỉ minh họa cách đo và cách phân tích; chúng không chứng minh Vinmec Central Park có điểm nghẽn đó. Nhóm đối chiếu các khoảng thời gian trong log với ba lời kể của người bệnh nhưng không dùng lời kể để chỉnh log, vì lời kể là ký ức và độ tin cậy thấp.

#### 2.2.2.6. Thu thập đơn giá nhân công và giá dịch vụ

Để tính chi phí, nhóm lấy mức lương của 8 vai trò từ tin tuyển dụng (truy cập 04/12/2026), mỗi vai trò dùng một tin có ghi mức lương; đơn giá theo giờ bằng trung bình của mức thấp nhất và cao nhất chia cho 208 giờ mỗi tháng (48 giờ mỗi tuần nhân 52 tuần chia 12 tháng, là giả định của nhóm). Đây không phải lương của Vinmec, vì tin tuyển dụng của Vinmec chỉ ghi "thỏa thuận" hoặc "cạnh tranh", và chưa tính bảo hiểm, thưởng hay chi phí gián tiếp, nên kết quả là cận dưới. Giá dịch vụ lấy từ bảng giá niêm yết của Vinmec Central Park áp dụng từ 14/10/2025; đó là số tiền người bệnh trả chứ không phải chi phí của bệnh viện nên không cộng vào chi phí nguồn lực.

#### 2.2.2.7. Chuẩn hóa và đối chiếu dữ liệu thu thập

Biên bản của 7 buổi (5 phỏng vấn thật, 1 mô phỏng, 1 giả định) được chuẩn hóa theo cùng một mẫu và tổng hợp trong một tệp chung (T29). Việc chuẩn hóa có bốn quy tắc:

- **Mỗi ý gắn mã buổi.** Mọi ý và số liệu trong bản tổng hợp ghi kèm mã buổi (PV-BN-01...) để truy ngược về biên bản gốc.  
- **Tách thật, mô phỏng, giả định.** Biên bản PV-BN-04 mang nhãn dữ liệu mô phỏng và PV-TN-01 là giả định của nhóm; hai biên bản này không tính vào bất kỳ số đếm hay số liệu phỏng vấn nào, và nội dung PV-TN-01 chỉ nằm ở một mục riêng.  
- **Ghi mức tin cậy của số liệu.** Số liệu định lượng đều do người trả lời nhớ lại, nên ghi theo ba mốc (nhỏ nhất, thường gặp, lớn nhất) kèm mức tin cậy thấp hoặc trung bình. Điểm nghẽn được xếp theo số buổi thật nêu ra; ý do người ghi tự rút ra từ câu trả lời được đánh dấu riêng.  
- **Giữ các điểm chưa thống nhất.** Khi các buổi nói khác nhau, nhóm không chọn một phía mà ghi thành việc cần xác minh. Ví dụ điều dưỡng cho biết kết quả xét nghiệm máu có sau vài giờ đến khoảng 24 giờ, trong khi người bệnh kể 60 đến 90 phút.

Bản tổng hợp gồm chín bảng: danh sách buổi, so sánh kế hoạch với thực tế, tổng hợp định tính theo câu hỏi, tổng hợp định lượng, quy trình as-is hợp nhất theo tám bước, điểm nghẽn, đề xuất của người được phỏng vấn, các điểm cần xác minh và danh mục kiểm tra. Các bảng này được bàn giao làm dữ liệu đầu vào cho những phần mô hình hóa và phân tích ở các chương tiếp theo.

**Bảo mật và đạo đức thu thập dữ liệu.** Người tham gia được giới thiệu mục đích học tập và được hỏi chấp thuận trước khi phỏng vấn; việc ghi âm cần có chấp thuận riêng. Người tham gia có thể bỏ qua câu hỏi hoặc dừng trao đổi. Khảo sát chỉ được đề nghị sau khi người bệnh hoàn tất khám. Nhóm không thu thập tên, số điện thoại, mã bệnh nhân, hồ sơ bệnh án hay chẩn đoán; biên bản chỉ ghi vai trò, event log dùng mã lượt ẩn danh và phản hồi khảo sát dùng mã KS-xx. Các biện pháp này được thực hiện theo nguyên tắc bảo vệ dữ liệu cá nhân quy định tại Luật số 91/2025/QH15 \[15\] và văn bản hướng dẫn thi hành \[16\].

*Nguồn: interviews/summary.md, interviews/notes/.*

## Tài liệu tham khảo (phần 2.2)

1. M. Dumas, M. La Rosa, J. Mendling, and H. A. Reijers, *Fundamentals of Business Process Management*, 2nd ed. Berlin, Germany: Springer, 2018, doi: 10.1007/978-3-662-56509-4.  
2. S. Kvale and S. Brinkmann, *InterViews: Learning the Craft of Qualitative Research Interviewing*, 2nd ed. Los Angeles, CA, USA: SAGE Publications, 2009\.  
3. Object Management Group, *Business Process Model and Notation (BPMN)*, Version 2.0, formal/2011-01-03, 2011\.  
4. J. P. Womack and D. T. Jones, *Lean Thinking: Banish Waste and Create Wealth in Your Corporation*, rev. ed. New York, NY, USA: Free Press, 2003\.  
5. A. Parasuraman, V. A. Zeithaml, and L. L. Berry, "SERVQUAL: A multiple-item scale for measuring consumer perceptions of service quality," *Journal of Retailing*, vol. 64, no. 1, pp. 12–40, 1988\.  
6. F. F. Reichheld, "The one number you need to grow," *Harvard Business Review*, vol. 81, no. 12, pp. 46–54, Dec. 2003\.  
7. V. Braun and V. Clarke, "Using thematic analysis in psychology," *Qualitative Research in Psychology*, vol. 3, no. 2, pp. 77–101, 2006, doi: 10.1191/1478088706qp063oa.  
8. Bộ Y tế, "Quyết định số 1313/QĐ-BYT ngày 22/4/2013 về việc ban hành Hướng dẫn quy trình khám bệnh tại Khoa Khám bệnh của bệnh viện," Hà Nội, 2013\. [https\://bvyhoccotruyenhatinh.vn/images/vanban/QD1313BYT%20%281%29.pdf](https://bvyhoccotruyenhatinh.vn/images/vanban/QD1313BYT%20%281%29.pdf) (truy cập 13/12/2026).  
9. Bộ Y tế, "Quyết định số 6858/QĐ-BYT ngày 18/11/2016 về việc ban hành Bộ tiêu chí chất lượng bệnh viện Việt Nam," Hà Nội, 2016\. [https\://benhvientinh.quangtri.gov.vn/vi/nvlaws/Quyet-dinh/Bo-tieu-chi-chat-luong-benh-vien-Viet-Nam-phien-ban-2-0-26/](https://benhvientinh.quangtri.gov.vn/vi/nvlaws/Quyet-dinh/Bo-tieu-chi-chat-luong-benh-vien-Viet-Nam-phien-ban-2-0-26/) (truy cập 13/12/2026).  
10. Bộ Y tế, "Quyết định số 3869/QĐ-BYT ngày 28/08/2019 ban hành các mẫu phiếu và hướng dẫn khảo sát hài lòng người bệnh và nhân viên y tế," Hà Nội, 2019\. [https\://soyte.tuyenquang.gov.vn/van-ban/3869-qd-byt.doc](https://soyte.tuyenquang.gov.vn/van-ban/3869-qd-byt.doc) (truy cập 13/12/2026).  
11. Vinmec, "Quy trình khám chữa bệnh tại Vinmec" (cập nhật 19/10/2026). [https\://www\.vinmec.com/vie/bai-viet/quy-trinh-kham-chua-benh-tai-vinmec-vi](https://www.vinmec.com/vie/bai-viet/quy-trinh-kham-chua-benh-tai-vinmec-vi) (truy cập 13/12/2026).  
12. A. Berti, S. J. van Zelst, and W. van der Aalst, "Process Mining for Python (PM4Py): Bridging the gap between process- and data science," *arXiv*:1905.06169, 2019\.  
13. SimPy Team, *SimPy: Discrete event simulation for Python*, documentation. [https\://simpy.readthedocs.io](https://simpy.readthedocs.io) (truy cập 13/12/2026).  
14. Camunda, "Developer quickstart with Docker Compose," Camunda 8.9 Self-Managed documentation. [https\://docs.camunda.io/docs/8.9/self-managed/quickstart/developer-quickstart/docker-compose/](https://docs.camunda.io/docs/8.9/self-managed/quickstart/developer-quickstart/docker-compose/) (truy cập 13/12/2026).  
15. Quốc hội nước Cộng hòa xã hội chủ nghĩa Việt Nam, "Luật Bảo vệ dữ liệu cá nhân, Luật số 91/2025/QH15," Hà Nội, 26/6/2025. [https\://vanban.chinhphu.vn/?docid=214590\&pageid=27160](https://vanban.chinhphu.vn/?docid=214590&pageid=27160) (truy cập 13/12/2026).  
16. Chính phủ nước Cộng hòa xã hội chủ nghĩa Việt Nam, "Nghị định số 356/2025/NĐ-CP ngày 31/12/2025 quy định chi tiết một số điều và biện pháp thi hành Luật Bảo vệ dữ liệu cá nhân," Hà Nội, 2025\.

